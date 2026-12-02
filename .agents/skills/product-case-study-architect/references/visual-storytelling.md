# Visual Storytelling, Art Direction & Output B Architecture

This module governs **Layer 03 visual direction** and **Output B (Portfolio-Ready Web Presentation)**, synthesizing lessons from all nine portfolio benchmarks without locking every project into one generic template.

---

## 1. Twelve Visual Storytelling Principles

Derived from the nine benchmark portfolios (`JenBeauty`, `Locate Us`, `Untitled × Lyrics`, `Stitch`, `Grab`, `Klausen`, `Adnet DS`, `JOP`, `PPN`):

1. **Strong Editorial Hierarchy**: Clear contrast between display headlines, section eyebrows, concise body copy (`60–72ch` measure), and monospace or muted captions.
2. **Intentional Typography**: Pair one legible sans-serif body face (e.g., `Inter`, `Manrope`, `Plus Jakarta Sans`) with either an editorial serif accent (Vidushi's `Awesome Serif Italic`) or structured technical mono/condensed display (`Olha`'s `Sofia Sans Condensed` + `Spline Sans Mono`).
3. **Generous Whitespace**: Give major section transitions `72–120px` vertical breathing room so screens and diagrams never feel cramped.
4. **Large, Purposeful Product Visuals**: Present key interfaces large enough to read UI hierarchy and microcopy, framed inside clean containers (`1px` subtle border or tonal backdrop).
5. **Distinguished Mockups vs. Real Screenshots**: Clearly label real captured screens separately from stylized device/presentation mockups.
6. **Consistent Image Treatments**: Standardize aspect ratios, corner radii (`8–16px`), subtle shadows, and figure captions across a case study.
7. **Structured Scannable Layouts**: Use 2-column `Overview + Metadata Sidebar` layouts (`Adnet DS`, `JOP`, `PPN`) or 4-column spec strips (`JenBeauty`, `Locate Us`, `Olha`).
8. **Rhythmic Section Transitions**: Alternate full-bleed dark/tonal visual bands (`Klausen`), pastel callout plates (`Adnet DS`), or sticky chapter jumps (`Amy La`, `Vidushi`) to prevent fatigue on long reads.
9. **Balanced Text-to-Visual Ratio**: Never stack >300 words of uninterrupted prose without a diagram, comparison card, wireframe breakdown, or screen walkthrough.
10. **Thesis-Driven Section Headings**: Use headings and eyebrows together (`THE BRIEF` + `What can a family learn from a map?`).
11. **Cohesive Accent Discipline**: Restrict portfolio shell colors to 1–2 neutral surfaces plus the product's natural semantic or brand accent.
12. **Strong Opening & Closing Anchors**: Open with a clear value hook + hero visual; close with concrete outcomes/hypotheses, honest reflection, and `Previous / Next` project links.

---

## 2. Seven Visual Direction Archetypes

Select the archetype that matches the **product's real domain and audience**, never forcing one skin onto every case study:

| Archetype | Aesthetic & Palette | Typography Pairing | Layout Rhythm | Benchmark Inspiration |
|---|---|---|---|---|
| **1. Minimal Editorial** | Warm off-white (`#FFFEFC` / `#FAF8F5`), charcoal ink (`#18181B`), 1 crisp accent | Geometric sans + subtle editorial serif or mono labels | Centered `720px` narrative column + wide `1080px` artifact breaks + top jump bar | `Untitled × Lyrics`, `Stitch` |
| **2. Modern SaaS / Product Systems** | Light neutral (`#F4F4F4` / `#FFFFFF`), `1px` structural borders (`#D7D7D7`), subtle 40–60px grid, pastel semantic badges | Clean grotesk (`Manrope` / `Inter`) + optional italic serif callouts | 2-col overview + metadata aside; floating bottom chapter dock (`Overview · Process · Execution · Impact`) | `Adnet DS`, `JOP`, `PPN` |
| **3. Premium Consumer Product** | Clean light surface + rich brand accent band derived from product tokens | Rounded/humanist geometric sans (`Poppins` / `Plus Jakarta`) | Lifestyle context hero + mobile frame storyboards paired side-by-side with journey steps | `JenBeauty` |
| **4. Experimental Creative Portfolio** | High-contrast `#F7F7F7` ↔ `#101010` dark-zone shifts, full-bleed photography/video | Condensed uppercase display + technical monospace metadata | Full-bleed hero reveal, 4-col arrowed spec bar, wide dark-zone showcase bands | `Klausen`, `Grab` |
| **5. Enterprise Design System** | Architectural grid, neutral slate (`#0F172A` / `#F8FAFC`), crisp token swatches & spacing diagrams | Neutral sans + monospace token labels | Audit comparison tables, live token hierarchy diagrams, component anatomy callouts, 4-audience impact grid | `Adnet DS` |
| **6. Mobile-First Storytelling** | Crisp neutral shell framing 9:19.5 phone frames + tablet companion shots | Clean sans (`Inter` / `SF Pro` feel) | Sequential 3-step horizontal/vertical storyboard (`Trigger → Core Action → Confirmation`) with numbered badges | `Locate Us`, `Stitch` |
| **7. Data-Driven Case Study** | High-contrast white cards on cool gray (`#F8FAFC`), restrained semantic status colors | Tabular-numeral sans (`Inter` `tabular-nums`) + mono metrics | Top KPI/GSM scorecard strip, structured before/after tables, Mermaid logic flows, validation tables | `JOP`, `Adnet DS` |

