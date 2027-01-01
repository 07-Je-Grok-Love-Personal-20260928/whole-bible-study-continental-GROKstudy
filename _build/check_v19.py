"""v19 comprehensive automated verification (_build/check_v19.py).

Verifies:
1. High substantive <p> annotation coverage across all 118 HTML pages (>= 85%).
2. Zero raw markdown (==...== or **...**) leaked into <main>.
3. Zero trivial filler-word boxes (<span class="mk-logic">并且</span> etc.).
4. All 6 genuinely distinct annotation systems (highlighter, pen, logic, flash, classic, prism) + off
   exist in #tpanel, switch cleanly, persist in localStorage, and produce measurably DIFFERENT
   computed CSS styles (background-image, background-color, font-size, border, text-decoration-line, font-family).
5. WCAG >= 4.5:1 contrast across ALL 6 annotation systems x BOTH dark (night) & light (dawn) themes (0 failures).
6. #tpanel fits and scrolls cleanly with zero horizontal overflow on short mobile viewport (wk390s 390x620).
"""
import glob, os, re, sys
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

SITE = '/workspace/wb/site'
BASE = 'http://127.0.0.1:8765'

# 1. Static coverage & cleanliness audit across all 118 HTML files
MARK_CLS = {
    'mk-thesis','mk-core','mk-christ','mk-cov','mk-logic','mk-def','mk-mem','mk-warn',
    'hy','hg','hb','k','cx','key','ud','ub','ug','uo','uw','cr','must','mnf'
}
FILLERS = {'并且', '以及', '因为', '所以', '但是', '而且', '或者'}
files = sorted(glob.glob(f'{SITE}/*.html'))
subst_p = marked_p = 0
raw_md = []
filler_hits = 0

for f in files:
    fn = os.path.basename(f)
    if fn in ('ot.html', 'nt.html'):
        continue
    html = open(f, encoding='utf-8').read()
    # Check raw markdown inside <main>
    m_main = re.search(r'<main\b[^>]*>(.*?)</main>', html, re.S)
    if m_main:
        mbody = re.sub(r'<script\b[^>]*>.*?</script>', '', m_main.group(1), flags=re.S)
        if re.search(r'==[^=]{4,60}==', mbody):
            raw_md.append((fn, '==...=='))
        if re.search(r'\*\*[^*<]{4,60}\*\*', mbody):
            raw_md.append((fn, '**...**'))
    soup = BeautifulSoup(html, 'html.parser')
    main = soup.find('main')
    if not main:
        continue
    for sp in main.find_all('span', class_='mk-logic'):
        if sp.get_text(strip=True) in FILLERS:
            filler_hits += 1
    for p in main.find_all('p'):
        if p.find_parent(['footer','nav','aside','header','figcaption']):
            continue
        if p.find_parent(class_=re.compile(r'\b(legend-em|lgmini|srcl|srcft|tpanel|toc|mm|hero-sub)\b')):
            continue
        txt = p.get_text(' ', strip=True)
        if len(re.findall(r'[\u4e00-\u9fff]', txt)) < 18:
            continue
        subst_p += 1
        for el in p.find_all(['mark','span','b','strong']):
            if set(el.get('class') or []) & MARK_CLS:
                marked_p += 1
                break

cov_pct = marked_p * 100.0 / max(1, subst_p)
print(f'[1] Static audit: {len(files)} files | substantive <p>: {marked_p}/{subst_p} ({cov_pct:.1f}%) | raw_md: {raw_md} | filler_hits: {filler_hits}')
assert cov_pct >= 85.0, f'FAIL coverage {cov_pct:.1f}% < 85%'
assert not raw_md, f'FAIL raw markdown leaked: {raw_md}'
assert filler_hits == 0, f'FAIL filler_hits={filler_hits}'

# 2. Browser verification: 6 systems + off, distinct computed styles, persistence, WCAG contrast, short viewport
SYSTEMS = ['highlighter', 'pen', 'logic', 'flash', 'classic', 'prism', 'off']

