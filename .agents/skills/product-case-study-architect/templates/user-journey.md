# User Journey & Experience Flow Mapping

> Save populated artifact to `project-output/02-analysis/user-journey.md`.
> Distinguish **observed current-state flows** from **proposed future-state journeys**, and keep one actor + one scenario per journey map per [skills/ux-writing/references/case-study-storytelling-and-editing.md](../skills/ux-writing/references/case-study-storytelling-and-editing.md).

## 1. Actor & Scenario

- **Primary Actor**: `<User Role / Proto-Persona>`
- **Evidence Status**: `<Observed in code / Research-backed / Hypothesis>`
- **Trigger / Entry Point**: `<How and why the user enters this journey>`
- **Target Completion State**: `<Observable end state when job succeeds>`

## 2. Stage-by-Stage Journey Table

| Stage | User Goal | User Actions | System Response / Touchpoint | Pain Points / Friction | Design Opportunity |
|---|---|---|---|---|---|
| **1. Entry / Discovery** | | | | | |
| **2. Evaluation / Setup** | | | | | |
| **3. Core Execution** | | | | | |
| **4. Edge / Error Handling** | | | | | |
| **5. Completion / Follow-up** | | | | | |

## 3. Core User Flow & Decision Points

```mermaid
flowchart LR
  Start(["Entry Point"]) --> Step1["Primary Screen"]
  Step1 --> Decision{"Valid Input / Auth?"}
  Decision -- "Yes" --> Success["Confirmation & Next Action"]
  Decision -- "No" --> Error["Inline Error + Recovery Path"]
  Error --> Step1
```

## 4. Service Blueprint (Include for Multi-Role / Backend-Heavy Products)

| Layer | Stage 1 | Stage 2 | Stage 3 |
|---|---|---|---|
| **User Actions** | | | |
| **Frontstage (UI)** | | | |
| **Backstage (Ops/Admin)** | | | |
| **Support Systems / APIs** | | | |
