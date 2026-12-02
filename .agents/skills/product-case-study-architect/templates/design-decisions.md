# Design Exploration & Decision Log

> Save populated log to `project-output/03-decisions/design-decisions.md`.
> **Rule**: Never invent historical iterations. If exploring alternatives retrospectively from shipped code, explicitly set `Process Type: Reconstructed Design Exploration`.

## 1. Information Architecture & Scope Trade-offs

- **Sitemap / Navigation Structure**: `<How routes/tabs/menus are grouped>`
- **Phased Scope Decision (`v1` vs. `v2`)**: `<What shipped first vs. what was intentionally deferred>`
- **Product Logic & Edge-Case Rules**:
  - **Rule 1 (`<Topic>`)**: `<How ownership, rollups, loops, or permissions behave>`

## 2. Major Design Decisions

### Decision 01: `<Decision Title>`
- **Process Type**: `<Historical Documented Iteration / Reconstructed Design Exploration>`
- **Original Problem**: `<Specific user or technical friction>`
- **Options Considered**:
  1. **Option A (`<Name>`)**: `<Summary>`
  2. **Option B (`<Name>`)**: `<Summary>`
  3. **Option C (`<Name> — Selected`)**: `<Summary>`
- **Why Selected**: `<UX reasoning, user mental model, accessibility, or engineering fit>`
- **Why Alternatives Were Rejected**: `<Concrete trade-offs—rigidity, cognitive load, migration risk>`
- **Expected User Benefit**: `<How this simplifies or accelerates user progress>`
- **Technical / Business Implications**: `<Implementation scope, compatibility, maintenance cost>`
- **Evidence ID**: `<EV-00X>`

---

### Decision 02: `<Decision Title>`
- **Process Type**: `<Historical Documented Iteration / Reconstructed Design Exploration>`
- **Original Problem**: `<Specific user or technical friction>`
- **Options Considered**:
  1. **Option A (`<Name>`)**: `<Summary>`
  2. **Option B (`<Name> — Selected`)**: `<Summary>`
- **Why Selected**: `<Reasoning>`
- **Why Alternatives Were Rejected**: `<Trade-offs>`
- **Expected User Benefit**: `<Benefit>`
- **Technical / Business Implications**: `<Implications>`
- **Evidence ID**: `<EV-00X>`

## 3. UI, Token & Accessibility Architecture Decisions

- **Typography & Hierarchy**: `<Font choices and scaling justification>`
- **Color & Contrast System**: `<Semantic palette and WCAG 2.2 AA compliance>`
- **Component Reuse & States**: `<Loading, empty, error, keyboard focus, target sizing>`
