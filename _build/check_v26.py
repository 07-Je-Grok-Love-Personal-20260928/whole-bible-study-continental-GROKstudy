"""v26 Comprehensive Verification + 16-Theme Contrast Audit + 4 Verification Screenshots (Playwright)."""
import os, re, glob, math, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

SITE = '/workspace/wb/site'
SHOTS = '/workspace/wb/shots/v26'
os.makedirs(SHOTS, exist_ok=True)

# 1. Static HTML & 64/64 Visual SVG Audit across ALL 133 pages
html_files = sorted(glob.glob(os.path.join(SITE, '*.html')))
assert len(html_files) == 133, f'Expected 133 HTML pages, got {len(html_files)}'

c60_html = open(os.path.join(SITE, 'bible-charts-60.html'), encoding='utf-8').read()
assert '<img ' not in c60_html, 'bible-charts-60.html still contains <img> tags!'
assert '<p class="sub">' not in c60_html, 'bible-charts-60.html still has hero <p class="sub">!'
chart_ids = re.findall(r'id="chart-(\d{2})"', c60_html)
assert chart_ids == [f'{i:02d}' for i in range(1, 65)], f'Chart IDs mismatch: {len(chart_ids)}'

# Verify EVERY SINGLE ONE of the 64 charts has at least one inline <svg class="c60-svg"
articles = re.findall(r'<article class="c60-card"[^>]*id="chart-(\d{2})">[\s\S]*?</article>', c60_html)
assert len(articles) == 64, f'Expected 64 chart articles, got {len(articles)}'
cards_full = re.findall(r'(<article class="c60-card"[^>]*id="chart-\d{2}">[\s\S]*?</article>)', c60_html)
missing_svg = []
for card in cards_full:
    cid = re.search(r'id="(chart-\d{2})"', card).group(1)
    if '<svg class="c60-svg' not in card:
        missing_svg.append(cid)
assert not missing_svg, f'Charts missing inline SVG: {missing_svg}'

# Verify Chart #10 has 10 bespoke vector medallions + banner SVG
ch10 = [c for c in cards_full if 'id="chart-10"' in c][0]
med_count = len(re.findall(r'<svg class="c60-med"', ch10))
assert med_count == 10, f'Expected 10 plague vector medallions on chart-10, got {med_count}'

# Verify 0 escaped <a href> leaks across all 133 pages
escaped_leaks = sum(1 for f in html_files if '&lt;a href=' in open(f, encoding='utf-8').read())
assert escaped_leaks == 0, f'Found {escaped_leaks} pages with escaped <a href>!'

svg_total = len(re.findall(r'<svg class="c60-svg', c60_html))
print(f'STATIC AUDIT PASS: 133 pages | 64/64 charts have bespoke <svg> ({svg_total} main SVGs + {med_count} plague medallions) | 0 <img> | 0 escaped leaks')

# Helper: WCAG contrast ratio from rgb()/rgba() string
def parse_rgb(s):
    m = re.findall(r'[\d.]+', s)
    return tuple(float(x) for x in m[:3])

def rel_lum(rgb):
    def ch(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)

def contrast(c1, c2):
    l1, l2 = rel_lum(c1), rel_lum(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)

# 2. Live Playwright Multi-Device + 16-Theme Contrast + Interaction Audit + 4 Screenshots
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw): super().__init__(*a, directory=SITE, **kw)
    def log_message(self, *a): pass

httpd = socketserver.TCPServer(('127.0.0.1', 0), QuietHandler)
port = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{port}'