def srgb_lum(rgb):
    def lin(c):
        c /= 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(rgb[0]) + 0.7152 * lin(rgb[1]) + 0.0722 * lin(rgb[2])

def contrast_ratio(fg, bg):
    l1, l2 = srgb_lum(fg), srgb_lum(bg)
    if l1 < l2:
        l1, l2 = l2, l1
    return (l1 + 0.05) / (l2 + 0.05)

def parse_rgba(s):
    m = re.match(r'rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)(?:\s*,\s*([\d.]+))?\s*\)', s or '')
    if not m:
        return (0, 0, 0, 0.0)
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)), float(m.group(4)) if m.group(4) is not None else 1.0)

def blend(fg_rgba, bg_rgb):
    a = fg_rgba[3]
    return (
        int(round(fg_rgba[0] * a + bg_rgb[0] * (1 - a))),
        int(round(fg_rgba[1] * a + bg_rgb[1] * (1 - a))),
        int(round(fg_rgba[2] * a + bg_rgb[2] * (1 - a))),
    )

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={'width': 390, 'height': 620}, device_scale_factor=2)
    page = ctx.new_page()
    page.goto(f'{BASE}/covenant.html', wait_until='networkidle')

    # Verify all 7 buttons exist in #tpanel and fit without horizontal overflow on wk390s (390x620)
    page.click('#tpBtn')
    page.wait_for_selector('#tpanel:not([hidden])')
    btns = page.eval_on_selector_all('.mkseg button[data-mark]', 'els => els.map(e => e.dataset.mark)')
    assert btns == SYSTEMS, f'FAIL mkseg buttons {btns} != {SYSTEMS}'
    tp_box = page.evaluate('''() => {
      const el = document.getElementById('tpanel');
      const r = el.getBoundingClientRect();
      return {w: r.width, h: r.height, sw: el.scrollWidth, cw: el.clientWidth, vh: window.innerHeight};
    }''')
    print(f'[2] tpanel wk390s (390x620): {tp_box}')
    assert tp_box['sw'] <= tp_box['cw'] + 2, f'FAIL tpanel horizontal overflow: {tp_box}'
    assert tp_box['h'] <= tp_box['vh'], f'FAIL tpanel taller than viewport: {tp_box}'
    page.click('#tpBtn')

    # Test switching + localStorage persistence + distinct computed styles on forms.html (has all 6 roles!)
    page.goto(f'{BASE}/forms.html', wait_until='networkidle')
    page.evaluate('document.querySelectorAll("details").forEach(d => d.open = true)')

    sigs = {}
    for sys_name in SYSTEMS:
        page.evaluate(f'window.__setMark("{sys_name}")')
        assert page.evaluate('document.documentElement.dataset.mark') == sys_name
        assert page.evaluate('localStorage.getItem("wb-mark")') == sys_name
        st = page.evaluate('''() => {
          const get = sel => {
            const el = document.querySelector('main ' + sel);
            if (!el) return null;
            const cs = getComputedStyle(el);
            return {
              bgImg: cs.backgroundImage !== 'none',
              bgCol: cs.backgroundColor,
              color: cs.color,
              fs: parseFloat(cs.fontSize),
              td: cs.textDecorationLine,
              bl: cs.borderLeftWidth,
              br: cs.borderRadius,
              bw: cs.borderTopWidth,
              ff: cs.fontFamily.slice(0, 20),
            };
          };
          return {
            thesis: get('.mk-thesis'),
            logic: get('.mk-logic'),
            christ: get('.mk-christ'),
            cov: get('.mk-cov'),
            def: get('.mk-def'),
          };
        }''')
        sigs[sys_name] = st

    # Verify each of the 6 active systems has a genuinely distinct visual signature
    assert sigs['highlighter']['thesis']['bgImg'] is True, 'highlighter thesis must have gradient brush stroke'
    assert sigs['pen']['thesis']['bgImg'] is False and parse_rgba(sigs['pen']['thesis']['bgCol'])[3] == 0.0, 'pen must have ZERO background fill'
    assert 'underline' in sigs['pen']['thesis']['td'], 'pen thesis must have underline'
    assert parseFloat_or_0(sigs['logic']['thesis']['bl']) >= 2.5 if False else float(sigs['logic']['thesis']['bl'].replace('px','')) >= 2.5, f"logic thesis must have left bar: {sigs['logic']['thesis']}"
    assert float(sigs['logic']['logic']['bw'].replace('px','')) >= 1.0, f"logic pivot must have border pill: {sigs['logic']['logic']}"
    assert sigs['flash']['thesis']['fs'] > sigs['highlighter']['thesis']['fs'], f"flash thesis must be larger than highlighter: {sigs['flash']['thesis']['fs']} vs {sigs['highlighter']['thesis']['fs']}"
    assert sigs['classic']['thesis']['bgImg'] is False and parse_rgba(sigs['classic']['thesis']['bgCol'])[3] == 0.0, 'classic must have zero background pill'
    assert float(sigs['prism']['thesis']['bw'].replace('px','')) >= 0.8 and float(sigs['prism']['christ']['bw'].replace('px','')) >= 0.8, f"prism must have glass card borders: {sigs['prism']}"
    assert sigs['off']['thesis']['bgImg'] is False and parse_rgba(sigs['off']['thesis']['bgCol'])[3] == 0.0, 'off must strip backgrounds'

    # Reload persistence check
    page.evaluate('window.__setMark("classic")')
    page.reload(wait_until='networkidle')
    assert page.evaluate('document.documentElement.dataset.mark') == 'classic', 'FAIL localStorage persistence after reload'
    page.evaluate('window.__setMark("highlighter")')
    print('[3] All 6 annotation systems + off verified: distinct computed CSS + localStorage persistence PASS')

    # 3. WCAG >= 4.5:1 contrast check across ALL 6 systems x Dark (night) & Light (dawn)
    min_cr = 99.0
    fails = []
    checked = 0
    for theme in ('night', 'dawn'):
        page.evaluate(f'window.__setTheme("{theme}")')
        page.evaluate('window.__setMarkPal("fresh")')
        page.wait_for_timeout(850)
        for sys_name in ['highlighter', 'pen', 'logic', 'flash', 'classic', 'prism']:
            page.evaluate(f'window.__setMark("{sys_name}")')
            page.wait_for_timeout(220)
            samples = page.evaluate('''() => {
              const card = document.querySelector('main section.blk, main .hc-item, main');
              let bg = getComputedStyle(document.body).backgroundColor;
              const roles = ['.mk-thesis', '.mk-christ', '.mk-cov', '.mk-logic', '.mk-def', '.mk-warn'];
              const out = [];
              for (const r of roles) {
                const el = document.querySelector('main ' + r);
                if (!el) continue;
                const cs = getComputedStyle(el);
                out.push({role: r, fg: cs.color, elBg: cs.backgroundColor, bodyBg: bg});
              }
              return out;
            }''')
            for s in samples:
                body_rgb = parse_rgba(s['bodyBg'])[:3]
                el_bg = parse_rgba(s['elBg'])
                eff_bg = blend(el_bg, body_rgb) if el_bg[3] > 0 else body_rgb
                fg_rgb = parse_rgba(s['fg'])[:3]
                cr = contrast_ratio(fg_rgb, eff_bg)
                checked += 1
                if cr < min_cr:
                    min_cr = cr
                if cr < 4.5:
                    fails.append((theme, sys_name, s['role'], round(cr, 2), s['fg'], eff_bg))

    print(f'[4] Contrast check across 6 systems x 2 themes: {checked} samples, min={min_cr:.2f}:1, fails={len(fails)}')
    if fails:
        print('CONTRAST FAILS:', fails)
    assert not fails, f'FAIL WCAG contrast: {fails}'

    br.close()

print('ALL v19 CHECKS PASSED!')
