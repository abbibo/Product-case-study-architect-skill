# Product Case Study Architect

**Version:** `1.2.0` · **License:** [MIT](LICENSE) · **Architecture:** Antigravity Progressive-Disclosure Agent Skill

An evidence-based UI/UX & Product Design intelligence skill—bundled with an integrated, reusable [`ux-writing`](skills/ux-writing/SKILL.md) skill—that inspects real codebases, archives, live websites, and design artifacts to produce senior-level product discovery reports, microcopy audits, decision logs, written case studies, presentation outlines, and portfolio-ready web experiences.

---

## 1. What This Skill Does

Rather than generating generic AI templates, **Product Case Study Architect** operates across three sequential intelligence layers:

- **Layer 01 — Product Intelligence**: Inspects actual source files, routes, components, design tokens, roles, APIs, UX states (populated, loading, empty, error), accessibility markers, and visual assets (`scripts/inspect-repository.py`, `scripts/collect-assets.py`). Classifies capabilities strictly as `implemented`, `partially_implemented`, `planned_or_inferred`, or `proposed_improvement`.
- **Layer 02 — Design Intelligence**: Applies established UX methodologies (NN/g heuristics, Jobs to Be Done, Double Diamond, Service Blueprints, WCAG 2.2 AA, Material Design 3, Apple HIG, HEART/GSM), captures messy real-world compromises and AI-directed execution (`For AI` / `With AI`), and mines a **20–30 item Strategic-to-Micro Decision Inventory** without fabricating interviews or metrics.
- **Layer 03 — Storytelling Intelligence**: Adapts narrative depth (4–14 sections), structures top decisions using the **Six-Part Decision Story Arc** (`Title → Hook → Before → Decision → After → Result`), and selects visual art direction (`minimal_editorial`, `modern_saas`, `premium_consumer`, `experimental_creative`, `enterprise_design_system`, `mobile_first`, `data_driven`) validated against a **100-point Quality Scorecard** (`scripts/validate-case-study.py`).

### Supported Inputs
- Local repository directory or `.zip` archive (or cloned GitHub repository)
- Live website URLs and competitor references
- Figma / design URLs, screenshots, PRDs, briefs, or research syntheses
- Incomplete/partial inputs (adapts transparently and asks only essential missing questions)

### Supported Outputs
- **Output A**: Full evidence-backed Markdown case study (`project-output/04-final-case-study/case-study.md`)
- **Output B**: Portfolio-ready responsive, accessible web case study page
- **Output C**: 10-minute interview & portfolio review presentation outline (`templates/case-study-outline.md`)
- **Output D**: Discovery audit, asset inventory, problem/research/decision docs, `project-data.json`, `evidence-register.json`, and `validation-report.md`

---

## 2. How to Install

### Dependencies
- **Python 3.10+** (verified on Python 3.12.10)
- **Zero external packages required**: All inspection, asset-collection, schema-validation, and testing scripts use **Python standard library only**.

### Option A — Workspace Installation (Recommended for Project Teams)
Workspace skills live under `.agents/skills/` at the repository root and are automatically discovered by Antigravity:

```text
<your-workspace>/
└── .agents/
    ├── skills.json                              # Registers nested skills/ux-writing/ for standalone discovery
    └── skills/
        └── product-case-study-architect/
            ├── SKILL.md
            ├── skills/
            │   └── ux-writing/                  # Integrated & reusable UX Writing Skill
            │       ├── SKILL.md
            │       ├── ATTRIBUTION.md
            │       ├── references/
            │       ├── templates/
            │       └── examples/
            ├── references/
            ├── templates/
            ├── schemas/
            ├── scripts/
            ├── examples/
            └── tests/
```

If installing from `product-case-study-architect-v1.2.0.zip`, extract it directly into `<your-workspace>/.agents/skills/` so `SKILL.md` resolves at `.agents/skills/product-case-study-architect/SKILL.md` (and optionally add `.agents/skills.json` pointing to `.agents/skills/product-case-study-architect/skills` for standalone `ux-writing` discovery).

### Option B — Global Installation (Available Across All Workspaces)
Extract `product-case-study-architect/` into your global Antigravity configuration directory:

- **Windows**: `C:\Users\<YourUser>\.gemini\config\skills\product-case-study-architect\`
- **macOS / Linux**: `~/.gemini/config/skills/product-case-study-architect/`

Workspace-installed versions automatically take precedence over global installs.

---

## 3. How to Invoke

### Example 1 — Analyze a Repository First (Discovery Only)
```text
/product-case-study-architect

Analyze this repository:
[GitHub URL or local directory]

Understand the complete product, its architecture,
features, user flows, and existing UI.

Do not write the case study yet.
First prepare a comprehensive discovery report.
```

### Example 2 — Build a Complete Case Study
```text
/product-case-study-architect

