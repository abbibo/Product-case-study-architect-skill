# Accessibility, Plain Language, Layout Hygiene & Localization

Accessible UX writing ensures everyone—including screen-reader users, keyboard
and voice-control users, people under high cognitive stress, non-native
speakers, and users zooming to 200%—can read and act without ambiguity.

---

## 1. Screen Reader & Assistive Tech Copy (WCAG 2.2 AA)

- **Links survive out of context (WCAG 2.4.4):** Screen readers list page links
  alphabetically without surrounding sentences. Front-load the destination
  (`"Read privacy policy"`, `"View invoice INV-204"`), never `"Click here"`,
  `"Read more"`, or duplicate `"Learn more"` labels pointing to different pages.
- **No sensory or positional instructions (WCAG 1.3.3):** Never write `"Click
  the green button below"` or `"See sidebar on the right"`. Color fails for
  color-blind users (~350M globally), `"right/below"` breaks on mobile reflow, and
  `"click"` excludes touch/voice users. Name the control: `"Select Save
  changes"`.
- **Action-oriented accessible names (WCAG 4.1.2 / 2.5.3):**
  - Icon-only buttons use the action verb (`aria-label="Close dialog"`,
    `"Delete invoice"`), never the glyph name (`"X"`, `"Trash icon"`).
  - Visible labels must appear inside `aria-label` so voice-control commands
    (`"Click Save"`) succeed.
- **Programmatic field & error association (WCAG 3.3.1 / 3.3.2):**
  - Pair `<label for>` with `aria-describedby` pointing to the inline error and
    hint, plus `aria-invalid="true"` on failing fields.
  - Prefix field errors visually or with `.sr-only` `"Error:"` so screen readers
    announce error state immediately, never relying on red borders alone.
- **Live-Region Announcement Ladder:**
  1. Focus moves into target (opened modal, first invalid input) → focus change
     is the announcement.
  2. Tied to a control (field error, live char count) → `aria-describedby`.
  3. Non-urgent update (`"Changes saved"`, `"12 results loaded"`, `aria-busy`
     completion) → `role="status"` (`aria-live="polite"` + `aria-atomic="true"`),
     rendered in a persistent container.
  4. Urgent form-wide failure or session timeout → `role="alert"`
     (`aria-live="assertive"`). **Never steal keyboard focus onto a toast.**
- **Alt text by purpose (WCAG 1.1.1):**
  - Informative UI screenshot: name screen, state, and proof (`"LedgerFlow
    approvals queue showing aging badge and open review drawer"`).
  - Decorative icons/ornaments: `alt=""` or `aria-hidden="true"`. Never start
    with `"Image of..."` or `"Screenshot of..."` in `alt` when redundant.

---

## 2. Plain Language, Readability & Inclusive Wording

### Comprehension & Reading-Level Benchmarks
- **Sentence comprehension curve:** `<= 8 words` achieves ~100% comprehension;
  `<= 14 words` achieves ~90%; `25+ words` causes sharp drop-off.
- **Target length by UI element:**
  - Buttons / CTAs: `1–3 words` (max `4`, `15–25 chars`)
  - Page / section headings: `3–7 words` (`30–55 chars`)
  - Inline validation errors: `5–12 words`
  - System errors (cause + fix): `12–18 words`
  - Instructions / helper text: `<= 14–20 words`
  - Case study body prose: `12–20 words/sentence`, `2–4 lines` (`35–65 words`)
    per paragraph
- **Reading level targets (Flesch-Kincaid):**
  - Consumer / public tools: **7th–8th grade** (`"use"` not `"utilize"`, `"buy"`
    not `"purchase"`, `"end"` not `"terminate"`).
  - Professional / B2B SaaS: **9th–10th grade** (domain terms permitted once
    defined or shared by the target role).

### Inclusive & Device-Agnostic Writing
- **Gender-neutral language:** Use singular `"they/them"`, roles (`"Subscribers
  can..."`), or plural phrasing instead of `"he/she"`; replace gendered job
  titles.
- **Input-neutral verbs:** Use `"Select"` when pointer and touch both apply,
  `"Tap"` on mobile-only views, `"Click"` only when pointer-exclusive.
- **Spell out load-bearing negations (GOV.UK finding):** Users frequently misread
  contracted negative safety warnings (`"can't"` read as `"can"`). Use
  contractions for normal flow (`"it's"`, `"you're"`), but write `"This cannot
  be undone"` and `"Do not share this key"` in critical warnings.
