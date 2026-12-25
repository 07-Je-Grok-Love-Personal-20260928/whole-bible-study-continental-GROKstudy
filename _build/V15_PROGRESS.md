# v15 Progress (2026-12-25)

## Milestone 1 (DONE — commit 2a3c426)
- Global light-theme Mermaid SVG contrast fix + all legends/notes moved to bottom `#srcnote`.

## Milestone 2 (DONE — commit 52e8ddd)
- Added 9th topic group `topics-church.html` (4 deep Continental Reformed topics, 32,763 visible chars, `church16` 5-mode memory map), upgraded `topics.html` to 9 groups / 31 topics, fetched `EXO.30.json` RCUV 2010 (missing=6, 99.94%), updated `README.md`.

## Milestone 3 (DONE)
- Fixed 360px `creeds.html` `.srcft` clip-x, `topics-church.html` memo chip `span.bvr` narrow-stack, Mermaid `foreignObject` line-height clipping, and escaped `<a>` in `topics.html` 读法 card.
- All checks passed:
  - `build.py`: 193 verbatim quotes, 26,211 links (0 broken), 50 Mermaid SVGs, Liu 76 chapters 100%, RCUV missing=6 (99.94%).
  - `check_contrast.py`: 1,192 visible Mermaid SVG nodes across 19 pages x 8 themes -> **min 6.42:1, 0 failures**.
  - `check_mm.py`: 120 mode-checks across `wk390`, `a360`, `c1440` -> **0 issues**, all maps fit on 1 phone screen.
  - `check_overlap.py`: Chromium (360/390/768/1440) & WebKit (390/1440) -> **0 issues**.
  - `check_layout.py`: ALL 12 device profiles (incl. mobile Edge iOS/Android & `wk390s`) on `dawn` -> **0 issues**.
  - `check_verse.py`: 145 checks across `wk390`, `a360`, `c1440` -> **0 problems**.
  - `check_ix.py`: 124 interaction checks -> **0 issues**.
  - `perf9.py` (m390, 4x CPU throttle): gesture scroll p95 16.7–16.75 ms, 0 jank, 0 long tasks on all tested pages.
- Captured & visually verified 8 screenshots in `/workspace/wb/shots/v15/`.
