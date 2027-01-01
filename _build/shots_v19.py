"""v19 visual verification screenshots (7 shots in /workspace/wb/shots/v19/)."""
import os
from playwright.sync_api import sync_playwright

OUT = '/workspace/wb/shots/v19'
os.makedirs(OUT, exist_ok=True)
BASE = 'http://127.0.0.1:8765'

with sync_playwright() as p:
    br = p.chromium.launch()

    # Mobile 390x844 @2x
    mctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
    mp = mctx.new_page()

    # 1. 01-tpanel-6systems-390.png — 🎨 panel showing all 6 annotation systems + off + 4 palettes
    mp.goto(f'{BASE}/covenant.html', wait_until='networkidle')
    mp.click('#tpBtn')
    mp.wait_for_selector('#tpanel:not([hidden])')
    mp.evaluate('document.getElementById("tpanel").scrollTop = 260')
    mp.wait_for_timeout(250)
    mp.screenshot(path=f'{OUT}/01-tpanel-6systems-390.png')
    mp.click('#tpBtn')

    # 2. 02-sys-highlighter-light-390.png — ✏️ 荧光手账 (light dawn theme, covenant.html)
    mp.evaluate('localStorage.setItem("wb-theme","dawn");localStorage.setItem("wb-mark","highlighter");localStorage.setItem("wb-markpal","fresh")')
    mp.goto(f'{BASE}/covenant.html', wait_until='networkidle')
    mp.locator('section.blk').first.scroll_into_view_if_needed()
    mp.wait_for_timeout(300)
    mp.screenshot(path=f'{OUT}/02-sys-highlighter-light-390.png')

    # 3. 03-sys-pen-light-390.png — ✒️ 彩色钢笔 (light dawn theme, creeds.html)
    mp.evaluate('localStorage.setItem("wb-theme","dawn");localStorage.setItem("wb-mark","pen");localStorage.setItem("wb-markpal","fresh")')
    mp.goto(f'{BASE}/creeds.html', wait_until='networkidle')
    mp.locator('#cr-apostles').scroll_into_view_if_needed()
    mp.wait_for_timeout(300)
    mp.screenshot(path=f'{OUT}/03-sys-pen-light-390.png')

    # 4. 04-sys-logic-dark-390.png — 📐 逻辑导图 (dark night theme, forms.html Heidelberg Q1)
    mp.evaluate('localStorage.setItem("wb-theme","night");localStorage.setItem("wb-mark","logic");localStorage.setItem("wb-markpal","fresh")')
    mp.goto(f'{BASE}/forms.html', wait_until='networkidle')
    mp.evaluate('document.querySelectorAll("details").forEach(d => d.open = true)')
    mp.locator('.hc-item').first.scroll_into_view_if_needed()
    mp.wait_for_timeout(300)
    mp.screenshot(path=f'{OUT}/04-sys-logic-dark-390.png')

    # 5. 05-sys-flash-dark-390.png — 🧠 闪记层次 (dark night theme, topics-redemptive.html)
    mp.evaluate('localStorage.setItem("wb-theme","night");localStorage.setItem("wb-mark","flash");localStorage.setItem("wb-markpal","fresh")')
    mp.goto(f'{BASE}/topics-redemptive.html', wait_until='networkidle')
    mp.locator('section.blk').first.scroll_into_view_if_needed()
    mp.wait_for_timeout(300)
    mp.screenshot(path=f'{OUT}/05-sys-flash-dark-390.png')

    # 6. 06-sys-classic-sepia-390.png — 📜 古典精装 (sepia theme, story.html)
    mp.evaluate('localStorage.setItem("wb-theme","sepia");localStorage.setItem("wb-mark","classic");localStorage.setItem("wb-markpal","warm")')
    mp.goto(f'{BASE}/story.html', wait_until='networkidle')
    mp.locator('section.blk').first.scroll_into_view_if_needed()
    mp.wait_for_timeout(300)
    mp.screenshot(path=f'{OUT}/06-sys-classic-sepia-390.png')

    # 7. 07-sys-prism-desktop-1440.png — 🌈 彩虹分层 (desktop 1440x900, covenant.html light)
    dctx = br.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)
    dp = dctx.new_page()
    dp.goto(f'{BASE}/covenant.html', wait_until='networkidle')
    dp.evaluate('localStorage.setItem("wb-theme","dawn");localStorage.setItem("wb-mark","prism");localStorage.setItem("wb-markpal","fresh")')
    dp.goto(f'{BASE}/covenant.html', wait_until='networkidle')
    dp.locator('section.blk').first.scroll_into_view_if_needed()
    dp.wait_for_timeout(300)
    dp.screenshot(path=f'{OUT}/07-sys-prism-desktop-1440.png')

    br.close()
print('Saved 7 v19 screenshots to', OUT)
