"""v18 visual verification screenshots (6 shots in /workspace/wb/shots/v18/)."""
import os
from playwright.sync_api import sync_playwright

OUT = '/workspace/wb/shots/v18'
os.makedirs(OUT, exist_ok=True)
BASE = 'http://127.0.0.1:8765'

with sync_playwright() as p:
    br = p.chromium.launch()

    # Mobile 390px context
    mctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
    mp = mctx.new_page()

    # 1. 01-books-matrix-mobile-390.png (dark)
    mp.goto(f'{BASE}/books-matrix.html', wait_until='networkidle')
    mp.locator('#bm-matrix').scroll_into_view_if_needed()
    mp.wait_for_timeout(300)
    mp.screenshot(path=f'{OUT}/01-books-matrix-mobile-390.png')

    # 3. 03-tpanel-mark-palettes-390.png
    mp.goto(f'{BASE}/creeds.html', wait_until='networkidle')
    mp.click('#tpBtn')
    mp.wait_for_selector('#tpanel:not([hidden])')
    mp.evaluate('document.getElementById("tpanel").scrollTop = 340')
    mp.wait_for_timeout(250)
    mp.screenshot(path=f'{OUT}/03-tpanel-mark-palettes-390.png')
    mp.click('#tpBtn')

    # 4. 04-creeds-fresh-light-390.png (light theme)
    mp.evaluate('localStorage.setItem("wb-theme","dawn");localStorage.setItem("wb-mark","full");localStorage.setItem("wb-markpal","fresh")')
    mp.goto(f'{BASE}/creeds.html', wait_until='networkidle')
    mp.locator('#cr-apostles').scroll_into_view_if_needed()
    mp.wait_for_timeout(300)
    mp.screenshot(path=f'{OUT}/04-creeds-fresh-light-390.png')

    # 6. 06-covenant-fresh-light-390.png (light theme)
    mp.goto(f'{BASE}/covenant.html', wait_until='networkidle')
    mp.locator('section.blk').first.scroll_into_view_if_needed()
    mp.wait_for_timeout(300)
    mp.screenshot(path=f'{OUT}/06-covenant-fresh-light-390.png')

    # 5. 05-forms-fresh-dark-390.png (dark theme, Heidelberg LD1 expanded)
    mp.evaluate('localStorage.setItem("wb-theme","night");localStorage.setItem("wb-mark","full");localStorage.setItem("wb-markpal","fresh")')
    mp.goto(f'{BASE}/forms.html', wait_until='networkidle')
    ld1 = mp.locator('#hc-ld1')
    ld1.scroll_into_view_if_needed()
    ld1.locator('summary').click()
    mp.wait_for_timeout(300)
    mp.screenshot(path=f'{OUT}/05-forms-fresh-dark-390.png')
    mctx.close()

    # Desktop 1440px light theme context
    dctx = br.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=2)
    dp = dctx.new_page()
    dp.goto(f'{BASE}/books-matrix.html', wait_until='networkidle')
    dp.evaluate('localStorage.setItem("wb-theme","dawn");localStorage.setItem("wb-mark","full");localStorage.setItem("wb-markpal","fresh")')
    dp.reload(wait_until='networkidle')
    dp.locator('#bm-matrix').scroll_into_view_if_needed()
    dp.wait_for_timeout(300)
    dp.screenshot(path=f'{OUT}/02-books-matrix-desktop-1440-light.png')
    dctx.close()

    br.close()
print('Captured 6 v18 screenshots in', OUT)
