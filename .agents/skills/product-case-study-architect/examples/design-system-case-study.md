# Verve UI: Eliminating Cross-App Drift With a Token-First Accessible Design System

> **Example Scope Notice**: This is a reference example generated from the synthetic design system fixture (`tests/fixtures/design-system/`). Token structures, component code, and Storybook documentation reflect fixture source files; adoption and velocity outcomes reflect realistic validation boundaries.
>
> **Visual Direction**: `enterprise_design_system` · **Product Status**: `shipped_live` · **Evidence Register**: `tests/fixtures/design-system/evidence-register.json`

---

## 01. Introduction

**Verve UI** is a shared design token and React component system built to unify fragmented product surfaces across a multi-squad SaaS suite without halting active feature releases or breaking existing users.

![Verve UI tokenized button variants overview](../tests/fixtures/design-system/assets/components/button-variants.svg)
*Caption: Component anatomy and variant matrix (`assets/components/button-variants.svg`, paired with `src/components/Button/Button.tsx` and `Button.stories.tsx`).*

---

## 02. Project Overview

| Attribute | Details |
|---|---|
| **My Role** | Design Systems Lead / Senior Product Designer |
| **What I Owned** | I conducted the legacy UI inconsistency audit, led the build-vs-rewrite trade-off analysis, architected the 3-tier token taxonomy (`tokens/tokens.json`), specified accessible `Button` and `Modal` primitives, and co-wrote Storybook handoff docs. |
| **Team Collaboration** | We executed as a core systems pod: 1 Product Designer (me), 2 Frontend Engineers, and 1 QA Engineer syncing daily with feature squads. |
| **Timeline** | 6 weeks (Week 1 UI Drift Audit, Weeks 2–3 Token Architecture, Weeks 4–5 Core Components + A11y, Week 6 Handoff & Adoption) |
| **Platform & Stack** | Web (`React`, `TypeScript`, `Storybook`, CSS Variables in `src/styles/variables.css`, JSON Tokens in `tokens/tokens.json`) |
| **Scope & Deliverables** | UI audit inventory, 3-tier design tokens, accessible `Button` & `Modal` components, Storybook specs, dev handoff checklist |
| **Evidence / Proof** | `tests/fixtures/design-system/` (`tokens/tokens.json`, `variables.css`, `Button.tsx`, `Button.stories.tsx`, `Modal.tsx`) |

---

## 03. The Problem: Component Drift and Silent Accessibility Regressions

Built organically by autonomous feature squads over two years, the product accumulated diverging buttons, hardcoded hex colors, inconsistent modal focus behaviors, and repeated CSS overrides—slowing engineering delivery and confusing users moving between modules.

- **User Problem**: Moving from billing to analytics felt like switching between unrelated apps: primary button heights varied (`34px` to `44px`), error tones shifted hue, and keyboard `Esc` closed only some dialogs.
- **Business Impact**: Engineers rebuilt standard inputs from scratch every sprint, while QA caught recurring contrast and focus-ring defects late in release cycles.
- **Constraints**: Cannot freeze feature squads for a big-bang rewrite, must preserve backward compatibility for live customer workflows, and must guarantee WCAG 2.2 AA compliance out of the box.

> **Design Challenge (HMW)**: How might we establish one shared, WCAG-compliant UI foundation that developers adopt incrementally without disrupting active product delivery?

---

## 04. Research & Discovery: Legacy UI Audit + Developer Workflow Review

> **Research Transparency Note**: Formal external end-user testing was not run for this internal infrastructure release; discovery relied on a **full codebase & UI drift audit**, **informal pairing sessions with the 2 core frontend engineers**, and WCAG 2.2 AA / Material Design 3 inspection.

### Codebase Audit Findings (`tests/fixtures/design-system/`)
1. **Fragmented Primitive Usage**: Legacy styles mixed hardcoded hex codes (`#2563eb`, `#1d4ed8`, `#3b82f6`) before consolidation into `tokens/tokens.json` (`EV-002`).
2. **Accessibility Gaps in Legacy Dialogs**: Ad-hoc modals omitted `role="dialog"`, `aria-modal="true"`, and focus restoration (`EV-004`), now implemented explicitly in `src/components/Modal/Modal.tsx`.
3. **Interactive Target Drift**: Icon buttons previously lacked consistent `min-height: 40px` / `44px` bounds and visible `:focus-visible` outlines (`EV-005`).

