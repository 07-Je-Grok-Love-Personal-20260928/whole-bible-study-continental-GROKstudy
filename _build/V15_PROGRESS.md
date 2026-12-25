# v15 Progress (2026-12-25)

## Milestone 1 (DONE)
- Fixed light-theme Mermaid SVG contrast globally in `_build/merpre.py` (HSL pastel remapping for dark fills + crisp borders + `#1a1d2e` text in `.ml`, `#f4f6ff` text in `.md`) and `assets/css/app.css` (mindmap `.section-root` override).
- Fixed orphan line wrap in `covenant.html` (`旧约施行`).
- Wrote & ran `_build/check_contrast.py`: 1,032 visible Mermaid SVG nodes across 18 pages x 8 themes (dawn, sakura, sepia, spring, jade, amber, night, contrast) -> **0 failures, min ratio 6.42:1**.
- Moved ALL `legend_mini()` / `legend_box()` color-coding bars & legends across all 110+ pages into the bottom `#srcnote` («📚 出处与说明») section via `lib.py` `provsec()`; also moved top-of-page helper/usage notes in `p_creeds.py`, `p_life.py`, and `p_stats.py` into `prov()`.
- Verified `build.py` passes (0 broken links, Liu 76 chapters 100%, 0 `lgmini`/`legendbox` before `#srcnote`).

## Milestone 2 (NEXT)
- Add new 9th topic group `topics-church.html` («第九组 · 教会、救恩与末世») with 4 deeply written Continental Reformed topics (教会与圣礼、基督的三重职分、救恩次序、末世论与新天新地), integrated into `topics.html`, nav, TOC, memory maps, and cross-links.
- Fetch any newly cited RCUV 2010 chapters from FHL.

## Milestone 3 (NEXT)
- Full verification suite (contrast, memory maps, overlap Chromium/WebKit, 12-profile layout, verse popover, interaction, perf9 smoothness) + light-theme & desktop/mobile screenshots + deploy to GitHub Pages, Surge v15, Netlify v15 + GitHub release.
