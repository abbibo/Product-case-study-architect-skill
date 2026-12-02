# Case Study Patterns & Adaptive Narrative Architecture

This module governs **Layer 03 (Storytelling Intelligence)**: how to transform discovery and design findings into a persuasive, scannable, non-generic product design narrative tailored to the actual project.

---

## 1. The Core Narrative Principle

A senior product design case study is **an argument about problem-solving judgment**, not a chronological diary of Figma deliverables or a Dribbble screen gallery.

Following IxDF's "Idea Story" framing (Andreas Komninos, [IxDF](https://ixdf.org/literature/article/how-to-create-the-perfect-structure-for-a-ux-case-study)) and NN/g hiring-manager research (Rachel Krause, [ux.center](https://ux.center/en/guides/ux-portfolio/)), every case study must answer:

1. **What question or friction started the work?** (Problem & Opportunity)
2. **What exactly did *you* own vs. the team?** (Role & Collaboration Clarity)
3. **What evidence shaped your understanding?** (Research & Code/Product Audit)
4. **What options did you consider, reject, and choose—and why?** (Design Judgment)
5. **What changed for users and the business, or what remains unvalidated?** (Impact & Honesty)
6. **What did the constraints teach you?** (Reflection & Next Steps)

---

## 2. The 14-Section Master Blueprint (Adaptive)

Use this 14-section architecture as the **canonical vocabulary**, selecting and compressing sections to fit the project's true scope and available evidence.

| # | Section | Core Job | Required When... | Compress / Merge When... |
|---|---|---|---|---|
| **01** | **Hero / Project Introduction** | Hook reader in <10 seconds: name, positioning statement, category, platform, hero visual | Always required | Never omit |
| **02** | **Project Overview** | Context, role ("I" vs. "we"), team ratio, timeline, scope, deliverables, stack/tools | Always required | Never omit |
| **03** | **The Problem** | Current friction, who hurts, business stakes, limitations, evidence, HMW/challenge | Always required | Never omit |
| **04** | **Research and Discovery** | Codebase/product audit, interviews, heuristics, competitive benchmark, research gaps | Always required (even if desk/code audit only) | Merge with 05 if only 1–2 concise insights exist |
| **05** | **Key Insights** | Observation → Supporting Evidence → User Implication → Design Opportunity | When 3+ distinct findings shift strategy | Merge into 04 for narrow single-deliverable projects |
| **06** | **User Journey / Experience Mapping** | End-to-end journey stages, user emotions/quotes/pain points, service blueprint, Mermaid flow | Multi-step workflows, marketplaces, 0→1 products | Omit or keep micro-flow for pure brand websites or token libraries |
| **07** | **Ideation and Exploration** | IA, wireframes, rejected concepts, trade-offs, phased scope rules (`v1` vs. `v2`) | Complex flows, multi-option product decisions | Merge with 08 for focused visual/editorial scopes |
| **08** | **Design Solution** | Feature-by-feature or journey-by-journey breakdown linking UI directly back to user needs | Always required | Never omit |
| **09** | **UI Design and Visual System** | Typography, color tokens, grid, spacing, components, responsive rules, high-fidelity screens | Products with custom UI, brand sites, design systems | Merge with 08 if focusing purely on one single workflow tweak |
| **10** | **Key Interactions** | Critical micro-interactions, empty/loading/error states, edge-case rules, prototypes | Rich interactive apps, multi-role SaaS, mobile gestures | Merge into 08 for static marketing sites |
| **11** | **Validation and Iteration** | Usability tests, heuristic checks, A/B or before/after iterations, remaining limitations | When testing/feedback occurred; otherwise disclose gap honestly | Never fabricate—rename *"Validation Status & Limitations"* if untested |
| **12** | **Impact and Outcomes** | Verified metrics (HEART, conversion, task success, dev velocity) OR explicit unvalidated hypotheses | Always include a closing results/hypothesis block | Must explicitly separate verified results vs. expected hypotheses |
| **13** | **Learnings and Reflection** | What worked, what failed, systemic lessons, future roadmap opportunities | Always required for senior storytelling | Keep concise (2–4 sharp points) |
| **14** | **Closing** | Final visual anchor, live/repo links, collaborator credit, next-project navigation | Always required | Never omit |

---

## 3. Project-Type Section Prioritization Matrix

Never force the exact same verbose 14-chapter template onto every project. Adapt weight and emphasis:

