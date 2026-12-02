# Portfolio Benchmark Analysis

This document studies nine reference portfolio case studies and four authoritative UX portfolio guides as **design and storytelling artifacts**. Rather than summarizing them superficially, it extracts structural mechanics, design-decision patterns, visual systems, generalizable principles, and anti-patterns to avoid copying verbatim.

> **Inspection Method & Transparency Note**: All nine portfolio URLs and four supporting guides were fetched and inspected directly via public HTTP responses (DOM HTML, metadata, CSS stylesheets, and public client JS bundles) on `2026-11-30`. Interactive live-browser rendering (e.g., WebGL 3D canvas shaders, scroll-triggered GSAP timelines, and embedded Framer canvas screenshots without alt-text) could not be visually captured via Chrome DevTools because remote browser debugging was inactive in the build environment. All observations below reflect strictly verified markup, copy, CSS tokens, and metadata; visually unrendered pixels are explicitly marked as unavailable rather than inferred.

---

## 1. Cross-Portfolio Synthesis: Common vs. Unique Patterns

### Patterns Shared Across High-Performing Case Studies

1. **Above-the-Fold Positioning Before Screens**: Strong case studies open with project name, one-line value proposition, category/platform tags, and explicit metadata (`Role`, `Team`, `Timeline`, `Scope`) before diving into solutions (`JenBeauty`, `Locate Us`, `Untitled × Lyrics`, `Stitch`, `Adnet DS`, `JOP`, `PPN`).
2. **Scoped Designer Contribution ("I" vs. "We")**: Every credible team case study explicitly separates individual ownership from team output (e.g., Amy La naming exact teammates and her prototyping/research scope; Vidushi Singh stating exact team ratios such as `1 Product Designer, 2 Developers, 1 QA`; Bhupendra Rajput stating `MY ROLE: Google Play artwork design`).
3. **Problem-First Framing**: Rather than starting with UI deliverables, effective studies define *who* experienced *what friction* and *why it mattered* (`Untitled × Lyrics`, `Stitch`, `Adnet DS`, `JOP Goal Alignment`).
4. **Explicit Trade-Offs and Rejected Paths**: The strongest differentiator between junior galleries and senior case studies is showing what *did not ship* and why (`Stitch`'s 4 rejected concepts; `Adnet`'s "Revamp vs. Design System" decision; `JOP`'s phased rollout; `PPN`'s "The Forms We Almost Shipped").
5. **Contextual Next-Project Navigation**: Nearly every case study closes with persistent or bottom-anchored next/previous case navigation (`JenBeauty`, `Locate Us`, `Untitled × Lyrics`, `Olha Lazarieva`, `Vidushi Singh`).

### Patterns Unique to Specific Designers & Archetypes

| Designer / Reference | Distinctive Technique | Best Suited For |
|---|---|---|
| **Harvi Pancholi (`JenBeauty`)** | Cohesive lifestyle storytelling framing product around *everyday habit & trust* before discussing UI, paired with brand identity rationale (purple + Poppins) | Consumer mobile apps, wellness/beauty, brand-plus-product engagements |
| **Bhupendra Rajput (`Locate Us`)** | Radical scannability for focused scope (`App Store / Google Play` campaign): `EVIDENCE` metadata tag (`Published app + original artwork`), 3-bullet brief, 1 crisp decision rationale | Focused deliverables, visual/marketing-surface projects, junior or compact scopes |
| **Amy La (`Untitled × Lyrics`, `Stitch`)** | Sticky sub-nav section anchors (`TL;DR · Problem · Research · Ideation · Solution · Learnings · Remix`), numbered creator journey pain quotes, and visual exploration critiques showing rejected ideas | 0→1 consumer tools, creator tools, hackathon/sprint case studies |
| **Olha Lazarieva (`Grab`, `Klausen`)** | Editorial-brutalist high-craft showcase: full-bleed clip-path transitions, condensed uppercase display (`Sofia Sans Condensed`) + mono metadata (`Spline Sans Mono`), barcode geography tag, dark/light section inversion | Brand websites, luxury/automotive/creative web experiences where art direction is primary |
| **Vidushi Singh (`Adnet DS`, `JOP`, `PPN`)** | Systems & product rigor: floating bottom section-tracker dock (`Overview · Process · Execution · Impact`), explicit limitation disclosures (`"We had no direct access to users"`), edge-case rules Q&A, early sticky-note wireframes alongside final screens, stakeholder-segmented impact cards | B2B SaaS, enterprise workflows, multi-role ecosystems, design systems |

