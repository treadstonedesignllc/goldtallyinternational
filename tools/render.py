import sys, os
sys.path.insert(0, "/home/claude/goldtally/build")
import art
from playwright.sync_api import sync_playwright
OUT = "/home/claude/goldtally/src"
og = open("og.html").read().replace("ART", art.hero_bars().replace('class="anim"', ''))
open("/tmp/og.html", "w").write(og)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto("file:///tmp/og.html"); pg.wait_for_timeout(300)
    pg.screenshot(path=f"{OUT}/assets/img/og-default.png")
    for size, name, square in [(32, "favicon-32.png", False), (180, "apple-touch-icon.png", True), (512, "icon-512.png", True)]:
        h = open("icon.html").read().replace("SIZE", str(size)).replace("RAD", "0" if square else str(size // 4)).replace("FS", str(int(size * 0.7)))
        open("/tmp/icon.html", "w").write(h)
        pg2 = b.new_page(viewport={"width": size, "height": size})
        pg2.goto("file:///tmp/icon.html"); pg2.wait_for_timeout(100)
        pg2.screenshot(path=f"{OUT}/static/{name}", omit_background=True)
    b.close()
print("ok")
