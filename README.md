# Product Case Study Architect (UX Case Study Builder)

**Latest Version:** `v1.0.0` · **License:** [MIT](.agents/skills/product-case-study-architect/LICENSE)

An AI agent skill that investigates real product repositories, design files, and live sites to produce senior-level, evidence-based UI/UX case studies, discovery audits, and portfolio-ready web presentations.

---

## Download Latest Version

- **Direct Download (`v1.0.0`):** [Download `product-case-study-architect-v1.0.0.zip`](https://github.com/abbibo/product-case-study-architect-skill/raw/main/product-case-study-architect-v1.0.0.zip)
- **Repository File:** [`product-case-study-architect-v1.0.0.zip`](./product-case-study-architect-v1.0.0.zip)
- **All Releases:** [GitHub Releases](https://github.com/abbibo/product-case-study-architect-skill/releases)

---

## Quick Install

### Option 1 — Download & Extract ZIP
1. Download [`product-case-study-architect-v1.0.0.zip`](https://github.com/abbibo/product-case-study-architect-skill/raw/main/product-case-study-architect-v1.0.0.zip).
2. Extract it into your project's `.agents/skills/` folder (workspace install) or your global skills folder:
   - **Workspace:** `<your-workspace>/.agents/skills/product-case-study-architect/SKILL.md`
   - **Windows (Global):** `C:\Users\<YourUser>\.gemini\config\skills\product-case-study-architect\SKILL.md`
   - **macOS / Linux (Global):** `~/.gemini/config/skills/product-case-study-architect/SKILL.md`

### Option 2 — Clone with Git
```bash
git clone https://github.com/abbibo/product-case-study-architect-skill.git
```

---

## What's Included

- **Layer 01 — Product Intelligence:** Inspects source files, routes, components, design tokens, APIs, UX states, and accessibility markers (`scripts/inspect-repository.py`, `scripts/collect-assets.py`).
- **Layer 02 — Design Intelligence:** Applies NN/g heuristics, Jobs to Be Done, Double Diamond, Service Blueprints, WCAG 2.2 AA, and HEART/GSM without fabricating interviews or metrics.
- **Layer 03 — Storytelling Intelligence:** Generates Markdown case studies, portfolio-ready web pages, presentation outlines, and 100-point quality validation reports (`scripts/validate-case-study.py`).
- **Zero External Dependencies:** All scripts use Python 3.10+ standard library only.

For full documentation, usage examples, and architecture details, see:
- [Full Skill README](.agents/skills/product-case-study-architect/README.md)
- [Skill Definition (`SKILL.md`)](.agents/skills/product-case-study-architect/SKILL.md)
- [Changelog](.agents/skills/product-case-study-architect/CHANGELOG.md)
