# LedgerFlow: Governing Multi-Role Invoice Approvals Without Breaking Finance Workflows

> **Example Scope Notice**: This is a reference example generated from the synthetic B2B SaaS fixture (`tests/fixtures/saas-dashboard/`). Implementation facts trace to fixture code and client synthesis records; post-deployment validation limits are clearly disclosed.
>
> **Visual Direction**: `modern_saas` · **Product Status**: `beta` · **Evidence Register**: `tests/fixtures/saas-dashboard/evidence-register.json`

---

## 01. Introduction

**LedgerFlow** is a B2B SaaS payables platform enabling mid-market finance teams to route, verify, and approve vendor invoices across distinct submitter, approver, and admin permissions with auditable compliance rules.

![LedgerFlow multi-role invoice approvals queue capture](../tests/fixtures/saas-dashboard/public/screens/approvals-screen.png)
*Caption: Actual beta screen capture (`public/screens/approvals-screen.png`, representing `src/app/approvals/page.tsx`) showing role-filtered approval queue and drawer trigger.*

---

## 02. Project Overview

| Attribute | Details |
|---|---|
| **My Role** | Senior Product Designer |
| **What I Owned** | I audited the Next.js codebase and RBAC matrix, synthesized PM-provided interview notes, designed the phased approval architecture, defined edge-case rules, and specified `ApprovalDrawer.tsx` states. |
| **Team Collaboration** | We shipped as a cross-functional squad: 1 Product Designer (me), 1 PM, 2 Full-Stack Engineers, and 1 QA Engineer. |
| **Timeline** | 8 weeks (Weeks 1–2 Discovery & Rules, Weeks 3–6 Execution, Weeks 7–8 Beta QA) |
| **Platform & Stack** | Responsive Web App (`Next.js`, `TypeScript`, `Tailwind CSS`, `Prisma`, `src/lib/rbac.ts`) |
| **Scope & Deliverables** | RBAC permission matrix, invoice approval flow, slide-over review drawer, edge-case governance spec |
| **Evidence / Proof** | `tests/fixtures/saas-dashboard/` + client synthesis notes (`docs/pm-interview-synthesis.md`) |

---

## 03. The Problem: Email Bottlenecks and Silent Approval Loops

Finance teams outgrowing spreadsheets struggled with ambiguous ownership: submitters could not tell who was holding an invoice, while approvers opened emails lacking line-item context and vendor history.

- **User Problem**: Approvers switched across 3–4 tabs (email PDF, ERP budget, Slack thread) before approving an invoice, while submitters received zero status feedback after upload.
- **Business Impact**: Delayed month-end close and compliance audit exposure whenever self-approvals or circular delegation occurred.
- **Constraints**: Must respect strict RBAC roles defined in `src/lib/rbac.ts` (`submitter`, `approver`, `admin`, `viewer`), fit inside existing table-heavy desktop workflows (`1280px+`), and avoid forcing complex rule builders onto beta teams on Day 1.

> **Design Challenge (HMW)**: How might we make invoice approval decisions fast and context-complete for busy budget owners while guaranteeing strict audit safety across roles?

---

## 04. Research & Discovery: PM-Led Synthesis + Codebase RBAC Audit

> **Research Transparency Note**: Direct customer usability testing of the redesigned drawer has not yet occurred at scale; discovery combined **PM-supplied synthesis of 6 finance stakeholder interviews** (`docs/pm-interview-synthesis.md`, `EV-002`) with a full codebase audit of `src/app/invoices/page.tsx`, `src/app/approvals/page.tsx`, and `prisma/schema.prisma`.

### Key Discovery Signals
- **Stakeholder Breakdown (Supplied Doc)**: 2 CFOs/Controllers (`admin`), 2 Department Heads (`approver`), 2 Operations Coordinators (`submitter`).
- **Observed Codebase Reality**:
  - `src/app/dashboard/page.tsx` and `src/app/invoices/page.tsx` are `implemented`.
  - `src/app/approvals/page.tsx` and `ApprovalDrawer.tsx` implement single-step approval and rejection reasons, whereas multi-tier conditional thresholds (`>$10,000` dual sign-off) exist in `prisma/schema.prisma` as `partially_implemented` schema fields (`EV-003`).
  - Initial `ApprovalDrawer.tsx` lacked explicit `aria-busy` loading states and relied on modal-less inline error text without retry guidance (`EV-006`).

