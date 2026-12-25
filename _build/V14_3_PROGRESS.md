# v14.3 progress — deepen topics-redemptive + O(1) scroll perf + hub polish
Date: 2026-12-24 · Version: v14.3
Parent: v14.2-20261223 (main a61a155, tag stays). User t33u: 救赎史主线页内容继续加深，继续完成所有可以的优化，检查确定没问题交付。

## Visible <main> text chars (tags/style/svg/whitespace stripped)
- topics-redemptive.html: 20104 -> 35002 (+14898)
- topics.html: 5815 -> 6190 (+375)
- topics-people.html: 48090 -> 48090

## Checkpoints
- [x] Root-caused & fixed ~65ms (redemptive) / ~27.5ms (people) mobile 4x scripted scroll long task: O(1) chrome-only .navhid + cached scrollHeight (both -> 0ms LT, p95 16.7ms)
- [x] Deepened all 5 topics in topics-redemptive.html (_build/topics_v143_redemptive.py): +20 deep cards, +10 stories, +10 hard clarifications, +4 deep comparison tables, +4 Mermaid diagrams
- [x] Polished topics.html hub (以马内利轨迹 & 三职 cards) & bumped v14.3 / 2026-12-24 / README.md
- [x] Fetched 4 RCUV chapters from FHL (EXO.10, NUM.8, PSA.41, ISA.50); build.py exit 0 (193 quotes, 25552 links 0 broken, Liu 76 100%, RCUV missing=6)
- [ ] Full checks: check.py, check_ix.py, check_overlap.py, check_layout.py (12 profiles), check_verse.py, check_mm.py, perf9.py
- [ ] Screenshots in /workspace/wb/shots/v14_3/ + visual inspection
- [ ] Tag v14.3-20261224 + GitHub release + GH Pages + Surge v14.3 + NEW Netlify v14.3 + HTTP 200 verification

## Final release (2026-12-24 evening PT)
- build.py exit 0: verified short quotes 193; links checked 25552, broken 0; Liu verbatim 76 chapters 100.0%; RCUV needed 10241, embedded 10235, missing 6 (99.94%). No CNAME in repo.
- Release commit af67b97 "v14.3: release prep — O(1) scroll-padding, closed-details layout-shift fix, build" (assets/js/app.js, assets/css/app.css, sources.html). Build also rewrote RCUV JSON key order only (parsed JSON identical); those files were restored, not committed.
- Tag v14.3-20261224 -> af67b97. Release: https://github.com/07-Je-Grok-Love-Personal-20260928/whole-bible-study-continental-GROKstudy/releases/tag/v14.3-20261224
- GitHub Pages build: built on af67b97. Live app.js/app.css/sources.html/topics-redemptive.html byte-identical to the commit.
- Surge: https://whole-bible-study-20261224-v14-3-grokstudy.surge.sh/ (CNAME written by Surge into stage143 deleted). Live files byte-identical.
- Netlify NEW site: https://whole-bible-study-20261224-v14-3-grokstudy.netlify.app/ (site id 233c333d-beb3-4cdf-b1e2-dec78769b190). Netlify post-processes HTML (pretty URLs/quote style + comment); visible text identical to local.
- All 3 hosts: HTTP 200 and ?v=v14.3 on index.html, topics.html, topics-redemptive.html.
- Checks (logs in /workspace/wb/v143logs/): check.py 110 pages 0 problems; check_mm.py 26 maps pass; check_ix.py 140 checks done; check_overlap.py Chromium [360,390,430,768,1440] TOTAL {}; WebKit [375,390] TOTAL {}; check_layout.py 12 profiles TOTAL {} (layout2.log, after scroll-padding fix); check_verse.py 881 checks, topic pages 0 problems, index.html had layout-shift on a360/c1440 (verse.log) -> fixed by details.dx:not([open]){content-visibility:visible}; retest after deploy PROFILES=a360,c1440 index.html: 30 checks, 0 problems.
- perf9.py mobile 390 4x: gesture p95 16.7-16.8ms, jank 0, lt 0 on topics-redemptive, topics-people, topics, index. Scripted scroll: p95 16.7, but one long task each on topics-redemptive (94ms), topics-people (56ms), index (99ms).
- Screenshots /workspace/wb/shots/v14_3/: m390_redemptive_top.png, m390_redemptive_deep.png, m390_redemptive_table.png, m390_topics_hub.png, d1440_redemptive_top.png, d1440_redemptive_deep.png, d1440_redemptive_diagram.png, d1440_topics_hub.png. Inspected: clean, v14.3 labels. Desktop TOC shows the pre-existing "拖动右边缘调整目录宽度" hint bubble (also in v14.2 shots).
- <main> visible text (svg/script/style/whitespace stripped): topics-redemptive 19973 -> 34857; topics 3997 -> 4372.
- [x] checks  [x] screenshots  [x] deploy
