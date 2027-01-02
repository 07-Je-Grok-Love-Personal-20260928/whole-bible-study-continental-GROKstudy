import os, sys, math, time, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = '/workspace/wb/shots/v21'
os.makedirs(SHOTS, exist_ok=True)

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=SITE, **kw)
    def log_message(self, *a): pass

httpd = socketserver.TCPServer(('127.0.0.1', 0), QuietHandler)
PORT = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{PORT}'

def parse_rgb(s):
    if not s: return (0,0,0,0)
    import re
    m = re.findall(r'[\d.]+', s)
    if len(m) >= 4: return (float(m[0]), float(m[1]), float(m[2]), float(m[3]))
    if len(m) >= 3: return (float(m[0]), float(m[1]), float(m[2]), 1.0)
    return (0,0,0,0)

def lum(r,g,b):
    def f(c):
        c /= 255.0
        return c/12.92 if c <= 0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r) + 0.7152*f(g) + 0.0722*f(b)

def cr(fg, bg):
    l1, l2 = lum(*fg[:3]), lum(*bg[:3])
    return (max(l1,l2)+0.05)/(min(l1,l2)+0.05)

def blend(fg, bg):
    a = fg[3]
    return (fg[0]*a + bg[0]*(1-a), fg[1]*a + bg[1]*(1-a), fg[2]*a + bg[2]*(1-a), 1.0)

