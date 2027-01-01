# v18 (2026-12-31) Progress Log

## Completed
- [x] M1: Completely redesigned `1.2 66卷速查总表` (`books-matrix.html`) — zero wide tables, 10-genre grouped responsive card matrix (1/2/3 cols), live OT/NT tabs + 10 genre pills + instant search + live match count.
- [x] M1: Ground-up overhaul of site-wide annotation system — 6 semantic roles (`mk-thesis`, `mk-christ`, `mk-cov`, `mk-logic`, `mk-def`, `mk-warn`), cross-`<sup>` verbatim-safe matching in `_build/conf_mark.py`, zero filler-word boxes, diverse visual encodings (font size, soft tint, ink color, dotted/hairline/double/wavy underlines).
- [x] M1: Added 4 user-selectable annotation color palettes (`fresh`, `warm`, `jewel`, `ink`) inside top-right `🎨` panel with `localStorage` persistence and 0-FOUC head init.
- [x] M2: Full build & verification (`build.py`, `check_v18.py`, `check_contrast.py`, `check_mm.py`, `check_overlap.py`, `check_layout.py`, `check_verse.py`, `perf9.py`) + 6 visual verification screenshots in `/workspace/wb/shots/v18/`.
- [x] M3: Updated `README.md`, commit, tag `v18-20261231`, GitHub release, and 3-platform deployment (GitHub Pages + Surge v18 + Netlify v18).
