# v13 progress (branch v13-wip from main v12.2)
- [ ] 1 provenance -> bottom '📚 出处与说明'
- [ ] 5 verse popovers (src FHL bible.fhl.net qb.php version=rcuv gb=1 → simplified RCUV 和合本2010; cache /workspace/wb/src/rcuv/)
- [ ] 2 visuals  - [ ] 3 perf  - [ ] 6 checks  - [ ] deploy
- [x] vref.py parser; build wraps 11872 refs/4130 unique; data-bk ctx on book cards + liu chapters; fetch.py (FHL rcuv gb=1, UA header) running -> /workspace/wb/src/rcuv/raw
- [x] 16:10 RCUV fetched 815 chapters (raw cached /workspace/wb/src/rcuv/raw); vdata.py -> assets/data/rcuv/*.json 65 books 929KB; 7844/7849 verses (5 = RCUV no such verse number)
- [x] provenance: lib.provsec() collects <!--PV-->..<!--/PV--> blocks + <!--PK:cci|liu|cuv--> keys -> h2#srcnote 📚 出处与说明 + details.srcft at page bottom; conf src lines -> float 原文 ↗ chip (.srcic)
- [x] verse.js popover tested chromium 1440 OK (toggle close works)
- [x] 16:30 EARLY DEPLOY stage13 (commit 6229901): surge OK; netlify site 6fc49753-10d9-497a-81da-0302ea888730 created + deployed
