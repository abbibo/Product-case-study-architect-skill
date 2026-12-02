# `<Project Name>`: `<Compelling Positioning Headline>`

> **Visual Direction**: `<Selected Archetype>` · **Status**: `<Shipped / Beta / MVP / Concept>` · **Evidence Register**: `evidence-register.json`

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

> **Research Transparency Note**: `<State exactly what primary research, code audit, heuristic review, or client synthesis was used—and clearly note any missing user access or testing gaps.>`

`<Summarize discovery methods executed and why each was chosen.>`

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

> **Exploration Note**: `<Mark as documented historical iterations OR explicitly label as Reconstructed Design Exploration if derived retrospectively from code.>`

### Decision 1: `<Title>`
- **Problem**: `<Friction addressed>`
- **Options Considered**: `<Option A>` vs. `<Option B>` vs. **`<Selected Option>`**
- **Why Selected**: `<Rationale tied to user mental model, accessibility, or system constraints>`
- **Why Rejected**: `<Explicit flaws of alternatives>`
- **Resulting Benefit & Trade-off**: `<User gain + technical/business trade-off>`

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
