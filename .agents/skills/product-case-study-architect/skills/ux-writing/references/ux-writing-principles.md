# UX Writing Principles, Content Design & Voice Governance

Content design is structural product design expressed through words. Rewriting
interfaces to be concise, scannable, and objective produced a **+124% measured
usability gain** in Nielsen Norman Group testing, whereas promotional hype cut
usability by **-27%**.

---

## 1. Empirical Ground Truth (How People Read Products)

- **Users scan; they rarely read word-for-word:** NN/g research shows **79% of
  users scan** and at most **28% of words** on a page are read during typical
  visits (16% read linearly).
- **First-two-words fixation:** Eyetracking shows scanners anchor on the left
  rail and absorb primarily the **first 2 words (~11 characters)** of headings,
  links, and menu labels. Anything buried at the end of a string is invisible.
- **Trust beats charm:** In NN/g's 4-industry tone study, **trustworthiness
  accounted for ~52% of user willingness to act and recommend**, while
  friendliness explained **~8%**. Casual-but-serious phrasing beat stiff formal
  copy on *both* trust (+0.3) and friendliness (+0.7). Never sacrifice clarity or
  trust to sound clever.
- **Point-of-need delivery:** Short-term memory holds ~20 seconds. Explanations
  placed upfront in carousels or footers are forgotten or skipped; place words
  directly beside the control or decision that needs them.

---

## 2. The Four Quality Standards & 4-Pass Editing Loop

