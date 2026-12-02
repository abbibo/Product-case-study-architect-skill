---
name: ux-writing
description: >-
  Unified UX writing, content design, and product case study editing skill.
  Write, audit, and edit user-facing interface copy (buttons, CTAs, IA labels,
  forms, empty/loading/error/success states, confirmations, onboarding, auth,
  notifications, AI UI copy) and senior Product Design case study narratives
  (problem framing, research insights, personas, journeys, decision rationales).
  Automatically invoked by product-case-study-architect during discovery,
  analysis, decision mining, and case study authoring, or standalone whenever
  writing, reviewing, or stripping AI-generated tells from UX and product text.
---

# UX Writing & Content Design

Write clear, scannable, human-centered product copy and senior Product Design
case studies. Every rule traces to empirical research (NN/g, Baymard, W3C) or
production style systems—never generic marketing advice or guesswork.

## Modes of Operation

Choose the mode that matches the task:

1. **Product Microcopy Mode (`Write`)** — Draft UI copy from a component, screen,
   or flow description (buttons, forms, nav labels, states, onboarding, auth, AI
   patterns).
2. **Copy Audit & Strip Mode (`Audit / Strip`)** — Inspect existing product
   strings or case study prose, strip AI-generated tells, enforce element rules,
   and return Before/After rewrites with concrete rule citations.
3. **Case Study Storytelling Mode (`Narrative`)** — Automatically active inside
   `product-case-study-architect` across Layers 01–03 to sharpen research
   insights, relevance-tested personas, single-actor journeys, IA labels,
   decision rationales, and portfolio prose.

## Core Operating Rules (Non-Negotiable)

1. **Inventory before writing.** In any codebase or design file, inspect
   existing strings (`locales/`, i18n calls, components) first to build a
   consistent noun/verb glossary. Never introduce synonyms for an established
   action (`Delete` vs. `Remove`).
2. **Respect an explicit brand voice.** Documented product voice guidelines
   override default voice choices, except on failure/safety paths where
   clarity, blame-free phrasing, and recovery always hold.
3. **Front-load for scanners.** Eyetracking shows 79% of users scan and fixate
   on the first two words (~11 characters). Put the primary action, object, or
   thesis first in every heading, button, link, and insight.
4. **Apply the Four Quality Standards.** Every piece of text must be
   **Purposeful** (serves user + product goal), **Concise** (fewest words
   without losing meaning), **Conversational** (natural spoken order), and
   **Clear** (zero ambiguity about state or next step).
5. **Write like a senior Product Designer, not a marketer.** Use concrete nouns
   and active verbs (`"Cut checkout from 4 steps to 2"`), not hype
   (`"seamless, intuitive paradigm"`). Never trade user trust for charm.
6. **Zero fabrication in UI copy and case studies.** Never invent user quotes,
   research counts, metrics, deletion counts, or failure causes. In UI copy,
   mark missing product facts with a named `<slot>` and list a `Needs:`
   question; in case studies, label unvalidated segments as hypotheses.
7. **Pass the Pre-Ship Writing Gate.** Every shipped UI string and case study
   section must pass the checks in
   [templates/case-study-writing-checklist.md](templates/case-study-writing-checklist.md).

## Progressive Disclosure Map

Load only the reference or template needed for the active task:

| Need / Task | File to Read |
|---|---|
| Core principles, 4-pass edit loop, cognitive load, voice vs. tone, copy testing | [references/ux-writing-principles.md](references/ux-writing-principles.md) |
| Surface formulas: IA nav, buttons, forms, states, dialogs, onboarding, auth, AI copy | [references/interface-microcopy-patterns.md](references/interface-microcopy-patterns.md) |
| Accessibility (WCAG 2.2), screen readers, plain language, layout/orphans, i18n | [references/accessibility-and-localization.md](references/accessibility-and-localization.md) |
| Case study prose, insights, personas, journeys, decision rationales & 16 AI tells | [references/case-study-storytelling-and-editing.md](references/case-study-storytelling-and-editing.md) |
| Terminology glossary & Strip-Mode UI string audit template | [templates/ux-copy-audit-and-rewrite.md](templates/ux-copy-audit-and-rewrite.md) |
| Brand Voice Chart, tone-by-moment & terminology matrix template | [templates/voice-and-terminology-guide.md](templates/voice-and-terminology-guide.md) |
| Fillable templates for empty, error, confirmation, onboarding, auth & AI copy | [templates/ui-states-and-flows-copy.md](templates/ui-states-and-flows-copy.md) |
| Pre-ship checklists, 12-question gate & 100-pt writing evaluation rubric | [templates/case-study-writing-checklist.md](templates/case-study-writing-checklist.md) |
| Before/After UI microcopy rewrites with scores and rule citations | [examples/ui-microcopy-transformations.md](examples/ui-microcopy-transformations.md) |
| Before/After Product Design case study prose rewrites | [examples/case-study-prose-transformations.md](examples/case-study-prose-transformations.md) |
| Licenses and upstream repository credits | [ATTRIBUTION.md](ATTRIBUTION.md) |

