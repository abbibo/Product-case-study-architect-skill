# Atelier Kestrel: Translating Architectural Craft Into an Accessible B2B & Editorial Web Flagship

> **Example Scope Notice**: This is a reference example generated from the synthetic marketing website fixture (`tests/fixtures/marketing-website/`). Source observations map directly to Astro templates and CSS tokens; conversion telemetry is honestly labeled as uninstrumented.
>
> **Visual Direction**: `experimental_creative` · **Product Status**: `shipped_live` · **Evidence Register**: `tests/fixtures/marketing-website/evidence-register.json`

---

## 01. Introduction

**Atelier Kestrel** is a bespoke architectural lighting and brass hardware studio website built to communicate material craftsmanship to interior architects while streamlining technical specification sheet downloads and trade sample inquiries.

![Atelier Kestrel editorial desktop flagship hero](../tests/fixtures/marketing-website/public/images/hero-mockup.png)
*Caption: Presentation mockup (`public/images/hero-mockup.png`) framing the desktop landing composition from `src/pages/index.astro`.*

---

## 02. Project Overview

| Attribute | Details |
|---|---|
| **My Role** | Lead Web & UX/UI Designer |
| **What I Owned** | I conducted the Astro codebase & accessibility audit, defined the dual editorial/trade IA, established art direction and typography tokens (`src/styles/tokens.css`), and designed responsive collection and trade inquiry templates. |
| **Team Collaboration** | We worked as a compact 2-person team: 1 Designer (me) and 1 Frontend Engineer implementing Astro templates. |
| **Timeline** | 5 weeks (Week 1 Audit & IA, Weeks 2–3 Art Direction & Spec Flow, Weeks 4–5 Responsive Build & QA) |
| **Platform & Stack** | Responsive Web (`Astro`, semantic HTML5, CSS custom properties in `src/styles/tokens.css`) |
| **Scope & Deliverables** | Brand flagship IA, collection detail template, trade inquiry flow, responsive mobile layout, accessibility remediation |
| **Evidence / Proof** | `tests/fixtures/marketing-website/` (`src/pages/index.astro`, `collections/[slug].astro`, `trade-inquiries.astro`, `tokens.css`) |

---

## 03. The Problem: Editorial Beauty Blocking Specification Utility

Architectural studios often trap visitors between two extremes: sterile industrial PDF catalogs lacking brand authority, or indulgent WebGL portfolios that bury dimensions, wattage, finish codes, and lead times behind slow animations.

- **User Problem**: Specifying architects visiting on studio desktops or job-site phones struggled to quickly verify brass patina options, download CAD/IES files, or submit multi-fixture trade inquiries.
- **Business Impact**: Incomplete specification inquiries forced sales coordinators into multi-day back-and-forth emails before quoting.
- **Constraints**: Preserve atmospheric editorial restraint (`#f7f7f7` gallery surfaces paired with `#101010` dark contrast bands) while keeping fast static Astro page loads and full mobile accessibility.

> **Design Challenge (HMW)**: How might we deliver gallery-grade architectural storytelling that simultaneously surfaces technical specs and trade inquiry actions in two clicks or fewer?

---

## 04. Research & Discovery: Code Audit & Competitive Pattern Benchmark

> **Research Transparency Note**: No live user interviews or post-launch analytics exports were available for this case study. Discovery rests on inspecting `tests/fixtures/marketing-website/` templates/CSS, competitive benchmarking of 3 architectural lighting studios, and WCAG 2.2 AA inspection.

### Codebase Audit Findings
1. **Implemented Core Pages**: `index.astro` (studio positioning + curated collection showcase), `collections/[slug].astro` (fixture detail + specification table), and `trade-inquiries.astro` (project inquiry form).
2. **Critical Accessibility Defect Caught in Initial Markup**:
   - The legacy `<head>` included `maximum-scale=1, user-scalable=no`, violating WCAG 2.2 SC 1.4.4 (Resize Text) and blocking zoom on mobile job sites (`EV-003`).
   - Muted caption hex `#aaaaaa` on `#f7f7f7` measured below `3:1` contrast—failing WCAG AA (`EV-004`).
