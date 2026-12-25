"""Automated WCAG contrast checker for all Mermaid SVG nodes across light & dark themes."""
import os, sys, glob, re, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEMES_TO_CHECK = ['dawn', 'sakura', 'sepia', 'spring', 'jade', 'amber', 'night', 'contrast']

class QuietHandler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=SITE, **kw)
    def log_message(self, *a): pass

def main():
    pages = []
    for fp in sorted(glob.glob(os.path.join(SITE, '*.html'))):
        if 'class="mersvg ' in open(fp).read():
            pages.append(os.path.basename(fp))
    print(f"Checking Mermaid contrast on {len(pages)} pages x {len(THEMES_TO_CHECK)} themes...")

    srv = ThreadingHTTPServer(('127.0.0.1', 0), QuietHandler)
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()

    fails = []
    total_nodes = 0
    min_ratio = 99.0

    js_audit = r"""() => {
      function parseRGB(str) {
        if (!str || str === 'none' || str === 'transparent') return null;
        const m = str.match(/rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)(?:[,\s/]+([\d.]+))?\)/);
        if (!m) return null;
        const a = m[4] !== undefined ? parseFloat(m[4]) : 1;
        if (a < 0.1) return null;
        return [parseFloat(m[1])/255, parseFloat(m[2])/255, parseFloat(m[3])/255];
      }
      function lum([r, g, b]) {
        const lin = c => c <= 0.03928 ? c/12.92 : Math.pow((c+0.055)/1.055, 2.4);
        return 0.2126*lin(r) + 0.7152*lin(g) + 0.0722*lin(b);
      }
      function ratio(c1, c2) {
        const l1 = lum(c1), l2 = lum(c2);
        return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
      }
      const res = [];
      for (const box of document.querySelectorAll('.mersvg')) {
        const st = getComputedStyle(box);
        if (st.display === 'none' || st.visibility === 'hidden') continue;
        const nodes = box.querySelectorAll('g.node');
        for (const n of nodes) {
          const shape = n.querySelector('rect, polygon, circle, ellipse, path.basic');
          const bg = shape ? parseRGB(getComputedStyle(shape).fill) : null;
          const lbl = n.querySelector('.nodeLabel, foreignObject span, foreignObject div, text');
          if (!lbl || !bg) continue;
          const txt = (lbl.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 32);
          if (!txt) continue;
          const fg = parseRGB(getComputedStyle(lbl).color) || parseRGB(getComputedStyle(lbl).fill);
          if (!fg) continue;
          const cr = ratio(fg, bg);
          res.push({ txt, cr: Math.round(cr*100)/100, fg: getComputedStyle(lbl).color, bg: getComputedStyle(shape).fill });
        }
      }
      return res;
    }"""

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx = b.new_context(viewport={'width': 390, 'height': 844})
        pg = ctx.new_page()
        for fn in pages:
            pg.goto(f'http://127.0.0.1:{port}/{fn}', wait_until='domcontentloaded')
            for th in THEMES_TO_CHECK:
                is_light = th in ('dawn','jade','amber','sakura','sepia','spring')
                pg.evaluate("""([t, lt]) => {
                  const d = document.documentElement;
                  d.dataset.theme = t;
                  d.classList.toggle('light', lt);
                }""", [th, is_light])
                nodes = pg.evaluate(js_audit)
                total_nodes += len(nodes)
                for nd in nodes:
                    if nd['cr'] < min_ratio: min_ratio = nd['cr']
                    if nd['cr'] < 4.5:
                        fails.append((fn, th, nd['txt'], nd['cr'], nd['fg'], nd['bg']))
        b.close()
    srv.shutdown()

    print(f"Checked {total_nodes} visible Mermaid SVG nodes across {len(pages)} pages x {len(THEMES_TO_CHECK)} themes.")
    print(f"Minimum contrast ratio observed: {min_ratio:.2f}:1")
    print(f"Failures (< 4.5:1): {len(fails)}")
    for f in fails[:25]:
        print("  FAIL:", f)
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
