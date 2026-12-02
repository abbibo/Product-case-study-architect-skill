# UX Copy Inventory, Audit & Rewrite Template

> Use standalone for product copy reviews, or save inside
> `project-output/02-analysis/ux-copy-audit.md` during Layer 01–02 discovery.
> **Evidence Rule:** Cite exact `path/to/file:line` or screen IDs. Report
> unseen CMS/API-driven strings explicitly as `Not verified`.

---

## 1. Product Terminology & Voice Inventory

Inspect locale files (`locales/*.json`, `i18n`, `*.po`, `*.strings`), routes,
and components before flagging or proposing copy changes.

- **Source Files Inspected:** `<e.g., src/app/**, locales/en.json>`
- **Uninspected / Server-Provided Strings (`Not verified`):** `<e.g., backend error payloads in /api/billing>`
- **Observed Capitalization Policy:** `<Sentence case / Title Case — note any mixed drift>`
- **Observed Speaker Register:** `<None / Second-person "you/your" / First-person "my" — flag any mixing>`
- **Explicit Brand Voice Guide Found:** `<Yes (link) / No — applying calm minimal default>`

### Noun & Verb Glossary (Consistency Check)

| Concept / Action | Canonical Term | Drifting Variants Observed | Affected Location(s) |
|---|---|---|---|
| `<Primary object, e.g., Project>` | `<Project>` | `<e.g., Workspace, Board>` | `<file:line>` |
| `<Permanent removal>` | `<Delete>` | `<e.g., Remove, Trash>` | `<file:line>` |
| `<Nav label>` | `<Approvals>` | `<e.g., Pending Queue>` | `<file:line>` |

---

## 2. Strip-Mode Copy Audit Findings

**Severity Scale:**
- **`HIGH`**: Blocks task completion, hides error recovery, drops persistent label, or lacks confirmation/undo on destructive action.
- **`MEDIUM`**: Harms comprehension, mixes terminology/register, fails element rule, or risks 2x i18n overflow.
- **`LOW`**: Isolated wording polish or punctuation/case cleanup.

| # | Severity | Element & Location (`file:line`) | Before (Current String) | After (Recommended Rewrite) | `Removed:` (16 AI Tells) / `Rule:` (Element Job) | Rationale & User Impact |
|---|---|---|---|---|---|---|
| 1 | `HIGH` | `<Destructive modal · src/...>` | `"Are you sure? [OK] [Cancel]"` | `"Delete '<name>'? Removes <n> <items>. This cannot be undone." [Cancel] [Delete <object>]` | `Removed:` Unnamed consequence · `Rule:` Verb-echo + permanence + count | Reflexive OK clicks cause data loss; needs product `<slot>` facts |
| 2 | `HIGH` | `<Inline error · src/...>` | `"Invalid input"` | `"<Field> must <specific rule>"` | `Removed:` Blame language · `Rule:` State what failed + fix | Generic error leaves user guessing why submit failed |
| 3 | `MEDIUM` | `<Empty state · src/...>` | `"Nothing here yet."` | `"No <items> yet. <Action that creates first one>." [<Verb object>]` | `Rule:` Name what belongs + single primary CTA | Clean of AI tells, but fails empty-state guidance rule |

### Missing Product Facts (`Needs:` Questions)

List every `<slot>` introduced above; never fill with guesses:
- **Item #1 (`Confirmation`):** `<What items does <object> hold, how many are removed, and can it be undone?>`
- **Item #3 (`Empty state`):** `<What belongs in this list, and which single action creates the first item?>`

---

## 3. Decisions for the Product Team

Items with more than one valid UX copy call (list max 1 line + recommendation):
- **Decision A (`<e.g., Undo toast vs. modal for archiving>`):** Recommend `<immediate action + 10s Undo toast>` because `<reversible frequent action>`.
- **Decision B (`<e.g., Voice register across navigation>`):** Recommend `<bare nouns ("Invoices", "Settings")>` to eliminate `"Your"` / `"My"` drift.

---

## 4. What Held Up (Verified Clean Copy)

Record strings that passed both **Check 1** (zero AI tells) and **Check 2**
(element rules) so future edits preserve them:

- `<e.g., src/components/ApprovalDrawer.tsx:84 — "Approve invoice" / "Request changes": clear verb+object, sentence case, unambiguous immediate outcome.>`
