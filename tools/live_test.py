import subprocess,time,json
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(["python3","-m","http.server","8765","-d","/home/claude/goldtally/dist/preview"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
spot={"xau":{"price":3785.94,"currency":"USD","unit":"oz"},"spot_usd_oz":3785.94,"silver_usd_oz":46.29,"price_as_of":"2026-12-04T20:21:40Z","stale":False,"source":"xaus.com"}
pts=[{"d":"2026-%02d-%02d"%(m,d),"c":3500+m*20+d,"h":0,"l":0} for m in range(1,13) for d in range(1,29)]
pts[-1]={"d":"2026-12-04","c":3783.3,"h":1,"l":1};pts[-2]={"d":"2026-12-03","c":3770.9,"h":1,"l":1}
hist={"symbol":"XAUUSD","points":pts}
rates={"USD":1,"AED":3.6725,"PKR":276.32362,"INR":93.087307,"GBP":0.76,"EUR":0.87}
fx={"result":"success","time_last_update_utc":"Fri, 04 Dec 2026 00:02:32 +0000","base_code":"USD","rates":rates}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);pg=b.new_page()
    errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.route("https://xaus.com/api/v1/spot*",lambda r:r.fulfill(status=200,content_type="application/json",body=json.dumps(spot),headers={"access-control-allow-origin":"*"}))
    pg.route("https://xaus.com/api/v1/history*",lambda r:r.fulfill(status=200,content_type="application/json",body=json.dumps(hist),headers={"access-control-allow-origin":"*"}))
    pg.route("https://open.er-api.com/**",lambda r:r.fulfill(status=200,content_type="application/json",body=json.dumps(fx),headers={"access-control-allow-origin":"*"}))
    pg.goto("http://localhost:8765/index.html");pg.wait_for_timeout(800)
    print("ticker:",pg.locator("[data-ticker]").inner_text()[:160].replace("\n"," "))
    print("board oz:",pg.locator("[data-board] [data-o=oz]").inner_text(),"|",pg.locator("[data-board] [data-o=change]").inner_text())
    print("stamp:",pg.locator("[data-board] [data-stamp]").inner_text())
    print("melt 10g 14K:",pg.locator("[data-tool=value] [data-o=value]").inner_text())
    pg.goto("http://localhost:8765/gold-price/pkr/index.html");pg.wait_for_timeout(800)
    print("PKR per tola:",pg.locator("[data-board] [data-o=tola]").inner_text(),"| chart:",pg.locator("[data-o=chartnote]").first.inner_text())
    pg.locator("[data-range='1826']").first.click();pg.wait_for_timeout(200)
    print("5Y paths:",pg.locator("[data-chart] svg path").count())
    print("errors:",errs)
    b.close()
srv.terminate()
