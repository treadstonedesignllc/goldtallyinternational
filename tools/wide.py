import subprocess,time,sys
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(["python3","-m","http.server","8765","-d","/home/claude/goldtally/dist/preview"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    for u in sys.argv[1].split(","):
      for w in (390,820):
        pg=b.new_page(viewport={"width":w,"height":900});pg.goto("http://localhost:8765/"+u);pg.wait_for_timeout(400)
        print(u,w,pg.evaluate("""()=>{const W=document.documentElement.clientWidth;return (()=>{const r=[];const t=document.querySelector('.hdr-tools');r.push(t.getBoundingClientRect().width);document.querySelector('.nav-toggle span').style.display='none';r.push(t.getBoundingClientRect().width);document.querySelector('.nav-toggle span').style.display='';const s=document.querySelector('.cur-mini');s.style.width='90px';r.push(t.getBoundingClientRect().width);return r})()}"""))
    b.close()
srv.terminate()
