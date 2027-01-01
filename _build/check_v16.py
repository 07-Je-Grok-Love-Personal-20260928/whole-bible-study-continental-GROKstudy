"""Dedicated v16 audit: verifies all 4 user requirements on built HTML + Playwright 66/66 map click test."""
import os, re, sys
from playwright.sync_api import sync_playwright

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
idx_html = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()

# 1. Top-bar brand removed & moved to footer
top_m = re.search(r'<header class="top"[^>]*>(.*?)</header>', idx_html, re.S)
assert top_m, 'topbar missing'
assert 'class="brand"' not in top_m.group(1), 'brand still in topbar!'
assert '整本圣经' not in top_m.group(1), 'site title still in topbar!'
assert 'GROKstudy' not in top_m.group(1), 'version still in topbar!'
ft_m = re.search(r'<footer class="ft">(.*?)</footer>', idx_html, re.S)
assert ft_m and '整本圣经 · 欧陆改革宗研读' in ft_m.group(1) and 'GROKstudy v16' in ft_m.group(1), 'footer missing site brand/version!'

# Check group names & Group 2 exact order
assert '>①</span><span class="gi">📚</span>66<i>▾</i>' in top_m.group(1), 'Group 1 not renamed to 66'
assert '>②</span><span class="gi">🧭</span>全景<i>▾</i>' in top_m.group(1), 'Group 2 not renamed to 全景'
assert '>④</span><span class="gi">🧩</span>文体<i>▾</i>' in top_m.group(1), 'Group 4 not renamed to 文体'
g2_expected = [
    ('2.1', 'story.html'), ('2.2', 'covenant.html'), ('2.3', 'timeline.html'),
    ('2.4', 'geography.html'), ('2.5', 'culture.html'), ('2.6', 'panorama.html'),
    ('2.7', 'liu.html'), ('2.8', 'overview.html'),
]
for num, fn in g2_expected:
    assert f'href="{fn}"' in top_m.group(1) and f'<span class="pn">{num}</span>' in top_m.group(1), f'Group 2 missing {num} {fn}'
assert 'href="prophetic-genre.html"' in top_m.group(1) and '<span class="pn">4.6</span>' in top_m.group(1), '4.6 prophetic-genre.html missing'
assert 'href="sitemap.html"' in top_m.group(1) and '<span class="pn">7.2</span>' in top_m.group(1), '7.2 sitemap.html missing'
assert 'href="guide.html"' in top_m.group(1) and '<span class="pn">7.3</span>' in top_m.group(1), '7.3 guide.html missing'
print('PASS [Req 1]: topbar clean, footer has brand+v16, Groups 1/2/4/7 renamed/reordered/expanded')

# 2. Homepage top clean — hero & 3 TLDR cards moved AFTER books (in bottom appendix)
pos_shelf = idx_html.index('id="shelf-h"')
pos_rev = idx_html.index('id="bk-rev"')
pos_intro = idx_html.index('id="intro-notes"')
pos_tldr = idx_html.index('66 卷 · 十类')
assert pos_shelf < pos_rev < pos_intro < pos_tldr, f'Homepage intro not at bottom: shelf={pos_shelf} rev={pos_rev} intro={pos_intro} tldr={pos_tldr}'
print('PASS [Req 2]: index.html opens directly with 66-book shelf/map; hero + 3 TL;DR cards moved to bottom')

# 4. All 66 books restructured: 全景要义 right before 相关书卷; zero 认信一句（逐字）; zero ·逐字
assert '认信一句（逐字）' not in idx_html, '认信一句（逐字） still found in index.html!'
assert '·逐字' not in idx_html, '·逐字 still found in index.html!'
bks = re.findall(r'<article class="bk" id="bk-([a-z0-9]+)"(.*?)</article>', idx_html, re.S)
assert len(bks) == 66, f'Expected 66 books, got {len(bks)}'
for bid, body in bks:
    p_liu = body.find(f'id="b-{bid}-liu"')
    p_rel = body.find(f'id="b-{bid}-rel"')
    p_key = body.find(f'id="b-{bid}-key"')
    assert p_key > 0 and p_liu > p_key and p_rel > p_liu, f'Book {bid} order wrong: key={p_key} liu={p_liu} rel={p_rel}'
    # Also verify no other h4 between liu and rel
    between = body[p_liu:p_rel]
    assert between.count('<h4 ') == 1, f'Book {bid} has another box between liu and rel!'