---

## 2. Individual Reference Audits

### Reference 1: JenBeauty — Harvi Pancholi
- **URL**: `https://harvipancholi.framer.website/case-study/jenbeauty`
- **Access & Evidence**: HTTP 200 Framer HTML/CSS (`292 KB`), full DOM headings, copy, metadata, font tokens, and image metadata inspected. Visual pixel layout of embedded screenshots inside Framer cards not visually rendered without live browser.
- **Section Flow**:
  1. Hero Title (`JenBeauty`) + 1-line positioning + tags (`On-Demand Beauty App`, `BeautyTech`)
  2. Structured Metadata Strip (`Role: Brand & Product Designer`, `Timeline: 6 weeks`, `Design Scope: Brand Identity & End-to-End UI/UX`, `Platform: Mobile Application`)
  3. *Project Introduction: Bringing the Salon Experience to Your Doorstep*
  4. *Understanding the Beauty Consumer: Designing Around Everyday Self-Care Habits*
  5. *Structuring the Booking Journey: From Service Discovery to a Seamless Appointment*
  6. *Crafting the Visual Experience: An Interface That Feels as Good as the Experience*
  7. *A More Personalised Experience: Making Self-Care More Convenient and Rewarding*
  8. *The Final Experience: Self-Care, Reimagined Around Your Lifestyle*
  9. *Next Project* teaser (`Resolved Markets`) + Contact CTA
- **Visual & Typography Notes (from CSS/DOM)**: Clean sans-serif (`Inter` portfolio chrome, `Poppins` inside product UI), editorial narrative paragraphs paired with full-width showcase frames (`962x641` / `1200x675` landscape aspect ratios).
- **1. What makes it effective**: Establishes emotional & behavioral product context (trust + routine fit for at-home services) *before* explaining UI choices; connects visual style (purple palette + Poppins) back to product trust and approachability.
- **2. Presentation techniques**: Scannable `Topic: Narrative Subtitle` headings that summarize the section's thesis right in the headline.
- **3. Storytelling structure**: Context → Consumer Psychology → Flow Architecture → Visual Language → Engagement/Retention Layer → Synthesis.
- **4. Visual design techniques**: Clear metadata matrix up front; deliberate pairing of product narrative with identity rationale.
- **5. What can be learned & generalized**: Use `Topic: Thesis Statement` section headings so skimmers learn the takeaway from headings alone. Always ground visual decisions (color, type) in domain psychology.
- **6. What not to copy directly**: Long narrative prose blocks without concrete artifact callouts (missing explicit usability test evidence, research sample sizes, or rejected wireframe comparisons; some portfolio `<img>` tags had unrelated template placeholder `alt` text — never ship mismatched alt text).

---

### Reference 2: Locate Us — Bhupendra Rajput
- **URL**: `https://bhupendra-rajput.framer.website/work/locate-us`
- **Access & Evidence**: HTTP 200 Framer HTML/CSS (`325 KB`), full DOM headings, metadata, copy, and color variables inspected. Promotional phone/tablet graphic pixels not visually rendered without live browser.
- **Section Flow**:
  1. Back navigation (`← Selected work`) + Eyebrow (`APP STORE DESIGN / GOOGLE PLAY`)
  2. `h1`: `Locate Us — Family GPS Tracker` + 1-sentence role summary
  3. 4-column Metadata Grid (`MY ROLE`, `SCOPE`, `STATUS`, `EVIDENCE`)
  4. `THE BRIEF` — *What can a family learn from a map?* + 3 scannable `h3` principles (*Give each feature a clear message*, *Explain who the map is for*, *Keep the campaign recognisable*)
  5. `DESIGN DECISIONS` — *Give each feature its own frame*
  6. `PHONE + TABLET PROMOTIONAL SERIES` — interactive swipe gallery + direct store proof link (`View published app on Google Play ↗`)
  7. `CONTINUE EXPLORING` (`← PREVIOUS PROJECT` / `NEXT PROJECT ↗`) + Contact footer
