# CareLoop: Designing Calm, Error-Resilient Medication Check-Ins for Family Caregivers

> **Example Scope Notice**: This is a reference example generated from the synthetic mobile fixture (`tests/fixtures/mobile-app/`). Every technical claim traces directly to fixture source files; UX hypotheses and validation gaps are labeled explicitly to demonstrate truthful portfolio practice.
>
> **Visual Direction**: `mobile_first` · **Product Status**: `mvp` · **Evidence Register**: `tests/fixtures/mobile-app/evidence-register.json`

---

## 01. Introduction

**CareLoop** is a cross-platform mobile app enabling aging adults and remote family caregivers to coordinate daily medication schedules without noisy alarm fatigue or constant check-in texts.

![CareLoop daily dose timeline mobile screen capture](../tests/fixtures/mobile-app/assets/screens/home-screen.png)
*Caption: Actual MVP screen capture (`assets/screens/home-screen.png`, mapped to `app/(tabs)/index.tsx`) showing today's time-grouped dose card list.*

---

## 02. Project Overview

| Attribute | Details |
|---|---|
| **My Role** | Lead Product Designer (Retrospective UX & Architecture Case Study) |
| **What I Owned** | I audited the Expo/React Native codebase, mapped route and state coverage, evaluated WCAG/Apple HIG/M3 mobile ergonomics, and formulated design exploration trade-offs and the validation plan. |
| **Team Collaboration** | We partnered around a 2-engineer React Native MVP fixture alongside my product & UX design audit. |
| **Timeline** | 4-week MVP sprint + 1-week retrospective UX discovery audit |
| **Platform & Stack** | iOS & Android (`Expo`, `React Native`, `TypeScript`, JSON design tokens in `theme/tokens.json`) |
| **Scope & Deliverables** | Repository discovery report, heuristic & a11y audit, flow architecture, reconstructed decision log, validation protocol |
| **Evidence / Proof** | `tests/fixtures/mobile-app/` (`app/(tabs)/index.tsx`, `app/schedule.tsx`, `app/dose/[id].tsx`, `components/DoseCard.tsx`) |

---

## 03. The Problem: Alarm Fatigue and Silent Missed Doses

Family caregivers coordinating medication for relatives face two compounding failures: notification apps overwhelm patients with generic alarms, while silent check-offs leave remote caregivers uncertain whether a dose was taken, delayed, or skipped intentionally.

- **User Problem**: Care recipients struggle with small confirmation targets and confusing overdue states, while caregivers lack clear distinction between *"due now"*, *"snoozed"*, and *"missed requiring follow-up"*.
- **Business Impact**: Missed check-ins erode caregiver trust within the first week, driving abandonment back to phone calls and paper pillboxes.
- **Constraints**: Small-screen legibility for older adults (minimum `44x44pt` / `48x48dp` targets), intermittent connectivity in home environments, and strict MVP scope limiting background SMS automation in v1.

> **Design Challenge (HMW)**: How might we make confirming or snoozing a daily dose effortless for older adults while giving remote caregivers calm, unambiguous visibility without turning every delay into an emergency?

---

## 04. Research & Discovery: Codebase Audit and Heuristic Evaluation