Use the repository I provided and these reference
websites to develop a complete product design case study.

Project context:
[Describe role, team, timeline, NDA status, and goals]

Main topic:
[Describe the product or feature]

Design references:
[Website URLs or preferred visual archetype]

Analyze everything before writing.
```

### Example 3 — Create a Portfolio Web Presentation (Output B)
```text
/product-case-study-architect

Turn the completed case study into a premium,
responsive portfolio website.

Use an editorial visual style, sophisticated
typography, large product mockups, clear
storytelling and polished interactions.

Preserve the accuracy of the original product.
```

---

## 4. Providing a Repository & Running Scripts Directly

You can point the agent at a local path, a `.zip` archive, or run the standalone CLI tools directly:

```bash
# 1. Inspect codebase structure, routes, tokens, roles, states, and a11y
python scripts/inspect-repository.py <path-or-zip> --output-dir project-output/01-discovery

# 2. Collect, deduplicate, inspect image dimensions, and classify visual assets
python scripts/collect-assets.py <path-or-zip> --output-dir project-output/01-discovery

# 3. Validate schemas, cross-references, anti-fabrication rules, and 100-pt scorecard
python scripts/validate-case-study.py \
  --case-study project-output/04-final-case-study/case-study.md \
  --project-data project-output/project-data.json \
  --evidence project-output/evidence-register.json \
  --output project-output/validation-report.md \
  --min-score 85
```

---

## 5. Providing Reference Websites

When supplying reference portfolios or inspiration links:
- Specify whether the reference guides **narrative structure** (e.g., problem → journey → rejected ideation) or **visual art direction** (e.g., typography pairing, light/dark contrast pacing, sticky chapter dock).
- The skill extracts structural principles rather than copying layouts or copy verbatim. See [references/portfolio-benchmark-analysis.md](references/portfolio-benchmark-analysis.md) for audited benchmarks.

---

## 6. How to Generate & Verify a Case Study

1. **Intake**: Fill `templates/project-intake.md` clarifying role (`"I"` vs. `"we"`), timeline, NDA limits, and target outputs.
2. **Discovery**: Run `inspect-repository.py` and `collect-assets.py`, then inspect key screens and states in source files.
3. **Analysis**: Document user segments (marking unvalidated segments as `is_hypothesis: true`), problem framing, competitive context, and user flows.
4. **Decisions**: Record rejected options and trade-offs (`Is Reconstructed?` flagged honestly if historical sketches do not exist).
5. **Draft & Validate**: Author the case study using `templates/final-case-study.md`, generate `project-data.json` and `evidence-register.json`, and pass `validate-case-study.py` targeting **>= 85/100** without fabricating metrics or interviews.

---

## 7. Customizing the Output

- **Visual Direction**: Set `metadata.visual_direction` in `project-data.json` to any of the 7 archetypes documented in [references/visual-storytelling.md](references/visual-storytelling.md).
- **NDA / Confidentiality**: Set `metadata.nda_status` to `sanitized_nda` and replace proprietary screens with structural wireframes/diagrams (`ux.center` guidance).
- **Compact Scopes**: Compress optional sections (`05`, `06`, `09`, `10`) for narrow deliverables like app store campaigns or single-component updates.

---

## 8. Extending & Testing the Library

### Adding Modules
- **New Methodology Guide**: Add a `.md` file in `references/` and link it in the progressive-disclosure table in `SKILL.md`.
- **Integrated Companion Skills**: Reusable companion skills (such as `skills/ux-writing/`) live under `skills/` inside `product-case-study-architect/` and are registered in `.agents/skills.json` for standalone discovery.
- **New Domain Template**: Add a `.md` template in `templates/` matching existing field conventions.
- **Additional Quality Rules**: Extend `analyze_case_study_markdown()` in `scripts/validate-case-study.py` and add regression tests in `tests/`.

### Running the Automated Test Suite
Run the four test scripts directly with Python 3 (note: filenames use hyphens per the skill layout spec, so invoke each script directly rather than dotted `unittest` module discovery):

```bash
python tests/test-evidence-validation.py -v
python tests/test-project-schema.py -v
python tests/test-case-study-structure.py -v
python tests/test-ux-writing-quality.py -v
```

---

## Known Limitations

- **Live Browser Capture**: `inspect-repository.py` analyzes source files statically. Rendering live pages, WebGL canvases, or capturing live screenshots requires running the project's dev server alongside a browser tool or headless browser session.
- **Figma Private Files**: `collect-assets.py` extracts Figma URLs found in repo code/docs, while reading private Figma boards requires user-supplied exports or an authenticated Figma MCP integration.
- **Metric Verification**: `validate-case-study.py` enforces structural traceability against `evidence-register.json`, but human honesty remains essential when attesting `user_reported` inputs.