- **Visual & Typography Notes**: Clean `Inter`-based portfolio system with neutral dark grays (`#141414`–`#404040`) and focused brand blues (`#0052d9`, `#0052ff`).
- **1. What makes it effective**: Proves that a focused deliverable (store artwork) does *not* need a bloated 14-section UX template. Introducing an explicit **`EVIDENCE`** field (`Published app + original artwork`) alongside `STATUS` immediately builds credibility.
- **2. Presentation techniques**: Problem framed as a sharp rhetorical question (*"What can a family learn from a map?"*); concise 1–2 sentence rules per decision; interactive swipe strip plus outbound verification link.
- **3. Storytelling structure**: Compact 4-act arc: Scope & Evidence → Brief & Framing → Focused Design Decision → Artifact Series & Live Proof.
- **4. Visual design techniques**: High-whitespace monochrome editorial shell that lets the product's blue palette carry all visual weight; clear uppercase micro-eyebrows (`THE BRIEF`, `DESIGN DECISIONS`).
- **5. What can be learned & generalized**: Scale case-study length to real scope. Include an explicit `STATUS` + `EVIDENCE` metadata card and external proof links when shipped.
- **6. What not to copy directly**: Do not apply this ultra-short format to complex end-to-end SaaS or mobile product architecture projects where user research, IA, edge cases, and usability validation are required.

---

### Reference 3: Untitled × Lyrics — Amy La
- **URL**: `https://amylalai.com/untitledlyrics-fromreel/#problem`
- **Access & Evidence**: HTTP 200 HTML (`294 KB`), full DOM headings, text blocks, meta tags (`2912x1632` hero OG image), and asset structure inspected. Animated GIF/video interaction previews not played interactively.
- **Section Flow**:
  1. Persistent top navigation (`HOME · PLAY · ABOUT`) + `BACK` + Title (`Untitled × Lyrics`)
  2. Sticky/anchor jump bar (`TL;DR · Problem · Research · Solution · Learnings · Remix`)
  3. `Overview` + 4-column metadata (`Role`, `Timeline: 10/5/2025 - 10/11/25`, `Team` with full teammate names, `Skills`)
  4. `The Problem` — bold problem statement + single HMW question (*"How can we design a lightweight interaction..."*)
  5. *Key insights about the music space* (3 crisp research insights, including AI resistance among artists)
  6. `The Solution` — 3-step sequential flow (*creates loop → records punch-in takes → generates & fine-tunes rhyme styles*) with labeled interactive demo clips
  7. `Key Takeaways` (2 reflective lessons: *Visualize as early as possible*, *Immerse into the problem space*)
  8. Next case study card (`STITCH: VIDEO CREATION`)
