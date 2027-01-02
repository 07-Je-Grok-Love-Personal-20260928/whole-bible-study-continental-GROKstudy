import os, re, json, http.server, threading
from playwright.sync_api import sync_playwright

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = "/workspace/wb/shots/v23"
os.makedirs(SHOTS, exist_ok=True)

# 1. Static check: 0 mid-page .crsub in creeds.html
CR = json.load(open(os.path.join(SITE, "_build/data/cci/creeds.json"), encoding="utf-8"))
cr_html = open(os.path.join(SITE, "creeds.html"), encoding="utf-8").read()
assert "crsub" not in cr_html, "Found mid-page .crsub in creeds.html!"

# Start local HTTP server
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=SITE, **kwargs)
    def log_message(self, format, *args):
        pass

srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler)
port = srv.server_address[1]
t = threading.Thread(target=srv.serve_forever, daemon=True)
t.start()
base = f"http://127.0.0.1:{port}"

PAGES = [
    "topics.html", "topics-people.html", "topics-church.html", "creeds.html",
    "forms.html", "index.html", "story.html", "covenant.html",
    "memory-maps.html", "mm-acts.html", "liu-ot01.html", "history.html"
]

with sync_playwright() as p:
    browser = p.chromium.launch()

    # Desktop 1440x900 checks
    ctx = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    pg = ctx.new_page()

    narrow_failures = []
    overflow_failures = []

    for fn in PAGES:
        pg.goto(f"{base}/{fn}", wait_until="networkidle")
        pg.wait_for_timeout(150)

        # Check horizontal overflow
        ov = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if ov > 1:
            overflow_failures.append((fn, "desktop1440", ov))

        # Check multi-line <p> and <li> width fill ratio against their immediate block container
        res = pg.evaluate("""() => {
            const bad = [];
            let checked = 0;
            const els = document.querySelectorAll('main p, main li');
            for (const el of els) {
                const cs = getComputedStyle(el);
                if (cs.display === 'none' || cs.visibility === 'hidden') continue;
                if (el.closest('details:not([open]), .tpanel, .ndd, .mnav, .toc, table, .donut, .legend-em, .steps, .kcard')) continue;
                const r = el.getBoundingClientRect();
                if (r.width < 100 || r.height < 10) continue;
                const lh = parseFloat(cs.lineHeight) || 24;
                if (r.height < lh * 1.7) continue; // only multi-line
                const par = el.parentElement;
                if (!par) continue;
                const pcs = getComputedStyle(par);
                if (pcs.display.includes('flex') || pcs.display.includes('grid')) continue;
                const pr = par.getBoundingClientRect();
                const padL = parseFloat(pcs.paddingLeft) || 0;
                const padR = parseFloat(pcs.paddingRight) || 0;
                const avail = pr.width - padL - padR;
                if (avail < 300) continue;
                checked++;
                const ratio = r.width / avail;
                if (ratio < 0.88) {
                    bad.push({
                        tag: el.tagName,
                        cls: el.className,
                        w: Math.round(r.width),
                        avail: Math.round(avail),
                        ratio: Number(ratio.toFixed(2)),
                        txt: el.innerText.trim().slice(0, 60)
                    });
                }
            }
            return { checked, bad };
        }""")
        if res["bad"]:
            narrow_failures.append((fn, res["bad"][:5]))
        print(f"  {fn}: desktop overflow={ov}px, multi-line p/li checked={res['checked']}, narrow={len(res['bad'])}")

    # Specific interactive / DOM assertions + 5 AFTER screenshots
    # Shot 1: topics.html Section 四
    pg.goto(f"{base}/topics.html", wait_until="networkidle")
    pg.wait_for_timeout(150)
    sec4_check = pg.evaluate("""() => {
        const h = document.getElementById('extra');
        const grid = h.nextElementSibling;
        const txt = grid.innerText;
        const links = [...grid.querySelectorAll('a')].map(a => ({href: a.getAttribute('href'), text: a.innerText}));
        return { hasRawA: txt.includes('<a '), links };
    }""")
    assert not sec4_check["hasRawA"], f"Raw <a still in topics.html: {sec4_check}"
    assert len(sec4_check["links"]) == 5, f"Expected 5 links in topics.html Section 四, got {sec4_check['links']}"
    print("PASS: topics.html Section 四 has 5 real clickable links & 0 raw HTML")
    pg.locator("#extra").scroll_into_view_if_needed()
    pg.evaluate("() => window.scrollBy(0, -80)")
    pg.wait_for_timeout(150)
    pg.screenshot(path=f"{SHOTS}/01-topics-links-fixed-1440.png")

    # Verify history.html link too
    pg.goto(f"{base}/history.html", wait_until="networkidle")
    hist_ok = pg.evaluate("""() => {
        const main = document.querySelector('main');
        return !main.innerText.includes('<a ') && !!main.querySelector('a[href="kings-chronicles.html"]');
    }""")
    assert hist_ok, "history.html link check failed!"
    print("PASS: history.html has real clickable kings-chronicles.html link & 0 raw HTML")

    # Shot 2: topics-people.html 7. 雅各
    pg.goto(f"{base}/topics-people.html", wait_until="networkidle")
    pg.wait_for_timeout(150)
    pg.evaluate("""() => {
        const el = [...document.querySelectorAll('details, summary, h4, h3, .card')].find(e => e.innerText.includes('7. 雅各') || e.innerText.includes('7.雅各'));
        if (el) {
            const d = el.closest('details');
            if (d) d.open = true;
            el.scrollIntoView({block: 'start'});
            window.scrollBy(0, -70);
        }
    }""")
    pg.wait_for_timeout(200)
    pg.screenshot(path=f"{SHOTS}/02-topics-people-fullwidth-1440.png")

    # Shot 3: topics-church.html 二、教会与圣礼
    pg.goto(f"{base}/topics-church.html", wait_until="networkidle")
    pg.wait_for_timeout(150)
    pg.evaluate("""() => {
        const el = [...document.querySelectorAll('h2')].find(e => e.innerText.includes('教会与圣礼'));
        if (el) {
            el.scrollIntoView({block: 'start'});
            window.scrollBy(0, -70);
        }
    }""")
    pg.wait_for_timeout(200)
    pg.screenshot(path=f"{SHOTS}/03-topics-church-fullwidth-1440.png")

    # Shot 4 & 5: creeds.html Athanasian Creed + 结构钩子 + DOM verbatim check
    pg.goto(f"{base}/creeds.html", wait_until="networkidle")
    pg.wait_for_timeout(150)
    for k in ("apostles", "nicene", "athanasian"):
        dom_txt = pg.locator(f"#cr-{k}").inner_text()
        assert re.sub(r"\s", "", dom_txt) == re.sub(r"\s", "", CR[k]["text"]), f"DOM Verbatim mismatch in {k}!"
    print("PASS: All 3 creeds 100% verbatim in live DOM & 0 mid-page .crsub")
    ath_check = pg.evaluate("""() => {
        const rows = [...document.querySelectorAll('#cr-athanasian .ath-row')];
        const nums = rows.map(r => r.querySelector('.num')?.innerText.trim());
        const expected = Array.from({length: 42}, (_, i) => (i+1) + ')');
        return { count: rows.length, match: JSON.stringify(nums) === JSON.stringify(expected), sample: nums.slice(8, 15) };
    }""")
    assert ath_check["count"] == 42 and ath_check["match"], f"Athanasian numbering failed: {ath_check}"
    print("PASS: Athanasian Creed has 42 intact rows 1)..42), sample:", ath_check["sample"])

    pg.locator("#cr-athanasian").scroll_into_view_if_needed()
    pg.evaluate("() => window.scrollBy(0, -70)")
    pg.wait_for_timeout(150)
    pg.screenshot(path=f"{SHOTS}/04-creeds-athanasian-clean-1440.png")

    pg.evaluate("""() => {
        const el = [...document.querySelectorAll('.note, .co')].find(e => e.innerText.includes('结构钩子'));
        if (el) {
            el.scrollIntoView({block: 'center'});
        }
    }""")
    pg.wait_for_timeout(150)
    pg.screenshot(path=f"{SHOTS}/05-creeds-hook-fullwidth-1440.png")

    # Mobile 390x620 overflow checks
    mctx = browser.new_context(viewport={"width": 390, "height": 620}, device_scale_factor=2, is_mobile=True, has_touch=True)
    mpg = mctx.new_page()
    for fn in ("topics.html", "topics-people.html", "topics-church.html", "creeds.html", "history.html", "index.html"):
        mpg.goto(f"{base}/{fn}", wait_until="networkidle")
        mpg.wait_for_timeout(120)
        ov = mpg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if ov > 1:
            overflow_failures.append((fn, "mobile390", ov))
        print(f"  {fn}: mobile390 overflow={ov}px")

    browser.close()

srv.shutdown()

assert not narrow_failures, f"Narrow prose failures: {narrow_failures}"
assert not overflow_failures, f"Overflow failures: {overflow_failures}"
print("ALL v23 CHECKS PASSED! 0 narrow prose blocks, 0 overflow, 5 screenshots saved.")
