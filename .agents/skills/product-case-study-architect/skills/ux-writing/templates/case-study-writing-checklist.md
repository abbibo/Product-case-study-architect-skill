# UX Writing Checklists, Pre-Ship Gate & Quality Rubric

> Run this checklist before finalizing any UI microcopy, discovery audit, or
> Product Design case study (`Output A`, `Output B`, or `Output C`).

---

## Part 1 — 12-Question Pre-Ship Gate (Binary Pass/Fail)

A single **"Yes"** to any defect below sends that line back for an immediate
rewrite—never leave a footnote excusing weak copy:

1. **Preamble?** Does the sentence open with `"Here's your..."`, `"In this case study, I will..."`, or `"It is worth noting..."`? → *Delete opener; lead with the point.*
2. **Negative parallelism?** Any `"not just X — it's Y"`? → *Drop the negative half; state the positive fact.*
3. **UI em dash?** Any em dash (`—`) or en dash-as-em-dash inside shipped UI microcopy, or dramatic side-clause em-dash spam in body prose? → *Replace with period, comma, or clean phrasing (verbatim quotes excepted).*
4. **Promotional / AI adjective?** `"Seamless"`, `"effortless"`, `"intuitive"`, `"powerful"`, `"robust"`, `"cutting-edge"`, `"revolutionary"`, `"game-changing"`? → *Replace with observable behavior or measurable detail.*
5. **Wrong capitalization?** Title Case on a web button/label/nav item, mixed casing in sibling controls, or ALL CAPS? → *Standardize to sentence case.*
6. **Filler or copula avoidance?** `"In order to"`, `"serves as"`, `"is used to"`, `"basically"`, `"actually"`, `"successfully"`, or `"please"` in routine buttons? → *Use direct verbs (`to`, `is`, `<Verb> <object>`).*
7. **Generic closer or routine `!`?** `"Enjoy!"`, `"Happy exploring!"`, or exclamation marks on errors/routine saves? → *Remove or replace with specific next action.*
8. **Unverifiable claim or guessed number?** Any invented interview count, quote, metric lift, delete count, or failure cause not backed by input/evidence? → *Cut unconfirmed claims; use `<slot>` + `Needs:` in UI copy or mark as hypothesis in case studies.*
9. **Generic / blaming / unreadable UI pattern?** `"Submit"`, `"OK"`/`"Yes"`/`"No"` on real choices, `"Click here"`, `"Learn more"`, `"Are you sure?"`, `"Oops!"`, `"Something went wrong"`, `"Invalid input"`, placeholder-only label, or `"Nothing here yet."`? → *Apply surface formula (`Verb+object`, cause+fix, consequence+permanence).*
10. **Missing or spurious flow element?** Reversible delete given a modal instead of an Undo toast, or destructive flow missing confirmation? → *Align to Confirm/Undo/Nothing decision tree.*
11. **Context-free artifact or tool-list dump?** Persona/journey/screenshot missing *what changed*, or `"Process: Figma, Miro, Notion..."` without rationale? → *Add "So what?" and explicit trade-offs.*
12. **Hidden ownership or defensive apology?** Unclear `"I"` vs. `"we"` attribution, or `"Unfortunately we had no time for research"`? → *Separate personal ownership and reframe constraints as intentional choices.*

---

## Part 2 — Quick Role-Play & Scan Tests

- **Read-Aloud Role-Play (UI):** Read titles/body as the product and buttons/inputs as the user. Does the dialogue sound honest, specific, and human?
- **First-2-Words Scan Test (UI):** Read only the first 2 words of every button, link, nav item, and heading. Does the user still know where to click?
- **2-Minute Portfolio Scan Test (Case Study):** Read only `H1`, thesis `H2`s, metadata table, bold callouts, and image captions. Can a hiring manager grasp *Problem → Insight → Rejected Alternatives → Solution → Honest Status* cold?
- **Paragraph Density Check:** Confirm body paragraphs stay **2–4 lines (35–65 words)** with no wall of uninterrupted text > ~250 words.

---

## Part 3 — 100-Point UX Writing & Storytelling Evaluation Rubric

Use alongside `scripts/validate-case-study.py` to grade writing craft:

| Criterion | Max Pts | Full-Mark Standard |
|---|---:|---|
| **1. Designer Voice & Plain Language** | **20** | Sounds like a seasoned Product Designer; active voice, concrete nouns/verbs, 0 promotional fluff, natural sentence rhythm (avg <= 18–20 words). |
| **2. Scannability & Information Hierarchy** | **15** | Thesis-driven `H2`s, 2–4 line paragraphs, structured tables/callouts, front-loaded signal words, zero orphan galleries. |
| **3. Ownership & Constraint Honesty** | **15** | Explicit `"I"` vs. `"we"` responsibilities, active framing of messy constraints/compromises, zero defensive excuses, zero fabricated evidence/metrics. |
| **4. Research, Personas & Journey Precision** | **15** | Insights tie `Observation -> Evidence -> Implication -> Opportunity`; personas pass the Relevance Test (proto-personas marked); single-actor journeys/blueprints clear. |
| **5. Decision Rationale & Trade-Off Depth** | **15** | Pairs Strategic + Micro choices using Hook → Before → Decision & Rejections → After → Result; accurately cites UX laws/WCAG where relevant. |
| **6. Product Microcopy, IA & State Craft** | **10** | Evaluates or specifies clean nav labels, `verb + noun` CTAs, cause-specific errors, empty/loading/success/auth/AI states, and consistent glossary. |
| **7. Accessibility, Inclusive & i18n Hygiene** | **10** | Descriptive link/button labels, no sensory instructions, meaningful image `alt` text, spelled-out load-bearing negations (`cannot`), clean typography/layout safety. |
| **Total** | **100** | **Target: `>= 85 / 100`** *(Zero items failing Part 1 Binary Gate)* |
