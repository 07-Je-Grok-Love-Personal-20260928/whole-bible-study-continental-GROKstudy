# v19 Progress (2026-12-31)

- [x] M1: Site-wide paragraph-level semantic annotator (`_build/para_mark.py`), 6 genuinely distinct 1-click annotation systems (+ off) in `🎨` panel, unified CSS/JS, editorial typography & breathing room polish, raw markdown fixes, full `build.py` clean pass (3,824/3,828 substantive `<p>` = 99.9%, 0 broken links, 198/198 verbatim quotes, 76/76 Liu verbatim 100.0%)
- [x] M2: Full verification suite (`check_v19.py` 72/72 WCAG ≥ 4.65:1 PASS, `check_contrast.py` 1,384 nodes min 6.42:1 0 fails, `check_mm.py` 0 errors, `check_overlap.py` 0 issues, `check_layout.py` wk390s + c1440 × night/dawn 0 issues, `check_verse.py` 532 checks, `perf9.py` gesture p95 16.7–16.8 ms 0 jank 0 lt) + 7 visual verification screenshots in `/workspace/wb/shots/v19/`
- [x] M3: Update `README.md`, push `main` + tag `v19-20261231` + GitHub Release, deploy Surge v19 + NEW Netlify v19, verify HTTP 200 & `?v=v19` on all 3 live hosts