---

## 05. Key Insights

1. **Context Switching Causes 80% of Approval Delays (Qualitative Theme)** — **Observation**: Department heads delayed sign-off because invoice PDFs and PO limits lived outside the approval table (`EV-002`). **Design Opportunity**: Co-locate summary line items, cost-center tag, and audit history inside a keyboard-accessible slide-over drawer (`ApprovalDrawer.tsx`) without leaving the queue.
2. **Role Boundaries Must Be Explicit Up Front** — **Observation**: Four distinct RBAC roles (`submitter`, `approver`, `admin`, `viewer`) share overlapping UI tables (`EV-004`). **Design Opportunity**: Render tailored primary actions per role and disable self-approval visibly with clear helper copy rather than throwing a post-click API error.
3. **Flexible Rule Builders Overwhelm Beta Onboarding** — **Observation**: Exposing nested `AND/OR` threshold trees in Phase 1 risked misconfigured orphaned approvals (`EV-005`). **Design Opportunity**: Ship fixed 2-step linear escalation in Phase 1 (`v1`), deferring conditional routing trees to Phase 2 (`v2`).

---

## 06. User Journey & Service Architecture

I mapped the primary `Submitter → Approver → Ledger Sync` journey alongside backstage validation checks so engineering and design shared one state machine.

```mermaid
flowchart LR
  Submit["Submitter Uploads Invoice (/invoices)"] --> Guard{"Submitter == Approver?"}
  Guard -- "Yes (Blocked)" --> Reassign["Auto-Route to Next Approver / Admin"]
  Guard -- "No" --> Queue["Pending Queue (/approvals)"]
  Queue --> Drawer["Approver Opens ApprovalDrawer.tsx"]
  Drawer --> Decision{"Approve or Request Changes?"}
  Decision -- "Approve" --> API["POST /api/invoices/approve"]
  Decision -- "Reject" --> Reason["Mandatory Reason Field -> Notify Submitter"]
  API -- "Fail" --> ErrorState["Inline Error Banner + Retry Preserving Notes"]
  API -- "Success" --> Audit["Immutable Audit Trail Recorded"]
```

---

## 07. Ideation, Phased Scope & Product Rules

### Phased Prioritization (`v1` vs. `v2`)
- **Phase 1 (Beta Shipped)**: Linear 1-to-2 step approval (`Department Approver → Finance Admin`), mandatory rejection reason, read-only `viewer` audit view.
- **Phase 2 (Planned / Deferred)**: Conditional `>$10k` amount-based branching and custom multi-department parallel rules (`partially_implemented` in `prisma/schema.prisma`).

### Edge-Case Governance Rules (Defined With Engineering)
1. **Self-Approval Prevention**: If a user holds both `submitter` and `approver` privileges on their own expense, the UI disables `"Approve"` with an explanation tooltip and routes to a secondary approver.
2. **Circular Delegation Guard**: Before saving delegation rules, the backend validates the entire chain so `User A -> User B -> User A` cannot deadlock an invoice.
3. **Orphan Queue Protection**: Deactivating an `approver` automatically flags pending invoices to `admin` reassignment rather than leaving items invisible.

### Major Design Decision: Slide-Over Drawer vs. Full-Page Navigation vs. Inline Table Buttons
- **Original Problem**: Reviewing invoice context without losing queue position across 25+ pending payables.
- **Options Considered**:
  1. *Inline Table Approve Buttons* — Fast bulk clicking, zero visibility into mismatched line items (high compliance risk).
  2. *Full-Route Navigation (`/approvals/[id]`)* — Loses filter/scroll context on every back navigation.
  3. **Slide-Over `ApprovalDrawer.tsx` (`560px`) + Keyboard Next/Prev (Selected)** — Keeps queue visible while displaying line items, PO budget, and rejection form.
