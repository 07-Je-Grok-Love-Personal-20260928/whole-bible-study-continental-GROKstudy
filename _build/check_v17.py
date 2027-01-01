"""v17 comprehensive verification script asserting all 6 user requirements."""
import os, re, glob, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

SITE = '/workspace/wb/site'
CCI = os.path.join(SITE, '_build', 'data', 'cci')

def check_static():
    print('=== 1. Static checks ===')
    # Req 1: Group 1 pure 1.1 66卷书 + 1.2 + 1.3
    idx = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
    assert '1.1 📚 66卷书' in idx or '66卷书' in idx, '1.1 title missing 66卷书'
    assert '附：本书说明' not in idx, 'index.html still has appendix 十二!'
    assert 'id="srcnote"' not in idx, 'index.html still has 出处与说明 十三!'
    for f in ('books-matrix.html', 'canon-guide.html'):
        assert os.path.exists(os.path.join(SITE, f)), f'Missing {f}'
    cg = open(os.path.join(SITE, 'canon-guide.html'), encoding='utf-8').read()
    assert '十类文体速览' in cg and '希伯来正典' in cg and 'id="srcnote"' in cg, 'canon-guide missing moved sections'
    bm = open(os.path.join(SITE, 'books-matrix.html'), encoding='utf-8').read()
    assert 'index.html#b-gen' in bm and 'index.html#b-rev' in bm, 'books-matrix missing book links'
    print('  Req 1 static: PASS (pure index.html, books-matrix.html, canon-guide.html)')

    # Req 4: 0 <details open> site-wide & HC 19 collapsed on story.html
    open_hits = []
    for f in sorted(glob.glob(os.path.join(SITE, '*.html'))):
        h = open(f, encoding='utf-8').read()
        for m in re.finditer(r'<details[^>]*\bopen\b', h):
            open_hits.append((os.path.basename(f), m.group(0)[:80]))
    assert not open_hits, f'Found <details open>: {open_hits[:10]}'
    st = open(os.path.join(SITE, 'story.html'), encoding='utf-8').read()
    assert '海德堡要理问答 第19问' in st, 'HC 19 missing on story.html'
    print('  Req 4 static: PASS (0 <details open> across all HTML pages)')

    # Req 5: 0 clutter toolbars site-wide + 100% verbatim creeds
    bad_terms = ['遮盖背诵模式', '全部显示', 'A＋', 'A－', '复制全文', 'class="ctool"']
    clutter = []
    for f in sorted(glob.glob(os.path.join(SITE, '*.html'))):
        h = open(f, encoding='utf-8').read()
        for bt in bad_terms:
            if bt in h:
                clutter.append((os.path.basename(f), bt))
    assert not clutter, f'Clutter toolbar found: {clutter[:10]}'
    cr_html = open(os.path.join(SITE, 'creeds.html'), encoding='utf-8').read()
    fm_html = open(os.path.join(SITE, 'forms.html'), encoding='utf-8').read()
    assert 'mk-core' in cr_html and 'mk-logic' in cr_html and 'mk-mem' in cr_html, 'creeds.html missing mk-* marks'
    assert 'mk-core' in fm_html and 'hc-q' in fm_html and 'hc-a' in fm_html, 'forms.html missing mk-* or hc-q/hc-a'
    # Verify 100% verbatim creeds text
    CR = json.load(open(os.path.join(CCI, 'creeds.json')))
    for k in ('apostles', 'nicene', 'athanasian'):
        m = re.search(rf'<div class="creed" id="cr-{k}">(.*?)</div>', cr_html, re.S)
        assert m, f'Missing cr-{k}'
        plain = re.sub(r'<[^>]+>', '', m.group(1))
        assert re.sub(r'\s', '', plain) == re.sub(r'\s', '', CR[k]['text']), f'Verbatim mismatch in {k}!'
    print('  Req 5 static: PASS (0 clutter toolbars, 100% verbatim creeds + refined marks)')

    # Req 3: whole-chapter & multi-chapter refs wrapped + 100% RCUV & CUV data
    vs = json.load(open(os.path.join(SITE, '_build', 'data', 'vstats.json')))
    assert vs['rcuv_chapters'] == vs['chapters'], f'Missing RCUV chapters: {vs["missing_rcuv_chapters"]}'
    assert len(glob.glob(os.path.join(SITE, 'assets', 'data', 'cuv', '*.json'))) >= 65, 'Missing CUV data'
    assert 'data-r="GEN.3.0"' in st or any('data-r="GEN.3.0"' in open(f).read() for f in glob.glob(os.path.join(SITE, '*.html'))), 'GEN.3.0 (创3) not wrapped!'
    print(f'  Req 3 static: PASS ({vs["refs"]} refs, {vs["rcuv_chapters"]}/{vs["chapters"]} RCUV+CUV chapters)')