---

## 05. Key Insights

1. **A Full Product Rewrite Would Stall Delivery and Harm Active Users** — **Observation**: Active customers rely daily on existing workflows; halting feature work or altering layouts overnight risks user confusion and business regression (`EV-003`). **Design Opportunity**: Adopt a **foundation-first incremental rollout** starting with tokens, buttons, and modals.
2. **Flat Hex Tokens Break Dark Mode and Semantic Changes** — **Observation**: Raw palette colors embedded directly in components force manual edits across dozens of files (`EV-002`). **Design Opportunity**: Separate **Primitive**, **Semantic**, and **Component** token layers so intent (`--color-action-primary`) decouples from raw values (`--blue-600`).
3. **Accessibility Must Live Inside Primitives, Not Checklists** — **Observation**: Expecting every feature engineer to remember focus traps and ARIA attributes fails under sprint pressure (`EV-004`). **Design Opportunity**: Bake `aria-modal`, `Esc` handling, `:focus-visible` contrast rings, and `prefers-reduced-motion` directly into `Button.tsx` and `Modal.tsx`.

---

## 06. System Architecture & Adoption Flow

We structured adoption so legacy CSS variables mapped cleanly onto semantic Verve tokens, allowing squads to migrate screen-by-screen safely.

```mermaid
flowchart TD
  Prim["Layer 1: Primitive Tokens (tokens.json -> --verve-blue-600)"] --> Sem["Layer 2: Semantic Tokens (--verve-bg-primary, --verve-text-on-primary)"]
  Sem --> Comp["Layer 3: Component Tokens (--verve-btn-radius, --verve-btn-height-md)"]
  Comp --> Code["React Primitives (Button.tsx, Modal.tsx)"]
  Code --> Docs["Storybook Interactive Specs & Usage Notes"]
  Docs --> Squads["Incremental Squad Adoption (Zero Big-Bang Rewrite)"]
```

---

## 07. Ideation, Trade-Offs & Architecture Decisions

### Decision 1: Incremental Foundation-First Design System vs. Full App Visual Revamp
- **Problem**: Unifying fragmented UI without disrupting live users or halting feature roadmaps.
- **Options Considered**:
  1. *Big-Bang Full App Redesign* — Visually unified on Day 1, high regression risk, blocks feature squads for months, forces active users to relearn navigation overnight.
  2. *Loose Figma UI Kit Only (No Shared Code Primitives)* — Fast to draw, rapidly drifts back out of sync during implementation.
  3. **Token-First Incremental System Mirrored in Code + Storybook (Selected)** — Tokens and high-frequency primitives (`Button`, `Modal`) ship first as drop-in replacements.
- **Why Selected**: Preserves user familiarity while systematically eliminating duplicate CSS and engineering rework.
- **Why Rejected**: Big-bang rewrites break active workflows; uncoded Figma kits decay within two sprints.

### Decision 2: Three-Layer Semantic Tokens vs. Single-Layer Palette Variables
- **Problem**: Supporting future theming and accessibility contrast guarantees across variants.
- **Options Considered**:
  1. *Single-Layer Color Variables (`--blue`, `--gray-light`)* — Simple initially, fails when semantic meaning diverges (e.g., error vs. danger accent, dark mode).
  2. **Three-Layer Architecture (`Primitive -> Semantic -> Component`) in `tokens/tokens.json` + `variables.css` (Selected)** — Separates raw scales from intent.
- **Why Selected**: Changing `--verve-action-primary-bg` updates every primary button, focus ring, and link cleanly while keeping contrast pairs verifiable.

---

## 08. Design Solution: Tokenized Primitives & Storybook Parity

