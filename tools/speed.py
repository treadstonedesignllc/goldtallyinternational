"""A23 speed check: measure key pages of dist/site with Playwright on a throttled mobile profile.

Usage: python3 tools/speed.py [dist/site] [comma,separated,paths]
Reports per page (median of 3 runs): FCP, LCP, CLS, requests, first-party bytes raw and gzip,
largest image, render-blocking files, LCP element.
Third-party hosts (Google Fonts, xaus.com, open.er-api.com) are stubbed or blocked, so numbers
cover first-party files only. Gzip size estimates what Netlify sends compressed.
"""
import gzip, json, os, statistics, subprocess, sys, time
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

ROOT = sys.argv[1] if len(sys.argv) > 1 else "dist/site"
PAGES = (sys.argv[2].split(",") if len(sys.argv) > 2 else
         ["/", "/my-gold/", "/gold-market-signal/", "/gold-price/", "/gold-price/bdt/", "/gold-price/22k/",
          "/guides/", "/guides/gold-facts-and-figures/", "/tools/", "/gold-market-report/"])
PORT = 8767
OBS = """window.__lcp=0;window.__lcpEl='';new PerformanceObserver(l=>{for(const e of l.getEntries()){window.__lcp=e.startTime;const el=e.element;window.__lcpEl=el?(el.tagName.toLowerCase()+(el.className?'.'+String(el.className).split(' ')[0]:'')):''}}).observe({type:'largest-contentful-paint',buffered:true});
window.__cls=0;new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)window.__cls+=e.value}).observe({type:'layout-shift',buffered:true});"""


def local_file(url):
    path = urlparse(url).path
    f = os.path.join(ROOT, path.lstrip("/"))
    if path.endswith("/"):
        f = os.path.join(f, "index.html")
    return f if os.path.isfile(f) else None


def measure(b, path):
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg = ctx.new_page()
    cdp = ctx.new_cdp_session(pg)
    cdp.send("Network.enable")
    cdp.send("Network.emulateNetworkConditions", {"offline": False, "latency": 150,
             "downloadThroughput": 1.6 * 1024 * 1024 / 8, "uploadThroughput": 750 * 1024 / 8})
    cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4})
    pg.route("https://fonts.googleapis.com/**", lambda r: r.fulfill(status=200, content_type="text/css", body="/*fonts*/"))
    for host in ("https://xaus.com/**", "https://open.er-api.com/**", "https://fonts.gstatic.com/**"):
        pg.route(host, lambda r: r.abort())
    got = []
    pg.on("response", lambda r: got.append((r.url, r.request.resource_type)) if r.url.startswith(f"http://localhost:{PORT}") else None)
    pg.add_init_script(OBS)
    pg.goto(f"http://localhost:{PORT}{path}", wait_until="load")
    pg.wait_for_timeout(1500)
    m = pg.evaluate("""()=>{const f=performance.getEntriesByName('first-contentful-paint')[0];
      const rb=performance.getEntriesByType('resource').filter(r=>r.renderBlockingStatus==='blocking').map(r=>r.name);
      return {fcp:f?f.startTime:0,lcp:window.__lcp,cls:window.__cls,lcpEl:window.__lcpEl,rb:rb}}""")
    ctx.close()
    raw = gz = 0
    img = ("", 0)
    seen = set()
    for url, kind in got:
        f = local_file(url)
        if not f or f in seen:
            continue
        seen.add(f)
        data = open(f, "rb").read()
        raw += len(data)
        gz += len(gzip.compress(data, 9)) if kind in ("document", "script", "stylesheet", "fetch", "xhr") or f.endswith((".svg", ".json")) else len(data)
        if kind == "image" and len(data) > img[1]:
            img = (urlparse(url).path, len(data))
    m.update(reqs=len(got), raw=raw, gz=gz, img=img)
    return m


def main():
    srv = subprocess.Popen(["python3", "-m", "http.server", str(PORT), "-d", ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    import urllib.request
    for _ in range(50):  # wait until the local server answers (a fixed 1 s sleep failed once on 28 Dec)
        try:
            urllib.request.urlopen(f"http://localhost:{PORT}/", timeout=1).close()
            break
        except Exception:
            time.sleep(0.2)
    out = {}
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            measure(b, PAGES[0])  # warm-up: the first cold load in a fresh browser runs slow and skewed the first page
            for path in PAGES:
                runs = [measure(b, path) for _ in range(3)]
                med = lambda k: statistics.median(r[k] for r in runs)
                last = runs[-1]
                out[path] = {"fcp_ms": round(med("fcp")), "lcp_ms": round(med("lcp")), "cls": round(med("cls"), 3),
                             "requests": last["reqs"], "kb_raw": round(last["raw"] / 1024), "kb_gzip": round(last["gz"] / 1024),
                             "largest_img": f'{last["img"][0]} {round(last["img"][1] / 1024)} KB' if last["img"][1] else "none",
                             "render_blocking": [urlparse(u).path or u for u in last["rb"]], "lcp_el": last["lcpEl"]}
                print(path, json.dumps(out[path]))
            b.close()
    finally:
        srv.terminate()
    return out


if __name__ == "__main__":
    main()
