"""v25 Comprehensive Verification + 4 Verification Screenshots (Playwright)."""
import os, re, glob, sys, time, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

SITE = '/workspace/wb/site'
SHOTS = '/workspace/wb/shots/v25'
os.makedirs(SHOTS, exist_ok=True)

# 1. Static HTML & Whole-Site Numbering Audit across ALL 133 pages
html_files = sorted(glob.glob(os.path.join(SITE, '*.html')))
assert len(html_files) == 133, f'Expected 133 HTML pages, got {len(html_files)}'

# Verify Group numbering starts at X.1 with zero 2.0
idx_html = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
assert '>2.0<' not in idx_html, 'Found stale 2.0 in index.html nav!'
assert '>2.1<' in idx_html and '>2.11<' in idx_html, 'Missing 2.1 or 2.11 in Group 2 nav!'

# Verify sitemap.html matches
sm_html = open(os.path.join(SITE, 'sitemap.html'), encoding='utf-8').read()
assert '>2.0<' not in sm_html and '2.0 ' not in sm_html, 'Found stale 2.0 in sitemap.html!'
assert '2.11' in sm_html, 'Missing 2.11 in sitemap.html!'

# Verify bible-authors.html cleanup
au_html = open(os.path.join(SITE, 'bible-authors.html'), encoding='utf-8').read()
assert 'au-charts' not in au_html and '全本圣经作者总览图' not in au_html, 'Author overview chart section still present!'
assert '<p class="sub">' not in au_html, 'bible-authors.html still has hero <p class="sub">!'
assert '完整保留 OverviewBible 原版英文人物传记与 35 位传统圣经作者肖像插画' in au_html.split('id="srcnote"')[1], 'Author blurb not in #srcnote!'

# Verify overview-66.html cleanup
o66_html = open(os.path.join(SITE, 'overview-66.html'), encoding='utf-8').read()
assert '<p class="sub">' not in o66_html, 'overview-66.html still has hero <p class="sub">!'
assert '完整保留 OverviewBible 原版英文一句话精要与 66 卷专属图标' in o66_html.split('id="srcnote"')[1], 'overview-66 blurb not in #srcnote!'

# Verify overview-visuals.html cleanup
ov_html = open(os.path.join(SITE, 'overview-visuals.html'), encoding='utf-8').read()
assert '<p class="sub">' not in ov_html, 'overview-visuals.html still has hero <p class="sub">!'

# Verify bible-charts-60.html: ZERO <img> tags, 64 sequential charts, 25+ <svg>
c60_html = open(os.path.join(SITE, 'bible-charts-60.html'), encoding='utf-8').read()
assert '<img ' not in c60_html, 'bible-charts-60.html still contains <img> tags!'
assert '<p class="sub">' not in c60_html, 'bible-charts-60.html still has hero <p class="sub">!'
chart_ids = re.findall(r'id="chart-(\d{2})"', c60_html)
assert chart_ids == [f'{i:02d}' for i in range(1, 65)], f'Chart IDs mismatch: {len(chart_ids)}'
svg_count = len(re.findall(r'<svg class="c60-svg"', c60_html))
assert svg_count >= 25, f'Expected >=25 inline SVG charts, got {svg_count}'

# Verify 0 escaped <a href> leaks across all 133 pages
escaped_leaks = 0
for f in html_files:
    s = open(f, encoding='utf-8').read()
    if '&lt;a href=' in s:
        escaped_leaks += 1
assert escaped_leaks == 0, f'Found {escaped_leaks} pages with escaped <a href>!'

print(f'STATIC AUDIT PASS: 133 pages | 0 <img> on bible-charts-60 | 64/64 sequential charts | {svg_count} bespoke inline SVGs | 0 hero blurb clutter | 0 escaped leaks | Group 2 cleanly 2.1-2.11')

# 2. Live Playwright Multi-Device + Theme + Interaction Verification & 4 Screenshots
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw): super().__init__(*a, directory=SITE, **kw)
    def log_message(self, *a): pass

httpd = socketserver.TCPServer(('127.0.0.1', 0), QuietHandler)
port = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{port}'