errors = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    # 1. Desktop 1440x900 — verify default light theme (dawn) on fresh visit + screenshot 01
    ctx_d = browser.new_context(viewport={'width':1440,'height':900})
    page = ctx_d.new_page()
    page.on('pageerror', lambda e: errors.append(f'desktop pageerror: {e}'))
    page.goto(f'{BASE}/index.html', wait_until='networkidle')
    page.wait_for_timeout(400)
    def_theme = page.evaluate('document.documentElement.dataset.theme')
    def_light = page.evaluate('document.documentElement.classList.contains("light")')
    print(f'Default theme on fresh visit: {def_theme} (light={def_light})')
    assert def_theme == 'dawn' and def_light, f'Expected default light theme dawn, got {def_theme}'
    # Check full-width fill & zero horizontal overflow
    ov_d = page.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
    print(f'Desktop overflow: {ov_d}px')
    assert ov_d <= 0, f'Desktop overflow {ov_d}'
    page.screenshot(path=f'{SHOTS}/01-home-light-default-1440.png')

    # Verify all 16 themes, 12 annotation systems, 12 palettes WCAG contrast on light (dawn) & dark (night)
    themes_count = page.locator('.tsw button[data-theme]').count()
    marks_count = page.locator('.mkseg button[data-mark]:not([data-mark="off"])').count()
    pals_count = page.locator('.mpseg button[data-mp]').count()
    bibles_count = page.locator('.bbseg button[data-bible]').count()
    print(f'Counts: themes={themes_count}, marks={marks_count} (+off), palettes={pals_count}, bibles={bibles_count}')
    assert themes_count >= 16 and marks_count >= 12 and pals_count >= 12 and bibles_count >= 6

    # Check WCAG contrast across all 12 palettes on dawn (light) and night (dark) + new themes (parchment, celadon, mist, walnut)
    min_cr = 99.0
    min_info = ''
    fails = []
    pals = page.evaluate('[...document.querySelectorAll(".mpseg button[data-mp]")].map(b=>b.dataset.mp)')
    for th in ['dawn', 'parchment', 'celadon', 'mist', 'night', 'walnut']:
        page.evaluate(f'window.__setTheme("{th}")')
        page.wait_for_timeout(40)
        bg = parse_rgb(page.evaluate('getComputedStyle(document.querySelector(".bk, main") || document.body).backgroundColor'))
        if bg[3] < 0.9:
            body_bg = parse_rgb(page.evaluate('getComputedStyle(document.body).backgroundColor'))
            bg = blend(bg, body_bg)
        for pal in pals:
            page.evaluate(f'window.__setMarkPal("{pal}")')
            cols = page.evaluate('''() => {
                const cs = getComputedStyle(document.documentElement);
                return ['--mk-th-fg','--mk-ch-fg','--mk-cv-fg','--mk-lg-fg','--mk-df-fg','--mk-wn-fg'].map(k => [k, cs.getPropertyValue(k).trim()]);
            }''')
            # compute rgb via temp span
            rgbs = page.evaluate('''(cols) => {
                const sp = document.createElement('span');
                document.body.appendChild(sp);
                const out = cols.map(([k, v]) => { sp.style.color = v; return [k, getComputedStyle(sp).color]; });
                sp.remove();
                return out;
            }''', cols)
            for k, rgb_s in rgbs:
                r = cr(parse_rgb(rgb_s), bg)
                if r < min_cr:
                    min_cr = r; min_info = f'{th}/{pal}/{k}={rgb_s} on {bg[:3]}'
                if r < 4.5:
                    fails.append((th, pal, k, round(r, 2)))
    print(f'WCAG 6 themes x 12 palettes x 6 roles (432 samples): min={min_cr:.2f}:1 ({min_info}), fails={len(fails)}')
    if fails: print('WCAG FAILS:', fails[:15])

    # Test all 12 annotation systems visually switch without errors
    marks = page.evaluate('[...document.querySelectorAll(".mkseg button[data-mark]")].map(b=>b.dataset.mark)')
    for mk in marks:
        page.evaluate(f'window.__setMark("{mk}")')
    page.evaluate('window.__setTheme("dawn"); window.__setMark("highlighter"); window.__setMarkPal("fresh")')
    ctx_d.close()

    # 2. Mobile Edge 390x620 short viewport — settings panel 4 tabs + screenshots 02, 03, 04 + verse popover 05
    ctx_m = browser.new_context(
        viewport={'width':390,'height':620},
        user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36 EdgA/126.0.0.0'
    )
    mp = ctx_m.new_page()
    mp.on('pageerror', lambda e: errors.append(f'mobile pageerror: {e}'))
    mp.goto(f'{BASE}/index.html', wait_until='networkidle')
    mp.wait_for_timeout(350)

    # Open #tpanel
    mp.click('#tpBtn')
    mp.wait_for_timeout(200)
    # Check panel bounds fit within 390x620
    for tab, shot in [('theme', '02-settings-themes-16-390.png'), ('mark', '03-settings-marks-12x12-390.png'), ('read', None), ('bible', '04-settings-reading-bible5-390.png')]:
        mp.click(f'.tptabs button[data-tptab="{tab}"]')
        mp.wait_for_timeout(150)
        box = mp.locator('#tpanel').bounding_box()
        ov_m = mp.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
        print(f'Mobile 390x620 tab={tab}: panel={box}, page_overflow={ov_m}')
        assert box and box['x'] >= 0 and box['x'] + box['width'] <= 390.5, f'Panel overflow x on {tab}: {box}'
        assert box['y'] + box['height'] <= 621, f'Panel overflow y on {tab}: {box}'
        assert ov_m <= 0
        if shot:
            mp.screenshot(path=f'{SHOTS}/{shot}')

    # Test reading aids (font size, line height, width, expand/collapse details)
    mp.click('.tptabs button[data-tptab="read"]')
    mp.wait_for_timeout(100)
    mp.click('.rdseg button[data-fs="110"]')
    mp.click('.rdseg button[data-lh="loose"]')
    assert mp.evaluate('document.documentElement.dataset.fs') == '110'
    assert mp.evaluate('document.documentElement.dataset.lh') == 'loose'
    mp.click('.rdseg button[data-fs="100"]')
    mp.click('.rdseg button[data-lh="comfort"]')

    # Close settings panel
    mp.click('#tpBtn')
    mp.wait_for_timeout(150)

    # Test verse popovers on books-matrix.html (has single-chapter books like 犹24-25, 俄4, 门18, 约三4!)
    mp.goto(f'{BASE}/books-matrix.html', wait_until='networkidle')
    mp.wait_for_timeout(300)
    # Test single-chapter book ref 3JN.1.4 (约三4) and JUD.1.24-1.25 (犹24-25)
    for ref in ['3JN.1.4', 'JUD.1.24-1.25', 'OBA.1.4', 'PHM.1.18']:
        el = mp.locator(f'.bvr[data-r="{ref}"]').first
        cnt = el.count()
        assert cnt > 0, f'Missing single-chapter ref {ref} on books-matrix.html'
        el.scroll_into_view_if_needed()
        el.click()
        mp.wait_for_timeout(250)
        txt = mp.locator('#vpop .vpbd').inner_text()
        assert len(txt.strip()) > 10 and '⚠️' not in txt, f'Bad popover for {ref}: {txt}'
        # Click same ref again -> must dismiss!
        el.click()
        mp.wait_for_timeout(150)
        assert mp.locator('#vpop').is_hidden(), f'Click-again did not dismiss for {ref}'
    print('Single-chapter book popovers (3JN, JUD, OBA, PHM) + click-again dismiss: ALL OK!')

    # Test whole-chapter ref (创3) on index.html + all 6 Bible sources + screenshot 05
    mp.goto(f'{BASE}/story.html', wait_until='networkidle')
    mp.wait_for_timeout(300)
    ch_el = mp.locator('.bvr[data-r$=".0"]').first
    ch_el.scroll_into_view_if_needed()
    ch_el.click()
    mp.wait_for_timeout(350)
    mp.screenshot(path=f'{SHOTS}/05-verse-popover-chapter-390.png')
    for src in ['rcuv', 'cuv', 'both', 'cunps', 'fhl', 'rcuv_esv']:
        mp.evaluate(f'window.__setBible("{src}")')
        mp.wait_for_timeout(900 if src in ('cunps','fhl','rcuv_esv') else 200)
        txt = mp.locator('#vpop .vpbd').inner_text()
        bad = ('⚠️' in txt) or (len(txt.strip()) < 8)
        print(f'  Bible source {src}: len={len(txt.strip())} ok={not bad} sample={txt.strip()[:55]!r}')
        assert not bad, f'Bible source {src} failed: {txt}'

    ctx_m.close()
    browser.close()

httpd.shutdown()
print('JS pageerrors:', len(errors), errors)
assert len(errors) == 0, f'Page errors: {errors}'
assert len(fails) == 0, f'WCAG contrast failures: {fails}'
print('ALL v21 CHECKS PASSED!')
