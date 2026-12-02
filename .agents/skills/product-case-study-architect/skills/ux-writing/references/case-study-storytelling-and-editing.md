# Case Study Storytelling, Design Rationale & AI-Tell Editing

This module adapts UX writing discipline for **senior Product Designers**
writing portfolio case studies, discovery reports, research syntheses, and
interview walkthroughs inside `product-case-study-architect`.

---

## 1. Write Like a Senior Product Designer, Not a Marketer

Hiring managers spend ~2 minutes on a first pass scanning for **ownership,
judgment, and proof**. Marketing copy destroys credibility immediately.

| Marketing / Junior Tell | Senior Product Designer Standard |
|---|---|
| *"In today's fast-paced digital landscape, users demand seamless, intuitive experiences."* | *"Finance approvers opened 3 tabs—PDF invoice, PO budget, and Slack—before approving a single payment."* |
| *"We leveraged cutting-edge AI to revolutionize workflows."* | *"I designed inline fallback states and scoped AI autofill to invoice line items so approvers could override any field before saving."* |
| *"Responsible for wireframes, user flows, prototypes, UI design in Figma."* | *"I audited 18 approval screens, reduced the submission form from 3 steps to 1 grouped view, and specified keyboard drawer navigation."* |
| *"Unfortunately we had no time for research."* | *"With a 5-day launch window and no end-user access, I deferred interviews, audited 3 support queues and NN/g error heuristics, and scoped a post-launch test."* |

### Five Prose Rules for Portfolio Case Studies
1. **Thesis Headings Over Label Headings:** Write `## Research: Approvers Lost Context Switching Between PDFs and Approval Tables`, not `## Research`.
2. **2–4 Line Paragraphs (35–65 words):** Break narrative blocks every few lines with comparison tables, numbered decision lists, Mermaid flows, or captioned UI frames.
3. **Explicit `"I"` vs. `"We"` Ownership:** State what *you* personally decided, audited, designed, or coded (`"I"`, `"my"`). Use `"we"` only for shared execution after naming team roles (`1 PM, 2 Engineers, 1 QA`).
4. **Lead With the "So What?":** Every persona, journey diagram, wireframe, or screenshot must state *what changed in the product because of it*. Never drop an unexplained gallery.
5. **No Defensive Apologies:** Frame tight timelines, missing PRDs, or handed-down UI constraints actively as real-world trade-offs resolved through design principles.

---

## 2. Writing UX Research Insights, Personas & Journeys

### Research Synthesis & Insight Statements
Never list raw observations without linking them to design action. Format every
key insight cleanly in four tight parts:

- **Headline:** Crisp pattern or behavioral finding (`"Context Switching Drove Approval Delays"`)
- **Observation + Evidence:** Specific friction observed + exact traceable source (`EV-XXX`, file path, or supplied session count)
- **User Implication:** Why the friction slows, blocks, or breaks trust
- **Design Opportunity:** What changed (or is proposed) in IA, flows, or UI copy

**Strict Truthfulness Guard:** Never invent participant quotes (`"Sarah, 34, said..."`), survey stats (`"78% of users"`), or sample counts. When primary research does not exist, report codebase, heuristic, accessibility, and competitive audit evidence transparently.

### Writing Personas With the Relevance Test
Before keeping any attribute in a persona or proto-persona, apply one filter:
> **"Would changing this detail alter a single design, IA, or copy decision?"**

- **Cut noise:** Fictional hobbies, stock-photo backstories, made-up ages/salaries, or decorative quotes.
- **Keep decision drivers:** Role & permissions, job to be done (`When [situation], I want [progress], so I can [outcome]`), technical/motor/accessibility constraints, frequency of use, current workarounds, and real anxiety/trust barriers.
- **Honest labeling:** If derived from codebase RBAC roles or stakeholder briefs without direct user interviews, mark explicitly: `Status: Hypothesis-Based Proto-Persona (Pending User Validation)`.

### Writing User Journey Descriptions
- **One actor, one scenario, one goal per map:** Never blend `Submitter` and `Approver` into a single ambiguous row—separate maps or switch cleanly to a multi-lane **Service Blueprint** (`User Actions → Frontstage UI → Backstage Ops → Support Systems/APIs`).
- **Know the method boundaries:**
  - *Journey Map*: One actor moving across stages to reach a goal, pairing **Actions**, **Questions/Mindset**, **Friction/Emotion Valleys**, and **Opportunities**.
  - *Service Blueprint*: Adds backstage ops and API triggers behind multi-role or async UI states.
  - *User Flow (Mermaid)*: Exact screen-to-screen branching, validation gates, and error recovery loops.
- **Narrative precision:** Describe behaviors and system state transitions concisely (`"Approver opens drawer → verifies PO limit → approves or writes mandatory change reason"`), not click-by-click trivia (`"User moves mouse to top-right..."`).

---

## 3. Writing Design Rationales & Decision Explanations

Strong case studies pair **Strategic Decisions** (framing, segment focus, IA,
flow sequence, v1/v2 cuts) with **Micro Decisions** (button verb choices,
badge placement, toast vs. banner, inline error recovery, unit clarification).