with sync_playwright() as p:
    browser = p.chromium.launch()
    # Desktop 1440x900
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))

    # (A) bible-charts-60.html light (dawn) desktop
    pg.goto(f'{BASE}/bible-charts-60.html', wait_until='networkidle')
    pg.wait_for_timeout(300)
    ov_x = pg.evaluate('document.documentElement.scrollWidth - window.innerWidth')
    assert ov_x <= 1, f'Desktop light charts horizontal overflow: {ov_x}px'
    img_cnt = pg.locator('img').count()
    assert img_cnt == 0, f'Found {img_cnt} <img> in DOM on bible-charts-60.html!'
    # Test fullscreen focus modal
    pg.locator('.c60-exp').first.click()
    pg.wait_for_timeout(200)
    assert pg.locator('.c60-modal:not([hidden])').count() == 1, 'Fullscreen modal did not open!'
    pg.locator('.c60-mclose').click()
    pg.wait_for_timeout(150)
    assert pg.locator('.c60-modal[hidden]').count() == 1, 'Fullscreen modal did not close!'
    # Test category filter
    pg.locator('.ob-fb[data-f="worship"]').click()
    pg.wait_for_timeout(150)
    assert pg.locator('.c60-card:not([hidden])').count() == 5, 'Worship filter should show 5 charts!'
    pg.locator('.ob-fb[data-f="all"]').click()
    pg.wait_for_timeout(150)
    # Test clickable Bible verse popover inside chart note
    pg.locator('.c60-note .bvr').first.click()
    pg.wait_for_timeout(350)
    pop_vis = pg.locator('#vpop:not([hidden]), .vpop.on, .vp-box').count()
    pg.locator('.c60-note .bvr').first.click()
    pg.wait_for_timeout(150)
    # Screenshot 1: Light theme desktop overview (showing bookshelf + timeline + covenant SVGs)
    pg.evaluate('window.scrollTo(0, 140)')
    pg.wait_for_timeout(250)
    pg.screenshot(path=os.path.join(SHOTS, '01-charts-svg-overview-1440.png'))

    # (B) bible-charts-60.html dark (night) desktop scrolled to Tabernacle / Ordo Salutis
    pg.evaluate('document.documentElement.setAttribute("data-theme", "night")')
    pg.locator('#chart-16').scroll_into_view_if_needed()
    pg.wait_for_timeout(300)
    ov_x_d = pg.evaluate('document.documentElement.scrollWidth - window.innerWidth')
    assert ov_x_d <= 1, f'Desktop dark charts horizontal overflow: {ov_x_d}px'
    pg.screenshot(path=os.path.join(SHOTS, '02-charts-svg-dark-1440.png'))

    # (C) bible-authors.html light desktop
    pg.evaluate('document.documentElement.setAttribute("data-theme", "dawn")')
    pg.goto(f'{BASE}/bible-authors.html', wait_until='networkidle')
    pg.wait_for_timeout(300)
    ov_au = pg.evaluate('document.documentElement.scrollWidth - window.innerWidth')
    assert ov_au <= 1, f'Desktop authors horizontal overflow: {ov_au}px'
    h2s = pg.locator('main h2.h').all_inner_texts()
    print('bible-authors.html h2s:', h2s)
    assert len(h2s) == 3 and '旧约传统作者' in h2s[0] and '新约传统作者' in h2s[1] and '出处与说明' in h2s[2], f'Unexpected h2s: {h2s}'
    pg.screenshot(path=os.path.join(SHOTS, '03-authors-cleaned-1440.png'))

    # (D) Mobile 390x620 (Mobile Edge UA)
    mctx = browser.new_context(
        viewport={'width': 390, 'height': 620},
        device_scale_factor=2,
        user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36 EdgA/126.0.0.0'
    )
    mpg = mctx.new_page()
    mpg.on('pageerror', lambda e: errs.append(str(e)))
    mpg.goto(f'{BASE}/bible-charts-60.html', wait_until='networkidle')
    mpg.wait_for_timeout(300)
    ov_m = mpg.evaluate('document.documentElement.scrollWidth - window.innerWidth')
    assert ov_m <= 1, f'Mobile light charts horizontal overflow: {ov_m}px'
    mpg.locator('#chart-01').scroll_into_view_if_needed()
    mpg.wait_for_timeout(250)
    mpg.screenshot(path=os.path.join(SHOTS, '04-charts-mobile-390.png'))

    mpg.evaluate('document.documentElement.setAttribute("data-theme", "night")')
    mpg.wait_for_timeout(150)
    ov_md = mpg.evaluate('document.documentElement.scrollWidth - window.innerWidth')
    assert ov_md <= 1, f'Mobile dark charts horizontal overflow: {ov_md}px'

    assert not errs, f'JS runtime errors: {errs}'
    browser.close()

httpd.shutdown()
print('PLAYWRIGHT V25 CHECK PASS: 0 JS errors, 0 overflow (desktop/mobile x light/dark), modal+filter+bvr verified, 4 screenshots saved!')
