import subprocess,time,json
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(["python3","-m","http.server","8767","-d","/home/claude/goldtally/dist/preview"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
spot={"spot_usd_oz":3785.94,"silver_usd_oz":46.29,"price_as_of":"2026-12-06T09:00:00Z","stale":False}
pts=[{"d":"2026-%02d-%02d"%(m,d),"c":3300+m*35+d,"h":0,"l":0} for m in range(1,13) for d in range(1,29)]
fx={"result":"success","time_last_update_utc":"Sun, 06 Dec 2026 00:02:32 +0000","rates":{"USD":1,"BDT":122.2,"AED":3.6725,"INR":88.4}}
rates=[{"karat":k,"price_per_gram":p,"currency":"BDT","source":"BAJUS","fetched_at":"2026-12-06T10:00:00Z"} for k,p in [("22",17955),("21",17145),("18",14730),("trad",12005)]]
H={"access-control-allow-origin":"*"}
def J(o): return lambda r:r.fulfill(status=200,content_type="application/json",body=json.dumps(o),headers=H)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    for W in (1366,390):
        ctx=b.new_context(viewport={"width":W,"height":900},timezone_id="Asia/Dhaka",locale="bn-BD")
        pg=ctx.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.route("https://xaus.com/api/v1/spot*",J(spot));pg.route("https://xaus.com/api/v1/history*",J({"points":pts}))
        pg.route("https://open.er-api.com/**",J(fx));pg.route("https://nrqiuyacbogixfnesjbv.supabase.co/rest/v1/local_rates*",J(rates))
        pg.route("https://fonts.googleapis.com/**",lambda r:r.fulfill(status=200,content_type="text/css",body=""))
        pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='@font-face{font-family:Fraunces;src:url(/__f/Lora-Variable.ttf);font-weight:700}';document.head.appendChild(s)})")
        pg.goto("http://localhost:8767/my-gold/index.html");pg.wait_for_timeout(1500)
        pg.screenshot(path=f"/tmp/shots/vault_picker_{W}.png")
        print("picker title:",pg.locator(".lang-card h2").inner_text())
        pg.click(".lang-go");pg.wait_for_timeout(500)
        print("lang:",pg.evaluate("document.documentElement.lang"),"| h1:",pg.locator("h1").inner_text())
        def add(t,vals,k):
            pg.click("[data-add] >> nth=0");pg.wait_for_timeout(250)
            pg.click(f'[data-type="{t}"]');pg.wait_for_timeout(150)
            for u,v in vals.items(): pg.fill(f'[data-u="{u}"][data-p="w"]',str(v))
            pg.click(".vw-next");pg.wait_for_timeout(150)
            pg.click(f'[data-k="{k}"]');pg.wait_for_timeout(150)
            pg.click(".vw-next");pg.wait_for_timeout(150)
            pg.click(".vw-skip");pg.wait_for_timeout(300)
        add("necklace",{"vori":1,"ana":1,"rati":3},"21")
        add("ring",{"ana":2},"21")
        add("bangle",{"ana":12},"22")
        add("bracelet",{"vori":1},"22")
        pg.wait_for_timeout(1500)
        print("total:",pg.locator("#v-total").inner_text(),"|",pg.locator("#v-basis").inner_text())
        print("compare:",pg.locator("#v-compare").inner_text().replace("\n"," | "))
        print("items:",[x.replace("\n"," ") for x in pg.locator(".vi").all_inner_texts()])
        print("weight:",pg.locator("#v-weight").inner_text(),"| pure:",pg.locator("#v-pure").inner_text())
        print("zakat:",pg.locator("#v-zakat").inner_text().replace("\n"," | "))
        print("src:",pg.locator("#v-src").inner_text())
        print("scrollW:",pg.evaluate("document.documentElement.scrollWidth"),"errors:",errs)
        pg.add_style_tag(content="main>section,.ftr{content-visibility:visible!important}")
        pg.screenshot(path=f"/tmp/shots/vault_bn_{W}.png",full_page=True)
        pg.click(".lang-fab");pg.wait_for_timeout(400)
        print("toggled to:",pg.evaluate("document.documentElement.lang"),pg.locator("h1").inner_text(),"| total:",pg.locator("#v-total").inner_text())
        pg.screenshot(path=f"/tmp/shots/vault_en_{W}.png",full_page=True)
        ctx.close()
    b.close()
srv.terminate()