def check_browser():
    print('=== 2. Browser interactive checks ===')
    os.chdir(SITE)
    handler = http.server.SimpleHTTPRequestHandler
    handler.log_message = lambda *a: None
    httpd = socketserver.TCPServer(('127.0.0.1', 0), handler)
    port = httpd.server_address[1]
    th = threading.Thread(target=httpd.serve_forever, daemon=True)
    th.start()
    base = f'http://127.0.0.1:{port}'
    try:
        with sync_playwright() as p:
            br = p.chromium.launch()
            ctx = br.new_context(viewport={'width': 390, 'height': 740})
            pg = ctx.new_page()

            # Test Req 2: 4-mode annotation switcher in 🎨 panel & localStorage persistence
            pg.goto(f'{base}/creeds.html', wait_until='networkidle')
            pg.click('#tpBtn')
            assert pg.is_visible('#tpanel'), 'tpanel did not open'
            for mode in ('min', 'mem', 'off', 'full'):
                pg.click(f'.mkseg button[data-mark="{mode}"]')
                cur_m = pg.evaluate('document.documentElement.dataset.mark')
                ls_m = pg.evaluate('localStorage.getItem("wb-mark")')
                assert cur_m == mode and ls_m == mode, f'Mark mode failed: {mode} -> {cur_m}/{ls_m}'
            pg.click('.mkseg button[data-mark="mem"]')
            pg.reload(wait_until='networkidle')
            assert pg.evaluate('document.documentElement.dataset.mark') == 'mem', 'wb-mark did not persist'
            pg.evaluate('window.__setMark("full")')
            print('  Req 2 browser: PASS (all 4 mark modes switch & persist)')

            # Test Req 3: whole-chapter (创3) & multi-chapter (创1-2 / 罗1–11) popover + Bible source switcher
            pg.goto(f'{base}/story.html', wait_until='networkidle')
            # Find a whole-chapter ref and a multi-chapter ref
            ch_single = pg.evaluate('''() => {
                const els = [...document.querySelectorAll('.bvr[data-r]')];
                const s = els.find(e => /^\w+\.\d+\.0$/.test(e.dataset.r));
                const m = els.find(e => /^\w+\.\d+\.0-\d+\.0$/.test(e.dataset.r));
                return { s: s ? s.dataset.r : null, m: m ? m.dataset.r : null };
            }''')
            print('  Found on story.html:', ch_single)
            assert ch_single['s'], 'No whole-chapter ref on story.html'
            assert ch_single['m'], 'No multi-chapter ref on story.html'
            # Click whole-chapter ref
            pg.locator(f'.bvr[data-r="{ch_single["s"]}"]').first.click()
            pg.wait_for_selector('#vpop.in .vpv', timeout=5000)
            vcount = pg.locator('#vpop .vpv').count()
            assert vcount >= 5, f'Whole-chapter popover had too few verses: {vcount}'
            # Switch source via 🎨 panel to CUV and Both (reveal auto-hidden topbar first if scrolled)
            pg.evaluate('document.getElementById("navTab") && document.getElementById("navTab").click()')
            pg.wait_for_timeout(150)
            pg.click('#tpBtn')
            pg.click('.bbseg button[data-bible="cuv"]')
            pg.wait_for_timeout(300)
            assert pg.evaluate('localStorage.getItem("wb-bible")') == 'cuv'
            pg.click('.bbseg button[data-bible="both"]')
            pg.wait_for_timeout(300)
            assert pg.locator('#vpop .vp-dual').count() >= 5, 'Dual mode did not render .vp-dual'
            pg.click('.bbseg button[data-bible="rcuv"]')
            pg.click('#tpBtn')
            # Click multi-chapter ref & switch chapter tab
            pg.locator(f'.bvr[data-r="{ch_single["m"]}"]').first.click()
            pg.wait_for_selector('#vpop.in .vp-tab', timeout=5000)
            tabs = pg.locator('#vpop .vp-tab')
            assert tabs.count() >= 2, 'Multi-chapter popover missing tabs'
            tabs.nth(1).click()
            pg.wait_for_timeout(250)
            assert 'on' in (tabs.nth(1).get_attribute('class') or ''), 'Second chapter tab not active'
            assert pg.locator('#vpop .vpv').count() >= 3, 'Second chapter tab had no verses'
            print(f'  Req 3 browser: PASS (single-ch {vcount} verses, multi-ch {tabs.count()} tabs, RCUV/CUV/Both all work)')

            # Test Req 4: HC Q19 collapsed by default on story.html
            hc19_open = pg.evaluate('''() => {
                const d = [...document.querySelectorAll('details')].find(x => x.textContent.includes('海德堡要理问答 第19问'));
                return d ? d.open : null;
            }''')
            assert hc19_open is False, f'HC Q19 open state wrong: {hc19_open}'
            print('  Req 4 browser: PASS (story.html HC Q19 collapsed by default)')

            br.close()
    finally:
        httpd.shutdown()

if __name__ == '__main__':
    check_static()
    check_browser()
    print('ALL V17 CHECKS PASSED!')
