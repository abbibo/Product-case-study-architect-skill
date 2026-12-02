# Interface Microcopy Patterns & Surface Formulas

Load this reference when drafting, reviewing, or auditing UI strings across
product flows. **Never freestyle a surface that already has a proven formula.**

---

## 1. Information Architecture & Navigation Labels

Navigation copy succeeds when scanners can predict what lies behind each item
from the first two words alone:

- **Front-load bare nouns:** `"Invoices"`, `"Approvals"`, `"Team settings"`,
  `"Billing"`. Drop decorative prefixes (`"My"`, `"Manage"`, `"View"`) in top
  and sidebar navigation unless multi-role clarity requires them.
- **Match category breadth across siblings:** Keep parallel grammatical forms
  in nav lists and segmented tabs (all nouns, or all gerunds—never mix
  `"Settings"`, `"Billing"`, and `"Invite teammates"` as peer tabs).
- **Bridge user mental models, not DB tables:** Label `"Pending approvals"`
  instead of `"Queue_V2"`, `"Invoices"` instead of `"Payables objects"`.
- **Direct destination links over path recipes:** Link directly to
  `"Notification settings"` rather than instructing `"Go to Settings >
  Notifications > Email"`.
- **Validate findability:** Pair card sorting (generative grouping) and tree
  testing (evaluative navigation accuracy without visual styling bias).

---

## 2. Titles, Buttons & CTAs

### Page & Dialog Titles
- **Format:** Sentence case, no trailing period (keep `?` on confirmation
  questions).
- **Content / Category titles:** Noun phrases orienting location (`"Account
  settings"`, `"Approval queue"`).
- **Task / Action titles:** Short imperative or question (`"Invite teammate"`,
  `"Remove downloaded map?"`).

### Buttons & CTAs
- **Formula:** `Verb + object`, **1–3 words** (max 4, ~15–25 characters),
  sentence case, no articles when space is tight (`"Save changes"`, `"Create
  project"`, `"Delete invoice"`).
- **Verb-Echo Principle (Dialogs):** Answer buttons must repeat the dialog's
  action verb and object (`"Discard draft?"` → `"Discard draft"` / `"Keep
  editing"`). Never ship `Yes`, `No`, `OK`, or `Got it` for real decisions—users
  click assent words reflexively unread.
- **Promise the immediate next screen, not the final goal:** A button opening a
  room picker says `"Show rooms"`, not `"Book now"`. Write `"Send code"` rather
  than `"Get code"` (products guarantee sending, not carrier delivery).
- **Ban generic CTAs:** Never ship bare `"Submit"`, `"Click here"`, or repeated
  `"Learn more"` links (`"Learn more"` fails screen-reader link lists and NN/g
  scent tests). Use `"Place order"`, `"Create account"`, `"How exports work"`.
- **GOV.UK flow convention:** Use `"Continue"` when advancing without saving
  state and `"Save and continue"` only when data actually persists.
- **Click triggers (reduce hesitation beside the button):** Place short factual
  reassurance adjacent to high-friction CTAs (`"Start free trial"` + `"No card
  required. Cancel anytime."` underneath).
- **Never wrap or truncate buttons:** Shorten the label, never shrink the font.

---

## 3. Forms, Labels, Helpers & Inline Validation

- **Persistent visible labels above fields:** Sentence case noun phrases
  (`"Email address"`, `"Work phone"`), never trailing colons. **Placeholder-only
  labels are banned** (disappearing hints erase verification cues and break
  autofill/screen-reader detection). Placeholders show example values only
  (`"name@company.com"`), never instructions.
- **Explain non-obvious fields inline:** Use `"To <user benefit>, <ask>"`
  (`"To personalize recovery targets, add your birth year."`). Cut optional
  fields ruthlessly (`1–2` max per form).
- **Mark required/optional consistently:** On forms with mixed fields, mark
  required inputs with `*` (explained once at top) or label rare optional fields
  `"(optional)"`. Simple 2-field login forms need no markers.
- **Upfront requirements, not trap-door errors:** Display format and password
  rules permanently beneath the field before typing starts (live checklist for
  passwords) rather than revealing constraints one failed submit at a time.
