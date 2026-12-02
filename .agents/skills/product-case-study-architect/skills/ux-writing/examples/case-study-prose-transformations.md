# Product Design Case Study Prose Transformations

Before/After edits showing how UX writing discipline converts generic AI or
marketing copy into crisp, evidence-backed Product Designer storytelling.

---

## 1. Hero Positioning & Role Ownership

### Before (Marketing Fluff + Ambiguous Ownership)
> *"In today's fast-paced healthcare world, CareLoop revolutionizes medication
> adherence with a seamless, intuitive mobile experience. We designed end-to-end
> wireframes, prototypes, and UI in Figma to empower families effortlessly."*

### After (Senior Product Designer Voice)
> *"CareLoop helps older adults confirm daily medications in one tap while
> giving remote family caregivers clear status between due, snoozed, and missed
> doses."*
>
> - **What I owned:** I audited the Expo/React Native codebase, mapped missing
>   offline and empty states, enlarged primary card targets to 48px, and wrote
>   the 5-user validation plan.
> - **Team collaboration:** Two engineers built the MVP; I led the retrospective
>   UX and accessibility audit.

**Why it works:** Strips marketing adjectives (`seamless`, `intuitive`,
`revolutionize`), drops tool-list summaries, and states exact `"I"` vs. `"we"`
boundaries.

---

## 2. Section Headings & Research Insight Synthesis

### Before (Generic Heading + Context-Free Observation)
> `## Research`
> *"Studies show users love clean dashboards. We noticed people had trouble
> approving invoices in the old system so we created a slide-over drawer."*

### After (Thesis Heading + 4-Part Insight + Honest Evidence)
> `## Research: Approvers Stalled Switching Between Table Rows, PDFs, and Slack`
>
> - **Context Switching Delayed Sign-Off** — **Observation:** In 6
>   PM-supplied finance interviews (`EV-002`), approvers left the table across
>   3 tabs to verify line items and PO limits. **Design Opportunity:** Co-locate
>   PDF preview, PO budget, and approval buttons inside a 560px keyboard drawer.

**Why it works:** Scanners understand the core takeaway from the `H2` alone, and
every claim cites verifiable evidence (`EV-002`) without vague `"studies show"`
filler.

---

## 3. Persona / Proto-Persona Filtering (The Relevance Test)

### Before (Fictional Padding + Unsourced Claims)
> *"Meet Busy Brenda, 42, a coffee-loving Finance Director in Chicago who enjoys
> Peloton rides. 78% of directors like Brenda hate slow enterprise tools and
> want a sleek, modern UI."*

### After (Relevance-Tested Proto-Persona)
> ### Finance Approver (`Department Head` — Hypothesis Proto-Persona)
> - **Status:** Synthesized from `src/lib/rbac.ts` permissions and 6 PM
>   interview notes (`EV-002`); pending direct usability validation.
> - **JTBD:** When reviewing weekly departmental spend between meetings, I want
>   to verify invoice line items against remaining budget in one view so I can
>   approve without chasing submitters on Slack.
> - **Accessibility / Context:** Keyboard-heavy desktop workflow (`1280px+`),
>   reviews 20+ items sequentially.

**Why it works:** Cuts irrelevant lifestyle noise and fabricated statistics
(`78%`), preserves only attributes that alter UI decisions (keyboard triage,
multi-item speed), and discloses evidence status honestly.

---

## 4. Design Rationale (Six-Part Decision Story Arc)

### Before (Summary Without Trade-Offs)
> *"I changed the '+' icon to an 'Add' button and used a slide-over drawer
> because it's cleaner and more user-friendly."*

### After (Strategic + Micro Decision Arc)
> ### Replacing Full-Page Navigation & Bare `+` Icons With a 560px Drawer (`Strategic` + `Micro`)
> 1. **Hook:** Approvers lost filter and scroll position every time they clicked
>    into `/approvals/[id]`, while bare `+` table actions left submitters
>    unsure what entity would be created.
> 2. **Before:** Inline table approve buttons (fast, zero line-item visibility)
>    and separate route pages (complete context, high back-button latency).
> 3. **Decision & Rejected Options:** Selected a 560px slide-over drawer with
>    `Next / Previous` keyboard controls and changed bare `+` icons to explicit
>    `Add invoice` labels. Rejected inline table approval due to blind-approval
>    compliance risk.
> 4. **After:** Reviewers audit line items and PO limits without leaving the
>    filtered queue, and submitters read exact outcomes before clicking.
> 5. **Result & Trade-Off:** Preserves queue context (`560px` leaves queue
>    columns visible at `1280px+`), trading dense dual-pane side-by-side editing
>    for sequential triage speed; timed usability testing (`n = 5`) is queued.

**Why it works:** Pairs architectural judgment with microcopy craft, explains
rejected paths, and keeps validation expectations honest.

---

## 5. Framing Messy Constraints & AI-Directed Execution

### Before (Defensive Excuse + AI Hype)
> *"Unfortunately, deadlines meant we had to skip user testing. Also, I used
> AI to design and code the feature super fast."*

### After (Active Trade-Off + CEO-Mindset Accountability)
> *"With a 5-day release window and no direct customer access, I deferred
> moderated testing, audited 3 support logs against Nielsen error heuristics,
> and flagged post-launch checkout drop-off tracking for sprint 2. I synced
> semantic tokens via Figma MCP and directed an AI coding assistant to scaffold
> the payment retry states—personally auditing keyboard focus order and
> contrast ratios before merge."*

**Why it works:** Replaces apology with decisive risk management, and names
the designer's exact judgment and verification over AI-assisted execution.
