# Codebase Intelligence & Repository Inspection Protocol

This module governs **Layer 01 (Product Intelligence)**: how to investigate any real repository, directory, or archive systematically and translate code reality into accurate UX, UI, and architecture evidence.

---

## 1. Core Investigation Principle

Code is ground truth for **what actually exists**. Marketing docs, old briefs, and READMEs often describe planned aspirations. Always verify against implementation files before making product claims.

### Mandatory 4-Tier Classification Rule
Every feature, flow, screen, or capability documented during discovery **must** be assigned one exact status:

| Status Code | Definition | Example |
|---|---|---|
| `implemented` | Complete end-to-end UI, navigation entry point, state handling, and wired logic/API observed in code | `/checkout` route renders form, validates input, posts to `/api/orders`, shows confirmation screen |
| `partially_implemented` | UI shell or route exists, but uses stubbed data, missing handlers, disabled buttons, TODOs, or incomplete states | Settings page renders toggle UI with `// TODO: persist preference` or static mock array |
| `planned_or_inferred` | Mentioned in README, comments, docs, issues, or PRDs, or implied by unused DB models without UI | `UserRole.MODERATOR` in schema or `"Billing v2 coming soon"` in README without routes |
| `proposed_improvement` | Design recommendation added during your UX/heuristic/a11y analysis—did *not* exist in original repo | Adding distance sorting, multi-step progress indicator, or empty-state onboarding CTA |

**Zero-Hallucination Rule**: Never present `partially_implemented`, `planned_or_inferred`, or `proposed_improvement` capabilities as live shipped features.

---

## 2. Automated + Manual Inspection Workflow

### Step A: Automated Structural Pass
Run both discovery scripts first to build deterministic inventories:

```bash
python scripts/inspect-repository.py <repo-path-or-zip> --output-dir project-output/01-discovery
python scripts/collect-assets.py <repo-path-or-zip> --output-dir project-output/01-discovery
```

### Step B: Targeted Source Code Deep-Dive
After scanning automated output (`discovery-summary.json`, `repository-audit-raw.md`), read actual implementation files selectively:

1. **Entry Points & Routing Architecture**
   - Web: Next.js `app/` or `pages/`, React Router routes, Vue/Nuxt `pages/`, SvelteKit `src/routes/`, Astro `src/pages/`, static `.html` files.
   - Mobile: React Native / Expo Router (`app/`, `Stack.Screen`, `Tab.Screen`), Flutter (`MaterialApp` routes / `GoRouter`), SwiftUI (`NavigationStack` / `TabView`), Android Compose/XML (`NavHost`, navigation XML).
   - Map every route/screen to its role requirement (`public`, `authenticated`, `admin`, etc.).

2. **Screens, Flows & User Roles**
   - Trace top-level navigation links, sidebars, bottom tabs, modals/drawers, and multi-step wizards.
   - Inspect auth guards, middleware, and conditional role checks (`user.role === 'admin'`, RBAC policies, feature flags) to uncover distinct actor experiences.

3. **UI Components & Design System Signals**
   - Look for Tailwind configs (`tailwind.config.*`, `@theme`), CSS custom properties (`:root { --* }`), tokens JSON (`tokens.json`, Style Dictionary), ThemeProviders, or shared UI primitives (`components/ui/*`, Storybook `*.stories.*`).
   - Audit **drift vs. consistency**: count how many variants of buttons, cards, modals, or spacing scales exist across screens (key for design-system audits like `Adnet DS`).

4. **UX State Coverage (The Reality Check)**
   Inspect critical views for the four foundational states:
   - **Ideal / Populated State**: Real or sample data layout.
   - **Loading State**: Skeletons, spinners, Suspense fallbacks, optimistic updates—or blank screen flashes.
   - **Empty State**: Zero-item onboarding guidance vs. bare `"No items"` text or broken layout.
   - **Error & Offline State**: Inline form errors, API failure recovery buttons, 404/403 views, retry handling.

5. **Data Models, APIs & Integrations**
   - Inspect schema files (`schema.prisma`, SQL migrations, TypeScript types/interfaces, Pydantic/Zod schemas, OpenAPI specs) to understand real domain entities and business rules—not guesswork.
   - Note third-party integrations (Stripe, Auth0/Clerk, analytics, AI APIs, maps) as evidence of product scope and constraints.

6. **Live Visual Inspection (When Runnable Safely)**
   - For runnable web apps without missing paid secrets/external gates, install/run locally and inspect desktop (`1280x800`) and mobile (`375x812`) views via browser inspection, capturing real screenshots into `project-output/01-discovery/captures/` and recording exact routes/states captured.
   - For mobile apps or non-runnable environments, inspect screen layouts, token definitions, and assets statically and state explicitly what could not be rendered live.

---

## 3. Required Discovery Deliverables (`project-output/01-discovery/`)

Produce and verify:
1. `discovery-summary.json` & `asset-inventory.json` (generated by scripts + verified)
2. `repository-audit.md` (populated from [templates/repository-audit.md](../templates/repository-audit.md)) containing:
   - Repository & stack overview
   - Application & routing architecture (with IA Mermaid diagram)
   - Screen inventory (with implementation status)
   - Component & design-token inventory
   - Feature inventory (strictly 4-tier classified)
   - Asset inventory & visual gaps
   - Core user flow inventory
   - Existing UX, state-coverage, and accessibility observations
3. `product-overview.md` (populated from [templates/product-overview.md](../templates/product-overview.md))

---

## 4. Handling Sparse or Undocumented Codebases

- If a repo lacks a README or PRD, infer purpose **only** from observed UI copy, route names, database schemas, and domain identifiers—and mark those inferences with source file citations and `evidence_type: "explicit_inference"`.
- If a repo is backend-only or API-only, document endpoints, roles, data contracts, error codes, and developer/consumer UX—never invent frontend screens that do not exist.