For each flagship decision (`3–4` selected from `20–30` mined decisions), write
tightly across the **Six-Part Decision Story Arc**:

1. **Title:** Names both the friction and the selected trade-off.
2. **Hook (1 sentence):** Why the obvious first instinct failed or created risk.
3. **Before (1–2 sentences):** What existed or failed first (honestly labeled
   *Reconstructed Exploration* if retrospective from code).
4. **The Decision & Rejected Alternatives (2–4 sentences):** Exact Strategic +
   Micro choice, 1–2 rejected alternatives, and the behavioral/technical reason
   each lost (cite Jakob's, Hick's, Fitts's, Miller's Law, Progressive Disclosure,
   or WCAG criteria accurately—never hand-wave).
5. **After (1–2 sentences):** What the user sees and does now.
6. **Result & Trade-Off (1–2 sentences):** Verified metric/code delta OR honest
   expected impact + trade-off accepted.

---

## 4. The 16 Banned AI-Tell & Copy Defect Patterns

Run **Check 1** (pattern sweep) on every UI string and case study draft:

| # | Pattern | Bad Example | Fixed Example |
|---|---|---|---|
| 1 | **Preamble** | `"Here's your confirmation: changes are saved."` / `"In this case study, I will explore..."` | `"Changes saved."` / State the product and problem directly. |
| 2 | **Inflated significance** | `"Congratulations! You unlocked a whole new way to manage work."` / `"Revolutionized onboarding"` | `"Project created."` / `"Cut onboarding from 6 fields to 2."` |
| 3 | **Promotional adjective** | `"Seamless, effortless, intuitive, robust, world-class, cutting-edge"` | State the concrete behavior (`"Auto-saves every edit"`, `"Takes ~2 min"`). |
| 4 | **Negative parallelism** | `"This isn't just a form — it's peace of mind."` | `"Saves automatically as you type."` |
| 5 | **Vague attribution** | `"Studies show users love clean dashboards."` | Cite real evidence (`"In 6 stakeholder reviews (EV-002)..."`) or cut. |
| 6 | **Filler phrase** | `"In order to save changes, please click below."` / `"It is worth noting that..."` | `"To save changes, select Save."` / Cut opener. |
| 7 | **Copula avoidance** | `"This toggle serves as a mechanism to enable dark mode."` | `"This toggle turns on dark mode."` |
| 8 | **Forced rule of three** | `"Fast, simple, and powerful invoicing."` | `"Send invoices and track approvals in one queue."` |
| 9 | **Em dash in UI copy** | `"Export ready — download before midnight."` (UI microcopy threshold: **1**; prose: avoid dramatic side-clause spam) | `"Export ready. Download before midnight."` |
| 10 | **Title Case in UI labels** | `"Save Changes"` (web button) | `"Save changes"` (sentence case default) |
| 11 | **Generic upbeat closer** | `"You're all set! Enjoy!"` / `"Happy designing!"` | `"You're all set. Next: invite your team."` |
| 12 | **Decorative emoji** | `"Upload complete! 🎉"` / `"Oops! 😅"` | `"Upload complete."` (Emoji only where established format requires) |
| 13 | **Apology with no fact** | `"Oops! Something went wrong. Please try again later."` | `"Couldn't save because the connection dropped. Reconnect and save again."` |
| 14 | **Unnamed consequence** | `"Are you sure?"` (destructive modal) | `"Delete 'Q3 Roadmap'? Removes <n> tasks. This cannot be undone."` |
| 15 | **Passive tool-list dump** | `"Process: Figma, Miro, Notion, Maze, Photoshop."` | Explain *why* each method ran and *what decision* it changed. |
| 16 | **Unexplained gallery / hype quote** | `"Final Screens"` with no captions + `"Users loved the modern UI"` | Caption screen, route, problem solved, and evidence status. |

---

## 5. Dual-Check Strip Mode & Zero-Guessing Slots

When auditing or editing existing strings (`Strip Mode`):

1. **Check 1 (Pattern Table → `Removed:`):** Flag every pattern from Section 4
   found in the original string.
2. **Check 2 (Element Rule → `Rule:`):** Verify the string satisfies its surface
   formula even when zero tells appear (`"Nothing here yet."` and `"Submit"` pass
   all 16 tells yet fail empty-state and button rules).
3. **Never ship empty praise or fake fixes:** If both checks pass, confirm the
   copy holds up and skip rewriting.
4. **Never guess missing facts (`<slot>` + `Needs:`):** If fixing `"Are you
   sure?"` or `"Something went wrong"` requires product facts absent from the
   input (deleted item count, reversibility, failure cause), insert named slots
   (`all <n> <items>`, `<Whether delete can be undone>`, `<cause>`) and list one
   question per slot on a `Needs:` line.
5. **Flag legal/compliance copy:** Do not alter the meaning of terms, consent, or
   pricing disclaimers without explicit human sign-off; clean surface formatting
   only when asked.
