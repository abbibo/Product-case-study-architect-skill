# UX Writing & Case Study Storytelling Bridge (Layer 03)

This module connects `product-case-study-architect` to the dedicated
[`ux-writing`](../skills/ux-writing/SKILL.md) skill so universal UX writing,
microcopy surface rules, terminology auditing, accessibility copy, and AI-tell
editing live in one canonical place without duplication.

> **Mandatory Load:** Before drafting or editing any case study section,
> research insight, persona, journey narrative, UI copy audit, or web copy
> (`Output A`, `Output B`, `Output C`), read:
> - [../skills/ux-writing/SKILL.md](../skills/ux-writing/SKILL.md)
> - [../skills/ux-writing/references/case-study-storytelling-and-editing.md](../skills/ux-writing/references/case-study-storytelling-and-editing.md)
> - [../skills/ux-writing/templates/case-study-writing-checklist.md](../skills/ux-writing/templates/case-study-writing-checklist.md)

---

## 1. Architect-Specific Narrative Contracts

Apply these structural formats alongside the prose and microcopy rules in
`skills/ux-writing/`:

### Six-Part Decision Story Arc (Flagship `3–4` Stories in Case Study)
Mined from your `20–30` Strategic-to-Micro decision inventory (`7–10`
shortlisted), structure each showcase decision around concrete conflict and
judgment:

```markdown
### [Clear Title Framing Friction & Resolution] (`Strategic` + `Micro`)

1. **Hook**: [One-line tension—what wasn't working or why the obvious fix failed]
2. **Before the Decision**: [Failed attempts tried first and why each broke]
3. **The Decision & Rejected Options**: [Exact Strategic + Micro choice made, rejected alternatives, and why each lost]
4. **After the Decision**: [How the experience, flow, or microcopy changed]
5. **Result**: [Observed metric/code delta OR honest expected cognitive-load/discoverability impact]
```

*(Parts `1–5` plus the `Title` form the complete 6-Part Story Arc:
`Title → Hook → Before → Decision → After → Result`.)*

### Analytical Decision Log Format (`templates/design-decisions.md`)
For audit logs (`project-output/03-decisions/design-decisions.md`), document:

```markdown
### Decision: [Short Action Title] ([Strategic / Micro] · [Iterative? Yes/No])

- **Problem to Solve**: [Specific user friction, IA flaw, or microcopy defect]
- **Options Considered**:
  1. *[Option A]* — [How it worked]
  2. *[Option B]* — [How it worked]
  3. *[Option C — Selected]* — [How it worked]
- **Why [Option C] Won**: [Evidence, user mental model, WCAG/UX law, or scalability fit]
- **Why Others Were Rejected**: [Explicit trade-offs—rigidity, blind-approval risk, breaking active users]
- **User & Technical Impact**: [Workflow gain + engineering/business trade-off accepted]
```

> **Truthfulness Guard:** When reviewing an existing repository without
> documented historical explorations, place alternatives under
> **Reconstructed Design Exploration (Retrospective Analysis)**—never claim the
> original team considered options unverified by commits, PRs, ADRs, or intake
> notes.

---

## 2. How `ux-writing` Enhances Each Layer

| Layer / Step | What `skills/ux-writing/` Governs | Key Artifact / Reference |
|---|---|---|
| **Layer 01–02 Discovery & Analysis** | Terminology inventory (noun/verb glossary), Strip-Mode audit of existing CTAs/errors/empty/loading/auth states, IA label clarity | [ux-copy-audit-and-rewrite.md](../skills/ux-writing/templates/ux-copy-audit-and-rewrite.md) |
| **Layer 02 Personas & Insights** | Relevance-Tested proto-personas, single-actor journey narrative clarity, 4-part insight synthesis (`Observation -> Evidence -> Implication -> Opportunity`) | [case-study-storytelling-and-editing.md](../skills/ux-writing/references/case-study-storytelling-and-editing.md) |
| **Layer 02 Micro Decisions** | Evaluating or rewriting product UI microcopy (`+` → `Add invoice`, cause-specific validation, Undo toasts vs. destructive modals, AI trust copy) | [interface-microcopy-patterns.md](../skills/ux-writing/references/interface-microcopy-patterns.md) |
| **Layer 03 Output A / B / C** | Senior Product Designer voice, thesis headings, 2–4 line paragraphs, explicit `"I"` vs. `"we"` ownership, active messy-constraint & CEO-mindset framing, WCAG/i18n copy hygiene, 16-pattern AI-tell sweep | [case-study-writing-checklist.md](../skills/ux-writing/templates/case-study-writing-checklist.md) |
