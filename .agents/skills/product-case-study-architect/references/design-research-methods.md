# Design Research Methods & Synthesis Standards

This module provides established UX research methodologies for **Layer 02 (Design Intelligence)**, distinguishing industry-standard practice from project-specific recommendations and enforcing strict anti-fabrication safeguards.

---

## 1. Foundational Research Frameworks

### NN/g 3-Dimensional Research Landscape
Per the Nielsen Norman Group ([nngroup.com/articles/which-ux-research-methods](https://www.nngroup.com/articles/which-ux-research-methods/)), classify every research method along three axes before citing it:
1. **Attitudinal vs. Behavioral**: What users *say* (interviews, surveys) vs. what users *actually do* (usability tests, analytics, session logs, code telemetry).
2. **Qualitative vs. Quantitative**: *Why* friction occurs and how to fix it (observations, think-aloud tests) vs. *how many / how much* (completion rate, time-on-task, funnel drop-off).
3. **Context of Use**: Natural product use, scripted lab/remote tests, or non-user evaluation (heuristic/code inspection).

### Design Thinking & The Double Diamond
- **NN/g Design Thinking 101** ([nngroup.com/articles/design-thinking](https://www.nngroup.com/articles/design-thinking/)): Six iterative stages grouped into *Understand* (Empathize, Define), *Explore* (Ideate, Prototype), and *Materialize* (Test, Implement).
- **British Design Council Double Diamond** ([designcouncil.org.uk](https://www.designcouncil.org.uk/our-resources/the-double-diamond/)): Alternating cycles of **divergent** exploration and **convergent** focus across Problem Space (*Discover → Define*) and Solution Space (*Develop → Deliver*).

---

## 2. Core Discovery & Evaluation Methods

### Jobs to Be Done (JTBD)
- **Methodology**: Focuses on the progress a user seeks in a specific circumstance rather than demographic traits alone:
  `When [situation/context], I want to [motivation/progress], so I can [expected functional, emotional, or social outcome].`
- **Case Study Use**: Especially strong when existing code implements a workflow without documented user interviews—JTBD anchors product capabilities to concrete user circumstances without inventing fake demographics.

### User Segments, Personas vs. Hypothesis-Based Proto-Personas
- **Research-Backed Personas**: Built strictly from observed interview transcripts, behavioral logs, or documented role architectures (e.g., RBAC roles observed in code/DB models).
- **Proto-Personas (Hypothesis Segments)**: When no primary user research exists, synthesize **Hypothesis-Based Proto-Personas** anchored to codebase user roles (`admin`, `member`, `guest`), domain workflows, and accessibility/environmental contexts.
- **Mandatory Guardrail**: Never invent names with fabricated ages, salaries, quotes, or survey stats (`"73% of millennials..."`) unless directly supplied by user-provided verified research. Label unvalidated segments explicitly as `Status: Hypothesis (Pending User Validation)`.

### User Journey Mapping vs. Service Blueprints
Per NN/g ([nngroup.com/articles/journey-mapping-101](https://www.nngroup.com/articles/journey-mapping-101/) & [service-blueprints-definition](https://www.nngroup.com/articles/service-blueprints-definition/)):
- **User Journey Map**: Visualizes an actor moving through chronological stages to achieve a goal—capturing *Stages, User Actions, Touchpoints, Thoughts/Friction, Emotional Curve (where supported), and Design Opportunities*.
- **Service Blueprint**: Extends a journey map vertically to expose operational architecture:
  1. *Customer / User Actions*
  2. *Frontstage Interactions* (UI screens, notifications, visible responses)
  3. *Backstage Actions* (admin approvals, background jobs, human operators)
  4. *Support Processes & Systems* (APIs, databases, webhooks, third-party gateways)
- **When to Prefer Service Blueprints**: Multi-role B2B/B2C platforms, marketplaces, and codebases with asynchronous workflows, webhooks, or admin moderation (e.g., `PPN`).

### Information Architecture (IA) & Navigation Evaluation
- **Generative IA**: *Open/closed card sorting* reveals how users mentally group domain concepts and labels.
- **Evaluative IA**: *Tree testing* measures findability across a proposed navigation hierarchy without visual design bias.
- **Codebase-Derived IA**: Extract exact route trees, nav menus, breadcrumb hierarchies, and role-gated navigation from the repository, then evaluate depth, label clarity, and orphan states.

### Heuristic Evaluation (Jakob Nielsen's 10 Usability Heuristics)
Per NN/g ([nngroup.com/articles/ten-usability-heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)), audit live products or codebases systematically against all 10 heuristics:
1. *Visibility of system status* (loading states, progress feedback, save confirmations)
2. *Match between system and the real world* (domain language vs. internal DB/API jargon)
3. *User control and freedom* (undo, cancel, clear back/exit paths)
4. *Consistency and standards* (shared components, platform conventions—Jakob's Law)
5. *Error prevention* (confirmations for destructive actions, inline constraints before submit)
6. *Recognition rather than recall* (visible options, recent history, clear contextual labels)
7. *Flexibility and efficiency of use* (shortcuts, defaults, bulk actions for repeat users)
8. *Aesthetic and minimalist design* (signal-to-noise ratio, progressive disclosure)
9. *Help users recognize, diagnose, and recover from errors* (plain-language error states + recovery CTA, never raw error codes)
10. *Help and documentation* (contextual empty-state guidance, tooltips, concise onboarding)

> *Note*: NN/g emphasizes heuristic evaluation is an expert inspection method that **complements**—and never substitutes for—usability testing with real users.

### Competitive Analysis & Competitive Usability Evaluation
Per NN/g ([nngroup.com/articles/competitive-usability-evaluations](https://www.nngroup.com/articles/competitive-usability-evaluations/)):
- Go beyond a binary `"Has feature X?"` matrix. Compare:
  - Positioning & target segment
  - Information architecture & onboarding friction
  - Core user journey step counts and cognitive load
  - Interaction & UI pattern choices
  - Accessibility & performance observations
  - Structural weaknesses and strategic whitespace
- **Rule**: Cite source URLs and date inspected; never claim a competitor lacks a feature without verifying live documentation or public product pages.

### Empirical Domain Benchmarks (e.g., Baymard Institute)
For e-commerce, checkout, search, filtering, and form-heavy flows, cross-reference empirical benchmarks such as **Baymard Institute** guidelines ([baymard.com/research](https://baymard.com/research)):
- Faceted search & filter scannability
- Inline field validation timing and error-message clarity
- Guest checkout vs. forced account creation
- Transparent cost/fee previews prior to payment steps

### Usability Testing (Formative & Summative)
Per NN/g ([nngroup.com/articles/why-you-only-need-to-test-with-5-users](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/)):
- **Formative Testing** (iterative qualitative): Testing 5 representative users per cycle uncovers ~85% of major usability bottlenecks in qualitative iterative rounds.
- **Summative Testing** (benchmarking): Larger quantitative samples comparing task completion rate, time-on-task, error rate, and SUS/SEQ scores.
- **Strict Honesty Rule**: If no real usability tests were run, **explicitly mark usability testing as "Not Conducted — Proposed Test Protocol Provided"** and supply a concrete 3–5 task test plan (tasks, target participants, success criteria) as a next step.

---

## 3. Handling Research Gaps Gracefully

When inspecting a repository with zero user-research artifacts:

1. **Disclose the Research Constraint Up Front** (following the `PPN` model: *"No direct user interviews or usability tests were conducted; analysis relies on codebase inspection, heuristic evaluation, and competitive benchmarking."*).
2. **Audit What *Is* Verifiable**: Source code yields concrete behavioral evidence—error states, missing empty states, multi-step form friction, inconsistent UI patterns, broken focus rings, and technical debt.
3. **Separate Findings Clearly**:
   - *Observed Code/UI Evidence* (file paths, routes, rendered states)
   - *Heuristic / Accessibility Findings* (expert inspection against Nielsen & WCAG 2.2)
   - *Design Hypotheses* (proposed user needs, proto-personas, and validation plan)

---

## 4. Authoritative Reference Links

- Nielsen Norman Group UX Research Methods: https://www.nngroup.com/articles/which-ux-research-methods/
- NN/g 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/
- NN/g Journey Mapping 101: https://www.nngroup.com/articles/journey-mapping-101/
- NN/g Service Blueprints: https://www.nngroup.com/articles/service-blueprints-definition/
- NN/g Competitive Usability Evaluations: https://www.nngroup.com/articles/competitive-usability-evaluations/
- Design Council Double Diamond: https://www.designcouncil.org.uk/our-resources/the-double-diamond/
- Baymard Institute E-Commerce Research: https://baymard.com/research
- Lyssna UX Research & Testing Guides: https://www.lyssna.com/blog/ux-designer-portfolio/
