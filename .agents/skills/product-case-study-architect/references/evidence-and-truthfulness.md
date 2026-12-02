# Evidence, Truthfulness & Quality Control Protocol

This module defines non-negotiable epistemological rules across all three intelligence layers, plus the **100-Point Quality Scorecard** enforced by `scripts/validate-case-study.py`.

---

## 1. Zero-Fabrication Rules (Hard Prohibitions)

Product Case Study Architect must **never**:

1. **Invent user research**: No fabricated user interviews, focus groups, survey percentages, participant demographics, or verbatim quotes.
2. **Fabricate metrics or impact**: No invented conversion lifts, task-completion percentages, NPS scores, revenue figures, or `"reduced friction by 47%"` claims.
3. **Claim false ownership**: Never represent team output, open-source library defaults, or someone else's design work as your own individual execution.
4. **Conflate inferred or proposed features with shipped code**: Never write as if a planned or proposed improvement is live in production.
5. **Claim untested validation**: Never state or imply usability testing, A/B testing, or heuristic testing occurred if no evidence exists.
6. **Pass off reconstructed ideation as historical process**: When historical wireframes/sketches do not exist, never write *"First we sketched Option A in Week 1..."*—label it explicitly as **Reconstructed Design Exploration**.
7. **Copy copyrighted portfolio text**: Extract structural principles from benchmarks; write 100% original analysis tailored to the target product.
8. **Present assumptions as verified facts**: Competitor shortcomings, user motivations, and expected impacts without empirical evidence must be marked as hypotheses.

---

## 2. Five-Tier Evidence Traceability Taxonomy

Every factual claim in `project-data.json` and the final case study must map to an entry in `evidence-register.json` (`schemas/evidence.schema.json`) using one of five allowed `source_type` values:

| `source_type` | Description | Example Source Reference | Default Confidence |
|---|---|---|---|
| `repo_evidence` | Directly observed in source code, git history, configs, stylesheets, tests, or assets | `src/routes/checkout.tsx#L24-L89` | `high` |
| `user_input` | Explicitly supplied by the user in chat/intake (role, timeline, team, unreleased metrics) | `Intake session: User confirmed 6-week timeline & solo UX role` | `high` or `medium` |
| `supplied_document` | Directly read from PRD, research synthesis, Figma file, analytics export, or transcript provided | `docs/user-interview-synthesis.pdf (p. 3)` | `high` |
| `verified_public_source` | Directly observed from live public product pages, competitor sites, or cited guidelines | `https://www.nngroup.com/articles/... (inspected 2026-11-30)` | `high` or `medium` |
| `explicit_inference` | Reasoned UX hypothesis, proto-persona, heuristic critique, or reconstructed trade-off | `Heuristic audit of src/components/OrderForm.tsx (no primary user testing)` | `low` or `medium` |

### Allowed `verification_status` Values
- `verified`: Directly observed in code, supplied doc, or verified source.
- `user_reported`: Attested by the user/designer during intake without independent code/telemetry proof.
- `unverified_hypothesis`: Reasoned inference, proto-persona, or expected future outcome requiring validation.
- `unavailable_or_nda`: Known gap due to missing records, inaccessible site, or NDA restriction.

---

## 3. Standard Disclosure Templates

Use honest, clear phrasing whenever evidence has boundaries (modeled on `PPN` and `ux.center`):

- **Missing User Research**:
  > *"Research Scope Note: Direct end-user interviews and usability sessions were not conducted within this engagement. User segments below are hypothesis-based proto-personas synthesized from repository role models, domain workflows, and competitive analysis."*
- **Reconstructed Design Exploration**:
  > *"Exploration Note: Historical wireframe iterations were unavailable in the repository. Alternative approaches below represent a reconstructed design exploration evaluating the shipped UI against plausible architectural trade-offs."*
- **Unvalidated Impact / Metrics**:
  > *"Validation Status: Post-launch telemetry and summative usability testing are not yet available. Outcomes below represent expected impact hypotheses paired with a concrete HEART measurement plan."*
- **Confidentiality / NDA Sanitization**:
  > *"Confidentiality Note: Client identifiers and proprietary metrics have been sanitized under NDA; structural screens were redrawn to illustrate UX architecture accurately."*

---

## 4. The 100-Point Quality Scorecard

Every final case study is evaluated out of **100 points** across nine weighted dimensions:

| # | Category | Weight | What Earns Full Marks |
|---|---:|---:|---|
| 1 | **Product Understanding** | **15** | Clear value prop, platform/category context, user/business alignment, accurate reflection of implemented features |
| 2 | **Problem Framing** | **10** | Sharp user problem + business problem + constraints + HMW challenge backed by observed friction |
| 3 | **Research Quality** | **10** | Appropriate methods applied honestly (code/heuristic audit, competitive analysis, interviews if available), insights separated from assumptions |
| 4 | **UX Reasoning** | **15** | Logical IA, user flows/journeys, edge-case rules, state coverage (loading/empty/error), accessibility & ergonomics reasoning |
| 5 | **Design Decisions** | **15** | Concrete alternatives considered, explicit rejection rationale, trade-offs weighed, decisions tied directly to user needs |
| 6 | **UI Presentation** | **10** | Token/type/color/component rationale, coherent visual system, properly labeled real screens/assets (no unexplained gallery) |
| 7 | **Outcome & Impact** | **10** | Verified metrics cited truthfully OR rigorous GSM/HEART hypothesis + validation protocol without fabricated numbers |
| 8 | **Storytelling** | **10** | Cohesive narrative arc adapted to project type, crystal-clear `"I"` vs `"we"` ownership, scannable thesis headings, grounded learnings |
| 9 | **Accuracy & Evidence** | **5** | Zero unsupported claims, 100% alignment between case study and `evidence-register.json`, clean schema validation |

### Target Score & Anti-Gaming Rule
- **Target threshold**: **85 / 100** or higher before presenting a final case study.
- **Anti-Gaming Rule**: Never artificially raise a score by fabricating interviews, usability tests, metrics, or historical sketches. If the real project legitimately lacks user testing or live analytics, let the scorecard reflect that specific gap transparently and explain *exactly what real-world research or instrumentation would raise the score*.