> **Research Transparency Note**: Direct interviews with care recipients or caregivers and live usability testing were **not conducted** during this MVP cycle. Discovery rests on direct codebase inspection, heuristic evaluation (Nielsen's 10 Heuristics), mobile ergonomics analysis (Apple HIG / Material Design 3 / WCAG 2.2 AA), and competitive benchmarking of consumer pill reminders.

### What the Codebase Audit Revealed
1. **Implemented Core Timeline**: `app/(tabs)/index.tsx` groups doses chronologically (`Morning`, `Evening`) via `DoseCard.tsx`, and `app/dose/[id].tsx` handles single-dose inspection.
2. **Partially Implemented Schedule Editor**: `app/schedule.tsx` renders recurring frequency controls (`Daily`, `Every 8h`) with local state only—no persistence guard if navigating back mid-edit.
3. **Observed UX & Accessibility Gaps**:
   - `DoseCard.tsx` uses a compact `32x32` action badge in its initial style token—below Apple HIG's `44x44pt` and M3's `48x48dp` touch-target guidance (Fitts's Law risk for older users with reduced motor precision).
   - Overdue status relies heavily on red hex `#dc2626` without accompanying status icon or text differentiation (WCAG 1.4.1 Use of Color).
   - Empty state when no doses are scheduled renders plain text without an onboarding `"Add first medication"` CTA.

---

## 05. Key Insights

1. **Tap Precision Predicts Daily Adherence** — **Observation**: Primary dose check-off sits inside a dense card row with a `32px` hit area (`EV-004`). **User Implication**: Mis-taps between *"Mark Taken"* and *"Open Details"* cause accidental confirmations. **Design Opportunity**: Expand primary action hit-target to `>=48px` height and separate card navigation from confirmation.
2. **Silence Is Ambiguous for Caregivers** — **Observation**: Repository states cover `pending` and `taken`, omitting `snoozed` or `skipped_with_reason` (`EV-003`). **User Implication**: Delayed doses look identical to forgotten doses. **Design Opportunity**: Model an explicit `snoozed` intermediate state before escalation.
3. **Empty Onboarding Stalls First-Time Setup** — **Observation**: Initial empty list lacks guidance (`EV-005`). **User Implication**: New caregivers see a blank canvas instead of a guided routine setup. **Design Opportunity**: Provide a single primary action in the empty state.

---

## 06. User Journey & Flow Architecture

To clarify where CareLoop succeeds and where state transitions broke down, I mapped the core dose check-in journey from reminder receipt to caregiver status visibility.

```mermaid
flowchart LR
  Notif["Push Reminder Received"] --> Home["Today Timeline (index.tsx)"]
  Home --> Choice{"User Action"}
  Choice -- "Tap Mark Taken" --> Confirm["Immediate Optimistic Check + Undo Toast"]
  Choice -- "Tap Snooze 30m" --> Snooze["Snoozed State (Visible to Caregiver)"]
  Choice -- "Tap Card Body" --> Detail["Dose Detail (dose/[id].tsx)"]
  Detail --> ErrorCheck{"Network Error?"}
  ErrorCheck -- "Yes" --> Retry["Queue Offline & Show Sync Banner"]
  ErrorCheck -- "No" --> Synced["Caregiver Feed Updated"]
```

![CareLoop dose confirmation flow diagram](../tests/fixtures/mobile-app/assets/diagrams/careloop-flow.svg)
*Caption: Structural flow diagram (`assets/diagrams/careloop-flow.svg`) illustrating touchpoint separation between primary check-off and detail inspection.*

---

## 07. Ideation, Trade-Offs & Reconstructed Exploration

> **Exploration Note**: Historical Figma exploration sketches were absent from the repository; the two trade-offs below represent a **Reconstructed Design Exploration** comparing the shipped code structure against plausible alternatives.

### Decision 1: Time-Grouped Card List vs. Calendar Grid + Swipe Gestures
- **Problem**: Users need to scan today's remaining doses quickly without scrolling through dense weekly matrices.
- **Options Considered**:
  1. *7-Day Calendar Grid* — High overview density, tiny tap cells on 375px screens.
  2. *Swipe-Right-to-Confirm Gesture* — Fast for power users, fails WCAG 2.2 SC 2.5.7 (Dragging Movements) for users with tremors if no tap button exists.
  3. **Chronological Time-Bucket List with Explicit Tap Button (Selected)** — Matches `index.tsx` grouping (`Morning`, `Afternoon`, `Evening`).
- **Why Selected**: Preserves linear scan order (Miller's Law chunking) and allows a single `48dp` single-pointer tap button plus a dedicated detail route (`dose/[id].tsx`).
- **Why Alternatives Were Rejected**: Calendar grids compress touch targets; swipe-only gestures exclude motor-impaired users unless paired with explicit buttons.
- **User & Technical Benefit**: Lower cognitive load at wake/bedtime; clean modular `DoseCard` component reuse.

### Decision 2: Immediate Single-Tap Confirmation vs. Mandatory Modal Confirmation
- **Problem**: Preventing accidental check-offs without doubling daily interaction friction.
- **Options Considered**:
  1. *Mandatory "Are you sure?" modal on every dose* — Doubles taps across 4–6 daily medications.
  2. **One-Tap Confirmation + 5-Second Undo Banner (Selected)** — Preserves speed while upholding Nielsen's Heuristic #3 (User Control and Freedom).
- **Why Selected**: Older adults taking multiple daily doses need minimal tap overhead, while an accessible `"Undo"` toast safely reverses mis-taps.
- **Why Alternatives Were Rejected**: Repetitive confirmation dialogs train users to dismiss modals blindly without reading.

---

## 08. Design Solution: Segmented Daily Flow & Explicit States

1. **Separated Card Hit Zones (`DoseCard.tsx`)**: Dedicated right-aligned check-off action button (`min-height: 48px`) separated from card body navigation to `dose/[id].tsx`, preventing accidental check-ins when inspecting dosage notes.
2. **Semantic Status Pairing**: Paired color badges with explicit text + icon prefixes (`Due now`, `Taken 08:15`, `Snoozed 30m`, `Overdue`) so color-blind users and screen readers interpret status reliably.
3. **Guided Empty & Schedule Recovery**: Proposed addition of an actionable empty state in `index.tsx` and an unsaved-changes guard on `schedule.tsx` (`proposed_improvement`).

---

## 09. UI Design & Visual System

- **Typography**: System sans (`SF Pro` on iOS / `Roboto` on Android via Expo defaults) scaled with Dynamic Type support up to `200%` without fixed card pixel heights.
- **Color Tokens (`theme/tokens.json`)**: Calm warm neutral canvas (`#f8fafc`), high-contrast slate ink (`#0f172a`, contrast `> 15:1`), primary teal action (`#0d9488`), and amber/crimson semantic alerts paired with dark text labels.
- **Spacing & Ergonomics**: `16px` outer gutters, `12px` vertical card rhythm, `>= 48px` interactive targets aligned with Material 3 and Apple HIG (`44pt`).

---

## 10. Key Interactions & Edge-Case Governance

- **Loading & Offline Resilience**: Proposed optimistic local storage queue with explicit `"Waiting to sync"` state badge so check-ins never vanish in poor home Wi-Fi zones.
- **Schedule Edit Protection**: Warn users before discarding unsaved dosage changes when pressing native back on `app/schedule.tsx`.

---

## 11. Validation Status & Proposed Test Protocol

Formal usability testing has **not yet been conducted** on CareLoop (`validation_performed: false`). Before shipping beyond MVP:

1. **Moderated 5-Participant Usability Study** (3 older adults + 2 family caregivers):
   - *Task 1*: Confirm morning dose and immediately undo an accidental tap.
   - *Task 2*: Distinguish an overdue dose from a snoozed dose on first glance.
   - *Task 3*: Add a twice-daily medication in `schedule.tsx`.
2. **Accessibility Verification**: VoiceOver / TalkBack focus traversal and `200%` text scaling audit on `375px` viewports.

---

## 12. Impact & Outcomes

> **Outcome Verification Note**: Because CareLoop is an unshipped MVP without production analytics or completed user testing, **zero post-launch adoption metrics are claimed**. Outcomes below separate objective codebase audit deltas from unvalidated HEART measurement hypotheses.

| Dimension | Metric or Outcome | Verification Status | Detail & Evidence ID |
|---|---|---|---|
| **Codebase Ergonomics** | 3 critical UX/a11y risks identified in MVP source | `verified` | Touch target size `<44pt`, color-only overdue badge, missing empty-state CTA documented (`EV-004`, `EV-005`). |
| **Task Success (HEART)** | First-try dose check-off & undo success rate | `unverified_hypothesis` | Hypothesis: separating card navigation from `48dp` tap action reduces mis-taps during 5-user usability validation (`EV-008`). |
| **Retention (HEART)** | Day-14 dual caregiver + recipient active check-ins | `unverified_hypothesis` | Hypothesis: clearer snoozed vs. overdue states build caregiver confidence without alarm fatigue (`EV-008`). |

---

## 13. Learnings & Reflection

1. **Mobile Health Fails on Edge States, Not Happy Paths**: Auditing `DoseCard.tsx` and `schedule.tsx` showed the visual happy path was clean, while empty, offline, and accidental-tap recovery states carried nearly all real-world risk.
2. **Touch-Target Math Matters More Than Aesthetic Density**: Enforcing `48dp` hit zones and non-color state icons early prevents costly card layout refactoring later.
3. **What I Would Improve Next**: Prototype caregiver push-notification tone controls and validate snooze duration defaults with 5 real caregiver/recipient pairs.

---

## 14. Closing

CareLoop's discovery audit turns an early React Native MVP into a clear, accessibility-grounded product roadmap—proving that calm healthcare UX begins with honest state modeling and generous mobile ergonomics.
