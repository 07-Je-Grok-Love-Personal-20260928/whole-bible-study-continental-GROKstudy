# v25 (2027-01-02) Progress & Verification Log
- Deleted author overview chart section from `bible-authors.html` & renumbered sections `一、二、三`.
- Moved all hero explanatory blurbs (`overview-66.html`, `bible-authors.html`, `bible-charts-60.html`, `overview-visuals.html`) to bottom `#srcnote`.
- Redrew all 60 knowledge-base Bible charts + 4 Continental Reformed master charts (64 total, `图 01`–`图 64`) as native vector SVG/HTML/CSS with 0 `<img>` tags, 16-theme support, and 1-click fullscreen focus modal; removed legacy raster `assets/img/charts60/`.
- Unified all 8 navigation groups to start at `X.1` (`2.1`–`2.11`), 100% synced across topbar, sidebar, breadcrumbs, and `sitemap.html`.
- QA: 133 HTML pages, 37,905 links (0 broken), 18,015 clickable verse refs, 198 verbatim confessional quotes, 76 Liu Daoshun chapters 100% verbatim; `check_v25.py` / `check_mm.py` / `check_overlap.py` all exit 0; mobile 390px 4x CPU gesture p95 = 16.7–16.8ms (0 jank).
