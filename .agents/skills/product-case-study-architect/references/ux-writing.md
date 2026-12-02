# UX Writing & Senior Case Study Storytelling

This module defines writing craft for **Layer 03 (Storytelling Intelligence)**—ensuring every generated case study reads like a crisp, thoughtful senior product designer rather than generic AI prose or an unexplained list of tools.

---

## 1. Designing for the 2-Minute Portfolio Scan

Research by Nielsen Norman Group (Rachel Krause, 204 UX hiring professionals; Maria Rosala & Krause, 200+ hiring managers — cited in [ux.center](https://ux.center/en/guides/ux-portfolio/)) and [Lyssna](https://www.lyssna.com/blog/ux-designer-portfolio/) confirms hiring managers rarely read case studies word-for-word on first pass. They **scan** for judgment, role clarity, and proof.

### Three Structural Rules for Scannability

1. **Thesis Headings Over Generic Labels**:
   - *Weak*: `## Research` → `## Ideation` → `## Solution`
   - *Senior*: `## Research: Artists Avoid Prompt-Only AI and Draft via "Punch-In" Loops` (or an eyebrow `RESEARCH` paired with a headline thesis, as seen in `Untitled × Lyrics`, `Stitch`, and `JenBeauty`).
2. **Concise Paragraphs + High-Contrast Callouts**:
   - Keep body paragraphs to **2–4 lines** (roughly 35–65 words).
   - Pull problem statements, research constraints, key insights, and trade-offs into structured callout cards, tables, or numbered principles.
3. **Lead With the "So What?"**:
   - As Margaret Fu (Kickstarter) notes in Lyssna's guide, never drop an artifact (persona, affinity map, sitemap, wireframe) without stating **what you learned from it and what changed in the product because of it**.

---

## 2. Explicit "I" vs. "We" Ownership

Per Lexie Kane (NN/g, cited in [ux.center](https://ux.center/en/guides/ux-portfolio/)) and [Google UX Design Portfolio Tips](https://services.google.com/fh/files/misc/ux_design_portfolio_tips_19.pdf):

- Use **"I"** for work you personally executed or led (*"I audited 18 existing screens and mapped 5 inconsistent button implementations"*).
- Use **"we"** only for shared team execution, and clarify team composition in the overview (*"Alongside 1 PM and 2 engineers, I owned the interaction model while the PM led stakeholder interviews"*).
- Credit teammates or collaborators by role (or name if supplied) rather than claiming sole authorship over multi-person engineering or product work.
- **Anti-Pattern Warning**: Avoid passive-voice or tool-list summaries (`"Designed wireframes, user flows, prototypes in Figma"`). Explain *why* you chose each step and *what decision* came out of it.

---

## 3. The Design Decision Rationale Formula

Hiring managers and design directors evaluate **decision quality**. Every major product or UI decision must follow this six-part structure (derived from `Stitch`, `Adnet DS`, `JOP`, `PPN`, and `ux.center`):

```markdown
### Decision: [Short Action Title]

- **Problem to Solve**: [Specific user friction or architectural bottleneck]
- **Options Considered**:
  1. *[Option A]* — [How it worked]
  2. *[Option B]* — [How it worked]
  3. *[Option C — Selected]* — [How it worked]
- **Why [Option C] Won**: [Evidence, user mental model, accessibility, or system scalability reason]
- **Why Others Were Rejected**: [Explicit trade-offs—e.g., rigidity, circular dependency risk, breaking 2,000+ active users]
- **User & Technical Impact**: [Benefit to user workflow + engineering/business trade-off accepted]
```

> **Truthfulness Guard**: If reviewing an existing codebase where the original rejected alternatives were not documented, write the alternatives honestly under a subsection labeled **Reconstructed Design Exploration (Retrospective Analysis)**—never claim the original team evaluated those options unless verified in commit history, PRs, ADRs, or user input.

---

## 4. Product Microcopy & UI State Writing

When analyzing or proposing UI improvements inside a case study, evaluate the product's own UX writing across four critical surfaces:

1. **Action Labels**: Specific verb + object (`"Save alignment link"` vs. `"Submit"` or `"OK"`).
2. **Empty States**: Explain *why* the view is empty and offer a clear primary action—never leave a blank table or generic `"No data"`.
3. **Error Messages**: Plain language stating *what happened*, *why* (without exposing stack traces), and *how to recover* (Nielsen Heuristic #9).
4. **Progressive Disclosure Hints**: Clear helper copy explaining unfamiliar domain constraints (e.g., why a Key Result needs an owner or why permission levels restrict editing).

---

## 5. Voice & Tone Guardrails

- **Direct, Analytical, Grounded**: Prefer concrete nouns and verbs (`"cut 3 form steps into 1 grouped flow"`) over buzzwords (`"revolutionized a seamless, frictionless, intuitive paradigm"`).
- **Ban Empty Filler**: Strip phrases like *"In today's fast-paced digital world"*, *"As a passionate designer"*, and *"Users loved the clean modern UI"* (unless quoting a verified participant).
- **Standalone Clarity** (Google UX Portfolio Tips): Ensure a stranger reading cold—without you presenting live—understands the domain jargon, user constraints, why every screen looks the way it does, and what proof supports every claim.