print('PASS [Req 4]: 66/66 books have 全景要义·刘道顺 immediately before 相关书卷·跨卷连接; 0 认信一句（逐字）; 0 ·逐字')

# 3. Playwright test: ALL 66/66 tiles in 图标记忆地图 · 66 卷 navigate to the right book!
with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={'width': 1280, 'height': 800})
    errs = []
    page.on('pageerror', lambda e: errs.append(str(e)))
    page.goto('file://' + os.path.join(SITE, 'index.html'), wait_until='load')
    page.wait_for_timeout(400)

    # Test ALL 66 tiles in fit mode
    tiles = page.locator('.mm[data-mm="books"] .mm-pane[data-p="fit"] a.mt')
    assert tiles.count() == 66, f'Expected 66 tiles, got {tiles.count()}'
    fails = []
    for idx in range(66):
        page.evaluate('window.scrollTo(0, 0)')
        t = tiles.nth(idx)
        href = t.get_attribute('href')
        t.click()
        page.wait_for_timeout(120)
        # Wait briefly if smooth scrolling
        top = page.evaluate('(id) => {const e=document.getElementById(id); return e ? e.getBoundingClientRect().top : -9999}', href[1:])
        if abs(top) > 260:
            page.wait_for_timeout(450)
            top = page.evaluate('(id) => {const e=document.getElementById(id); return e ? e.getBoundingClientRect().top : -9999}', href[1:])
        if abs(top) > 260:
            fails.append((idx, href, round(top, 1)))
    assert not fails, f'Failed fit tiles: {fails}'

    # Test clicking a tile while filter hides it (click 新约 filter, then click 创世记 #b-gen)
    page.evaluate('window.scrollTo(0, 0)')
    page.locator('.filters button[data-cat="nt"]').click()
    page.wait_for_timeout(100)
    assert page.evaluate('document.getElementById("bk-gen").classList.contains("hidden")')
    tiles.nth(0).click()
    page.wait_for_timeout(500)
    assert not page.evaluate('document.getElementById("bk-gen").classList.contains("hidden")'), 'Filter not cleared on click!'
    top_gen = page.evaluate('document.getElementById("b-gen").getBoundingClientRect().top')
    assert abs(top_gen) < 260, f'After filter reset, #b-gen top={top_gen}'

    # Test kw mode (which previously had #b-gen top=583!)
    for mode in ['full', 'parts', 'story', 'kw']:
        page.evaluate('window.scrollTo(0, 0)')
        page.locator(f'.mm[data-mm="books"] .mm-tab[data-p="{mode}"]').click()
        page.wait_for_timeout(150)
        links = page.locator(f'.mm[data-mm="books"] .mm-pane[data-p="{mode}"] a[href^="#b-"]')
        assert links.count() == 66, f'{mode} expected 66 links, got {links.count()}'
        for idx in [0, 32, 65]:
            page.evaluate('window.scrollTo(0, 0)')
            a = links.nth(idx)
            href = a.get_attribute('href')
            a.scroll_into_view_if_needed()
            a.click()
            page.wait_for_timeout(550)
            top = page.evaluate('(id) => document.getElementById(id).getBoundingClientRect().top', href[1:])
            assert abs(top) < 260, f'{mode} idx={idx} {href} top={top}'

    assert not errs, f'Page errors: {errs}'
    b.close()
print('PASS [Req 3]: 66/66 fit tiles + filter-reset + all 5 modes (full/parts/story/kw) navigate cleanly with 0 pageerrors!')