- **Why Selected**: Balances speed (Miller's Law chunked summary) with review rigor, while `Esc` / focus trap keeps keyboard navigation predictable.
- **Why Rejected**: Inline buttons risked blind rubber-stamping; full-page loads slowed sequential triaging.

---

## 08. Design Solution: Role-Aware Queue & Auditable Drawer

- **Role-Segmented Queue (`/approvals`)**: Displays pending count, aging badge (`>5 days`), and clear status pills (`Pending Review`, `Changes Requested`, `Approved`) tailored by `src/lib/rbac.ts`.
- **Context-Complete `ApprovalDrawer.tsx`**: Groups vendor, invoice total, cost center, attachment preview, and prior approval stamps above fixed sticky footer actions (`Request Changes` secondary vs. `Approve Invoice` primary).
- **Mandatory Rejection Microcopy**: Clicking `Request Changes` reveals a progressive-disclosure comment field with quick chips (`Missing PO`, `Wrong Tax Code`, `Duplicate Invoice`) so submitters receive actionable feedback.

---

## 09. UI Design & Visual System

- **Typography**: `Inter` with `font-variant-numeric: tabular-nums` across currency columns so decimals align cleanly for fast visual reconciliation.
- **Color & Contrast**: Cool neutral canvas (`#f8fafc`), crisp `#ffffff` drawer surface, `#e2e8f0` `1px` structural hairlines, `#0f172a` ink, `#2563eb` primary action, and WCAG 2.2 AA verified badges (`#065f46` on `#d1fae5` for Approved; `#991b1b` on `#fee2e2` for Rejected).
- **Responsive Behavior**: Two-pane queue + `560px` drawer on desktop (`>=1024px`); full-width accessible drawer sheet on tablet/mobile (`<768px`).

---

## 10. Key Interactions & States

- **Loading & Optimistic Safety**: Approval triggers `aria-busy="true"` disabled state with spinner inside button; never permits double-submit POST requests.
- **Error Recovery**: Failed `/api/invoices` mutations preserve the reviewer's typed rejection note and render an inline retry banner (`EV-006`).
- **Empty State**: Completed queue displays `"All caught up — 0 invoices awaiting your review"` with a link to historical approved items.

---

## 11. Validation & Iteration Status

- **Beta QA & Heuristic Audit (Completed)**: Verified RBAC role visibility and keyboard drawer focus order across Chrome/Edge. Flagged `ApprovalDrawer.tsx` missing `aria-live` error announcement for immediate sprint fix.
- **Post-Launch Usability Testing (Pending)**: Formal timed usability benchmarking (`n = 5` approvers) is scheduled post-beta rollout to validate multi-invoice triage speed.

---

## 12. Impact & Outcomes

> **Outcome Verification Note**: Because LedgerFlow is currently in closed beta without live telemetry dashboards exported, quantitative lift metrics remain **unvalidated hypotheses**. Codebase and beta QA outcomes are documented accurately below.

| Audience / Dimension | Metric or Outcome | Verification Status | Detail & Evidence ID |
|---|---|---|---|
| **Engineering & Compliance** | RBAC + self-approval guard enforced across 4 roles | `verified` | `src/lib/rbac.ts` and `src/app/api/invoices/route.ts` verified (`EV-004`). |
| **Accessibility** | Tabular alignment & >=4.5:1 badge contrast | `verified` | Token audit confirmed semantic contrast tokens (`EV-007`). |
| **Task Success (HEART)** | Time-on-task per invoice approval & rejection rework rate | `unverified_hypothesis` | Hypothesis: drawer review cuts tab switching and clarifies change requests (`EV-008`). |

---

## 13. Learnings & Reflection

1. **Defer Rule Complexity Until Linear Ownership Works**: Scoping Phase 1 to 2-step linear escalation prevented overwhelming beta admins while schema readiness (`prisma/schema.prisma`) keeps Phase 2 clean.
2. **Design Edge Cases Alongside Engineering Early**: Agreeing on orphan-approver fallback and self-approval guards before UI polish avoided brittle error modals later.
3. **What I Would Improve Next**: Run 5 moderated think-aloud sessions on batch-invoice approval and instrument drawer time-to-decision telemetry.

---

## 14. Closing

LedgerFlow demonstrates how enterprise SaaS UX creates leverage not by adding visual ornament, but by uniting strict RBAC rules, contextual review surfaces, and transparent beta validation discipline.
