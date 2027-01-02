"""v24 verification: 4 new pages across desktop 1440 & mobile 390 x dawn/night, interactive filters/search, lightbox, verse popover, 0 broken images, 0 overflow + 4 screenshots."""
import os, sys, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

SITE = "/workspace/wb/site"
SHOTS = "/workspace/wb/shots/v24"
os.makedirs(SHOTS, exist_ok=True)

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw): super().__init__(*a, directory=SITE, **kw)
    def log_message(self, *a): pass

srv = socketserver.TCPServer(("127.0.0.1", 0), QuietHandler)
PORT = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{PORT}/"

PAGES = ["overview-66.html", "bible-authors.html", "overview-visuals.html", "bible-charts-60.html"]
errors = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    for vp_name, vp in [("1440", {"width": 1440, "height": 900}), ("390", {"width": 390, "height": 620})]:
        ctx = browser.new_context(viewport=vp, device_scale_factor=2 if vp_name == "390" else 1)
        page = ctx.new_page()
        page_errs = []
        page.on("pageerror", lambda e: page_errs.append(str(e)))
        for fn in PAGES:
            for th in ["dawn", "night"]:
                page.goto(BASE + fn, wait_until="networkidle", timeout=30000)
                if th == "night":
                    page.evaluate("document.documentElement.dataset.theme='night'")
                    page.wait_for_timeout(120)
                # Force eager load of visible imgs for screenshot/check
                st = page.evaluate("""() => {
                    const ovf = document.documentElement.scrollWidth - window.innerWidth;
                    const imgs = Array.from(document.querySelectorAll('img')).filter(i => !i.closest('.lb-modal[hidden]'));
                    const missingSrc = imgs.filter(i => !i.getAttribute('src')).length;
                    const brokenLoaded = imgs.filter(i => i.complete && i.naturalWidth === 0).length;
                    const bodyTxt = document.body.innerText;
                    const escaped = (bodyTxt.match(/<a[ ]+href=/g) || []).length;
                    return {ovf, totalImgs: imgs.length, missingSrc, brokenLoaded, escaped};
                }""")
                if st["ovf"] > 2: errors.append(f"{fn} {vp_name} {th} overflow={st['ovf']}px")
                if st["missingSrc"] or st["brokenLoaded"]: errors.append(f"{fn} {vp_name} {th} imgs={st}")
                if st["escaped"]: errors.append(f"{fn} {vp_name} {th} escaped={st['escaped']}")
                # Capture required shots on dawn
                if th == "dawn":
                    if vp_name == "1440" and fn == "overview-66.html":
                        page.wait_for_timeout(300)
                        page.screenshot(path=os.path.join(SHOTS, "01-overview-66-1440.png"))
                    elif vp_name == "1440" and fn == "bible-authors.html":
                        page.evaluate("window.scrollTo(0, 560)")
                        page.wait_for_timeout(350)
                        page.screenshot(path=os.path.join(SHOTS, "02-bible-authors-1440.png"))
                    elif vp_name == "1440" and fn == "bible-charts-60.html":
                        page.wait_for_timeout(350)
                        page.screenshot(path=os.path.join(SHOTS, "03-bible-charts-60-1440.png"))
                    elif vp_name == "390" and fn == "overview-66.html":
                        page.wait_for_timeout(350)
                        page.screenshot(path=os.path.join(SHOTS, "04-overview-mobile-390.png"))

        # Interactive tests on desktop 1440
        if vp_name == "1440":
            # 1. overview-66 filter + search
            page.goto(BASE + "overview-66.html", wait_until="networkidle")
            page.click('.ob-fb[data-f="nt"]')
            nt_cnt = page.inner_text('.ob-cnt b')
            if nt_cnt != "27": errors.append(f"overview-66 NT filter expected 27 got {nt_cnt}")
            page.click('.ob-fb[data-f="all"]')
            page.fill('.ob-search', 'Genesis')
            g_cnt = page.inner_text('.ob-cnt b')
            if int(g_cnt) < 1: errors.append(f"overview-66 search Genesis got {g_cnt}")

            # 2. bible-authors filter + verse popover
            page.goto(BASE + "bible-authors.html", wait_until="networkidle")
            page.click('.ob-fb[data-f="nt"]')
            au_nt = page.inner_text('.ob-cnt b')
            if au_nt != "8": errors.append(f"bible-authors NT filter expected 8 got {au_nt}")

            # 3. bible-charts-60 filter + Lightbox zoom + next + Esc + verse popover
            page.goto(BASE + "bible-charts-60.html", wait_until="networkidle")
            page.click('.ob-fb[data-f="paul"]')
            p_cnt = page.inner_text('.ob-cnt b')
            if p_cnt != "8": errors.append(f"charts60 paul filter expected 8 got {p_cnt}")
            page.click('.ob-fb[data-f="all"]')
            page.click('#chart-01 .c60-imgw')
            page.wait_for_timeout(200)
            lb_open = page.evaluate("() => !document.querySelector('.lb-modal').hidden")
            if not lb_open: errors.append("charts60 lightbox did not open")
            page.click('[data-lb="next"]')
            page.wait_for_timeout(120)
            lb_cap = page.inner_text('.lb-cap')
            if "#02" not in lb_cap: errors.append(f"charts60 lightbox next cap={lb_cap}")
            page.click('[data-lb="zoom"]')
            zoomed = page.evaluate("() => document.querySelector('.lb-stage').classList.contains('zoomed')")
            if not zoomed: errors.append("charts60 lightbox zoom toggle failed")
            page.keyboard.press("Escape")
            page.wait_for_timeout(100)
            lb_closed = page.evaluate("() => document.querySelector('.lb-modal').hidden")
            if not lb_closed: errors.append("charts60 lightbox did not close on Esc")

            # Verse popover test on bible-charts-60
            bvr = page.locator('.bvr').first
            bvr.click()
            page.wait_for_timeout(300)
            pop_ok = page.evaluate("() => { const p = document.getElementById('vpop'); return p && !p.hidden && p.innerText.length > 15; }")
            if not pop_ok: errors.append("charts60 verse popover failed to open")
            bvr.click()
            page.wait_for_timeout(150)

        if page_errs: errors.extend([f"{vp_name} pageerror: {e}" for e in page_errs])
        ctx.close()
    browser.close()

srv.shutdown()

# Disk check for every single local image referenced in the 4 new pages
import re
for fn in PAGES:
    txt = open(os.path.join(SITE, fn)).read()
    for src in re.findall(r'<img[^>]+src="([^"]+)"', txt):
        if not src.startswith("http") and not os.path.exists(os.path.join(SITE, src)):
            errors.append(f"{fn} missing file on disk: {src}")

print(f"CHECK_V24: tested 4 pages x 2 viewports x 2 themes + interactive filters/lightbox/vpop | errors={len(errors)}")
for e in errors: print("  ERR:", e)
sys.exit(1 if errors else 0)
