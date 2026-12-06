import sys, subprocess, time
from playwright.sync_api import sync_playwright
srv = subprocess.Popen(["python3", "-m", "http.server", "8766", "-d", "/home/claude/goldtally/dist/preview"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for w in [int(x) for x in sys.argv[1].split(",")]:
            pg = b.new_page(viewport={"width": w, "height": 900})
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.add_init_script("try{localStorage.setItem('gt.lang','en');localStorage.setItem('gt.country','AE');localStorage.setItem('gt.langAsked','1')}catch(e){}")
            pg.goto("http://localhost:8766/" + (sys.argv[2] if len(sys.argv) > 2 else "gold-market-signal/index.html"))
            pg.add_style_tag(content="main>section,.ftr{content-visibility:visible!important}.lang-modal{display:none!important}")
            h = pg.evaluate("document.body.scrollHeight")
            for y in range(0, h, 500):
                pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(120)
            pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(2600)
            pg.screenshot(path=f"/tmp/shots/" + (sys.argv[3] if len(sys.argv) > 3 else "sx") + f"_{w}.png", full_page=True)
            print(w, pg.evaluate("document.documentElement.scrollWidth"), errs[:3])
        b.close()
finally:
    srv.terminate()