3. **Missing Trade-Flow Guardrails**: `trade-inquiries.astro` initially lacked structured project timeline and fixture-code fields, forcing free-text guessing (`partially_implemented` validation).

---

## 05. Key Insights

1. **Two Distinct Visitors Share One URL** — **Observation**: Homeowners browse visually by room mood, whereas architects jump directly to dimensions, finish codes, and lead times (`EV-002`). **Design Opportunity**: Separate top-level mood storytelling (`index.astro`) from a structured technical specification band (`collections/[slug].astro`).
2. **Dark Editorial Bands Must Respect Contrast Math** — **Observation**: Alternating `#f7f7f7` and `#101010` bands deliver strong art direction (inspired by `Klausen`), but muted gray metadata fails legibility on light paper (`EV-004`). **Design Opportunity**: Shift muted metadata token to `#595959` on `#f7f7f7` (`>6.5:1` contrast) and `#b3b3b3` on `#101010`.
3. **Structured Inquiry Inputs Prevent Sales Rework** — **Observation**: Unstructured contact forms leave out project deadline and finish selection (`EV-005`). **Design Opportunity**: Add optional fixture-reference selector and target install quarter in `trade-inquiries.astro`.

---

## 06. Information Architecture & Specification Journey

I streamlined navigation to 4 primary items (`Collections`, `Craft`, `Trade Specs`, `Inquire`) so architects reach technical downloads directly from either the top nav or any collection detail page.

```mermaid
flowchart LR
  Home["Flagship Landing (index.astro)"] --> Collection["Collection Detail (collections/[slug].astro)"]
  Collection --> Mode{"Visitor Intent"}
  Mode -- "Technical Verification" --> Spec["Dimensions + Finish Table + CAD/IES Download"]
  Mode -- "Project Quote" --> Inquiry["Pre-Filled Trade Inquiry (trade-inquiries.astro)"]
  Inquiry --> Confirm["Confirmation + Typical Lead-Time Summary"]
```

---

## 07. Ideation, Trade-Offs & Exploration

> **Exploration Note**: Layout alternatives below reflect a **Reconstructed Design Exploration** evaluating trade-offs between editorial showcase styles and architect specification speed.

### Decision 1: Integrated Spec Band Inside Collection Pages vs. Gated Trade Portal
- **Problem**: Providing dimensions and CAD/IES files without forcing architects through an account-creation wall.
- **Options Considered**:
  1. *Login-Gated Trade Portal* — Protects pricing, creates high drop-off for specifying assistants checking quick dimensions.
  2. *Separate Unstyled PDF Directory* — Disconnects technical fixtures from photographed spatial scale.
  3. **Editorial Hero + Monospace Technical Spec Band on Public Page (Selected)** — Photographs set architectural proportion first, followed immediately by a scannable specification table and inquiry CTA.
