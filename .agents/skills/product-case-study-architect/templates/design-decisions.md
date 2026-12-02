# Design Exploration & Decision Log

> Save populated log to `project-output/03-decisions/design-decisions.md`.
> **Rule**: Never invent historical iterations. If exploring alternatives retrospectively from shipped code, explicitly set `Process Type: Reconstructed Design Exploration`.
> **Microcopy Decisions**: Evaluate and document UI copy, CTA, IA label, and error/empty-state choices using [skills/ux-writing/references/interface-microcopy-patterns.md](../skills/ux-writing/references/interface-microcopy-patterns.md).

## 1. Information Architecture & Scope Trade-offs

- **Sitemap / Navigation Structure**: `<How routes/tabs/menus are grouped>`
- **Phased Scope Decision (`v1` vs. `v2`)**: `<What shipped first vs. what was intentionally deferred>`
- **Product Logic & Edge-Case Rules**:
  - **Rule 1 (`<Topic>`)**: `<How ownership, rollups, loops, or permissions behave>`

## 2. Raw Decision Inventory (Target: 20–30 Decisions → Shortlist 7–10 → Showcase 3–4)

> Audit the entire project to list **20–30 decisions**, including micro UI craft choices and intentional **non-decisions** (what you chose *not* to do—such as skipping formal research for speed). Pair **Strategic** and **Micro** entries to demonstrate depth.

| ID | Decision / Non-Decision Summary | Level (`Strategic` / `Micro`) | Iterative? (`Yes/No`) | Shortlisted? (`7–10` / `Flagship 3–4`) | Evidence ID |
|---|---|---|---|---|---|
| `DEC-01` | `<e.g., Reframed UI issue as pricing trust problem>` | `Strategic` | `Yes` | `Flagship` | `<EV-00X>` |
| `DEC-02` | `<e.g., Replaced '+' icon with 'Add' label + unit pricing>` | `Micro` | `No` | `Flagship` | `<EV-00X>` |
| `DEC-03` | `<e.g., Skipped primary interviews due to 5-day launch; used heuristics>` | `Strategic (Non-Decision)` | `No` | `Shortlist` | `<EV-00X>` |

## 3. Flagship Design Decision Stories (6-Part Arc + Analytical Log)

### Decision 01: `<Clear Title Framing Friction & Resolution>` (`Strategic` / `Micro` · `Iterative?`)
- **Process Type**: `<Historical Documented Iteration / Reconstructed Design Exploration>`
- **1. Hook**: `<One-line tension—what failed or confused users>`
- **2. Before the Decision**: `<Failed attempts tried first and why each broke>`
- **3. Original Problem & Options Considered**:
  1. **Option A (`<Name>`)**: `<Summary>`
  2. **Option B (`<Name>`)**: `<Summary>`
  3. **Option C (`<Name> — Selected`)**: `<Summary>`
- **4. The Decision & Why Selected**: `<UX reasoning, user mental model, accessibility, or engineering fit>`
- **Why Alternatives Were Rejected**: `<Concrete trade-offs—rigidity, cognitive load, migration risk>`
- **5. After the Decision**: `<Resulting UI/flow state>`
- **6. Result & Technical/Business Trade-offs**: `<Observed outcome OR expected benefit + implementation cost>`
- **Evidence ID**: `<EV-00X>`

---

### Decision 02: `<Clear Title Framing Friction & Resolution>` (`Strategic` / `Micro` · `Iterative?`)
- **Process Type**: `<Historical Documented Iteration / Reconstructed Design Exploration>`
- **1. Hook**: `<One-line tension>`
- **2. Before the Decision**: `<Failed attempts>`
- **3. Original Problem & Options Considered**:
  1. **Option A (`<Name>`)**: `<Summary>`
  2. **Option B (`<Name> — Selected`)**: `<Summary>`
- **4. The Decision & Why Selected**: `<Reasoning>`
- **Why Alternatives Were Rejected**: `<Trade-offs>`
- **5. After the Decision**: `<Resulting state>`
- **6. Result & Technical/Business Trade-offs**: `<Benefit + implications>`
- **Evidence ID**: `<EV-00X>`

## 4. UI, Token & Accessibility Architecture Decisions

- **Typography & Hierarchy**: `<Font choices and scaling justification>`
- **Color & Contrast System**: `<Semantic palette and WCAG 2.2 AA compliance>`
- **Component Reuse & States**: `<Loading, empty, error, keyboard focus, target sizing>`

## 5. Messy-Project Ambiguity & Pragmatic Compromises

- **Ambiguity Faced**: `<Missing PRD, vague/prescriptive stakeholder, rushed timeline, legacy debt>`
- **Intentional Compromise**: `<What idealized UX step was deliberately skipped or compressed>`
- **Design Principles / Substitutes Used**: `<Heuristics, pattern libraries, or telemetry used instead>`
- **Business / Dev Unblock**: `<How this pragmatic trade-off kept delivery moving>`

## 6. AI-Directed Execution Decisions (Include When Applicable)

- **Designing *for* AI**: `<Generative/predictive behavior, confidence/fallback states, human-in-the-loop control>`
- **Building *with* AI ("CEO Mindset")**: `<How AI tools—e.g., Figma MCP, AI coding assistants, functional prototypes—were directed from vision to execution, and how human UX/quality review governed the output>`