- **Avoid idioms, sports metaphors, and regional holidays:** Non-native speakers
  and translation engines stumble on `"hit the ground running"`, `"ballpark"`,
  or `"home run"`.

---

## 3. Mechanics Defaults (Cross-System Baseline)

Apply consistently across every screen unless a platform guide (`Apple HIG`
native iOS/macOS alert/menu titles) or brand guide overrides:

| Element | Default Rule | Why |
|---|---|---|
| **Capitalization** | **Sentence case** everywhere (`Save changes`, `Team settings`) | Faster scanning, keeps proper nouns clear, zero ambiguity |
| **ALL CAPS** | **Banned** (except acronyms like `PDF`, `API`, `WCAG`) | Destroys word shape; screen readers may spell letters out |
| **Periods** | Omit on headings, buttons, labels, single fragments; use on 2+ sentences | Reduces visual clutter during scanning |
| **Exclamation marks** | Budget **0** in routine UI/errors; max `1` on major user wins | Prevents shouting and emotional fatigue |
| **Ampersands (`&`)** | Spell `"and"` (except legal brand names) | Cleaner screen-reader output and translation |
| **Numerals** | Always use numerals in UI copy (`"3 new tasks"`, even `1–9`) | Numerals act as visual scan anchors |
| **Dates & times** | Spelled month (`"Jan 24, 2026"`), never `01/02/2026`; `"7 am–10 pm"` | Eliminates `MM/DD` vs. `DD/MM` locale collisions |
| **Timestamps** | Relative (`"2 hours ago"`) for live feeds; absolute for audit records | Signals recency vs. permanent traceability |
| **Em dashes (`—`)** | **Zero** in UI microcopy; use periods, commas, or short sentences | Single em dashes read as AI-generated in short UI strings |

---

## 4. Where Copy Meets Layout & Internationalization

Copy fails if layout breaks it at `320px` width, `200%` text zoom, or in German:

- **Eliminate headline & toast orphans:** No single word stranded alone on a
  final line. Pair CSS `text-wrap: balance` (headings `<= 4–6` lines) and
  `text-wrap: pretty` (body blocks) with concise rewording—never insert manual
  `<br>` tags into stored strings.
- **Glue inseparable pairs at render time:** Keep number + unit (`"3 MB"`,
  `"10 min"`), currency (`"$100"`), and dates (`"Jan 24"`) together via
  `white-space: nowrap` wrappers (with narrow-screen fallback), avoiding raw
  `&nbsp;` pollution inside translation strings.
- **Line measure for comprehension:** Keep prose blocks to **`45–75` characters
  per line** (`max-inline-size: 30–40rem`), left/start-aligned (`text-align:
  start`). Center only 1-line hero statements or short empty-state headers.
  Never justify web prose.
- **Truncation is the last resort:** Rewrite shorter or wrap first. Never
  truncate button labels, page titles, or shared-prefix table rows (`"Report
  2026..."`). Where space forces truncation (`filenames/IDs`), use **middle
  truncation** (`"quarterly-...-v2.pdf"`) and require an accessible on-page
  reveal control (never rely on hover-only `title` attributes).
- **Budget 2–3x expansion for translation (W3C / IBM data):**
  - `<= 10` English chars expand **200–300%** (e.g., `"Views"` → 2.8–3x in
    German/Italian).
  - `11–30` chars expand **160–200%**.
  - CJK languages often *shrink* (~0.8x) and require `>= 12px` text, `~1.7`
    line-height, and no synthetic italics.
- **Write whole translatable messages:** Use ICU MessageFormat (`=0`, `one`,
  `other`) and `Intl.NumberFormat / DateTimeFormat / ListFormat`. Ban string
  concatenation (`"You have " + n + " files"`) and `(s)` plural hacks
  (`"1 item(s)"`). Isolate mixed-direction user strings with `<bdi>` or
  `dir="auto"`.

---

## 5. Honesty Limits for Visual vs. Code Reviews

When auditing screenshots or static mockups for a UX case study:
- **Assessable visually:** Contrast risk, font scale, visible vs. placeholder-only
  labels, color-only status indicators, target spacing, error copy quality, and
  layout measure.
- **Requires code or live browser verification:** Actual computed hex contrast,
  keyboard focus order, `aria-label` / `aria-describedby` / live-region wiring,
  `alt` text, 320px reflow, and 200% zoom behavior. State clearly what was
  verified in code/live preview vs. inferred visually.