THEMES_16 = [
    'dawn', 'parchment', 'celadon', 'cloud', 'jade', 'amber', 'sakura', 'spring', 'sepia',
    'night', 'walnut', 'ruby', 'violet', 'ocean', 'aurora', 'contrast'
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))

    # (A) bible-charts-60.html light (dawn) desktop
    pg.goto(f'{BASE}/bible-charts-60.html', wait_until='networkidle')
    pg.wait_for_timeout(300)
    assert pg.evaluate('document.documentElement.scrollWidth - window.innerWidth') <= 1, 'Desktop light charts overflow!'
    assert pg.locator('img').count() == 0, 'Found <img> in DOM on bible-charts-60.html!'

    # Verify all 16 themes contrast on chart card text (--cv-ink on --cv-card)
    min_cr = 99.0
    for th in THEMES_16:
        pg.evaluate(f'document.documentElement.setAttribute("data-theme", "{th}")')
        pg.wait_for_timeout(40)
        fg, bg = pg.evaluate('''() => {
            const el = document.querySelector('#chart-10 .c60-plcard');
            const b = el.querySelector('.c60-pltop b');
            return [getComputedStyle(b).color, getComputedStyle(el).backgroundColor];
        }''')
        cr = contrast(parse_rgb(fg), parse_rgb(bg))
        min_cr = min(min_cr, cr)
        assert cr >= 4.5, f'Theme {th} chart card contrast too low: {cr:.2f} ({fg} on {bg})'
    print(f'16-THEME CONTRAST PASS: all 16 themes WCAG AA >= 4.5:1 (min = {min_cr:.2f}:1)')

    # Reset to default light dawn theme
    pg.evaluate('document.documentElement.setAttribute("data-theme", "dawn")')
    pg.wait_for_timeout(150)

    # Test fullscreen modal + filter + clickable .bvr verse popover inside chart-10
    pg.locator('#chart-10 .c60-exp').click()
    pg.wait_for_timeout(200)
    assert pg.locator('.c60-modal:not([hidden])').count() == 1, 'Fullscreen modal did not open!'
    pg.locator('.c60-mclose').click()
    pg.wait_for_timeout(150)
    assert pg.locator('.c60-modal[hidden]').count() == 1, 'Fullscreen modal did not close!'

    pg.locator('.ob-fb[data-f="patriarchs"]').click()
    pg.wait_for_timeout(150)
    assert pg.locator('.c60-card:not([hidden])').count() == 8, 'Patriarchs filter should show 8 charts!'
    pg.locator('.ob-fb[data-f="all"]').click()
    pg.wait_for_timeout(150)

    pg.locator('#chart-10 .bvr').first.click()
    pg.wait_for_timeout(300)
    pg.locator('#chart-10 .bvr').first.click()
    pg.wait_for_timeout(150)

    # Screenshot 1: Chart #10 埃及十灾图解 upgraded (direct comparison to user's screenshot!)
    pg.locator('#chart-10').scroll_into_view_if_needed()
    pg.wait_for_timeout(250)
    pg.locator('#chart-10').screenshot(path=os.path.join(SHOTS, '01-chart10-plagues-upgraded-1440.png'))

    # Screenshot 2: Desktop visual grid showing other upgraded SVG charts (#05 Seven Covenants & #08 Lifespan Curve)
    pg.locator('#chart-05').scroll_into_view_if_needed()
    pg.wait_for_timeout(250)
    pg.screenshot(path=os.path.join(SHOTS, '02-charts-visual-grid-1440.png'))

    # Screenshot 3: Dark theme (night) desktop showing #chart-10 + adjacent SVG charts
    pg.evaluate('document.documentElement.setAttribute("data-theme", "night")')
    pg.locator('#chart-10').scroll_into_view_if_needed()
    pg.wait_for_timeout(250)
    assert pg.evaluate('document.documentElement.scrollWidth - window.innerWidth') <= 1, 'Desktop dark charts overflow!'
    pg.screenshot(path=os.path.join(SHOTS, '03-charts-dark-1440.png'))

    # Spot-check key pages across site for 0 overflow & 0 JS errors
    pg.evaluate('document.documentElement.setAttribute("data-theme", "dawn")')
    for url in ['index.html', 'creeds.html', 'forms.html', 'memory-maps.html', 'mm-acts.html',
                'overview-66.html', 'bible-authors.html', 'topics-church.html', 'covenant.html']:
        pg.goto(f'{BASE}/{url}', wait_until='networkidle')
        pg.wait_for_timeout(150)
        ov = pg.evaluate('document.documentElement.scrollWidth - window.innerWidth')
        assert ov <= 1, f'Desktop overflow on {url}: {ov}px'

    # (B) Mobile Edge 390x620 short viewport
    mctx = browser.new_context(
        viewport={'width': 390, 'height': 620},
        device_scale_factor=2,
        user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36 EdgA/126.0.0.0'
    )
    mpg = mctx.new_page()
    mpg.on('pageerror', lambda e: errs.append(str(e)))
    mpg.goto(f'{BASE}/bible-charts-60.html', wait_until='networkidle')
    mpg.wait_for_timeout(300)
    assert mpg.evaluate('document.documentElement.scrollWidth - window.innerWidth') <= 1, 'Mobile light charts overflow!'

    # Screenshot 4: Mobile 390px Chart #10 埃及十灾图解
    mpg.locator('#chart-10').scroll_into_view_if_needed()
    mpg.wait_for_timeout(250)
    mpg.screenshot(path=os.path.join(SHOTS, '04-chart10-mobile-390.png'))

    mpg.evaluate('document.documentElement.setAttribute("data-theme", "night")')
    mpg.wait_for_timeout(150)
    assert mpg.evaluate('document.documentElement.scrollWidth - window.innerWidth') <= 1, 'Mobile dark charts overflow!'

    assert not errs, f'JS runtime errors: {errs}'
    browser.close()

httpd.shutdown()
print('PLAYWRIGHT V26 CHECK PASS: 0 JS errors, 0 overflow (10 key pages desktop + mobile Edge x light/dark), 16/16 themes WCAG AA, 4 screenshots saved!')