- **Visual & Typography Notes**: Warm off-white paper canvas (`#fffefc`), clean minimalist typography, high-resolution illustrated covers (`2912x1632`), sequential flow captions.
- **1. What makes it effective**: Exceptional clarity for a 1-week sprint (`10/5/2025 - 10/11/25`). Shows *domain empathy* ("punch-in" workflow + musicians' skepticism of prompt-only AI like Suno) that directly shapes a human-in-the-loop interaction.
- **2. Presentation techniques**: Anchor pill navigation (`TL;DR · Problem · Research · Solution · Learnings`) lets busy reviewers jump directly to any section; solution is told as a sequential user micro-story rather than static feature bullets.
- **3. Storytelling structure**: Overview → Problem & HMW → 3 Domain Insights → 3-Step Sequential Solution → 2 Honest Learnings.
- **4. Visual design techniques**: High whitespace on `#fffefc` warm paper; bold thesis headings that double as section summaries; labeled prototype clips (`User generates lyrics`, `User fine-tunes lyrics`).
- **5. What can be learned & generalized**: Use H2 headings as full-sentence takeaways instead of generic labels like "Research". Show *how domain culture constrains the AI/tech solution*.
- **6. What not to copy directly**: Sprint timelines sometimes omit post-launch metrics or formal usability testing; when metrics do not exist, explicitly label impact as unvalidated rather than leaving outcomes ambiguous.

---

### Reference 4: Stitch — Amy La
- **URL**: `https://amylalai.com/stitch-fromhome/?carousel=carousel-2&slide=1`
- **Access & Evidence**: HTTP 200 HTML (`661 KB`), full DOM headings, 110 extracted text blocks, inline color hex palette, and 85 image elements inspected. Carousel slide visuals not rendered in live browser.
- **Section Flow**:
  1. Hero + jump bar (`TL;DR · Problem · Research · Ideation · Solution · Learnings · Remix`)
  2. `Overview` + metadata (`Role`, `Timeline: 08/2025 - 10/2025`, `Team`, `Skills`)
  3. `The Problem` + HMW (*"How can we empower regular people to tell the stories of their life?"*)
  4. *Current video creation tools and AI capabilities* — segmented competitor analysis (`BEGINNER TOOLS`, `AI TOOLS`, `PRO TOOLS`) → `Key Insight` (*"focused on editing, not storytelling"*)
  5. *A creator's journey* — 6 numbered journey steps (`[1] THINK OF AN IDEA` ... `[6] SHARE WITH OTHERS`) paired with first-person user barrier quotes
  6. *Coming up with different solutions* — 4 concrete **explored & rejected** concepts (*Fill-in-the-Slot* too rigid; *AI Vlogging Buddy* pivoted; *AI Camera Assistant* unnatural to creator workflow; *Edit video by editing script* feasibility issues)
  7. `The Solution` — 3-stage workflow (*Upload & frame story → Review/edit auto-synced script chapters → Record missing A-roll & share*)
  8. `Key Takeaways` — candid process reflections (*Keep your Figma file organized* at 40+ pages; *Help your teammates understand* research findings)
- **Visual & Typography Notes**: Warm canvas (`#fffefc`), dark neutral ink (`#262626` / `#333333`), vivid categorical accent colors (`#3671F0`, `#4949FF`, `#F5B039`, `#FF5C2D`) for journey/insight differentiation.
- **1. What makes it effective**: Textbook **Problem → Competitive Landscape → Creator Journey → Divergent Ideation & Rejections → Convergent Solution → Team Learnings** narrative. Explaining *why 4 appealing concepts were rejected* proves mature product judgment.
- **2. Presentation techniques**: Bracketed journey stages (`[1]`–`[6]`) paired with human friction statements; competitor taxonomy split by tool tier; URL-addressable carousel states (`?carousel=carousel-2&slide=1`).
- **3. Storytelling structure**: Double Diamond execution made visible—diverging across 4 concepts and converging onto media-first story framing.
- **4. Visual design techniques**: Warm editorial canvas contrasted with saturated categorical accents; caption-rich UI walk-throughs.
- **5. What can be learned & generalized**: Never hide discarded ideas—turn rejected explorations into a dedicated `Ideation & Trade-offs` showcase. Map user journeys around emotional & cognitive friction, not just clicks.
- **6. What not to copy directly**: Do not present creator quotes without clarifying whether they are direct interview verbatims or synthesized journey archetypes. Do not skip validation/testing coverage on a 2-month project without stating whether formal testing occurred.

---

### Reference 5: Yevgeniya Grab (Psychotherapy) — Olha Lazarieva
- **URL**: `https://www.olhalazarieva.com/grab`
- **Access & Evidence**: HTTP 200 SPA shell + full extracted React component `NU()` / shared template `TU` from `/static/js/main.b8af34b9.js` and CSS variables from `/static/css/main.01f4ae0c.css`. Live Three.js/GSAP visual frames and video assets not played in Chrome.
- **Section Flow (driven by shared template `TU`)**:
  1. `back` navigation link (auto-inverts color when scrolling over `.dark-zone`)
  2. Full-bleed hero image (`case-image`) with animated polygon clip-path reveal
  3. Giant condensed title (`yevgeniya grab - psychotherapy`)
  4. 4-column structured brief grid (`CHALANGE` [sic], `SERVICE`, `INDUSTRY`, `YEAR`) with diagonal arrows
  5. Editorial barcode graphic + location stamp (`( the united kingdom )`)
  6. Dual copy columns (`OVERVIEW`, `SOLUTION`) explaining why abstract 3D organic visuals replace clinical clichés
  7. Multi-band art-directed visual showcase (`caseBackgroundMain` parallax backdrop → top/middle/DSGN 3–7 showcase modules including oversized `YEVGENIYA GRAB` typography band, `adaptive design` mobile preview, and `contact page` preview)
  8. `More Works` horizontal paginated project switcher + live link (`visit website`)
- **Visual & Typography Notes**: High-contrast editorial minimalism (`--bg-color: #f7f7f7`, `--text-color: #101010`, `--text-gray-color: #908c8c`, `--white: #fff`, dark-zone `#101010`), pairing condensed display `Sofia Sans Condensed` with technical monospace `Spline Sans Mono`.
- **1. What makes it effective**: Exceptional **art direction and pacing**. Demonstrates how brand mood, sensory restraint, and editorial typography convey trust for sensitive domains (psychotherapy) without relying on heavy prose.
- **2. Presentation techniques**: Alternating light (`#f7f7f7`) and dark (`#101010`) bands with parallax background plates, adaptive mobile frame band, and custom cursor/clip-path transitions.
- **3. Storytelling structure**: Visual Hook → Compact Spec Grid → Concept Thesis (Overview + Solution) → Art-Directed Visual Proof → Live Site Verification.
- **4. Visual design techniques**: Display condensed + mono font contrast; barcode editorial motif; deliberate negative space; multi-device presentation (`adaptive design` band).
- **5. What can be learned & generalized**: Use visual pacing (light/dark contrast bands, parallax texture frames, dedicated responsive-view sections) for brand-heavy marketing websites. Pair expressive display headings with structured mono metadata.
- **6. What not to copy directly**:
  - Contains minimal UX research, user testing, or product metrics—insufficient alone for product-design or SaaS roles.
  - Hardcoded typo (`"CHALANGE"` in template array `MU`) and non-accessible `user-scalable=no` viewport meta—never copy anti-accessibility viewport locks or unproofread template strings.

---

### Reference 6: Klausen (Automotive House) — Olha Lazarieva
- **URL**: `https://www.olhalazarieva.com/klausen`
- **Access & Evidence**: HTTP 200 SPA shell + full extracted React component `DU()` and shared template `TU` + CSS tokens. Three.js showroom visuals and `klausen-video.mp4` not visually rendered without live Chrome.
- **Section Flow**: Mirrors `TU` art-direction architecture: Hero clip-path reveal → `klausen - automotive house` → 4-column spec grid (`website` / `web design, UX/UI design` / `automoto` / `2026`) → `( switzerland )` barcode stamp → `OVERVIEW` & `SOLUTION` (virtual 3D showroom + Swiss precision editorial grid) → 7 visual showcase bands (`caseBackgroundMain` + `1.jpg`–`5.jpg` + `adaptive design` `6.png` + `project page` looping video `klausen-video.mp4`) → `visit website` (`klausen.com`) + `More Works`.
- **1. What makes it effective**: Translates a brand attribute (*Swiss automotive craftsmanship*) directly into digital interaction craft (3D showroom framing, looping full-page video preview, responsive breakdown).
- **2. Presentation techniques**: Replaces static screenshot dumps with dedicated motion proof (`caseDSGNSevenVideo`) and mobile adaptation proof (`adaptive design`).
- **3. Storytelling structure**: Single-template editorial showcase prioritizing visual authority and interactive atmosphere.
- **4. Visual design techniques**: Same disciplined `#f7f7f7` / `#101010` palette with `Sofia Sans Condensed` + `Spline Sans Mono`, keeping portfolio chrome quiet so automotive photography dominates.
- **5. What can be learned & generalized**: A modular case-study shell with dedicated slots for motion (`video`), mobile adaptation (`adaptive design`), and live deployment link (`visit website`) makes brand-site portfolios feel cohesive and verifiable.
- **6. What not to copy directly**: Do not reuse identical rigid prop slots if a project requires deep UX problem-solving, IA diagrams, or research justification; avoid `maximum-scale=1, user-scalable=no`.

---

### Reference 7: Adnet Design System — Vidushi Singh
- **URL**: `https://vidushidesigns.com/work/adnet-ds`
- **Access & Evidence**: HTTP 200 SPA shell + full extracted React route, section metadata (`si`, `ci`, `li`), CSS custom properties, and component copy from `/assets/index-BLJrZXlq.js` and `/assets/index-dWZ20hF1.css`. Embedded diagrams and Figma/component PNGs not visually rendered.
- **Section Flow (tracked in sticky bottom dock)**:
  - **Overview** (`overview`, `discovery`, `revamp`): Existing dev-first platform friction (`no shared language`), metadata (`Role: End-to-end UX`, `Team: 1 Product Designer, 2 Developers, 1 QA`, `Duration: 1 month`), UI audit dissecting 5-variant button/input drift, and the strategic **`Revamp vs. design system`** decision callout (*"what happens to the users already on the platform?"* — protecting 2,000+ existing users).
  - **Process** (`process`, `strategizing`): Design principles, `Discovery → System Design → Documentation → Validation → Daily Sync` process diagram, and shared Notion tracker for design–dev alignment.
  - **Execution** (`execution`, `components`, `handoff`): Token architecture iterations, lean/scalable component rules (responsiveness, zero detachment overrides, shared naming), and developer handoff protocol (Figma mirroring code, state/edge-case annotations).
  - **Impact** (`impact`, `learnings`): Segmented 4-audience impact cards (`For The Users: 30%`, `For The Product: 100%`, `For The Developers: 50%`, `For The Designers: 3hrs saved/screen`) + 3 grounded learnings (*foundations are cheapest place to get things wrong*, *involve devs from day one*, *evolving process*).
- **Visual & Typography Notes**: Light architectural grid-paper backdrop (`#f4f4f4` + 60px repeating SVG grid), crisp `#101010` ink, `Manrope` geometric sans paired with `Awesome Serif Italic` editorial emphasis, pastel semantic callout plates (`--pink: #fde2f8`, `--blue: #cadcf6`, `--yellow: #fcf4cd`, `--green: #dcfcd4`, `--purple-strong: #8a38f5`), floating case-dock with `prefers-reduced-motion` support and accessible `aria-*` roles.
- **1. What makes it effective**: Frames a design system as a **business & migration problem**, not a component beauty contest. Protecting 2,000+ existing users via gradual foundation-first adoption instead of a disruptive full revamp is a textbook senior insight.
- **2. Presentation techniques**: Sticky floating bottom dock mapping 10 granular subsections into 4 high-level chapters (`Overview · Process · Execution · Impact`); segmented multi-stakeholder impact cards (Users, Product, Developers, Designers).
- **3. Storytelling structure**: Legacy Audit → Build vs. Revamp Trade-off → Cross-functional Alignment → Token & Component Architecture → Handoff Protocol → Multi-stakeholder Impact & Learnings.
- **4. Visual design techniques**: Tactile graph-paper aesthetic with subtle pastel color-coded highlight plates (`washi-tape` / sticker personality balanced against rigorous B2B structure).
- **5. What can be learned & generalized**: Evaluate design systems by *adoption, handoff friction, override rate, and zero disruption*—and present impact segmented by User, Product, Engineering, and Design.
- **6. What not to copy directly**: Only report exact impact percentages (`30%`, `50%`, `100%`) when actually measured and traceable; never invent similar round numbers for unmeasured projects.

---

### Reference 8: JOP Goal Alignment — Vidushi Singh
- **URL**: `https://www.vidushidesigns.com/work/jop-goals/`
- **Access & Evidence**: HTTP 200 SPA shell + full extracted React component copy, persona cards (`bi`), phase rules, and dock structure from `/assets/index-BLJrZXlq.js`. Embedded OKR diagrams and flow videos not rendered visually.
- **Section Flow**:
  - **Overview** (`overview`, `research`, `problem`, `audience`): Enterprise OKR context; framework research + constrained PM-led interviews (`6 people: 2 leaders, 2 managers, 2 employees`); 4 synthesized insight cards; *The Actual Problem* reframing (*customers asked for goal linking, research uncovered disconnected visibility & contribution tracking*); 3-tier audience table (`Leadership`, `Managers`, `Employees` with distinct needs & responsibilities).
  - **Process** (`prioritization`, `rules`, `user-flow`): *How did we decide what to ship first?* (`Phase 1: Objective → Parent KR` vs. `Phase 2: KR → KR`); **`Setting up rules`** Q&A answering edge cases (*progress dependency rules*, *progressive disclosure for long chains*, *orphan KR ownership*, *preventing circular dependency loops*); Manager-centric User Flow rationale.
  - **Execution** (`exploring`, `principles`, `final-screens`): *Exploring the Design Space* (comparing approaches and their usability flaws); 3 screen-level design principles (*simple by default*, *grounded in workflows*, *work within existing flows*); Phase 1 & Phase 2 video walkthroughs.
  - **Impact** (`impact`, `learnings`): 3-month post-rollout outcomes + candid reflection sketches (`lost sticky`, `wrong turn`, `still sketching`).
- **1. What makes it effective**: Best-in-class demonstration of **systems thinking and edge-case product logic**. Answering *"How do we prevent circular dependencies?"* and *"Should linked goals alter progress calculation?"* proves true enterprise product ownership.
- **2. Presentation techniques**: Q&A rule blocks for product logic; explicit Phase 1 vs. Phase 2 scoping; honest research constraint disclosure (*"limited time for broader research, interviewed 6 people"*).
- **3. Storytelling structure**: Domain Framework Research → Customer Request vs. Underlying Problem → Role Needs → Phased Prioritization → Edge-Case Rules → Flow & Explorations → Phased Screens → Impact.
- **4. Visual design techniques**: Consistent architectural grid + color-coded persona cards (`green`, `pink`, `blue`) + embedded muted looping video demos with captions.
- **5. What can be learned & generalized**: For SaaS and enterprise features, dedicate a section to **Product Rules & Edge Cases** plus **Phased Rollout Prioritization** (`v1` vs. `v2`).
- **6. What not to copy directly**: Do not invent 3-month rollout metrics or fake PM interview counts (`2 leaders, 2 managers, 2 employees`) if the actual project lacks those artifacts.

---

### Reference 9: People & Pets Network (PPN) — Vidushi Singh
- **URL**: `https://www.vidushidesigns.com/work/ppn/`
- **Access & Evidence**: HTTP 200 SPA shell + full extracted React case-study copy, problem cards (`Ni`), flow critiques (`Pi`), and dock structure from `/assets/index-BLJrZXlq.js`. Diagrams and wireframes not rendered visually.
- **Section Flow**:
  - **Overview** (`overview`, `research`): Hybrid B2B/B2C platform across 7 roles; **explicit research disclaimer** (*"We had no direct access to users throughout the project—no interviews, usability testing, or surveys"*), detailing exact client inputs (*8 synthesized sessions*, *detailed PRD*) vs. designer-created secondary artifacts (*competitor analysis, proto-personas, IA, service design blueprint, business model map*).
  - **Process** (`competitor`, `problem`, `personas`): *Competitor Benchmarking* across adjacent categories; 3-card *Defining the Problem* grid; *The 7-persona ecosystem*.
  - **Execution** (`business-model`, `forms`, `architecture`, `blueprint`, `final-screens`): Business model distinction (nonprofits vs. commercial providers); **`The Forms We Almost Shipped`** (early multi-step wireframes with sticky-note self-critiques paired against simplified final flows for *Business Subscription* and *Service Request*); IA & Service Design Blueprint; final 7-role screens.
  - **Impact** (`learnings`): Candid learnings on defining roles/permissions early, progressive disclosure in multi-step forms, and designing responsibly when user access is blocked (explicitly omitting fake impact metrics!).
- **1. What makes it effective**: **Gold standard for truthfulness under constraints**. Instead of fabricating interviews or post-launch percentages, Vidushi transparently discloses zero direct user access, labels personas as *proto-personas*, omits fake impact numbers, and lets **early wireframe critiques (`The Forms We Almost Shipped`) + system architecture + service blueprint** carry the proof of rigor.
- **2. Presentation techniques**: Side-by-side pink/yellow callout contrast (*What we got from client* vs. *What we built from it*); annotated early wireframes with sticky-note failure critiques (`cognitive overload`, `backend-facing fields`, `missing defaults`) right before final flows.
- **3. Storytelling structure**: Client Constraints & Inputs → Adjacent Competitor Gaps → 3-Pillar Problem → 7-Role Ecosystem & Business Model → Rejected/Critiqued Forms → Service Blueprint → Final Role Screens → Honest Learnings.
- **4. Visual design techniques**: Tactile sticky-note annotations integrated naturally into the scrapbook-meets-system aesthetic (`Awesome Serif Italic` + `Manrope` + pastel cards).
- **5. What can be learned & generalized**: When a repository or client lacks primary research or shipped metrics, **disclose it upfront**, build proto-personas and service blueprints clearly labeled as hypotheses, and showcase *annotated decision iterations* rather than inventing fake validation.
- **6. What not to copy directly**: Avoid copying identical copy across two different flow summaries (note an apparent copy-paste slip in the live bundle where `Final Submit a Service Request Flow` repeats the `subscription` enrollment summary paragraph—always verify section summaries match their specific flow!).

---

## 3. Supporting Industry Guides Inspected

| Source | URL | Core Takeaways Incorporated Into Skill |
|---|---|---|
| **ux.center — UX Portfolio Guide** | `https://ux.center/en/guides/ux-portfolio/` | Cites NN/g hiring manager surveys (Krause 204 hiring pros; Rosala & Krause 200+ hiring managers; Kane 963 UX pros): 3–5 case studies; 6 essential headings (*Problem, Role, Process, Decision, Result, Learning*); explicit `"I"` vs. `"we"` separation; anti-tool-list rule; numeric/observational results; transparent NDA/junior labeling (`"redrawn for confidentiality"`). |
| **Interaction Design Foundation (IxDF)** | `https://ixdf.org/literature/article/how-to-create-the-perfect-structure-for-a-ux-case-study` | Frame case studies as Orson Scott Card's **"Idea Story"** (begins with a driving why/how/what-if question; answers it through discovery and iteration; ends with evaluation and reflection). Three-act arc: Beginning (question + role) → Process (research + annotated sketch→wireframe→prototype evolution with selection rationale) → Conclusion (evaluation impact + lessons + collaborator credit). |
| **Google UX Design Portfolio Tips** | `https://services.google.com/fh/files/misc/ux_design_portfolio_tips_19.pdf` | 3–5 case studies showing end-to-end range; clarify individual role & cross-functional partners; combine text with infographics/diagrams; **standalone clarity** (a reviewer must follow problem, method, and solution without a live presenter); craft & attention to detail. |
| **Lyssna — UX Designer Portfolio Guide** | `https://www.lyssna.com/blog/ux-designer-portfolio/` | Treat the portfolio itself as a product; distinguish UX vs. UI vs. Product Design emphasis; never drop context-free artifacts (affinity maps/personas must state *what you learned and what changed*); pair website + PDF; show real constraints, failures, and trade-offs. |
