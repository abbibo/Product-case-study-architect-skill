# UI States, Flows & Microcopy Drafting Templates

> Fill these templates in **Write Mode** for product designs or case study
> Solution / Edge-State specs. **Zero-Guessing Rule:** If product data (counts,
> reversibility, failure causes) is not confirmed, keep `<slot>` markers and
> record questions on the `Needs:` line.

---

## 1. Navigation Labels & Primary CTAs

- **Top / Sidebar Navigation (Bare Nouns, Parallel Grammar):**
  - `[<Item 1>]` · `[<Item 2>]` · `[<Item 3>]` · `[<Item 4>]`
- **Primary Action Button (`Verb + object`, 1–3 words, sentence case):** `<Verb object>`
- **Click Trigger (Optional hesitation reducer beside CTA):** `<e.g., No card required · Cancel anytime>`
- **Descriptive Out-of-Context Link:** `<Action/destination, e.g., View invoice approval rules>` *(never "Learn more" or "Click here")*

---

## 2. Form Field & Cause-Specific Validation

- **Visible Field Label (Sentence case, no colon):** `<Field label>`
- **Required / Optional Marker:** `<Required `*` / (optional)>`
- **Persistent Helper Text (Upfront format rule / benefit reason):** `"To <user benefit>, enter <format>."`
- **Placeholder (Example format only—never replaces label):** `"<e.g., name@company.com>"`
- **Inline Errors by Sub-Cause (No blame, mirrors field label):**
  - *Blank:* `"Enter <field label>."`
  - *Format sub-cause 1:* `"<Field> is missing <specific requirement>."`
  - *Format sub-cause 2:* `"<Field> must be <exact constraint>."`
- **Live-Region / ARIA Pairing:** `aria-invalid="true"` + `aria-describedby="<field-id>-error"` + `.sr-only` `"Error:"` prefix.

---

## 3. Empty, Loading & Success States

### Empty State (`<First-use / User-cleared / No results / Permission>`)
- **Headline:** `"No <items> yet."` *(or `"All caught up."` / `"No <items> match '<query>'."`)*
- **Support Line (1 sentence max):** `"<Why empty + what action populates or fixes it>."`
- **Primary CTA (Only if genuine action exists):** `[<Verb object>]`
- **Needs (if missing):** `<What belongs in this view and what first action creates it?>`

### Loading & Async Progress
- **2–9s Wait:** `"<Present-progressive verb> <object>…"` *(e.g., `"Loading approvals…"`)*
- **>= 10s Wait (Determinate required):** `"<Verb>-ing <x> of <total> <items>… About <rounded-up range> remaining."`
- **Pending Button State:** Keep label visible beside spinner + `aria-disabled="true"` (`"<Verb>-ing…"`)

### Success / Undo Toast (`role="status"`)
- **Routine Confirmation:** `"<Object> <past-tense verb>."` *(no `"successfully"`, no `!`)*
- **Reversible Action Toast (`>= 10s` visible):** `"<Object> <past-tense verb>."` + `[Undo]`

---

## 4. Error & Destructive Confirmation Flows

### System / Detour Error (`role="alert"` or inline banner)
- **Title (if modal/banner):** `"Couldn't <action object>"`
- **Body:** `"<What failed> because <specific cause>. <Concrete recovery step>. <Sensitive reassurance if payment/data>."`
- **Recovery CTA:** `[<Retry or fix action>]`
- **Needs (if missing):** `<What technical or validation condition triggers this failure?>`

### Destructive Confirmation (Irreversible / High-Risk Only)
- **Dialog Title (Question with named object):** `"<Verb> '<item name>'?"`
- **Consequence Body:** `"This <removes/deletes> <exact consequence and <n> items>. <This cannot be undone / reversibility>."`
- **Verb-Echo Buttons (No pre-focused destructive default):** `[Cancel]` (or `"Keep <object>"`) / `[<Verb> <object>]`
- **Catastrophic Type-to-Confirm Field (Account / Workspace / Repo):** `"Type '<exact-name>' to confirm."`
- **Needs (if missing):** `<How many <items> are removed, who loses access, and is deletion permanent?>`

---

## 5. Onboarding, Permissions & Auth Copy

- **Just-in-Time Permission Prompt:**
  - **Headline:** `"Allow <permission> to <specific task>"`
  - **Body:** `"<Concrete feature benefit — never 'to improve your experience'>."`
  - **Actions:** `[Allow <permission>]` / `[Not now]`
- **Auth Form & Error Copy:**
  - **Sign-in CTA:** `"Sign in"` *(use `"Continue without an account"` when guest flow exists)*
  - **Auth Error (Rate-limited / non-enumerating):** `"Check your email and password, or reset your password."`
  - **2FA Label:** `"6-digit verification code"` *(not `"OTP"`, allow paste)*

---

## 6. AI Feature Trust & Wayfinder Copy (When Applicable)

- **Disclosure Label:** `"<Actioned> with AI"` *(e.g., `"Drafted with AI"`, `"Suggested categories"`)*
- **Point-of-Decision Caveat:** `"AI can miss edge cases. Verify <specific fields> against <source> before <final action>."`
- **Contextual Prompt Starters (3–5 chips):** `["<Action tied to current document/data>", ...]`
- **Action Plan / Verification Gate:** `"Before running: will <action> <n> <items>. [<Pause / Review / Approve>]."`
- **Privacy / Training Control Toggle:** `"Allow anonymized prompts to improve models"` *(opt-in default off; separate from history retention)*