- **Anxiety copy at point of hesitation:** Put security/privacy reassurance
  beside payment or government ID fields (`"Encrypted. We never store your card
  number."`), not hidden in page footers.
- **Cause-specific validation (Baymard standard):** Mirror the field's label
  and diagnose the specific sub-cause (`"Email is missing @"`, `"Email is
  missing a domain like .com"`, `"Card number is incomplete"`) instead of
  `"Invalid input"`.
- **Validation timing & input preservation:** Validate on blur (never keystroke-by-keystroke
  on incomplete typing, except live password checklists or known-length PINs).
  Clear errors immediately on the correcting keystroke. **Never wipe typed form
  data on error** (exception: clear failed password/PIN entries).
- **Disable Reset buttons:** Never place a `"Clear form"` or `"Reset"` button
  beside `"Submit"`.

---

## 4. Empty, Loading, Error & Success States

### Empty States (4 Subtypes — Never Bare `"Nothing here yet"`)
Formula: **What belongs here → Why it's empty → One primary action** (when an
action truly exists). Never display an empty state while data is still loading.

| Subtype | Job | Example |
|---|---|---|
| **First-use** | Orient & invite first item | `"No invoices yet. Upload a vendor PDF to start approvals."` + `[Upload invoice]` |
| **User-cleared** | Quietly confirm completion | `"All caught up. New requests appear here when assigned to you."` |
| **No results** | Plain state + query repair/exit | `"No invoices match 'Q4-Draft'. Check spelling or clear filters."` + `[Clear filters]` |
| **Permission / disabled** | Name blocker + unlock path | `"Calendar sync is turned off. Turn it on in Privacy settings."` + `[Open Privacy settings]` |

### Loading, Progress & Waiting
- **NN/g latency thresholds:**
  - **`< 1 s`:** No spinner (flashing indicators read as jank).
  - **`2–9 s`:** Spinner or full-page skeleton + one present-progressive line
    naming the work (`"Loading invoices…"`).
  - **`>= 10 s`:** Determinate progress (`"Uploading 3 of 12 files…"` or
    percent) is mandatory; indefinite spinners read as frozen.
- **Honest time estimates:** Round up with ranges (`"Takes about 2 minutes"`),
  warn before long jobs start, and offer async escape (`"We'll email you when
  the export is ready"`). Never write `"Please do not refresh this page"`.
- **Keep pending buttons readable:** Keep the action label visible beside the
  spinner (`"Saving…"` with `aria-disabled="true"`), never a bare unlabeled
  spinner.

### Error & Recovery States
- **Formula (Message Skeleton):** `What happened (named object + specific cause)
  → How to fix it → Sensitive status reassurance (if payment/data)`.
- **Blame-free wording:** Ban `"invalid"`, `"illegal"`, `"forbidden"`,
  `"wrong"`, `"failed to"`, `"Oops!"`, `"Uh-oh"`, exclamation marks, and bare
  codes (`"Error 403"` alone). Passive voice is *preferred* when active would
  blame the user (`"That page couldn't be found"`). Put machine codes quietly at
  the end only if support needs them (`"Reference: ERR-402"`).
- **Partial & repeat-failure handling:** On batch jobs, report both counts
  (`"9 of 12 files uploaded. Retry 3 failed files"`). If the same error fires 3+
  times, offer an alternate path or support contact—repeat errors are design
  bugs wearing copy patches.
- **Never swallow failures silently:** Every copy/save/send action needs a
  failure string; silent catches trigger double-submits.

### Success, Toasts & Banners
- **Formula:** `Object + past-tense verb` (`"Changes saved"`, `"Invoice
  approved"`). Keep parallel with loading copy (`"Saving changes…"` → `"Changes
  saved"`).
- **Ban `"successfully"` and routine `!`:** The confirmation *is* the success.
- **Toast vs. Banner/Dialog:** Use auto-dismissing toasts only for routine,
  non-blocking feedback (`~5 s`, or **`>= 10 s`** if carrying an `Undo` action).
  Never put critical errors or blocking steps in a toast; never name toast
  actions `OK` or `Dismiss`—use change verbs (`Undo`, `View`, `Retry`).

---

## 5. Confirmation Dialogs & Destructive Flows

Choose the lightest safe safeguard:

1. **Reversible & frequent (archive, mute, trash):** **No modal.** Execute
   immediately and show an actionable toast (`"Project archived"` + `[Undo]`).
2. **Risky or multi-item irreversible (overwrite, discard multi-step draft, send
   to group):** **Confirmation dialog.**
   - Title: Short question naming action + object (`Delete "Q3 Roadmap"?`)
   - Body: Concrete consequences only—what is lost, exact item/member count,
     and spelled-out permanence (`"This removes 14 tasks and revokes access for
     6 members. This cannot be undone."`)
   - Buttons: Verb-echo pair (`[Cancel]` / `[Delete project]`). If the action
     itself is cancelling (`Cancel subscription`), label `"Keep plan"` /
     `"Cancel plan"`. Never set a destructive button as the default focused
     button.
3. **Catastrophic (delete account, workspace, repository):** Dialog +
   type-to-confirm (`Type "acme-web" to confirm delete`), keeping the button
   disabled until exact match.
4. **Routine actions:** Zero confirmation—excess modals train reflexive
   clicks.

---

## 6. Onboarding, Permissions, Notifications & Authentication

### Onboarding & Contextual Help
- **Default to zero upfront onboarding:** NN/g studies show feature-tour
  carousels raise perceived task difficulty. Replace tours with actionable
  first-use empty states, inline defaults, and point-of-need helper text.
- **When setup truly requires steps (`3–5` max):** Show progress (`Step 2 of 4`),
  focus on one decision per screen, explain *why* in `< 20` words, and provide
  explicit skip/exit controls (`"Skip for now"`).

### Permission Requests
- Never batch OS permission prompts on first launch. Trigger at the moment the
  feature is tapped using **[Permission] so you can [specific user task]**:
  `"Allow location access so you can find clinics near you."` (Ban empty
  reasons like `"to improve your experience"`.) Pair `[Allow]` with `[Not now]`.

### Authentication & Access Copy
- **Guest-first checkout/browse:** Never force account creation when browsing or
  buying can proceed first (`"Continue as guest"` / `"You do not need an account
  to check out"`).
- **Accessible Auth (WCAG 3.3.8):** Explicitly permit password manager paste and
  passkeys (`autocomplete="username"` / `"current-password"` / `"one-time-code"`).
  Do not write copy requiring users to memorize or transcribe puzzles.
- **Auth Errors & Security Balance:** Tell users `"Check your email address or
  reset your password"` when account-enumeration limits require generic errors,
  and `"Incorrect password. Reset password or try again."` only when rate-limiting
  permits specific feedback. Use plain terms (`"6-digit code"`, `"Sign in"`)
  instead of `"OTP"` or `"Auth"`.

### Notifications & Toggles
- **Push notifications:** Payload first (`Dana: "Running 10 min late."`), never
  `"You have a new notification! Open app to read."` Stay within safe visible
  lengths (**title 35–50 chars**, **body 80–120 chars**); summarize bursts
  (`"8 tasks due today"`).
- **Toggles & Settings:** Label toggles purely by their **ON state** (`"Send
  weekly summary"`), never `"Disable emails"` or `"Don't send..."`. State
  consequences in helper text (`"Videos play muted until you tap them"`).

---

## 7. AI Product Feature Microcopy

When designing or documenting generative/predictive AI interfaces:

- **Clear Disclosure & Action Verbs:** Label AI actors and outputs with concrete
  verbs (`"Drafted with AI"`, `"Suggested summary"`) so users distinguish
  machine synthesis from verified records.
- **Point-of-Decision Caveats:** Place specific verification reminders beside
  outputs rather than generic login disclaimers (`"Check dates and amounts
  against the attached PDF."`).
- **Blank-Slate Wayfinding:** Surround AI inputs with 3–5 contextual starter
  actions or fillable templates tied to screen data instead of empty `"Ask
  anything"` boxes.
- **Consent & Data Controls:** Separate service retention from model-training
  opt-in in plain toggles; label private sessions unmistakably (`"Private
  session: prompts are not saved or used for training"`).
- **Human-in-the-Loop Governors:** For multi-step or costly AI actions, write
  skimmable action plans (`"Will update 12 records"`), visible `Pause / Stop`
  labels, and explicit pre-commit verification copy before irreversible writes.