## Quick Execution Workflow

### A. Writing or Auditing Product UI Copy

1. **Inventory & Name the Surface:** Check existing codebase vocabulary, then
   classify the element (`button`, `link`, `nav label`, `form field`, `error`,
   `empty state`, `loading`, `toast`, `confirmation`, `onboarding`, `auth`,
   `setting`, `AI disclosure/governor`). Load
   [references/interface-microcopy-patterns.md](references/interface-microcopy-patterns.md).
2. **Test Inferred Element Types:** If the user did not name the element type
   (e.g., `"Save changes"` could be a button or a redundant tooltip), evaluate the
   two most plausible types. If rules conflict, ask `Type:` instead of guessing.
3. **Map Moment & Voice:** Tone shifts down (calmer, plainer, zero humor) as
   user stress rises (`error`, `payment`, `deletion`). Use the default calm
   register unless a project voice guide applies.
4. **Draft or Strip Using Two Checks:**
   - **Check 1 (Banned Patterns):** Sweep against the 16 AI tells and anti-patterns
     in [references/case-study-storytelling-and-editing.md](references/case-study-storytelling-and-editing.md)
     (report under `Removed:`).
   - **Check 2 (Element Rule):** Verify the line fulfills its surface job (e.g.,
     buttons echo `verb + object`; errors state `what happened + how to fix`;
     empty states name `what belongs + primary action`; report under `Rule:`).
5. **Slot Missing Facts (Never Guess):** If a destructive dialog or error lacks
   confirmed counts, reversibility, or failure cause, emit `<slot>` placeholders
   and ask on a `Needs:` line. Flag legal/compliance copy for human sign-off.
6. **Verify Layout & Accessibility:** Confirm sentence case, zero em dashes in
   UI strings, persistent labels, descriptive link destinations, live-region fit,
   and 2–3x i18n expansion tolerance using
   [references/accessibility-and-localization.md](references/accessibility-and-localization.md).

### B. Writing & Editing Inside `product-case-study-architect`

When invoked during case study generation or review:

1. **Layer 01–02 Discovery & Copy Audit:** Populate the terminology glossary and
   flag real microcopy/IA/state defects (`HIGH / MEDIUM / LOW`) from inspected
   source files using [templates/ux-copy-audit-and-rewrite.md](templates/ux-copy-audit-and-rewrite.md).
   Report unseen CMS/server strings honestly as `Not verified`.
2. **Research Synthesis & User Modeling:** Format insights as
   `Observation -> Evidence -> User Implication -> Design Opportunity`. Filter
   persona details through the **Relevance Test** (*"Would this change a design
   decision?"*) and label unvalidated segments as hypothesis proto-personas.
   Keep each journey map to one actor with real or hypothesized friction states.
3. **Decision Rationales & IA Clarity:** Pair Strategic direction with concrete
   Micro UI copy decisions. State *why* chosen wording fits the user's mental
   model and *why* alternatives failed.
4. **Layer 03 Narrative & Strip Pass:** Write thesis-driven `H2` headings,
   2–4 line paragraphs (35–65 words), explicit `"I"` vs. `"we"` ownership, and
   honest constraint framing. Strip AI tells, repetition, tool-list dumps, and
   context-free screenshot galleries using
   [references/case-study-storytelling-and-editing.md](references/case-study-storytelling-and-editing.md).
5. **Final Writing Gate:** Score the finished case study and Output B/C copy
   against [templates/case-study-writing-checklist.md](templates/case-study-writing-checklist.md)
   before running `scripts/validate-case-study.py`.
