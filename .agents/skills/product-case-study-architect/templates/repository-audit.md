# Repository & Product Discovery Audit

> Save populated report to `project-output/01-discovery/repository-audit.md`.
> **Critical Rule**: Every feature or capability must be tagged `implemented`, `partially_implemented`, `planned_or_inferred`, or `proposed_improvement`. Never claim an inferred feature exists.

## 1. Repository Overview

- **Source Location**: `<Path / Repo URL / ZIP>`
- **Inspection Date**: `<YYYY-MM-DD>`
- **Primary Language(s) & Framework(s)**: `<Detected stack>`
- **Runtime / Preview Status**: `<Ran locally & inspected live / Static inspection only — reason>`
- **Key Dependencies**: `<Routing, UI kit, state, auth, analytics, testing>`

## 2. Application & Information Architecture

### Entry Points & Directory Map
`<Summarize entry files, src/ layout, and client/server boundaries>`

### Observed Route & Screen Hierarchy
```mermaid
flowchart TD
  Root["/ (Entry)"] --> RouteA["/route-a"]
  Root --> RouteB["/route-b"]
```

## 3. Screen Inventory

| Screen / View | Route / Entry | Primary Role(s) | Source File | Implementation Status | Notes |
|---|---|---|---|---|---|
| `<Screen Name>` | `<e.g., /dashboard>` | `<e.g., Member, Admin>` | `<file#L>` | `implemented` | |

## 4. Component & Design Token Inventory

### Design Tokens Observed
- **Typography**: `<Font families, scale tokens, source>`
- **Color Palette**: `<Primary, surface, semantic, border hex/CSS variables>`
- **Spacing / Layout Grid**: `<Spacing scale, breakpoints, container widths>`
- **Token Drift / Consistency Notes**: `<e.g., 3 different button border radii across files>`

### Reusable UI Components
| Component | Source Path | Variants / Props | Accessibility Support | Reuse Scope |
|---|---|---|---|---|
| `<Button>` | `<path>` | `<primary, ghost, loading>` | `<focus-visible, disabled>` | `<Used across N screens>` |

## 5. Feature Inventory (Strictly Classified)

| Feature / Capability | Status (`implemented` / `partially_implemented` / `planned_or_inferred` / `proposed_improvement`) | Evidence Source | Gaps / Notes |
|---|---|---|---|
| `<Feature>` | `implemented` | `<path#lines>` | |

## 6. Core User Flows, APIs & Data Models

- **Core Domain Entities**: `<Observed models/tables/types>`
- **Auth & User Roles**: `<Observed auth guards and RBAC roles>`
- **API / Backend Integrations**: `<Endpoints & external services>`
- **Documented User Flows**:
  1. `<Flow 1: Trigger -> Steps -> Outcome>`

## 7. UX State Coverage & Accessibility Observations

### State Matrix
| Screen / Flow | Populated | Loading | Empty | Error / Recovery |
|---|---|---|---|---|
| `<Flow>` | `<Yes/No>` | `<Skeleton/Spinner/Missing>` | `<Guidance/Missing>` | `<Message + Retry/Missing>` |

### Heuristic & Accessibility Snapshot
- **Observed Strengths**: `<Semantic HTML, aria labels, reduced motion, responsive grids>`
- **Observed Gaps**: `<Missing alt text, low contrast, clickable divs, missing focus styles>`

## 8. Visual Assets Discovered & Gaps
- Reference `project-output/01-discovery/asset-inventory.md` for full asset catalog.
- **Missing Visuals Needed**: `<Screens or states requiring live capture or diagramming>`
