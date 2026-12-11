#!/usr/bin/env python3
"""Quick screenshots for v14.1 topic pages."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path("/workspace/wb/shots/v14_1")
OUT.mkdir(parents=True, exist_ok=True)
PAGES = [
    ("topics.html", "hub"),
    ("topics-redemptive.html", "redemptive"),
    ("topics-contrast.html", "contrast"),
    ("topics-promise.html", "promise"),
    ("topics-worship.html", "worship"),
    ("topics-people.html", "people"),
]
BASE = "http://127.0.0.1:8765/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    ctx = browser.new_context(
        viewport={"width": 390, "height": 844},
        device_scale_factor=2,
        user_agent=(
            "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
            "AppleWebKit/605.1.15 (KHTML, like Gecko) "
            "CriOS/120.0.0.0 Mobile/15E148 Safari/604.1 EdgA/120.0.0.0"
        ),
    )
    page = ctx.new_page()
    for fn, tag in PAGES:
        page.goto(BASE + fn, wait_until="load", timeout=60000)
        page.wait_for_timeout(800)
        path = OUT / f"m390_{tag}.png"
        page.screenshot(path=str(path), full_page=False)
        print("shot", path)
        # also one scrolled into first topic block if present
        page.evaluate("() => { const h=document.querySelector('h2.h'); if(h) h.scrollIntoView(); }")
        page.wait_for_timeout(400)
        path2 = OUT / f"m390_{tag}_h2.png"
        page.screenshot(path=str(path2), full_page=False)
        print("shot", path2)
    # desktop hub
    page.set_viewport_size({"width": 1440, "height": 900})
    page.goto(BASE + "topics.html", wait_until="load")
    page.wait_for_timeout(800)
    path = OUT / "d1440_hub.png"
    page.screenshot(path=str(path), full_page=False)
    print("shot", path)
    browser.close()
print("done")