- **Why Selected**: Satisfies both creative inspiration and immediate engineering verification on one shareable link, reserving pricing tiers for `trade-inquiries.astro`.
- **Why Rejected**: Gated portals create friction before trust is established (Baymard / Jakob's Law research on premature registration walls).

### Decision 2: Restrained CSS Transitions vs. Heavy WebGL Scroll-Jacking
- **Problem**: Communicating tactile motion without sacrificing static Astro performance or motion sensitivity.
- **Options Considered**:
  1. *Heavy 3D WebGL Canvas + Custom Scroll Hijacking* — Visually dramatic, slows mobile cellular loads on site visits and breaks native scroll expectations.
  2. **Native Scroll + Subtle Clip/Opacity Transitions with `prefers-reduced-motion` (Selected)** — Instant first paint and clean mobile behavior.
- **Why Selected**: Respects accessibility (`prefers-reduced-motion`), eliminates mobile jank, and keeps focus on architectural photography.

---

## 08. Design Solution: Dual-Cadence Editorial & Specification Pages

![Atelier Kestrel responsive collection mobile view](../tests/fixtures/marketing-website/public/images/mobile-collection.png)
*Caption: Actual mobile responsive view (`public/images/mobile-collection.png`, `375px` viewport of `src/pages/collections/[slug].astro`) demonstrating stacked photo gallery above technical specification rows.*

1. **Flagship Hero & Material Narrative (`index.astro`)**: Opens with full-bleed architectural lighting photography, crisp 1-line positioning statement, and clean 4-column studio metadata (`Service`, `Craft`, `Region`, `Lead Time`).
2. **Collection Spec Sheet (`collections/[slug].astro`)**: Pairs warm `#f7f7f7` editorial narrative with a `#101010` dark contrast specification zone detailing wattage, IP rating, brass finish swatches, and direct inquiry link.
3. **Structured Trade Inquiry (`trade-inquiries.astro`)**: Pre-fills selected collection slug when linked from a product page and presents clear inline validation errors.

---

## 09. UI Design & Visual System (`src/styles/tokens.css`)

- **Typography**: Condensed editorial display headlines paired with clean sans body (`16px`–`18px` readable measure) and `Spline Sans Mono` / `ui-monospace` specification tables with `tabular-nums`.
- **Color Palette**: Architectural gallery paper (`#f7f7f7`), obsidian dark zone (`#101010`), accessible stone muted text (`#595959`), warm aged-brass accent (`#8a6534` verified `>=4.5:1` on light surfaces).
- **Responsive Grid**: 12-column desktop editorial grid collapsing smoothly to single-column stacked spec rows at `768px` and `375px` with zero horizontal overflow.

---

## 10. Key Interactions & Accessibility Fixes

- **Viewport Zoom Restored**: Removed `user-scalable=no` so architects inspecting fixture drawings on mobile can pinch-zoom freely (`EV-003`).
- **Contrast Remediation**: Replaced sub-`3:1` `#aaaaaa` text tokens with `#595959` across light editorial metadata (`EV-004`).
- **Reduced Motion Compliance**: Wrapped reveal transitions in `@media (prefers-reduced-motion: reduce)`.

---

## 11. Validation & Iteration Status

- **Automated & Code Accessibility QA (Completed)**: Verified semantic landmarks, contrast tokens, pinch-zoom enablement, and responsive stacking across `tokens.css` and `.astro` templates.
- **Live Analytics & Architect Usability Testing (Not Yet Collected)**: No form funnel telemetry or architect interviews were captured in this cycle.

---

## 12. Impact & Outcomes

> **Outcome Verification Note**: Live traffic conversion and quote-turnaround times are **unmeasured hypotheses**; verified results below reflect objective codebase and accessibility improvements shipped in the repository.

| Dimension | Metric or Outcome | Verification Status | Detail & Evidence ID |
|---|---|---|---|
| **WCAG 2.2 AA Remediation** | Removed zoom lock + fixed low-contrast metadata tokens | `verified` | Observed in `tokens.css` & Astro base layout (`EV-003`, `EV-004`). |
| **Inquiry Completion (HEART)** | Trade inquiry form completion rate & reduced follow-up emails | `unverified_hypothesis` | Hypothesis: pre-filled fixture codes reduce sales qualification rounds (`EV-007`). |
| **Engagement (HEART)** | Spec table interaction & CAD/IES download clicks per session | `unverified_hypothesis` | Proposed instrumentation via privacy-friendly event tracking (`EV-007`). |

---

## 13. Learnings & Reflection

1. **Art Direction Never Justifies Disabling Pinch-Zoom or Low Contrast**: Fixing `user-scalable=no` and `#aaaaaa` gray tokens elevated craft *and* legal WCAG 2.2 AA compliance without compromising minimalism.
2. **Monospace Specification Tables Belong Inside Editorial Sites**: Treating technical specs as part of the editorial rhythm prevented jarring visual jumps to external PDFs.
3. **What I Would Improve Next**: Instrument spec-sheet download telemetry and run 5 brief usability checks with practicing interior architects.

---

## 14. Closing

Atelier Kestrel bridges sensory luxury branding and practical B2B specification utility—showing how minimal editorial websites succeed when technical rigor is built into the art direction itself.
