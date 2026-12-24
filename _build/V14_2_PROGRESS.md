# v14.2 progress — full person profiles (40) + deepen contrast/comfort/land/all topics
Date: 2026-12-23 · Version: v14.2
Parent: v14.1-20261211 (main 3235ac0, tag stays). User t32u: 继续做，继续优化完成。

## Baseline visible main text chars (v14.1)
- topics.html: 3,997
- topics-redemptive.html: 19,973
- topics-promise.html: 14,448
- topics-land.html: 10,833
- topics-worship.html: 16,153
- topics-contrast.html: 6,164
- topics-comfort.html: 6,970
- topics-signs.html: 13,831
- topics-people.html: 12,109 (34 profiles avg ~179 chars)

## Checklist
- [ ] Expand 34 existing person profiles + add 6 key missing persons (哈拿/约伯/约拿/以斯拉/司提反/提摩太 = 40 total, ~550–850 chars each) + timeline visual
- [ ] Deepen topics-contrast (二分专题): substantial card for all 14 contrasts (canon, verses, covenant, Christ, misunderstanding, application)
- [ ] Deepen topics-comfort (苦难与安慰、智慧)
- [ ] Deepen topics-land (地、王国、安息)
- [ ] Deepen remaining summary-like topics (signs, worship, promise, redemptive, atlases)
- [ ] Update p_topics.py, topics_deep.py, lib.py (?v=v14.2, DATE=2026-12-23)
- [ ] Fetch any newly cited RCUV chapters (missing stays at 6)
- [ ] Investigate/improve perf9 mobile 390 4x (72ms scripted scroll long task on topics-redemptive)
- [ ] Run build.py asserts (quotes verbatim, 0 broken links, Liu 76 chapters 100%)
- [ ] Run check.py, check_ix.py, check_overlap.py, check_layout.py (12 profiles), check_verse.py, check_mm.py, perf9
- [ ] Screenshots in /workspace/wb/shots/v14_2/
- [ ] Update README (整本圣经研读-20261223-v14.2-GROKstudy), commit, push, tag v14.2-20261223 + release
- [ ] Deploy GH Pages, Surge whole-bible-study-20261223-v14-2-grokstudy.surge.sh, NEW Netlify site whole-bible-study-20261223-v14-2-grokstudy
- [ ] Verify all 3 URLs return 200 and show v14.2

## Resume 2026-12-23 20:08 (finisher)
- Inspected uncommitted diffs: README v14.2 retitle + notes (keep); p_topics.py profile era chip shortened + refs line un-chipped (keep); app.css content-visibility for deep cards/details (keep); 59 rcuv json = key-order only, semantically identical; sources.html verse count 10,124->10,126; topics-people.html = chip change.
- Rebuilt: build exit 0; 193 quotes verbatim; RCUV needed 10132 embedded 10126 missing 6; links 25548 broken 0; Liu 76 100%.
- Previous check_layout.py (pid 520251, 12 profiles x 9 topic pages) still running; waiting for it, no duplicate.

- Rebuild 20:5x (finisher): exit 0; 193 quotes; RCUV missing 6; links 25548 broken 0; Liu 76 100%; 40 prof-d profiles; no CNAME.
