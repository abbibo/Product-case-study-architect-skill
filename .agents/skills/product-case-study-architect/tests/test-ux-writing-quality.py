#!/usr/bin/env python3
"""Tests for the integrated ux-writing skill bundle, registration, and writing audit rules."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = SKILL_ROOT.parent.parent.parent
UX_WRITING_ROOT = SKILL_ROOT / "skills" / "ux-writing"
VALIDATE_SCRIPT = SKILL_ROOT / "scripts" / "validate-case-study.py"

spec = importlib.util.spec_from_file_location("validate_case_study", VALIDATE_SCRIPT)
assert spec and spec.loader
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class TestUxWritingIntegrationAndQuality(unittest.TestCase):
    def test_ux_writing_bundle_structure_and_registration(self):
        required_files = [
            UX_WRITING_ROOT / "SKILL.md",
            UX_WRITING_ROOT / "ATTRIBUTION.md",
            UX_WRITING_ROOT / "references" / "ux-writing-principles.md",
            UX_WRITING_ROOT / "references" / "interface-microcopy-patterns.md",
            UX_WRITING_ROOT / "references" / "accessibility-and-localization.md",
            UX_WRITING_ROOT / "references" / "case-study-storytelling-and-editing.md",
            UX_WRITING_ROOT / "templates" / "ux-copy-audit-and-rewrite.md",
            UX_WRITING_ROOT / "templates" / "voice-and-terminology-guide.md",
            UX_WRITING_ROOT / "templates" / "ui-states-and-flows-copy.md",
            UX_WRITING_ROOT / "templates" / "case-study-writing-checklist.md",
            UX_WRITING_ROOT / "examples" / "ui-microcopy-transformations.md",
            UX_WRITING_ROOT / "examples" / "case-study-prose-transformations.md",
        ]
        for path in required_files:
            self.assertTrue(path.exists(), f"Missing ux-writing file: {path}")

        skill_md = (UX_WRITING_ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: ux-writing", skill_md)
        self.assertIn("description:", skill_md)

        parent_skill = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("skills/ux-writing/SKILL.md", parent_skill)

        skills_json = WORKSPACE_ROOT / ".agents" / "skills.json"
        self.assertTrue(skills_json.exists(), "Missing .agents/skills.json registration")
        cfg = json.loads(skills_json.read_text(encoding="utf-8"))
        paths = [entry.get("path") for entry in cfg.get("entries", [])]
        self.assertIn(".agents/skills/product-case-study-architect/skills", paths)

    def test_attribution_covers_mit_and_source_repositories(self):
        attribution = (UX_WRITING_ROOT / "ATTRIBUTION.md").read_text(encoding="utf-8")
        for repo in [
            "content-designer/ux-writing-skill",
            "humbleteam/ux-writing",
            "rshokhnur/skills",
            "jakubkrehel/skills",
            "tommyjepsen/awesome-ux-skills",
            "MIT License",
        ]:
            self.assertIn(repo, attribution)

    def test_writing_audit_flags_ai_tells_and_dense_generic_drafts(self):
        ai_fluff_md = """# Revolutionary App

In today's fast-paced digital world, users expect a seamless, cutting-edge, effortless experience. This isn't just a dashboard — it's peace of mind. Studies show users love clean UI, and in order to stay competitive our platform serves as a way to optimize everything effortlessly with world-class workflows.

## Research

We looked into the problem and discovered many exciting things across the board. This paragraph intentionally packs well over one hundred words into a dense unbroken wall of repetitive marketing text designed to test whether the automated UX writing evaluator flags paragraphs that exceed the scannable sixty-five word target for hiring managers who only spend two minutes scanning a portfolio case study before deciding whether to interview a candidate or move on to the next application in a crowded recruiting pipeline filled with generic templates and unsubstantiated buzzwords that fail to communicate any real design judgment or verifiable product evidence whatsoever.

## Process

Figma, Miro, Sketch, Notion, Principle.
"""
        audit = validator.analyze_case_study_markdown(ai_fluff_md)
        wa = audit["writing_audit"]
        rules_hit = {f["rule"] for f in wa["findings"]}

        self.assertIn("promotional_adjective", rules_hit)
        self.assertIn("preamble_or_filler", rules_hit)
        self.assertIn("negative_parallelism", rules_hit)
        self.assertIn("vague_attribution", rules_hit)
        self.assertIn("generic_headings", rules_hit)
        self.assertIn("dense_paragraphs", rules_hit)
        self.assertIn("tool_list_dump", rules_hit)
        self.assertLess(wa["writing_score"], 60)
        self.assertFalse(wa["passed_writing_gate"])

        with tempfile.TemporaryDirectory() as tmp:
            bad_path = Path(tmp) / "fluff.md"
            bad_path.write_text(ai_fluff_md, encoding="utf-8")
            proc = subprocess.run(
                [
                    sys.executable,
                    str(VALIDATE_SCRIPT),
                    "--case-study",
                    str(bad_path),
                    "--min-writing-score",
                    "85",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(proc.returncode, 0)

    def test_concise_designer_case_study_passes_both_scorecards_at_high_bar(self):
        concise_md = """# LedgerFlow: Fixing Multi-Role Invoice Approvals