Evaluate and edit every piece of UX copy in strict sequence (adapted from Torrey
Podmajersky's framework):

1. **Purposeful** — Does this text help the user finish their task or answer a
   real hesitation right now? If the screen makes sense without it, **delete it**
   instead of polishing it.
2. **Concise** — Cut filler, preambles, and redundant phrasing until every word
   earns its space. Front-load the signal word or action.
3. **Conversational** — Read the line aloud. Use natural spoken word order,
   standard articles/prepositions (avoid robotic telegraphic fragments), active
   voice, and everyday contractions (`it's`, `you're`—except load-bearing
   negations).
4. **Clear** — Remove jargon, ambiguous synonyms, and vague promises so there is
   zero doubt about what just happened or what happens next.

---

## 3. Cognitive Load & Linguistic Economy

Users bring a finite mental budget to any screen. Separate **intrinsic load**
(necessary thinking to make a real decision) from **extraneous load** (wording
friction you can eliminate):

- **Front-load outcomes:** `"To save a draft, select Save"` beats `"If you would
  like to save your work for later, click the button below."`
- **Cut parsing overhead:** Prefer positive statements (`"Use letters and
  numbers"`) over negative inversions (`"Don't use special characters"`).
- **Replace nominalizations with verbs:** `"make a payment"` → `"pay"`,
  `"perform an installation"` → `"install"`, `"provide notification"` →
  `"notify"`.
- **Kill empty qualifiers and padding:** Strip `"basically"`, `"actually"`,
  `"just"`, `"in order to"`, `"successfully"`, `"please"` (in routine actions
  and buttons), and `"there is / there are"`.
- **Offload memory and math:** Restate prior choices in confirmations (`Delete
  "Q3 Roadmap"?`) and state concrete limits (`"Until Jan 31, you can deposit
  $400 more"` beats `"Monthly deposit cap is $1,000"`).

---

## 4. Inventory First: Consistent Product Terminology

Before writing a single new string—or auditing a product for a case study—run an
inventory pass across source code, locale files (`locales/*.json`, `i18n`,
`*.strings`, `*.po`), and UI screens:

1. **Map one noun per domain object:** Pick `"workspace"` or `"project"` or
   `"account"`—never alternate `"Account"` in navigation and `"Profile"` in
   settings for the same entity. Align labels with legal and billing terminology
   in regulated domains.
2. **Map one verb per action:** If a table menu says `"Archive"`, the toast must
   say `"Project archived"`, not `"Moved to storage"`. Differentiate permanent
   `"Delete"` from reversible `"Remove"` (e.g., detaching a member from a team).
3. **Respect speaker perspective (never mix registers):**
   - **No pronoun** when the label stands clearly alone (`"Settings"`,
     `"Billing"`, `"Favorites"`).
   - **`you / your`** when the product speaks to the user (`"Your export is
     ready"`).
   - **`I / my`** only for controls the user notionally speaks (`"I agree to the
     terms"`, `"Remember my choice"`), or where `"My"` is the consistent
     product-wide convention. Never write `"Change your preferences in My
     Account"`.
   - **Avoid `"we"`** in system error/status strings (`"Couldn't save file"` beats
     `"We couldn't save your file"`), except when a real human team acts
     (`"We'll review your appeal within 2 business days"`) or owns a privacy
     commitment (`"We never sell your data"`).
4. **Evidence over taste:** Do not flag a deliberate, consistent brand voice
   choice as a bug during audits unless it breaks consistency, misleads users,
   blocks translation, or clashes with user stress/stakes.

---

## 5. Voice vs. Tone Governance

**Voice** is the product's stable character across every screen. **Tone** shifts
dynamically with the user's emotional state and action stakes:

> **Core Tone Law:** Tone moves *down* (calmer, plainer, more serious) as user
> stress or risk increases; tone moves *up* (warmer) only immediately after a
> meaningful user milestone.

### Defining a Product Voice (3-Step Method)

1. **Position on NN/g's 4 Voice Dimensions:**
   - Funny ↔ Serious
   - Formal ↔ Casual
   - Respectful ↔ Irreverent
   - Enthusiastic ↔ Matter-of-fact
2. **Write 3–5 Paired Qualifiers (`"<Trait> but not <Excess>"`):**
   - *"Direct but not blunt"* · *"Helpful but not chatty"* · *"Playful but never
     in error or billing paths"*.
3. **Build an Actionable Voice Chart** ([templates/voice-and-terminology-guide.md](../templates/voice-and-terminology-guide.md)):
   Map each principle to concrete copy levers—concepts emphasized, preferred vs.
   banned vocabulary, sentence length, grammar, punctuation, and Do/Don't pairs.

### Tone by User Moment

| Moment | User State | Tone Posture | Example |
|---|---|---|---|
| Routine workflow | Neutral, focused | Quiet, instructive, brief | `"Add a filter to narrow results"` |
| First run / blank slate | Uncertain, evaluating | Inviting, action-oriented | `"Import CSV contacts to start"` |
| Sensitive form (card/ID) | Cautious, anxious | Precise, reassuring beside input | `"Encrypted. We never store your card."` |
| Error / blocked path | Frustrated | Calm, blame-free, fix-first | `"Code expired. Request a new code."` |
| Waiting (`>= 2s`) | Impatient | Honest work label, rounded-up range | `"Exporting 3 of 12 files..."` |
| Destructive confirm | Deliberating risk | Serious, specific counts + permanence | `"Delete 14 tasks? This cannot be undone."` |
| Routine completion | Relieved | Short past-tense confirmation | `"Changes saved"` |
| Real user milestone | Proud | Warm, tied to user's outcome | `"First invoice paid"` |

### Humor & Celebration Gates

- **Humor Gate (all 3 must pass):** (1) Zero money, data, health, or work at
  risk; (2) User is idle or just succeeded (never blocked); (3) Deleting the joke
  leaves the message 100% clear. High-frequency daily copy stays plain.
- **Celebration Gate (all 4 must pass, Intuit):** (1) The *user* achieved
  realized value (not product self-congratulation like `"Signed up
  successfully!"`); (2) Infrequent milestone; (3) Cannot backfire emotionally;
  (4) Words and punctuation (`<= 1` exclamation mark max) match achievement scale.

---

## 6. Validating Copy With Real Users

When recommending copy validation in a design case study (without fabricating
results):

- **Read-Aloud Role-Play (Immediate Sanity Check):** Speak titles/body as the
  product and buttons/inputs as the user. `"Discard draft?" → "Keep editing"`
  sounds natural; `"Are you sure?" → "OK"` fails immediately.
- **Cloze Test (Comprehension):** Remove every 6th word; users fill blanks.
  Average **>= 60%** accuracy indicates comprehension.
- **Highlighter Test (Clarity Localization):** Users highlight green (clear/useful)
  and blue (confusing/unnecessary) to pinpoint exact sentences to rewrite.
- **Naming Interviews (`3–5` users):** *"What would you expect this button or
  section to be called?"* uncovers user vocabulary vs. internal engineering names.
- **A/B Copy Tests (`n >= 20` minimum):** Reserve for high-impact headlines or
  CTAs with distinct structural hypotheses, never trivial synonym swaps.
