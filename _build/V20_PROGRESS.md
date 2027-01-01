# v20 Progress (2026-12-31)

## Completed
- [x] M1: Fixed ALL visual clipping & rendering bugs from user screenshot:
  - Removed all diagonal linear-gradient(100-104deg) on inline spans; replaced with pure vertical (to bottom) fills + box-decoration-break: clone.
  - Scoped inline mark rules to span.must so blockquote.v.must renders as a clean, even card with zero stray background bar.
  - Guarded TERMS in _build/lib.py, _build/para_mark.py, and _build/conf_mark.py (zero false substring matches: 审判中保存 never splits on 中保, 约主前 never splits on 约, 基督徒 never splits on 基督).
  - Skipped tiny metadata footnotes (.bgnote, .bmeta, .meta, etc.) in _build/para_mark.py.
  - Upgraded Continental Reformed expert semantic annotator: 4,158/4,184 substantive <p> (99.4%) and 1,017/1,053 <li> (96.6%), 198 verbatim quotes 100%, Liu 76 chapters 100%.
  - Upgraded 🎨 panel to 10 genuinely distinct 1-click annotation systems (+ off): highlighter, pen, logic, flash, classic, prism, colorink, underline, sermon, pastel, off.
  - Verified 120/120 WCAG contrast samples >= 4.5:1 (min 4.58:1, 0 fails) and #tpanel 0 overflow on 390x620.