---

## 3. Visual Asset Rules & Missing Asset Protocol

When working from a codebase, screenshots, or design links:

1. **Reuse Real Assets First**: Run `scripts/collect-assets.py` to discover actual screenshots, component previews, SVGs, diagrams, and brand assets in the project.
2. **Label Every Visual Explicitly**: Every figure caption must state:
   - Exact screen, route, or component represented
   - Evidence source (e.g., `Observed in src/pages/Checkout.tsx` or `Client screenshot assets/flow-1.png`)
   - Whether it is an **Actual Product Screen**, **Diagram / Flow**, **Low-Fi Wireframe**, or **Presentation Mockup**
3. **Never Fabricate Fake Screenshots**: Do not generate fictional UI dashboards claiming they are the live shipped app, and never insert irrelevant stock photos pretending they depict user testing sessions.
4. **Distinguish Presentation Mockups**: If wrapping a real screenshot inside a browser/device frame or annotated hero composition, state clearly: *"Presentation mockup framing actual screen capture from [source]"*.
5. **Document Asset Gaps Actionably**: When a section lacks visuals (e.g., no early wireframes or live screenshots exist), create a **Visual Asset Recommendation Table** specifying:
   - Target section
   - Recommended artifact (e.g., *"Annotated Playwright capture of `/settings/team` empty state"*, *"Mermaid service blueprint"*, *"Token contrast matrix diagram"*)
   - How to capture or generate it truthfully from the real app.

---

## 4. Requirements for Output B (Portfolio-Ready Web Case Study)

When the user asks to generate an actual web case study page (`Output B`):

- **Preserve Product Integrity**: Never silently redesign the documented product inside the portfolio page; if proposing redesign concepts, place them inside an explicitly labeled *"Proposed Explorations / Future Vision"* comparison block alongside the actual implemented state.
- **Stack Adaptation**:
  - Inside an existing React/Next/Vite/Astro/Vue repo: follow its existing framework, routing, and build conventions cleanly.
  - Standalone (no stack specified): build semantic HTML5 + modern responsive CSS (custom properties, CSS Grid/Flexbox, `clamp()` fluid type) + minimal progressive vanilla JS (or clean React/Vite if requested), with zero broken CDN dependencies.
- **Responsive Breakpoints**: Verified layout behavior at mobile (`375px`), tablet (`768px`), and desktop (`1280px+`) without horizontal overflow.
- **Accessibility & Motion**:
  - Semantic landmarks (`<header>`, `<nav>`, `<main>`, `<article>`, `<section>`, `<footer>`), single `<h1>`, sequential heading levels (`h1` → `h2` → `h3`).
  - Never disable pinch-zoom (`user-scalable=no` is forbidden).
  - Keyboard-accessible section dock/jump navigation (`focus-visible` outlines >= `3:1` contrast) and `aria-current="location"` or active indicators.
  - Wrap transitions/scroll animations in `@media (prefers-reduced-motion: reduce)` fallbacks.
  - Meaningful `alt` text on informative product screenshots; `alt=""` on purely decorative stickers/ornaments.
- **SEO & Metadata**: Complete `<title>`, meta `<description>`, OpenGraph tags, canonical URL placeholder, and clean JSON-LD `CreativeWork` structured data pattern (as demonstrated on `vidushidesigns.com`).
