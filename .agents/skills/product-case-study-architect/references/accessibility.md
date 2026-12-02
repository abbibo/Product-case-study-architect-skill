# Accessibility, Platform Ergonomics & Laws of UX

This module provides authoritative technical and ergonomic criteria for auditing repositories, evaluating UI quality, and crafting accessible portfolio outputs (**Layer 02 & Layer 03**).

---

## 1. W3C WCAG 2.2 Level AA Baseline

Per the World Wide Web Consortium ([w3.org/WAI/standards-guidelines/wcag](https://www.w3.org/WAI/standards-guidelines/wcag/)), WCAG 2.2 organizes conformance under **POUR** (**Perceivable, Operable, Understandable, Robust**), with Level AA serving as the standard benchmark across global regulations (ADA, Section 508, European Accessibility Act).

### Key Criteria to Inspect in Codebases & Portfolios

| Criterion | Requirement (WCAG 2.2 AA) | What to Inspect in Source Code |
|---|---|---|
| **1.1.1 Non-text Content** | Informative images/icons have descriptive text alternatives; decorative graphics use `alt=""` or `aria-hidden="true"` | `<img alt>`, icon-only `<button>` missing `aria-label` |
| **1.4.3 Contrast (Minimum)** | Normal text >= `4.5:1`; large text (>=18pt or 14pt bold) >= `3:1` | Design tokens, foreground/background pairs, disabled vs. readable placeholder text |
| **1.4.11 Non-text Contrast** | UI component boundaries, input borders, icons, focus rings >= `3:1` against adjacent colors | Custom checkboxes, toggles, ghost buttons, input borders |
| **1.4.4 / 1.4.10 Reflow & Resize** | Text scales up to `200%`; page reflows cleanly at `320px` CSS width without 2D scrolling | Hardcoded `px` heights on text cards, `overflow: hidden` clipping, `user-scalable=no` (violation) |
| **2.1.1 Keyboard & 2.4.7 / 2.4.11 Focus** | All interactive actions reachable by keyboard; focus visible (`>=3:1` contrast, not obscured by sticky headers/docks) | `<div onClick>` instead of `<button>`, `outline: none` without replacement `:focus-visible`, sticky nav overlap |
| **2.5.7 Dragging Movements** | Any drag interaction (sliders, Kanban, map pan, carousels) provides a single-pointer click/tap alternative | Drag-only carousels or reorder lists without Prev/Next or Up/Down buttons |
| **2.5.8 Target Size (Minimum)** | Interactive targets >= `24x24` CSS pixels (or adequate spacing exception) | Tiny `16x16` icon buttons, dense table row action icons, tight footer links |
| **3.3.1–3.3.4 Error Identification & Prevention** | Errors described in text (not color alone) with field association and clear correction guidance | Red borders without `aria-invalid`, `aria-describedby`, or helpful error copy |
| **3.3.8 Accessible Authentication** | Authentication avoids mandatory cognitive puzzle tests/CAPTCHA without passkey/password-manager/alternative support | Paste-blocking `onPaste={(e) => e.preventDefault()}` on password/OTP fields |
| **4.1.2 Name, Role, Value** | Custom widgets expose proper ARIA roles, states (`aria-expanded`, `aria-selected`), and live updates (`aria-live`) | Custom dropdowns, tabs, modals without focus trap or `role="dialog"` |

---

## 2. Platform Design Guidelines: Material Design 3 & Apple HIG

### Material Design 3 (Google — [m3.material.io](https://m3.material.io/))
- **Tonal Color Pairing**: Semantic surface/on-surface pairs (`primary` / `onPrimary`, `surface` / `onSurfaceVariant`) maintain automatic contrast across light and dark modes.
- **State Layers**: Consistent opacity overlays (`hover`, `focus`, `pressed`, `dragged`) visibly communicate interactive state changes beyond color shifts alone.
- **Touch Target Ergonomics**: `48x48 dp` minimum touch target bounds (even when the visible checkbox or icon is smaller), well above WCAG 2.2's `24px` floor.

### Apple Human Interface Guidelines (Apple — [developer.apple.com/design/human-interface-guidelines](https://developer.apple.com/design/human-interface-guidelines/))
- **Dynamic Type & Scaling**: Text styles adapt gracefully to user font-size preferences up through Accessibility sizes without truncation or broken containers.
- **Touch Target Ergonomics**: `44x44 pt` minimum comfortable tap area across iOS/iPadOS controls.
- **System Semantics**: Native VoiceOver accessibility labels, traits, and `Differentiate Without Color` / `Reduce Motion` system preferences respected cleanly.

---

## 3. Core Laws of UX for Decision Justification

When explaining *why* an interface decision works or fails in a case study, cite behavioral psychology accurately rather than hand-waving:

1. **Jakob's Law** (Jakob Nielsen): Users spend most of their time in *other* products and transfer mental models from them. Break conventions only when measured task value clearly outweighs relearning cost.
2. **Fitts's Law** (Paul Fitts): Acquisition time increases with distance and decreases with target size. Explains why primary mobile CTAs belong in thumb-reach bottom bars (`44–48px` tall) rather than tiny top-left links.
3. **Hick's Law** (William Edmund Hick): Decision time rises logarithmically with choice count and complexity. Supports progressive disclosure, smart defaults, and staged onboarding.
4. **Miller's Law** (George A. Miller): Working memory holds roughly `7 ± 2` chunks. Supports grouping dense forms (like `PPN`'s address/contact redesign), structured navigation categories, and scannable metric cards.
5. **Progressive Disclosure** (NN/g — [nngroup.com/articles/progressive-disclosure](https://www.nngroup.com/articles/progressive-disclosure/)): Defer secondary or complex configuration (e.g., `JOP`'s secondary KR-to-KR dependency chains) behind deliberate expansion so first-time workflows remain approachable while power needs stay accessible.

---

## 4. Accessibility Audit Checklist for Discovery Reports

Include an explicit accessibility summary inside every `repository-audit.md` and `case-study.md` covering:
- **Observed Implementations** (e.g., `prefers-reduced-motion`, semantic buttons, `aria-label` coverage, label-to-input `htmlFor` pairing)
- **Observed Gaps / Risks** (e.g., clickable `<div>` handlers, missing alt tags, low-contrast muted grays, missing focus styles, missing modal keyboard traps)
- **Scoped Remediation Priority** (Quick Token/Contrast Fixes vs. Structural Keyboard/ARIA Fixes)
