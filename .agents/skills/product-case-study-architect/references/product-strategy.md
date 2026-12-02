# Product Strategy, Prioritization & Outcome Measurement

This module equips **Layer 02 (Design Intelligence)** with product-strategy, problem-framing, trade-off prioritization, and outcome-measurement frameworks grounded in industry methodology.

---

## 1. Product-Market Context & Strategic Framing

Per Nielsen Norman Group ([nngroup.com/articles/ux-strategy](https://www.nngroup.com/articles/ux-strategy/)), UX strategy sits at the intersection of **user value**, **business goals**, and **technical feasibility**. Specifically in modern digital and Product-Led Growth (PLG) products:

- **Utility** answers: *Does the product solve a job users urgently need accomplished?*
- **Usability** answers: *Can users accomplish that job smoothly without excessive cognitive load, errors, or drop-off?*
- Together, utility and usability directly drive **adoption, retention, and Product-Market Fit (PMF)**—especially where users evaluate the product self-serve before talking to sales.

### Translating Code & Product Context Into Strategy Questions
When inspecting a product or repository, systematically establish:
1. **Value Proposition**: What core transformation does the product enable compared to spreadsheets, manual work, or incumbent tools?
2. **Primary Business Model & Incentives**: Self-serve SaaS subscription, B2B enterprise seat/usage licensing, two-sided marketplace commission, consumer freemium/IAP, lead generation, or internal platform efficiency.
3. **Ecosystem Dependencies**: Are there conflicting incentives across roles? (e.g., in `PPN`, balancing commercial listing visibility against nonprofit discoverability and seeker trust; in `JOP`, balancing leadership top-down visibility against IC autonomy).

---

## 2. Structured Problem Definition

Never write a vague problem statement (`"Users needed a better dashboard"`). Build a four-part bridge connecting human pain to business stakes:

1. **User Problem**: Who is blocked, in what context, from completing what job, and what evidence proves the friction?
2. **Business Problem**: Why does that user friction hurt retention, activation, support cost, conversion, or engineering velocity?
3. **Opportunity Statement & Design Challenge**: What shift in workflow, IA, or system capability resolves both simultaneously?
4. **How Might We (HMW) Framing**: 1–3 focused HMW questions broad enough for multiple solution concepts yet narrow enough to rule out off-scope ideas.
   - *Too broad*: "How might we improve mobile vlogging?"
   - *Right scope* (`Stitch`): "How can we empower regular people to turn fragmented clips into cohesive stories without timeline editing complexity?"

### Constraints & Success Criteria
Document real boundaries before proposing designs:
- **Technical constraints** (legacy APIs, browser/mobile runtime limits, backward-compatibility for active users—e.g., `Adnet`'s 2,000+ live users)
- **Timeline / team constraints** (1-week hackathon vs. 6-month multi-role build)
- **Research access constraints** (direct users vs. stakeholder-only vs. code-audit-only)
- **Regulatory / compliance constraints** (WCAG 2.2 AA, GDPR/HIPAA privacy, NDA bounds)

---

## 3. Phased Prioritization & Product Logic Rules

Senior product design demonstrates **what you deliberately postponed or constrained** to ship a coherent v1.

### Feature & Relationship Prioritization Matrix
When a complex domain introduces N possible capabilities (inspired by `JOP Goal Alignment`):
Score each capability on:
1. **User Value / Pain Relief** (High / Medium / Low)
2. **System & Engineering Complexity** (Low / Medium / High)
3. **Learnability / Cognitive Risk** (Low / Medium / High)

Ship the **minimum coherent mental model** in Phase 1 (high user value + low cognitive friction), and defer power-user or multi-hop complexity to Phase 2 after validating baseline behavior.

### Explicit Product Rules & Edge-Case Governance
For SaaS workflows, state machines, and multi-role tools, explicitly answer the edge-case rules in the case study:
- **Ownership & Orphans**: Can an entity exist without a parent owner? What happens when an owner is deactivated?
- **Calculation & Source of Truth**: Which actions alter metrics/rollups vs. remaining purely informational links?
- **Cycle / Loop Prevention**: How does the system prevent invalid graphs or circular dependencies?
- **Permission Boundaries**: Which roles can create, approve, edit, view, or delete?
- **Destructive & Irreversible Actions**: What confirmation, undo, or audit trail protects users?

---

## 4. Measuring Product Outcomes: JTBD + Google HEART (GSM)

Combine **Jobs to Be Done (JTBD)** (customer motivation & progress) with **Google's HEART Framework** (Kerry Rodden, Hilary Hutchinson, Xin Fu — [Measuring the User Experience on a Large Scale](https://research.google/pubs/measuring-the-user-experience-on-a-large-scale/)) via **Goals → Signals → Metrics (GSM)**:

| HEART Dimension | When to Use | Example JTBD Goal | Behavioral / Attitudinal Signal | Measurable Metric |
|---|---|---|---|---|
| **H — Happiness** | Satisfaction, confidence, perceived trust | Feel confident sharing or completing a high-stakes action | Positive post-task rating; fewer support tickets about confusion | CSAT, SEQ (Single Ease Question), NPS, pulse micro-survey |
| **E — Engagement** | Depth & frequency of meaningful product use | Return routinely rather than one-off setup | Repeat active workflows per week without reminders | Weekly active creators, sessions per completed workflow |
| **A — Adoption** | Onboarding & uptake of a new feature/system | Connect real data and reach first value rapidly | Completing first core setup within initial session/24h | % new accounts completing core setup; DS component adoption rate |
| **R — Retention** | Ongoing multi-week/month reliance | Keep using the product as part of recurring routine | Returning across subsequent work cycles | Day-30 cohort retention; repeat workflow completion rate |
| **T — Task Success** | Efficiency, effectiveness, error prevention | Complete multi-step work on first try without backtracking | Zero back-button retries, zero validation errors | Task completion rate (%), time-on-task (s), error rate (%) |

### Multi-Audience Impact Framing
Following `Adnet Design System`, segment impact where multiple groups benefit (especially for internal tools, B2B SaaS, and design systems):
- **For End Users**: Task success, time saved, reduced errors, accessibility compliance.
- **For Product**: Reduced UI drift, faster feature iteration cycles.
- **For Engineering**: Fewer clarification handoffs, reduced duplicate components.
- **For Design**: Reusable tokens/components, hours saved per screen.

### Strict Validation & Outcome Truthfulness Rule
1. **Verified Observed Metrics**: Only state exact numbers directly backed by user-supplied analytics, telemetry, usability test logs, or documented production records. Cite the source, sample size, and measurement window (e.g., *"3 months post-launch"* or *"n = 5 usability participants"*).
2. **Codebase-Observable Proxies**: You *may* cite objective repository metrics you directly measured (e.g., *"reduced duplicated button variants from 5 CSS implementations to 1 tokenized Button component"*, *"added missing error-recovery states across 4 forms"*, *"improved computed text contrast from 2.8:1 to 4.7:1"*).
3. **Unvalidated Expected Impact (Hypotheses)**: Whenever live metrics or user test numbers do not exist, **explicitly label the section `Expected Impact (Unvalidated Hypotheses) & Measurement Plan`** using the GSM table above so hiring managers see *how* you would measure success without pretending it already happened.

---

## 5. Authoritative References

- Google Research — HEART Framework (Rodden, Hutchinson, Fu): https://research.google/pubs/measuring-the-user-experience-on-a-large-scale/
- Nielsen Norman Group — UX Strategy & Product-Market Context: https://www.nngroup.com/articles/ux-strategy/
- NN/g — UX Metrics vs. Product Metrics: https://www.nngroup.com/articles/metrics-vs-ux/
- Jobs to Be Done Theory (Christensen / Ulwick outcome-driven framing)