### Archetype A: Mobile Application (`0→1` or Redesign)
- **Lead Weight**: Sections `01–08` + `10` (thumb-zone/mobile ergonomics, gesture/loop interactions, onboarding & offline/empty states, habit & retention hooks).
- **Signature Artifacts**: Annotated mobile journey map, rejected wireframe comparison, 3–4 step hero workflow (`Problem → Flow → Screens`), touch-target & Dynamic Type/M3 notes.
- **Reference Inspiration**: `JenBeauty` (lifestyle context), `Untitled × Lyrics` & `Stitch` (creator journey + rejected concepts).

### Archetype B: B2B SaaS / Enterprise Workflow
- **Lead Weight**: Sections `02–08` + `10–12` (role/permission matrix, phased prioritization, edge-case product rules, error prevention, progressive disclosure).
- **Signature Artifacts**: Role responsibility table (`Leadership / Managers / ICs`), Mermaid state/dependency flow, `"Product Rules & Edge Cases"` Q&A, before/after form friction comparison, stakeholder-segmented impact cards.
- **Reference Inspiration**: `JOP Goal Alignment` (phased rules + edge cases), `PPN` (multi-role ecosystem + sticky-note wireframe critiques + honest constraint disclosure).

### Archetype C: Marketing / Editorial / Brand Website
- **Lead Weight**: Sections `01–03`, `07–09`, `12`, `14` (positioning, conversion/information clarity, brand translation into typography/grid/motion, responsive adaptation, live site verification).
- **Signature Artifacts**: Art-direction rationale (why palette/type/motion reflect the brand), full-bleed desktop + responsive mobile (`adaptive design`) showcase, conversion/performance/SEO/WCAG notes.
- **Reference Inspiration**: `Klausen`, `Grab` (high-craft visual cadence, light/dark contrast bands), `Locate Us` (concise evidence-linked scope).

### Archetype D: Design System / Component Library
- **Lead Weight**: Sections `02–04` (UI inconsistency audit), `07` ("Revamp vs. Incremental System" trade-off), `09` (multi-tier token architecture: primitive → semantic → component), `10–12` (component variants, a11y baked in, Figma-to-code parity, handoff & adoption metrics).
- **Signature Artifacts**: Drift inventory (e.g., "5 inconsistent button styles across screens"), token taxonomy table, governance/handoff checklist, segmented impact across Users, Product, Developers, and Designers.
- **Reference Inspiration**: `Adnet Design System` (migration-safe foundation-first narrative).

---

## 4. Handling Special Portfolio Contexts

### A. Solo Codebase-Derived Case Studies (Retrospective / Open-Source / Side Projects)
When analyzing an existing repository without historical Figma sketches or user interviews:
1. Classify existing code capabilities accurately (`implemented` vs. `partially_implemented` vs. `proposed_improvement`).
2. Frame Discovery around **codebase heuristic evaluation, architecture audit, accessibility inspection, and competitive benchmarking**.
3. Label personas as **Hypothesis-Based Proto-Personas**.
4. Label any new concept comparisons as **Reconstructed Design Exploration** or **Proposed Iteration**.
5. Present expected improvements as **Unvalidated Hypotheses & Proposed Validation Plan**.

### B. NDA / Confidential Projects
Aligned with NN/g guidance ([ux.center](https://ux.center/en/guides/ux-portfolio/)):
1. State confidentiality explicitly up front (e.g., *"Client identifiers sanitized and screens redrawn under NDA"*).
2. Focus on **process, structural diagrams, abstracted wireframes, decision trade-offs, and sanitized research insights** rather than proprietary data or screenshots.
3. Never expose credentials, internal API keys, proprietary customer names, or unapproved confidential metrics extracted from a repository.

### C. Junior or Narrow-Scope Deliverables
If the actual project is a single feature, store listing, or visual campaign (like `Locate Us`):
- Do **not** pad it with fake discovery stages to look senior.
- Present a tight **4-to-6 section structure** (`Overview + Evidence → Brief/Problem → Key Decisions → Final Artifacts → Reflection`). Precision beats bloat.

---

## 5. Quality & Pacing Checks

- **10-Second Scan Test**: Can a hiring manager read only `H1`, `H2`, bold callouts, and figure captions and still grasp Problem → Key Insight → Rejected Alternatives → Final Solution → Result?
- **No Unexplained Galleries**: Every UI image or screen group requires a title, what user problem it solves, and what design choice it illustrates.
- **Coherent Output Formats**:
  - **Output A (Full Written Case Study)**: Deep standalone article (`project-output/04-final-case-study/case-study.md`).
  - **Output B (Portfolio Web Presentation)**: Interactive responsive page built for scanning (sticky section nav, visual rhythm, responsive images, accessible controls).
  - **Output C (Interview Presentation Outline)**: Slide-by-slide 10–15 minute verbal narrative prioritizing *hook → conflict → trade-off → proof → reflection*.
