import sys, subprocess, time
from playwright.sync_api import sync_playwright
pages = sys.argv[1].split(",")
widths = [int(w) for w in sys.argv[2].split(",")]
full = len(sys.argv) > 3 and sys.argv[3] == "full"
srv = subprocess.Popen(["python3", "-m", "http.server", "8765", "-d", "/home/claude/goldtally/dist/preview"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
FONT = "@font-face{font-family:Fraunces;src:url(file:///usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf);font-weight:700}"
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for pth in pages:
            for w in widths:
                pg = b.new_page(viewport={"width": w, "height": 900})
                errs = []
                pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
                pg.on("pageerror", lambda e: errs.append(str(e)))
                pg.goto(f"http://localhost:8765/{pth}")
                pg.add_style_tag(content="main>section,.ftr{content-visibility:visible!important}");pg.add_style_tag(content=FONT.replace("file:///usr/share/fonts/truetype/google-fonts/", "/__f/"))
                pg.wait_for_timeout(600)
                name = (pth.replace("/", "_").replace(".html", "") or "home") + f"_{w}.png"
                pg.screenshot(path=f"/tmp/shots/{name}", full_page=full)
                sw = pg.evaluate("document.documentElement.scrollWidth")
                print(name, "scrollWidth", sw, "errors:", [e for e in errs if "fonts.g" not in e and "ERR_" not in e][:5])
        b.close()
finally:
    srv.terminate()
