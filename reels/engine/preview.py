"""Preview stills: python3 reels/engine/preview.py script.json out.png t1 t2 ... | scenes  (no voice, sample data)"""
import sys, json
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import render
from pathlib import Path
from PIL import Image
script = json.loads(Path(sys.argv[1]).read_text())
data = render.live_data(allow_sample=True); script = render.fill_tokens(script, data)
clips, words, dur = render.build_timeline(script, use_voice=False)
reel = {"series_label": script["series_label"], "scenes": script["scenes"], "words": words, "duration": dur}
Path('/tmp/preview.html').write_text(render.make_html(reel))
times = sys.argv[3:]
if times == ["scenes"]:
    times = []
    for s in script["scenes"]:
        times += [s["start"] + (s["end"] - s["start"]) * f for f in (.25, .85)]
times = [float(x) for x in times]
from playwright.sync_api import sync_playwright
ims = []
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.on("pageerror", lambda e: print("ERR", e))
    pg.goto("file:///tmp/preview.html"); pg.wait_for_function("window.READY !== undefined"); pg.evaluate("window.READY"); pg.wait_for_timeout(400)
    for t in times:
        pg.evaluate(f"render({t})"); pg.screenshot(path="/tmp/at.png"); ims.append(Image.open("/tmp/at.png").convert("RGB").resize((270, 480)))
    b.close()
cols = 8; rows = (len(ims) + cols - 1) // cols
W = Image.new("RGB", (270 * cols, 480 * rows))
from PIL import ImageDraw
for k, im in enumerate(ims):
    ImageDraw.Draw(im).text((5, 5), f"{times[k]:.1f}s", fill="red"); W.paste(im, ((k % cols) * 270, (k // cols) * 480))
W.save(sys.argv[2]); print("duration", dur, [(s["type"], s["start"], s["end"]) for s in script["scenes"]])
