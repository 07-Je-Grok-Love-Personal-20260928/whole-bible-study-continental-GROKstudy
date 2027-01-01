# v16 (2026-12-31) Progress

- [x] M1: Top-bar brand removed -> bottom footer; GROUPS renamed/reordered (1=66, 2=全景 2.1..2.8, 4=文体 + 4.6 prophetic-genre.html, 7=资料 + 7.2 sitemap.html + 7.3 guide.html)
- [x] M1: Homepage top hero + 3 TL;DR cards moved to bottom appendix
- [x] M1: Fixed 66-book memory map navigation (goTo filter-reset, settle fix, recall exclusion, same-page hash handling, arrival flash)
- [x] M1: All 66 books restructured: 全景要义·刘道顺 moved immediately before 相关书卷·跨卷连接; removed 认信一句（逐字） label and ·逐字 suffix
- [x] M1: Fetched ISA.20 RCUV 2010 (missing=6, 99.94% coverage); build.py 0 errors, 27903 links 0 broken, Liu 100%, 198 verbatim quotes
- [x] M2: Full verification passed:
  - check_v16.py: Req 1–4 PASS (66/66 map links + filter-reset + 5 modes, 66/66 books order + clean labels)
  - check_contrast.py: 1296 Mermaid nodes across 21 pages x 8 themes, min 6.42:1, 0 failures
  - check_mm.py: all memory maps (incl. proph_g 12 tiles, sitemap7 38 tiles) 0 failures
  - check_overlap.py: 0 issues (fixed prophetic-genre hero() empty-box)
  - check_layout.py: 12 real-device profiles (wk375..c1920) TOTAL {} (0 failures)
  - check_verse.py: 550 checks, 0 problems
  - perf9.py (4x CPU throttle m390): p95 = 16.7–16.8ms
  - Fixed duplicate h2 Chinese numerals in prophetic-genre/sitemap/guide; captured 7 verification screenshots in /workspace/wb/shots/v16/
- [ ] M3: Git tag/release + GitHub Pages + Surge v16 + Netlify v16 + live HTTP 200 verification
