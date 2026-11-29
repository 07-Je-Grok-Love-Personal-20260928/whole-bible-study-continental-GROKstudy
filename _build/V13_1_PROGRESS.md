# v13.1 progress (branch v13.1-wip from v13-wip/main v13)
- [ ] mm.py memory-map generator + assets/css/mm.css + assets/js/mm.js
- [x] 19:10 mm.py + mm_data.py (19 maps on 18 pages), assets/css/mm.css, assets/js/mm.js, app.js window.__goTo, lib.page inject + h3.mmh (unnumbered TOC sub-item); V=v13.1
- [x] staging build /tmp/s131 (tar copy, served :8931; file:// for checkers). RCUV fetched 10 extra chapters (PSA8,72,73 ACT11,25,27 REV8,9,10,17) -> missing back to 6
- [x] check_mm.py (every map × 5 modes ×2 rounds; waits finite animations); forms+index wk390 0 problems; books 66 fits 390x664 at 6 cols, liu76 at 7 cols
- [ ] TODO: check_mm all profiles (crash-safe), fix prophets -14px verse-sheet shift (parent), rerun check_verse prophets wk390 + a360/c1440, other checkers, deploy
- [x] 19:30 EARLY DEPLOY (commit b179cad): surge v13-1 OK; netlify site cdc0e2fd-b2dd-4277-8174-6bd88b7f3985 created+deployed. 24 maps. prophets cv wk390 rerun on staging: 0
- [ ] 19:30 final checks running on repo build: check_mm 4 profiles (/tmp/v131_mm.log; wk390+a360 0), check.py 390/1440 103p 0 (/tmp/v131_chk.log), check_ix 390 (/tmp/v131_ix.log), check_layout 25 main pages wk390,a360 (/tmp/v131_cla.log) c1440,wk375 (/tmp/v131_clb.log), then check_overlap c390/1440+wk390, check_verse prophets wk390 + a360,c1440 all. shots in /workspace/wb/shots/v13_1 (regen acts after title fix). NEXT: perf, merge main, tag, release, redeploy
- [x] 19:41 check_mm wk390,a360,c1440,wk375 × 20p × 24 maps × 5 modes × 2: TOTAL {} ; fit 390x664 all ✓ (a360 liu76 688/680, wk375 books 649/600 & liu76 688/600 ✗). check_layout 25 main pages × 4 profiles: 0. check.py 390+1440 103p: 0 overflow/errs. Running: check_ix, check_overlap, then check_verse
- [x] 19:46 check_ix 390 103p 1497 checks 0; check_overlap chromium 390+1440 103p {}; check_verse prophets wk390 0 (x2); perf m390 REPS3 index/forms p95 16.7 lt 0 (v13 same). running: ovw, cv a360,c1440 all. NOW merge+tag+deploy
