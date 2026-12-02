# Changelog

All notable changes to **Product Case Study Architect** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.0] - 2026-12-02

### Added

- **Unified `ux-writing` Companion Skill (`skills/ux-writing/`)**: Installed a dedicated, reusable UX writing & content design skill inside `product-case-study-architect/skills/ux-writing/` (registered for workspace discovery in `.agents/skills.json`), synthesizing best practices from `content-designer/ux-writing-skill`, `humbleteam/ux-writing`, `rshokhnur/skills`, `jakubkrehel/skills`, and `tommyjepsen/awesome-ux-skills` with full license attribution in `skills/ux-writing/ATTRIBUTION.md`.
- **Automatic Integration Across All Three Layers**: Connected `product-case-study-architect/SKILL.md`, `references/ux-writing.md`, and core templates to `skills/ux-writing/` for terminology inventorying, Strip-Mode microcopy audits, Relevance-Tested personas, single-actor journeys, 16-pattern AI-tell elimination, and the 12-question Pre-Ship Writing Gate.
- **Automated UX Writing Validator & Regression Suite**: Extended `scripts/validate-case-study.py` with `audit_ux_writing_quality()` and `--min-writing-score`, plus `tests/test-ux-writing-quality.py` regression tests.

### Removed

- Pruned legacy `product-case-study-architect-v1.0.0.zip` from the repository root under the release retention policy (retaining only the latest packages: `v1.2.0` and `v1.1.0`).

## [1.1.0] - 2026-12-02

### Added

- **Messy-Project & Ambiguity Framing** across `SKILL.md`, `case-study-patterns.md`, `ux-writing.md`, `project-intake.md`, `design-decisions.md`, and `final-case-study.md` to capture missing PRDs, stakeholder constraints, and intentional research compromises without defensive apologies.
- **AI-Directed Execution ("CEO Mindset")** covering both designing *for* AI (predictive/generative UX, fallback states, trust) and building *with* AI (directing Figma MCP, AI coding workflows, and functional prototypes).
- **Strategic-to-Micro Decision Inventory** (`20–30` raw decisions per project, including intentional non-decisions and iterative attempts, paired across `Strategic` direction and `Micro` UI craft).
- **Six-Part Decision Story Arc** (`Title → Hook → Before → Decision → After → Result`) with a `20–30 → 7–10 → 3–4` flagship selection funnel in `SKILL.md`, `case-study-patterns.md`, `ux-writing.md`, `design-decisions.md`, and `final-case-study.md`.

## [1.0.0] - 2026-11-30

### Added

- Core progressive-disclosure `SKILL.md` implementing the three-layer architecture
  (Product Intelligence, Design Intelligence, Storytelling Intelligence).
- Nine methodology and benchmark reference documents in `references/`, including
  analysis of 9 primary portfolio references and 4 industry UX portfolio guides.
- Ten reusable Markdown templates in `templates/` covering intake, repository
  audit, product overview, problem definition, research, competitive analysis,
  user journeys, design decisions, case study outlines, and final case studies.
- JSON Schema Draft 2020-12 definitions in `schemas/` (`project-data.schema.json`
  and `evidence.schema.json`).
- Pure Python 3 standard-library tooling in `scripts/`:
  - `inspect-repository.py` (stack, route, component, token, state, auth, and a11y discovery)
  - `collect-assets.py` (deduplicated media inventory, dimension inspection, gap report)
  - `validate-case-study.py` (schema validation, anti-fabrication guards, 100-point scorecard)
- Four full-length domain example case studies in `examples/` (Mobile App, B2B SaaS,
  Editorial Website, Enterprise Design System).
- Automated `unittest` suite and 4 synthetic repository fixtures in `tests/`.
- Workspace & global distribution documentation (`README.md`, `LICENSE`) and
  packaged ZIP archive.
