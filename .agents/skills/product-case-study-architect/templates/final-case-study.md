# `<Project Name>`: `<Compelling Positioning Headline>`

> **Visual Direction**: `<Selected Archetype>` · **Status**: `<Shipped / Beta / MVP / Concept>` · **Evidence Register**: `evidence-register.json`
> **Writing Standard**: Apply [skills/ux-writing/SKILL.md](../skills/ux-writing/SKILL.md) and pass the [12-Question Pre-Ship Gate](../skills/ux-writing/templates/case-study-writing-checklist.md) before validating.

---

## 01. Introduction

`<One crisp paragraph introducing what the product is, who it serves, and why the work mattered.>`

![<Hero visual description — distinguish actual screenshot vs presentation mockup>](<relative-asset-path>)
*Caption: `<Screen/artifact represented and source>`*

---

## 02. Project Overview

| Attribute | Details |
|---|---|
| **My Role** | `<Specific role title>` |
| **What I Owned** | `<Explicit "I" responsibilities>` |
| **Team Collaboration** | `<Explicit "we" team composition & partners>` |
| **Timeline** | `<Duration or dates>` |
| **Platform & Stack** | `<Platforms / key technologies>` |
| **Scope & Deliverables** | `<Concrete outputs produced>` |
| **Evidence / Proof** | `<Repository, live URL, Figma, or NDA sanitization note>` |

---

## 03. The Problem: `<Thesis Summary>`

`<Explain what was happening, who experienced friction, and what evidence surfaced the problem.>`

- **User Problem**: `<Concrete user blockage>`
- **Business Impact**: `<Why solving it mattered to product adoption, retention, or velocity>`
- **Constraints**: `<Technical, compatibility, timeline, or access limits>`

> **Design Challenge (HMW)**: How might we `<focused design question>`?

---

## 04. Research & Discovery: `<Thesis Summary>`

> **Research Transparency Note**: `<State exactly what primary research, code audit, heuristic review, or client synthesis was used—and frame any skipped research honestly as an intentional constraint trade-off (e.g., deadline-driven reliance on heuristics/principles) rather than an oversight.>`

`<Summarize discovery methods executed, real-world ambiguity navigated, and why each method or compromise was chosen.>`

---

## 05. Key Insights

1. **`<Insight 1 Headline>`** — **Observation**: `<What happened>` · **Evidence**: `<Source / EV-XXX>` · **Opportunity**: `<What changed in the design>`
2. **`<Insight 2 Headline>`** — **Observation**: `<What happened>` · **Evidence**: `<Source / EV-XXX>` · **Opportunity**: `<What changed in the design>`
3. **`<Insight 3 Headline>`** — **Observation**: `<What happened>` · **Evidence**: `<Source / EV-XXX>` · **Opportunity**: `<What changed in the design>`

---

## 06. User Journey & Architecture

`<Show how users move through the experience, highlighting entry points, decision nodes, and friction hotspots.>`

```mermaid
flowchart LR
  A["Entry"] --> B["Core Action"]
  B --> C{"Decision / Validation"}
  C -- "Pass" --> D["Outcome"]
  C -- "Error" --> E["Recovery Guidance"]
```

---

## 07. Ideation, Trade-Offs & Exploration

> **Exploration Note**: `<Mark as documented historical iterations OR explicitly label as Reconstructed Design Exploration if derived retrospectively from code. Select 3–4 flagship decisions from your 20–30 inventory, pairing Strategic direction with Micro UI craft.>`

### Decision Story 1: `<Clear Title Framing Friction & Resolution>` (`Strategic` + `Micro`)
- **Hook**: `<One-line tension—what wasn't working or why the obvious path broke>`
- **Before the Decision**: `<Failed attempts tried first and why each failed>`
- **The Decision & Rejected Options**: `<Selected Strategic/Micro choice> vs. <Rejected Option A / Option B> — <Why alternatives lost>`
- **After the Decision**: `<How the flow or UI changed>`
- **Result & Trade-off**: `<Verified impact or expected cognitive-load/time gain + trade-off accepted>`

### Ambiguity, Compromises & AI Execution *(Include Applicable Parts)*
- **Constraint & Compromise Handled**: `<How missing docs, tight deadlines, or stakeholder ambiguity was resolved using design principles rather than ideal process>`
- **AI Product & Execution ("CEO Mindset")**: `<If applicable: how generative/predictive AI was designed into the product flow AND/OR how AI tools (e.g., Figma MCP, AI coding assistants) were directed from vision to working execution>`

---

## 08. Design Solution: `<Thesis Summary>`

### Feature / Flow A: `<Title>`
- **Problem Addressed**: `<Link directly to insight>`
- **Design Choice & Interaction**: `<Explain what the user sees, does, and how the UI responds>`

![<Screen/flow caption>](<relative-asset-path>)
*Caption: `<Actual product screen or presentation mockup + source path>`*

---

## 09. UI Design & Visual System

- **Typography**: `<Type scale, readability, hierarchy rationale>`
- **Color & Contrast**: `<Tokens, semantic accents, WCAG 2.2 AA contrast verification>`
- **Components & Responsive Rules**: `<Reusable primitives, mobile/tablet/desktop behavior>`

---

## 10. Key Interactions & Edge-Case States

- **Loading, Empty & Error States**: `<How edge states guide recovery rather than dead-ending users>`
- **Business Rules & Safeguards**: `<Ownership, cycle checks, permissions, accessibility keyboard support>`

---

## 11. Validation & Iteration Status

`<Document actual usability tests/feedback and resulting before/after iterations. If testing did not occur, rename/state transparently: "Validation Not Yet Executed" and provide a concrete 5-user test protocol.>`

---

## 12. Impact & Outcomes

> **Outcome Verification Note**: `<Explicitly distinguish Verified Observed Metrics from Unvalidated Hypotheses.>`

| Audience / Dimension | Metric or Outcome | Status (`verified` / `user_reported` / `unverified_hypothesis`) | Detail & Evidence ID |
|---|---|---|---|
| `<Users / Product / Eng / Design>` | `<Metric>` | `<Status>` | `<Detail + EV-XXX>` |

---

## 13. Learnings & Reflection

1. **`<What worked / systemic lesson>`**: `<Reflection>`
2. **`<What didn't work or limitation encountered>`**: `<Reflection>`
3. **`<What I would improve next>`**: `<Concrete next iteration>`

---

## 14. Closing

`<Concise closing takeaway + links to live product, repository, or next project.>`
