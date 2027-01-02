"""v22 comprehensive QA + screenshots for 66-Book Chapter Memory Maps."""
import json, os, re, subprocess, sys, time, urllib.request
from playwright.sync_api import sync_playwright

SITE = '/workspace/wb/site'
SHOTS = '/workspace/wb/shots/v22'
os.makedirs(SHOTS, exist_ok=True)
DATA = json.load(open(os.path.join(SITE, '_build', 'data', 'mm66.json'), encoding='utf-8'))
GENRES = DATA['genres']

# 1. Static verification: all 66 books & 1,189 chapters in 10 genre pages + 1,189/1,189 RCUV & CUV
rcuv_ch = sum(len(json.load(open(os.path.join(SITE, 'assets/data/rcuv', f)))['v']) for f in os.listdir(os.path.join(SITE, 'assets/data/rcuv')) if f.endswith('.json'))
cuv_ch = sum(len(json.load(open(os.path.join(SITE, 'assets/data/cuv', f)))['v']) for f in os.listdir(os.path.join(SITE, 'assets/data/cuv')) if f.endswith('.json'))
assert rcuv_ch == 1189, f'RCUV chapters={rcuv_ch}'
assert cuv_ch == 1189, f'CUV chapters={cuv_ch}'

found_books = set()
found_ch_refs = set()
for cat, pnum, fn, ic, name, desc, test in GENRES:
    html = open(os.path.join(SITE, fn), encoding='utf-8').read()
    for bcode in re.findall(r'data-book="([A-Z0-9]+)"', html):
        found_books.add(bcode)
    for ref in re.findall(r'class="cmm-tile" data-r="([A-Z0-9]+\.\d+)', html):
        found_ch_refs.add(ref)
assert len(found_books) == 66, f'Found {len(found_books)} books'
assert len(found_ch_refs) == 1189, f'Found {len(found_ch_refs)} chapter refs'
print(f'[STATIC PASS] 66/66 books, 1189/1189 chapters, RCUV={rcuv_ch}/1189, CUV={cuv_ch}/1189')

# 2. Start local HTTP server
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8765', '--directory', SITE], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for _ in range(30):
    try:
        urllib.request.urlopen('http://127.0.0.1:8765/index.html', timeout=1)
        break
    except Exception:
        time.sleep(0.2)

def lum(r, g, b):
    def f(x):
        x /= 255.0
        return x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

def parse_rgb(s):
    m = re.findall(r'[\d.]+', s or '')
    return (float(m[0]), float(m[1]), float(m[2])) if len(m) >= 3 else (0, 0, 0)

def cr(c1, c2):
    l1, l2 = lum(*c1), lum(*c2)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)

