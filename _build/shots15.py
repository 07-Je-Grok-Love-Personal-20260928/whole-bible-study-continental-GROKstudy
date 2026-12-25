"""Capture v15 verification screenshots (including light-theme mobile shots matching user screenshots 1-3)."""
import os, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = '/workspace/wb/shots/v15'
os.makedirs(OUT, exist_ok=True)

class QuietHandler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw): super().__init__(*a, directory=SITE, **kw)
    def log_message(self, *a): pass

def set_theme(pg, th, is_light):
    pg.evaluate("""([t, lt]) => {
      localStorage.setItem('wb-theme', t);
      document.documentElement.dataset.theme = t;
      document.documentElement.classList.toggle('light', lt);
    }""", [th, is_light])
    pg.wait_for_timeout(250)

def main():
    srv = ThreadingHTTPServer(('127.0.0.1', 0), QuietHandler)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{port}'

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])

        # Mobile 390x844
        mctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        mpg = mctx.new_page()

        # 1. covenant.html sakura light theme: flowchart (Screenshot 1 fix)
        mpg.goto(f'{base}/covenant.html', wait_until='networkidle')
        set_theme(mpg, 'sakura', True)
        mpg.locator('#three').scroll_into_view_if_needed()
        mpg.wait_for_timeout(400)
        mpg.screenshot(path=f'{OUT}/covenant_light_flow_390.png')

        # 2. covenant.html sakura light theme: top area without legend (Screenshot 3 fix)
        mpg.locator('#frame').scroll_into_view_if_needed()
        mpg.evaluate("window.scrollBy(0, -320)")
        mpg.wait_for_timeout(400)
        mpg.screenshot(path=f'{OUT}/covenant_light_top_390.png')

        # 3. covenant.html sakura light theme: bottom moved legend
        mpg.locator('#srcnote').scroll_into_view_if_needed()
        mpg.wait_for_timeout(400)
        mpg.screenshot(path=f'{OUT}/covenant_light_bottom_390.png')

        # 4. timeline.html spring light theme: 11-station flowchart scrolled to 统一王国 (Screenshot 2 fix)
        mpg.goto(f'{base}/timeline.html', wait_until='networkidle')
        set_theme(mpg, 'spring', True)
        mpg.locator('.mersvg.ml').first.scroll_into_view_if_needed()
        mpg.evaluate("""() => {
          const el = document.querySelector('.mersvg.ml');
          if (el) el.scrollLeft = 420;
        }""")
        mpg.wait_for_timeout(400)
        mpg.screenshot(path=f'{OUT}/timeline_light_flow_390.png')

        # 5. topics-church.html mobile night: memory map + first topic
        mpg.goto(f'{base}/topics-church.html', wait_until='networkidle')
        set_theme(mpg, 'night', False)
        mpg.locator('#mm-church16').scroll_into_view_if_needed()
        mpg.wait_for_timeout(500)
        mpg.screenshot(path=f'{OUT}/topics_church_390.png')

        # 6. topics.html mobile night: 31-tile memory map
        mpg.goto(f'{base}/topics.html', wait_until='networkidle')
        set_theme(mpg, 'night', False)
        mpg.locator('#mm-topics27').scroll_into_view_if_needed()
        mpg.wait_for_timeout(500)
        mpg.screenshot(path=f'{OUT}/topics_hub_390.png')
        mctx.close()

        # Desktop 1440x900
        dctx = b.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)
        dpg = dctx.new_page()

        # 7. topics-church.html desktop dawn light theme: flowchart & table
        dpg.goto(f'{base}/topics-church.html', wait_until='networkidle')
        set_theme(dpg, 'dawn', True)
        dpg.locator('.mersvg.ml').first.scroll_into_view_if_needed()
        dpg.wait_for_timeout(400)
        dpg.screenshot(path=f'{OUT}/topics_church_light_1440.png')

        # 8. topics.html desktop night: 9 groups hub
        dpg.goto(f'{base}/topics.html', wait_until='networkidle')
        set_theme(dpg, 'night', False)
        dpg.locator('#groups').scroll_into_view_if_needed()
        dpg.wait_for_timeout(400)
        dpg.screenshot(path=f'{OUT}/topics_hub_1440.png')

        dctx.close()
        b.close()
    srv.shutdown()
    print('Captured 8 screenshots in', OUT)

if __name__ == '__main__':
    main()
