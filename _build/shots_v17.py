import os, sys
from playwright.sync_api import sync_playwright

OUT = '/workspace/wb/shots/v17'
os.makedirs(OUT, exist_ok=True)
BASE = 'http://127.0.0.1:8765'

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
    pg = ctx.new_page()

    # 1. Pure index.html (1.1 66卷书)
    pg.goto(f'{BASE}/index.html', wait_until='networkidle')
    pg.wait_for_timeout(300)
    pg.screenshot(path=f'{OUT}/01-index-mobile-390.png')

    # 2. 🎨 theme panel open showing 4-mode 标记系统 + 3-mode 圣经来源
    pg.goto(f'{BASE}/creeds.html', wait_until='networkidle')
    pg.click('#tpBtn')
    pg.wait_for_timeout(250)
    pg.screenshot(path=f'{OUT}/02-tpanel-mark-bible-390.png')
    pg.click('#tpBtn')

    # 3. Multi-chapter Bible popover (GEN.1.0-2.0) on story.html
    pg.goto(f'{BASE}/story.html', wait_until='networkidle')
    pg.locator('.bvr[data-r="GEN.1.0-2.0"]').first.scroll_into_view_if_needed()
    pg.wait_for_timeout(200)
    pg.locator('.bvr[data-r="GEN.1.0-2.0"]').first.click()
    pg.wait_for_selector('#vpop.in .vp-tab', timeout=5000)
    pg.wait_for_timeout(250)
    pg.screenshot(path=f'{OUT}/03-popover-chapter-390.png')
    pg.keyboard.press('Escape')

    # 4. story.html (2.1) HC Q19 collapsed by default
    hc19 = pg.locator('details:has-text("海德堡要理问答 第19问")').first
    hc19.scroll_into_view_if_needed()
    pg.wait_for_timeout(200)
    pg.screenshot(path=f'{OUT}/04-story-hc19-collapsed-390.png')

    # 5. creeds.html (6.1) zero clutter toolbar + refined typography & marks
    pg.goto(f'{BASE}/creeds.html', wait_until='networkidle')
    pg.locator('#cr-apostles').scroll_into_view_if_needed()
    pg.wait_for_timeout(250)
    pg.screenshot(path=f'{OUT}/05-creeds-mobile-390.png')

    # 6. forms.html (6.2) expanded Heidelberg Lord's Day 1 showing refined Q/A + marks
    pg.goto(f'{BASE}/forms.html', wait_until='networkidle')
    ld1 = pg.locator('#hc-ld1')
    ld1.scroll_into_view_if_needed()
    ld1.locator('summary').click()
    pg.wait_for_timeout(250)
    pg.screenshot(path=f'{OUT}/06-forms-mobile-390.png')

    # 7. books-matrix.html (1.2)
    pg.goto(f'{BASE}/books-matrix.html', wait_until='networkidle')
    pg.wait_for_timeout(300)
    pg.screenshot(path=f'{OUT}/07-books-matrix-390.png')

    # 8. canon-guide.html (1.3)
    pg.goto(f'{BASE}/canon-guide.html', wait_until='networkidle')
    pg.wait_for_timeout(300)
    pg.screenshot(path=f'{OUT}/08-canon-guide-390.png')

    br.close()
print('Captured 8 screenshots in', OUT)
