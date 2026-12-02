# Product Case Study Architect (UX Case Study Builder)

**Latest Version:** `v1.2.0` · **License:** [MIT](.agents/skills/product-case-study-architect/LICENSE)

An AI agent skill that investigates real product repositories, design files, and live sites to produce senior-level, evidence-based UI/UX case studies, discovery audits, and portfolio-ready web presentations.

---

## Download Latest Version

> **Release Retention Note:** Only the latest skill versions are kept in the repository (`v1.2.0` and `v1.1.0`); older packages (such as `v1.0.0`) are removed once superseded.

- **Direct Download (`v1.2.0`):** [Download `product-case-study-architect-v1.2.0.zip`](https://github.com/abbibo/product-case-study-architect-skill/raw/main/product-case-study-architect-v1.2.0.zip)
- **Repository Package (`v1.2.0`):** [`product-case-study-architect-v1.2.0.zip`](./product-case-study-architect-v1.2.0.zip)
- **Previous Retained Release (`v1.1.0`):** [`product-case-study-architect-v1.1.0.zip`](./product-case-study-architect-v1.1.0.zip)
- **All Releases:** [GitHub Releases](https://github.com/abbibo/product-case-study-architect-skill/releases)

---

## Integrated UX Writing Skill (`v1.2.0`)

- **Dedicated Companion Skill (`skills/ux-writing/`):** Embedded inside `.agents/skills/product-case-study-architect/skills/ux-writing/` and registered via `.agents/skills.json` for standalone or integrated activation.
- **Synthesized Standards:** Combines content design, terminology inventorying, Strip-Mode AI-tell removal, UI state/microcopy formulas, WCAG 2.2 AA & i18n copy rules, Relevance-Tested personas, single-actor journeys, and senior Product Designer storytelling ([Attribution & MIT Notices](.agents/skills/product-case-study-architect/skills/ux-writing/ATTRIBUTION.md)).
- **Automated Writing Quality Gate:** `scripts/validate-case-study.py` validates both the 100-point Case Study Scorecard and UX Writing Quality (`--min-writing-score`).

---

## What's New in `v1.1.0`

- **Messy-Project & Ambiguity Framing:** Captures real-world constraints (missing PRDs, unclear or over-prescriptive stakeholders, tight deadlines, skipped research compromises) as proof of senior adaptability rather than defensive gaps.
- **AI-Directed Execution ("CEO Mindset"):** Documents both designing *for* AI (generative/predictive UX, trust, fallback states) and building *with* AI (directing tools like Figma MCP and AI coding assistants from vision to working software).
- **Strategic-to-Micro Decision Inventory:** Mines **20–30 raw decisions** per project (including deliberate *non-decisions* and iterative attempts), pairing **Strategic** choices (problem framing, IA) with **Micro** craft (icon vs. text label, badge placement, microcopy, toast vs. banner).
- **Six-Part Decision Story Arc:** Funnels `20–30` raw decisions → `7–10` shortlisted → `3–4` flagship stories using **Title → Hook → Before (failed attempts) → The Decision → After → Result**.

---

## Quick Install

### Option 1 — Download & Extract ZIP
1. Download [`product-case-study-architect-v1.2.0.zip`](https://github.com/abbibo/product-case-study-architect-skill/raw/main/product-case-study-architect-v1.2.0.zip).
2. Extract it into your project's `.agents/skills/` folder (workspace install) or your global skills folder:
   - **Workspace:** `<your-workspace>/.agents/skills/product-case-study-architect/SKILL.md`
   - **Windows (Global):** `C:\Users\<YourUser>\.gemini\config\skills\product-case-study-architect\SKILL.md`
   - **macOS / Linux (Global):** `~/.gemini/config/skills/product-case-study-architect/SKILL.md`

### Option 2 — Clone with Git
```bash
git clone https://github.com/abbibo/product-case-study-architect-skill.git
```

---

## How It Works: Three Layers & Six Steps

### Architecture
- **Layer 01 — Product Intelligence:** Inspects source files, routes, components, design tokens, roles, UX states (`loading`/`empty`/`error`), and visual assets (`scripts/inspect-repository.py`, `scripts/collect-assets.py`). Classifies capabilities strictly as `implemented`, `partially_implemented`, `planned_or_inferred`, or `proposed_improvement`.
- **Layer 02 — Design Intelligence:** Applies NN/g heuristics, JTBD, Service Blueprints, WCAG 2.2 AA, and HEART/GSM, builds the 20–30 decision inventory, and enforces a strict **Zero-Fabrication Guard**.
- **Layer 03 — Storytelling Intelligence:** Adapts narrative weight (`4–14` sections) and visual art direction (`7` archetypes) into decision-driven case studies validated against a **100-point Quality Scorecard** (`>= 85/100` target via `scripts/validate-case-study.py`).

### Execution Steps
1. **Intake & Scope Alignment:** Clarify `"I"` vs. `"we"` ownership, constraints, ambiguity, AI context, and NDA rules (`templates/project-intake.md`).
2. **Repository & Asset Discovery:** Scan codebase/ZIP and deduplicate visual assets (`project-output/01-discovery/`).
3. **Product, User & UX Analysis:** Define problem, proto-personas/research, competitive context, and flows (`project-output/02-analysis/`).
4. **Decision Intelligence:** Build the 20–30 Strategic-to-Micro Decision Inventory, log messy-project compromises, and capture AI execution stories (`project-output/03-decisions/`).
5. **Narrative & Art Direction:** Structure 3–4 flagship Six-Part Decision Stories across the adaptive section blueprint (`templates/case-study-outline.md`).
6. **Output & Quality Validation:** Generate requested deliverables (`Output A–D`) and verify schema + evidence traceability (`project-output/validation-report.md`).

---

## Generated Outputs & Case Study Sections

### Deliverables (`project-output/`)
- **Output A:** Full evidence-backed Markdown case study (`04-final-case-study/case-study.md`)
- **Output B:** Responsive, accessible portfolio web presentation
- **Output C:** 10-minute interview presentation outline (`04-final-case-study/presentation-outline.md`)
- **Output D:** Discovery audit, decision log, `project-data.json`, `evidence-register.json`, and `validation-report.md`

### Adaptive 14-Section Blueprint
Compressed to 4–6 sections for compact scopes or weighted by archetype (`Mobile App`, `B2B SaaS`, `Marketing Website`, `Design System`):
1. **01. Introduction (Hero)** · **02. Project Overview** · **03. The Problem** · **04. Research & Discovery** · **05. Key Insights**
2. **06. User Journey & Architecture** · **07. Ideation, Trade-Offs & Exploration** *(3–4 Six-Part Decision Stories + Compromises & AI Execution)*
3. **08. Design Solution** · **09. UI Design & Visual System** · **10. Key Interactions & Edge-Case States**
4. **11. Validation & Iteration Status** · **12. Impact & Outcomes** · **13. Learnings & Reflection** · **14. Closing**

---

## Documentation & Tests

- [Full Skill README](.agents/skills/product-case-study-architect/README.md)
- [Skill Definition (`SKILL.md`)](.agents/skills/product-case-study-architect/SKILL.md)
- [Changelog](.agents/skills/product-case-study-architect/CHANGELOG.md)
- **Zero External Dependencies:** All inspection, validation, and test scripts run on Python 3.10+ standard library only.
