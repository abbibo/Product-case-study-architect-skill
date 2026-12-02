#!/usr/bin/env python3
"""Tests for evidence schema conformance, traceability cross-refs, and anti-fabrication guards."""

from __future__ import annotations

import importlib.util
import json
import sys
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
VALIDATE_PATH = SKILL_ROOT / "scripts" / "validate-case-study.py"

spec = importlib.util.spec_from_file_location("validate_case_study", VALIDATE_PATH)
assert spec and spec.loader
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

FIXTURES = SKILL_ROOT / "tests" / "fixtures"
SCENARIOS = ["mobile-app", "saas-dashboard", "marketing-website", "design-system"]


class TestEvidenceValidation(unittest.TestCase):
    def test_all_fixture_evidence_registers_conform_to_schema(self):
        schema = json.loads((SKILL_ROOT / "schemas" / "evidence.schema.json").read_text(encoding="utf-8"))
        for name in SCENARIOS:
            ev_path = FIXTURES / name / "evidence-register.json"
            data = json.loads(ev_path.read_text(encoding="utf-8"))
            errors = validator.validate_against_schema(data, schema, f"${name}")
            self.assertEqual(errors, [], f"Schema errors in {name}: {errors}")

    def test_invalid_source_type_and_bad_id_rejected(self):
        schema = json.loads((SKILL_ROOT / "schemas" / "evidence.schema.json").read_text(encoding="utf-8"))
        bad_register = {
            "schema_version": "1.0.0",
            "project_id": "bad-proj",
            "generated_at": "2026-11-30T00:00:00Z",
            "claims": [
                {
                    "id": "BAD-1",
                    "claim": "Short",
                    "category": "user_research",
                    "source_type": "made_up_guess",
                    "source_ref": "nowhere",
                    "confidence": "high",
                    "verification_status": "verified",
                }
            ],
        }
        errors = validator.validate_against_schema(bad_register, schema, "$bad")
        self.assertTrue(any("BAD-1" in e for e in errors))
        self.assertTrue(any("made_up_guess" in e for e in errors))
        self.assertTrue(any("minLength" in e for e in errors))

    def test_cross_reference_catches_missing_evidence_and_false_verified_outcome(self):
        project_data = json.loads((FIXTURES / "mobile-app" / "project-data.json").read_text(encoding="utf-8"))
        evidence_data = json.loads((FIXTURES / "mobile-app" / "evidence-register.json").read_text(encoding="utf-8"))

        # Inject a broken reference and an unbacked verified outcome
        project_data["evidence_ids"].append("EV-999")
        project_data["outcomes"]["items"].append({
            "metric_or_outcome": "Fake Checkout Lift",
            "value": "+42%",
            "verification_status": "verified",
            "detail": "Fabricated number",
            "evidence_id": "EV-008",
        })
        errors, _ = validator.check_cross_references(project_data, evidence_data)
        self.assertTrue(any("EV-999" in e for e in errors))
        self.assertTrue(any("validation_performed=false" in e for e in errors))

    def test_anti_fabrication_catches_fake_interviews_and_fake_metrics(self):
        evidence_data = json.loads((FIXTURES / "mobile-app" / "evidence-register.json").read_text(encoding="utf-8"))
        fake_md = """# CareLoop
## Overview
My role was lead designer. We interviewed 14 patients and ran 5-user usability tests.
## Outcomes
Our redesign increased conversion by 47% and reduced errors by 62% after launch.
"""
        audit = validator.analyze_case_study_markdown(fake_md, None, evidence_data)
        self.assertGreaterEqual(len(audit["anti_fabrication_errors"]), 2)
        self.assertEqual(audit["scorecard"]["accuracy_and_evidence"]["score"], 0)
        self.assertFalse(audit["target_met"])


if __name__ == "__main__":
    unittest.main()
