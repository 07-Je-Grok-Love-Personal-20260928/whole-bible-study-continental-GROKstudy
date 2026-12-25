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
