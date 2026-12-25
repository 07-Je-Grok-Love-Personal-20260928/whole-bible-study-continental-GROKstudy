# v15 Progress (2026-12-25)

## Milestone 1 (DONE — commit 2a3c426)
- Global light-theme Mermaid SVG contrast fix (`_build/merpre.py` HSL pastel remapping + `assets/css/app.css` mindmap `.section-root`).
- Moved ALL `legend_mini()` / `legend_box()` across all 110+ pages + top/bottom helper notes in `p_creeds.py`, `p_life.py`, `p_stats.py`, `p_forms.py` to bottom `#srcnote`.

## Milestone 2 (DONE)
- Added 9th topic group `topics-church.html` («第九组 · 教会、救恩与末世»): 4 deeply written Continental Reformed topics (教会与圣礼、基督的三重职分、救恩次序、末世论与新天新地), **32,763 visible chars**, 4 Mermaid diagrams, 8 comparison tables, 16-tile 5-mode icon memory map (`church16`).
- Upgraded `topics.html` hub to 9 groups / 31 topics (**6,942 visible chars**) + 31-tile memory map, synced top nav & TOC, added cross-links from `covenant.html` and `forms.html`.
- Fetched `EXO.30.json` RCUV 2010 from FHL -> missing verses = 6 (99.94% coverage).
- Updated `README.md` for v15 (2026-12-25).
- `build.py` clean: 193 verbatim quotes, 26,211 links (0 broken), 50 Mermaid SVGs, Liu 76 chapters 100%.

## Milestone 3 (IN PROGRESS)
- Verification suite: `check_contrast.py`, `check_mm.py`, `check_overlap.py` (Chromium & WebKit), `check_layout.py` (12 profiles), `check_verse.py`, `check_ix.py`, `perf9.py`.
- Screenshots in `/workspace/wb/shots/v15/` + visual inspection.
- Deploy to GitHub Pages, Surge v15, Netlify v15 + GitHub release `v15-20261225`.
