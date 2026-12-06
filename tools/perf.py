import subprocess,time,json,sys
from playwright.sync_api import sync_playwright
root=sys.argv[1]; pages=sys.argv[2].split(",")
srv=subprocess.Popen(["python3","-m","http.server","8766","-d",root],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
res={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    for path in pages:
        runs=[]
        for i in range(3):
            ctx=b.new_context(viewport={"width":390,"height":844},device_scale_factor=2)
            pg=ctx.new_page();cdp=ctx.new_cdp_session(pg)
            cdp.send("Network.enable");cdp.send("Network.emulateNetworkConditions",{"offline":False,"latency":150,"downloadThroughput":1.6*1024*1024/8,"uploadThroughput":750*1024/8})
            cdp.send("Emulation.setCPUThrottlingRate",{"rate":4})
            pg.route("https://fonts.googleapis.com/**",lambda r:r.fulfill(status=200,content_type="text/css",body="/*fonts*/"))
            pg.route("https://xaus.com/**",lambda r:r.abort());pg.route("https://open.er-api.com/**",lambda r:r.abort())
            pg.add_init_script("""window.__lcp=0;new PerformanceObserver(l=>{for(const e of l.getEntries())window.__lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});window.__cls=0;new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)window.__cls+=e.value}).observe({type:'layout-shift',buffered:true});""")
            pg.goto(f"http://localhost:8766/{path}",wait_until="load");pg.wait_for_timeout(1500)
            m=pg.evaluate("""()=>{const n=performance.getEntriesByType('navigation')[0];const f=performance.getEntriesByName('first-contentful-paint')[0];let bytes=0;for(const r of performance.getEntriesByType('resource'))bytes+=r.transferSize||0;return {fcp:f?f.startTime:0,lcp:window.__lcp,cls:window.__cls,load:n.loadEventEnd,bytes:bytes+n.transferSize,reqs:performance.getEntriesByType('resource').length}}""")
            runs.append(m);ctx.close()
        avg={k:round(sum(r[k] for r in runs)/len(runs),3 if k=='cls' else 0) for k in runs[0]}
        res[path]=avg;print(path,avg)
    b.close()
srv.terminate()
