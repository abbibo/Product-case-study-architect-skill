#!/usr/bin/env python3
"""Tests for example case study quality scores, CLI execution, and weak-draft detection."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
VALIDATE_SCRIPT = SKILL_ROOT / "scripts" / "validate-case-study.py"

SCENARIO_MAP = [
    ("mobile-app", "mobile-app-case-study.md"),
    ("saas-dashboard", "saas-case-study.md"),
    ("marketing-website", "website-case-study.md"),
    ("design-system", "design-system-case-study.md"),
]


class TestCaseStudyStructureAndScoring(unittest.TestCase):
    def test_all_four_examples_pass_validation_and_reach_85_plus(self):
        with tempfile.TemporaryDirectory() as tmp:
            for fixture_dir, example_file in SCENARIO_MAP:
                report_path = Path(tmp) / f"{fixture_dir}-report.md"
                cmd = [
                    sys.executable,
                    str(VALIDATE_SCRIPT),
                    "--case-study",
                    str(SKILL_ROOT / "examples" / example_file),
                    "--project-data",
                    str(SKILL_ROOT / "tests" / "fixtures" / fixture_dir / "project-data.json"),
                    "--evidence",
                    str(SKILL_ROOT / "tests" / "fixtures" / fixture_dir / "evidence-register.json"),
                    "--output",
                    str(report_path),
                    "--min-score",
                    "85",
                ]
                proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
                self.assertEqual(
                    proc.returncode,
                    0,
                    f"{example_file} failed CLI validation:\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}",
                )
                payload = json.loads(proc.stdout)
                self.assertTrue(payload["passed"])
                self.assertTrue(payload["schemas_valid"])
                self.assertGreaterEqual(payload["score"], 85, f"{example_file} scored {payload['score']} < 85")
                self.assertTrue(report_path.exists())

    def test_weak_unstructured_gallery_draft_scores_below_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            weak_md = Path(tmp) / "weak.md"
            weak_md.write_text(
                "# Cool App\n\n## Process\nFigma, Miro, Photoshop, After Effects, Sketch.\n\n![ ](screen.png)\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(VALIDATE_SCRIPT), "--case-study", str(weak_md), "--min-score", "85"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(proc.returncode, 0)
            payload = json.loads(proc.stdout)
            self.assertLess(payload["score"], 50)


if __name__ == "__main__":
    unittest.main()