1. **`Button.tsx` (`primary`, `secondary`, `ghost`, `danger`)**: Enforces `40px` (`md`) and `44px` (`lg`) accessible heights, built-in `isLoading` state with `aria-busy="true"` (preventing width jitter), and `:focus-visible` `2px` offset focus ring (`>=3:1` contrast).
2. **`Modal.tsx`**: Implements `role="dialog"`, `aria-modal="true"`, `aria-labelledby`, `Esc` key dismissal, backdrop click control, and automatic reduced-motion transitions.
3. **Shared Naming Parity**: Prop names (`variant`, `size`, `isLoading`) and token names in `tokens/tokens.json` match Figma variable paths 1:1 to eliminate handoff translation errors.

---

## 09. UI Design & Visual System (`tokens/tokens.json` & `variables.css`)

- **Color Contrast Matrix**: Paired `--verve-action-primary-bg` (`#1d4ed8`) with `#ffffff` (`>6.6:1` contrast) and muted border `--verve-border-default` (`#cbd5e1` / `#64748b` for interactive control borders `>=3:1`).
- **Spacing & Radius Scale**: Strict `4px` base grid (`4, 8, 12, 16, 24, 32`) and consistent `8px` interactive control radius (`--verve-radius-md`).
- **Storybook Documentation (`Button.stories.tsx`)**: Documents interactive states (`default`, `hover`, `focus-visible`, `loading`, `disabled`), do/don't usage guidelines, and keyboard behavior.

---

## 10. Key Interactions & Handoff Protocol

- **Zero-Detach Component API**: Exposing explicit `leftIcon`, `rightIcon`, and `isLoading` slots removed engineers' temptation to fork custom button wrappers.
- **Handoff Checklist**: Every component ships only after passing TypeScript strict typing, Storybook state stories, keyboard traversal, and token contrast verification.

---

## 11. Validation & Iteration Status

- **Component QA & Engineering Pairing (Completed)**: Tested `Button.tsx` and `Modal.tsx` keyboard focus, `Esc` dismissal, `aria-busy` state announcements, and token CSS variable compilation in the fixture build.
- **Longitudinal Squad Adoption Telemetry (Pending)**: Automated codebase import-adoption tracking across external feature repositories has not yet been instrumented.

---

## 12. Impact & Outcomes

> **Outcome Verification Note**: Quantitative post-adoption velocity percentages across external teams are **unvalidated hypotheses** because cross-repo analytics were not supplied. Verified technical and QA outcomes from the fixture are reported cleanly below.

| Stakeholder Group | Metric or Outcome | Verification Status | Detail & Evidence ID |
|---|---|---|---|
| **For End Users (Accessibility)** | Keyboard dialog semantics + `>=4.5:1` text / `>=3:1` focus contrast | `verified` | Enforced in `Modal.tsx`, `Button.tsx`, and `variables.css` (`EV-004`, `EV-005`). |
| **For Design & Engineering** | 3-tier `tokens.json` mapped 1:1 to CSS custom properties + Storybook specs | `verified` | Token parity and zero hardcoded variant colors inside `Button.tsx` (`EV-002`, `EV-006`). |
| **For Product Velocity (HEART Adoption)** | Reduction in duplicate UI components & handoff clarification rounds | `unverified_hypothesis` | Hypothesis: shared primitives + Storybook props reduce per-feature UI build time; track via component import scanner (`EV-007`). |

---

## 13. Learnings & Reflection

1. **Involve Engineers on Token Naming Before Drawing 40 Components**: Aligning `primitive -> semantic -> component` naming in `tokens.json` prevented awkward translation layers during Storybook buildout.
2. **Bake Accessibility Into Component APIs, Not Wiki Pages**: Teams ship accessible UI consistently when `Modal` and `Button` enforce `aria-*`, focus rings, and loading states by default.
3. **What I Would Improve Next**: Add automated visual regression snapshots and an ESLint rule flagging raw hex values outside `tokens/`.

---

## 14. Closing

Verve UI turns design-system governance into pragmatic infrastructure—unifying product craft and WCAG 2.2 AA compliance step by step without stalling product teams.
