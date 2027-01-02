import glob, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vref

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = sorted(glob.glob(os.path.join(SITE, '*.html')))
print('Total HTML files:', len(files))

bn_pat = '|'.join(sorted(vref.NAME.keys(), key=len, reverse=True))
cand_rx = re.compile(rf'(?:{bn_pat})\s*(?:第?\s*\d{{1,3}}\s*(?:[-–—~～至、，,]\s*\d{{1,3}})*\s*(?:[:：]\s*\d{{1,3}}(?:\s*[-–—~～至、，,]\s*\d{{1,3}})*|[章篇]))')
short_ch_rx = re.compile(rf'(?<![A-Za-z0-9\u4e00-\u9fff])(?:{bn_pat})\s*\d{{1,3}}(?:\s*[-–—~～至]\s*\d{{1,3}})?(?![\d:：章节篇年月日岁个人次条问%卷册倍世纪万千百十余多左右天里米斤两元块段句字行页位名处种项步小分钟秒度点])')

unlinked_chv = []
unlinked_short = []
md_leaks = []
total_bvr = 0

for fp in files:
    fn = os.path.basename(fp)
    h = open(fp, encoding='utf-8').read()
    s = h.find('<main'); e = h.rfind('</main>')
    if s < 0: continue
    body = h[s:e]
    total_bvr += len(re.findall(r'class="bvr"', body))
    # strip existing .bvr spans, <a>, <svg>, <script>, <style>, <button>
    clean = re.sub(r'<span class="bvr"[^>]*>.*?</span>', ' ', body, flags=re.S)
    clean = re.sub(r'<(a|svg|script|style|button)[^>]*>.*?</\1>', ' ', clean, flags=re.S)
    clean = re.sub(r'<[^>]+>', ' ', clean)
    for m in cand_rx.finditer(clean):
        ctx = clean[max(0, m.start()-12):m.end()+12].replace('\n', ' ')
        unlinked_chv.append((fn, m.group(0), ctx))
    for m in short_ch_rx.finditer(clean):
        ctx = clean[max(0, m.start()-12):m.end()+12].replace('\n', ' ')
        unlinked_short.append((fn, m.group(0), ctx))
    # Check raw markdown/template leaks
    for pat, label in [(r'\*\*[^*]{2,40}\*\*', 'bold_md'), (r'\[\[[^\]]{2,30}\]\]', 'dbl_bracket'), (r'\{\{[A-Z0-9]+\|', 'quote_tpl')]:
        for m in re.finditer(pat, clean):
            md_leaks.append((fn, label, m.group(0)))

print(f'Total .bvr spans: {total_bvr}')
print(f'Unlinked ch:v / ch章 candidates: {len(unlinked_chv)}')
for x in unlinked_chv[:30]:
    print('  CHV:', x)
print(f'Unlinked short-ch candidates: {len(unlinked_short)}')
for x in unlinked_short[:30]:
    print('  SH:', x)
print(f'Raw markdown/template leaks: {len(md_leaks)}')
for x in md_leaks[:20]:
    print('  LEAK:', x)