## 01. Introduction

LedgerFlow helps finance teams review and approve vendor invoices in one queue. I audited the Next.js codebase and sharpened its RBAC workflow and UI copy.

![LedgerFlow approvals queue screen](public/screens/approvals-screen.png)
*Caption: Beta approvals screen capture mapped to `src/app/approvals/page.tsx`.*

## 02. Project Overview

- **My Role**: Senior Product Designer
- **What I Owned**: I mapped role permissions, tightened CTA and error copy, and defined edge-case states.
- **Team Collaboration**: I partnered with 1 PM and 2 engineers across an 8-week beta cycle.

## 03. The Problem: Email Loops Hid Approval Ownership

Submitters could not tell who held an invoice. Approvers opened 3 tabs to verify PDFs, PO budgets, and Slack notes (`EV-002`).

- **Constraints**: Fixed `src/lib/rbac.ts` roles (`submitter`, `approver`, `admin`, `viewer`) and 1280px desktop tables.
- **Design Challenge (HMW)**: How might we keep budget context beside the queue while enforcing strict RBAC rules?

## 04. Research & Discovery: PM Notes Plus Codebase Audit

> **Research Transparency Note**: Direct customer usability tests did not run during beta. Discovery combined 6 PM-supplied stakeholder interviews (`EV-002`) with a code audit.

I inventoried UI strings across `src/app/approvals/` and replaced vague `"Submit"` and `"Error"` labels with outcome-led copy.

## 05. Key Insights

1. **Tab Switching Stalled Decisions** — **Observation**: Approvers left the queue to check line items (`EV-002`). **Opportunity**: Co-locate invoice context inside a 560px drawer.
2. **Self-Approval Needed Upfront Guards** — **Observation**: Dual-role users hit API errors post-click (`EV-004`). **Opportunity**: Disable self-approval visibly with plain helper copy.

## 06. User Journey & Service Architecture

```mermaid
flowchart LR
  Submit["Upload Invoice"] --> Check{"Same Owner?"}
  Check -- "Yes" --> Route["Route to Admin"]
  Check -- "No" --> Drawer["Open 560px Drawer"]
```

## 07. Ideation, Trade-Offs & Flagship Decision

> **Exploration Note**: Alternatives below reflect a reconstructed design exploration grounded in beta code.

### Slide-Over Drawer Over Inline Table Buttons (`Strategic` + `Micro`)
- **Hook**: Inline approve buttons sped up clicks yet hid mismatched line items.
- **Before**: Full-page route jumps reset queue filters; bare `"Submit"` labels hid outcomes.
- **Decision & Rejected Options**: Selected a 560px drawer with `"Approve invoice"` and `"Request changes"` buttons. Rejected inline table approval due to audit risk.
- **After**: Approvers verify totals beside the queue, and failed mutations preserve typed notes.
- **Result**: Preserves filter state; 5-user timed usability testing remains queued.

## 08. Design Solution & UI Microcopy System

- **Typography & Tokens**: `Inter` with `tabular-nums` currency alignment and WCAG 2.2 AA badge contrast (`EV-007`).
- **Empty & Error States**: Empty queues display `"All caught up. 0 invoices waiting."` Failed requests show `"Couldn't save changes. Reconnect and retry."`
- **Accessibility**: Added `aria-busy` pending labels (`"Saving…"`) and `aria-live` error announcements (`EV-006`).

## 09. Validation, Impact & Honest Reflection

- **Impact (`verified` vs. `unverified_hypothesis`)**: Codebase QA verified RBAC enforcement (`EV-004`) and AA contrast (`EV-007`). Post-launch HEART time-on-task remains an unvalidated hypothesis (`EV-008`).
- **Learning**: Defining edge-case error copy and empty states with engineers early prevented brittle modals. Next, I would run 5 moderated triage sessions.
"""
        evidence_data = json.loads(
            (SKILL_ROOT / "tests" / "fixtures" / "saas-dashboard" / "evidence-register.json").read_text(encoding="utf-8")
        )
        project_data = json.loads(
            (SKILL_ROOT / "tests" / "fixtures" / "saas-dashboard" / "project-data.json").read_text(encoding="utf-8")
        )
        audit = validator.analyze_case_study_markdown(concise_md, project_data, evidence_data)
        self.assertGreaterEqual(audit["total_score"], 85)
        self.assertEqual(audit["anti_fabrication_errors"], [])
        self.assertEqual(audit["writing_audit"]["writing_score"], 100)
        self.assertLessEqual(audit["writing_audit"]["avg_sentence_words"], 20.0)
        self.assertEqual(audit["writing_audit"]["findings"], [])


if __name__ == "__main__":
    unittest.main()