try:
    with sync_playwright() as p:
        br = p.chromium.launch()
        # --- Desktop 1440x900 ---
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        errs = []
        page.on('pageerror', lambda e: errs.append(str(e)))
        page.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)

        # A. mm-acts.html desktop light theme + 5 modes + 默记 + popover + contrast
        page.goto('http://127.0.0.1:8765/mm-acts.html', wait_until='networkidle')
        ov_d = page.evaluate('document.documentElement.scrollWidth - window.innerWidth')
        assert ov_d <= 1, f'Desktop overflow on mm-acts.html: {ov_d}'
        page.screenshot(path=os.path.join(SHOTS, '01-mm-acts-desktop-1440.png'))

        # Test all 5 modes
        for m in ('full', 'parts', 'cov', 'kw', 'fit'):
            page.locator(f'#cmm-act .cmm-tab[data-m="{m}"]').click()
            vis = page.locator(f'#cmm-act .cmm-pane[data-p="{m}"]').is_visible()
            assert vis, f'Mode {m} not visible'

        # Test 默记 mode
        page.locator('#cmm-act .cmm-mask-btn').click()
        assert page.locator('#cmm-act').evaluate('el => el.classList.contains("cmm-mask")')
        page.locator('#cmm-act .cmm-pane.on .cmm-tile[data-r="ACT.2"]').click()
        assert page.locator('#cmm-act .cmm-pane.on .cmm-tile[data-r="ACT.2"]').evaluate('el => el.classList.contains("cmm-rev")')
        assert page.locator('#vpop').is_hidden() or page.locator('#vpop').count() == 0
        page.locator('#cmm-act .cmm-mask-btn').click()
        assert not page.locator('#cmm-act').evaluate('el => el.classList.contains("cmm-mask")')

        # Test normal-mode popover open & second-click close
        page.locator('#cmm-act .cmm-pane.on .cmm-tile[data-r="ACT.2"]').click()
        page.wait_for_selector('#vpop.in .vpv', timeout=5000)
        pop_txt = page.locator('#vpop .vpbd').inner_text()
        assert '五旬节' in pop_txt or len(pop_txt) > 80, f'Unexpected popover text: {pop_txt[:80]}'
        page.locator('#cmm-act .cmm-pane.on .cmm-tile[data-r="ACT.2"]').click()
        assert page.locator('#vpop').is_hidden()

        # WCAG AA contrast on .cmm-* across 4 representative themes (2 light, 2 dark)
        min_cr = 99.0
        fails = []
        for th in ('dawn', 'parchment', 'night', 'contrast'):
            page.evaluate(f'document.documentElement.dataset.theme="{th}";document.documentElement.classList.toggle("light",{str(th in ("dawn","parchment")).lower()})')
            page.wait_for_timeout(250)
            res = page.evaluate('''() => {
                const cv = document.createElement('canvas'); cv.width = 1; cv.height = 1;
                const cx = cv.getContext('2d');
                const bodyBg = getComputedStyle(document.documentElement).getPropertyValue('--bg').trim() || '#060a1c';
                function flat(c, base) {
                    cx.clearRect(0,0,1,1);
                    cx.fillStyle = base || bodyBg; cx.fillRect(0,0,1,1);
                    cx.fillStyle = c; cx.fillRect(0,0,1,1);
                    const d = cx.getImageData(0,0,1,1).data;
                    return 'rgb('+d[0]+','+d[1]+','+d[2]+')';
                }
                const tileBg = flat(getComputedStyle(document.querySelector('.cmm-tile')).backgroundColor);
                const cardBg = flat(getComputedStyle(document.querySelector('.cmm-card')).backgroundColor);
                const tabOnBg = flat(getComputedStyle(document.querySelector('.cmm-tab.on')).backgroundColor, cardBg);
                return {
                    bg: tileBg,
                    nCol: flat(getComputedStyle(document.querySelector('.cmm-tile .cmm-n')).color, tileBg),
                    tCol: flat(getComputedStyle(document.querySelector('.cmm-tile .cmm-t')).color, tileBg),
                    cardBg,
                    titleCol: flat(getComputedStyle(document.querySelector('.cmm-title')).color, cardBg),
                    tabOnBg,
                    tabOnCol: flat(getComputedStyle(document.querySelector('.cmm-tab.on')).color, tabOnBg),
                };
            }''')
            for lbl, fg, bg_ in [('tile-n', res['nCol'], res['bg']), ('tile-t', res['tCol'], res['bg']), ('title', res['titleCol'], res['cardBg']), ('tab-on', res['tabOnCol'], res['tabOnBg'])]:
                r = cr(parse_rgb(fg), parse_rgb(bg_))
                if r < min_cr: min_cr = r
                if r < 4.5: fails.append((th, lbl, round(r, 2)))
        page.evaluate('document.documentElement.dataset.theme="dawn";document.documentElement.classList.add("light")')
        assert not fails, f'WCAG contrast fails: {fails}'
        print(f'[CONTRAST PASS] 16 .cmm-* samples across 4 themes, min={min_cr:.2f}:1, 0 fails')

        # B. memory-maps.html desktop hub + topbar ② 记忆 dropdown open
        page.goto('http://127.0.0.1:8765/memory-maps.html', wait_until='networkidle')
        ov_hub = page.evaluate('document.documentElement.scrollWidth - window.innerWidth')
        assert ov_hub <= 1, f'Hub desktop overflow: {ov_hub}'
        # Test hub search & filters
        page.fill('#cmmSearch', '五旬')
        page.wait_for_selector('#cmmChHits .cmm-chhit', timeout=4000)
        hits_n = page.locator('#cmmChHits .cmm-chhit').count()
        assert hits_n >= 1, 'Search returned 0 hits'
        page.fill('#cmmSearch', '')
        # Open ② 记忆 topbar dropdown for screenshot
        page.locator('.nav .ng').nth(1).locator('.ngb').click()
        page.wait_for_timeout(150)
        page.screenshot(path=os.path.join(SHOTS, '02-mm-hub-desktop-1440.png'))
        print(f'[HUB PASS] desktop overflow={ov_hub}, instant search hits={hits_n}')

        # C. Test single-chapter book section tile popover (Obadiah)
        page.goto('http://127.0.0.1:8765/mm-minor-prophets.html#mm-oba', wait_until='networkidle')
        page.locator('#cmm-oba .cmm-pane.on .cmm-tile[data-r="OBA.1:1-4"]').click()
        page.wait_for_selector('#vpop.in .vpv', timeout=5000)
        oba_txt = page.locator('#vpop .vpbd').inner_text()
        assert len(oba_txt) > 40, 'Obadiah popover empty'
        print('[SINGLE-CH PASS] Obadiah 1:1-4 popover loaded cleanly')

        # --- Mobile 390x620 (Edge UA) ---
        mctx = br.new_context(
            viewport={'width': 390, 'height': 620},
            user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 EdgiOS/120.0 Mobile/15E148 Safari/605.1.15',
            is_mobile=True, has_touch=True
        )
        mp = mctx.new_page()
        mp.on('pageerror', lambda e: errs.append(str(e)))
        mp.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)

        # Check all 11 new pages on 390x620 for 0 horizontal overflow
        for fn in ['memory-maps.html'] + [g[2] for g in GENRES]:
            mp.goto(f'http://127.0.0.1:8765/{fn}', wait_until='networkidle')
            ov = mp.evaluate('document.documentElement.scrollWidth - window.innerWidth')
            assert ov <= 1, f'Mobile 390 overflow on {fn}: {ov}'
        print('[MOBILE 390 PASS] 11/11 new pages 0 horizontal overflow')

        # Screenshot 3: mobile mm-acts.html in 默记 mode with 2 tiles revealed
        mp.goto('http://127.0.0.1:8765/mm-acts.html', wait_until='networkidle')
        mp.locator('#cmm-act .cmm-mask-btn').click()
        mp.locator('#cmm-act .cmm-pane.on .cmm-tile[data-r="ACT.2"]').click()
        mp.locator('#cmm-act .cmm-pane.on .cmm-tile[data-r="ACT.9"]').click()
        mp.locator('#cmm-act').scroll_into_view_if_needed()
        mp.wait_for_timeout(150)
        mp.screenshot(path=os.path.join(SHOTS, '03-mm-acts-mobile-390.png'))

        # Screenshot 4: mobile mm-poetry.html Psalms 5-Book sub-tabs & chapter popover
        mp.goto('http://127.0.0.1:8765/mm-poetry.html#mm-psa', wait_until='networkidle')
        mp.locator('#cmm-psa .cmm-psb[data-ps="2"]').click()
        mp.wait_for_timeout(100)
        mp.locator('#cmm-psa .cmm-psb[data-ps="1"]').click()
        mp.locator('#cmm-psa').scroll_into_view_if_needed()
        mp.locator('#cmm-psa .cmm-pane.on .cmm-tile[data-r="PSA.23"]').click()
        mp.wait_for_selector('#vpop.in .vpv', timeout=5000)
        mp.wait_for_timeout(150)
        mp.screenshot(path=os.path.join(SHOTS, '04-mm-poetry-psalms-390.png'))

        assert not errs, f'JS errors: {errs}'
        print('[ALL PASS] 0 JS errors, 4 screenshots saved in', SHOTS)
        br.close()
finally:
    srv.terminate()
