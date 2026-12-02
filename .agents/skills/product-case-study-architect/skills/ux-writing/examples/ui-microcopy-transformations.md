# UI Microcopy Before/After Transformations

Practical examples applying **Check 1** (AI tells), **Check 2** (element
rules), `<slot>` + `Needs:` zero-guessing, and 4-Standard scoring (`0–10`).

---

## 1. Payment & Checkout Error (Strip Mode + Score)

- **Before:** `"Oops! Something went wrong while processing your payment. Please try again later!"`
  - *Score:* Purposeful `2/10`, Concise `4/10`, Conversational `4/10`, Clear `2/10` (**3/10**)
- **After (Cause Provided):** `"Payment failed because your card was declined. Check your card details or use another method. Your card was not charged."`
  - *Score:* Purposeful `9/10`, Concise `9/10`, Conversational `9/10`, Clear `9/10` (**9/10**)
- **After (Cause Missing — Slot Form):** `"Payment didn't go through because <cause>. <Fix for that cause>. Your card was not charged."`
- **Removed:** Apology with no fact, routine exclamation mark
- **Rule:** Error must state what failed, why, and how to recover
- **Needs (if cause missing):** `What billing or validation condition caused the payment failure?`

---

## 2. Destructive Confirmation Dialog (Verb-Echo & Slots)

- **Before:** `"Are you sure? All your data will be permanently deleted!" [Yes] [No]`
- **After:**
  - *Title:* `Delete "Q3 Roadmap"?`
  - *Body:* `This removes the project and all <n> <items> inside it. <Whether deletion can be undone>.`
  - *Buttons:* `[Cancel]` `[Delete project]`
- **Removed:** Unnamed consequence, generic `"Yes/No"` assent labels
- **Rule:** Confirmation names object, count, permanence, and repeats `verb + object`
- **Needs:** `What items does a project hold, how many are inside it, and can deletion be undone?`

---

## 3. First-Use Empty State (Zero AI Tells, Yet Failed Element Rule)

- **Before:** `"Nothing here yet."`
- **After (Product Context Known):** `"No invoices yet. Upload a vendor PDF to start approvals."` + `[Upload invoice]`
- **After (Context Missing — Slot Form):** `"No <items> yet. <Action that adds the first one>."` + `[<Verb object>]`
- **Rule:** Empty state must name what belongs in the space and the single action that fills it (`Removed:` omitted because zero AI tells triggered)
- **Needs (if missing):** `What belongs in this view, and what single action populates it?`

---

## 4. Button vs. Tooltip Ambiguity (Inferred Type Split)

- **Before:** `"Save changes"` *(element type omitted)*
- **Type:** Is this a **button** or the **tooltip on a Save changes button**?
  - As a **button**, it passes (`verb + object`, sentence case, clear outcome).
  - As a **tooltip**, it fails by repeating its own label; if the button label is already self-explanatory, remove the tooltip or describe its extra behavior (`"Saves changes to the live workspace"`).

---

## 5. Form Validation & Accessible Auth

- **Before:**
  - *Placeholder:* `"Enter your email (e.g. name@domain.com)"` *(no visible `<label>`)*
  - *Error:* `"Invalid email"`
  - *Password hint (shown only after failed submit):* `"Error: Password must be 8+ chars with symbols & cannot fail checks!"`
- **After:**
  - *Visible Label:* `Email address` · *Placeholder:* `name@company.com`
  - *Inline Errors (cause-specific):* `"Email is missing @"` / `"Enter your email address"`
  - *Upfront Password Checklist:* `"Use at least 8 characters including a letter and a number"`
  - *2FA Field:* `6-digit verification code` *(paste enabled; never `"OTP"`)*

---

## 6. Loading State & Undo Toast

- **Before:** `"Loading... Please do not refresh this page!"` → `"Your project has been successfully archived!"`
- **After:**
  - *Loading (`2–9 s`):* `"Loading invoices…"` *(or `"Uploading 3 of 12 files… About 1 minute left"` for `>= 10 s`)*
  - *Success / Undo Toast (`>= 10 s`, `role="status"`):* `"Project archived."` `[Undo]`
- **Removed:** Preamble (`"Your X has been"`), `"successfully"`, routine exclamation mark, `"Please do not refresh"` instruction
- **Why it works:** Reversible actions act immediately with Undo instead of modal friction, and loading copy tracks the exact work.

---

## 7. Navigation Labels & Toggle Controls

- **Before (Mixed Grammar & Negative Toggle):**
  - *Tabs:* `My Profile` | `Manage Invoices` | `View Approvals` | `Settings`
  - *Toggle:* `"Don't send weekly email digest"`
- **After (Parallel Bare Nouns & ON-State Toggle):**
  - *Tabs:* `Profile` | `Invoices` | `Approvals` | `Settings`
  - *Toggle:* `"Send weekly invoice summary"`
- **Why it works:** Front-loads scannable nouns without speaker-register drift (`"My"` vs. none) and eliminates double-negative mental math on toggles.

---

## 8. Permission Prompt & AI Feature Disclosure

- **Permission Before:** `"'CareLoop' would like to send you notifications to improve your experience."`
- **Permission After:** `"Allow notifications so you get daily dose reminders and snooze updates."` `[Allow notifications]` `[Not now]`
- **AI Feature Before:** `"Magic AI Assistant ✨ — Click here to let our cutting-edge AI seamlessly handle your report!"`
- **AI Feature After:** `"Draft summary with AI"` *(button)* + `"Drafted with AI. Verify dates and totals against the attached invoice before approving."` *(point-of-decision caveat)*
