"""Shareable graphics for the Social Media Manager (A28) and Data Journalist (A27). Owner: A14, Graphic Designer.

    python3 tools/social_graphics.py                 # every set in SETS plus the market note card
    python3 tools/social_graphics.py gold-karats-explained
    python3 tools/social_graphics.py market-note     # daily card from src/static/data/market-brief.json

Output: ops/outbox/graphics/<slug>/ with
    carousel-1.png .. carousel-5.png   Instagram carousel, 1080 x 1350
    pinterest.png                      1000 x 1500
    x-linkedin.png                     1200 x 675
and ops/outbox/graphics/market-note/<date>-square.png (1080) and <date>-x-linkedin.png (1200 x 675).

Facts on every graphic are copied from the published page they promote (checked against dist/site before rendering).
Only our own brand and art. Never other brands' logos, characters or designs.
"""
import base64, html, io, json, os, re, sys
from datetime import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "ops", "outbox", "graphics")
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
LOGO = os.path.join(ROOT, "brand", "logo-large.png")
SITE = "goldtallyinternational.com"
E = html.escape

# ---------- visuals (HTML, brand palette) ----------

def v_ladder(scale=1.0):
    rows = [("24K", 99.9, "999", "99.9%"), ("22K", 91.67, "916", "91.67%"), ("21K", 87.5, "875", "87.5%"),
            ("18K", 75, "750", "75%"), ("14K", 58.5, "585", "58.5%"), ("9K", 37.5, "375", "37.5%")]
    r = "".join(f'<div class="lr"><b>{k}</b><div class="lt"><i style="width:{w}%"></i></div><span class="mk">{m}</span><span class="pc">{p}</span></div>' for k, w, m, p in rows)
    return f'<div class="ladder" style="font-size:{scale}em">{r}<div class="cap">Gold content by karat, with the hallmark fineness in parts per thousand</div></div>'


def v_units(scale=1.0, cols=2):
    units = [("Tola", "11.6638 g", "South Asia and the Gulf"), ("Vori", "11.664 g", "Bangladesh"), ("Tael", "37.429 g", "Hong Kong"),
             ("Luong", "37.5 g", "Vietnam"), ("Baht", "15.244 g", "Thailand"), ("Pawn", "8 g", "Sri Lanka"),
             ("Troy ounce", "31.1035 g", "World gold prices")]
    c = "".join(f'<div class="uc"><span>{n}</span><b>{g}</b><small>{w}</small></div>' for n, g, w in units)
    return f'<div class="units" style="font-size:{scale}em;grid-template-columns:repeat({cols},1fr)">{c}</div>'


def v_drivers(scale=1.0):
    d = ["Interest rates and the Federal Reserve", "The US dollar", "Central bank buying", "Investment demand and ETFs",
         "Crises, inflation and uncertainty", "Local duty, tax and currency"]
    r = "".join(f'<div class="dr"><b>{i + 1}</b><span>{E(t)}</span></div>' for i, t in enumerate(d))
    return f'<div class="drivers" style="font-size:{scale}em">{r}</div>'


SETS = {
    "gold-karats-explained": dict(
        page="/guides/gold-karats-explained/",
        kicker="Know your gold",
        title="Gold karat chart: 24K to 9K",
        hook="What does the karat number on your gold actually mean?",
        facts=["A karat is one part in 24: 24K is pure gold, 22K is 91.67% gold, 18K is 75% and 9K is 37.5%.",
               "Hallmarks give the same figure in parts per thousand, which is why 22K is stamped 916 and 18K is stamped 750."],
        check=["91.67", "916", "750", "37.5"],
        sources=["UK Hallmarking Act 1973", "Bureau of Indian Standards"],
        visual=v_ladder),
    "gold-weight-units-around-the-world": dict(
        page="/guides/gold-weight-units-around-the-world/",
        kicker="Know your gold",
        title="Gold weight units around the world",
        hook="Tola, vori, tael, baht: how many grams is each?",
        facts=["A tola is 11.6638 g, a Bangladeshi vori is 11.664 g, a Hong Kong tael is 37.429 g, a Vietnamese luong is 37.5 g, a Thai baht is 15.244 g and a Sri Lankan pawn is 8 g.",
               "A troy ounce, the unit world gold prices are quoted in, is 31.1035 g."],
        check=["11.6638", "11.664", "37.429", "15.244", "31.1035"],
        sources=["NIST Handbook 44", "Hong Kong Customs and Excise Department"],
        visual=v_units),
    "what-moves-the-gold-price": dict(
        page="/guides/what-moves-the-gold-price/",
        kicker="How the market works",
        title="What moves the gold price",
        hook="What actually moves the gold price?",
        facts=["Central banks bought 863 tonnes of gold in 2025, below the more than 1,000 tonnes a year of 2022 to 2024 but far above their 2010 to 2021 average of 473 tonnes a year.",
               "According to the Banque de France, mining provided about 75% of gold supply in 2023 and recycling about 25%."],
        check=["863 tonnes", "473 tonnes", "Banque de France"],
        sources=["World Gold Council", "Banque de France"],
        visual=v_drivers),
}

CSS = """
@font-face{font-family:Lora;src:url(file://LORA);font-weight:400 700}
*{box-sizing:border-box}
body{margin:0;overflow:hidden;position:relative;background:#0F0E0C;font-family:Inter,sans-serif;color:#fff}
.glow{position:absolute;right:-30%;top:-25%;width:120%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,rgba(201,162,75,.16),rgba(201,162,75,0) 60%)}
.logo{position:absolute;left:var(--pad);top:calc(var(--pad) * .8);height:var(--logo);width:auto}
.main{position:absolute;left:var(--pad);right:var(--pad);top:calc(var(--pad) * .8 + var(--logo) + 30px);bottom:calc(var(--pad) + 40px);display:flex;flex-direction:column;justify-content:center;gap:34px}
.kick{font:600 22px/1 Inter;letter-spacing:.14em;text-transform:uppercase;color:#E4C77F}
h1{font:700 var(--h1)/1.08 Lora;margin:0;letter-spacing:-.5px}
.fact{font:600 var(--fact)/1.28 Lora;margin:0;color:#fff}
.sub{font:400 28px/1.45 Inter;color:#CFC6B3;margin:0}
.foot{position:absolute;left:var(--pad);right:var(--pad);bottom:calc(14px + var(--pad) * .45);display:flex;justify-content:space-between;font:500 24px Inter;color:#9B9281}
.foot b{color:#E4C77F;font-weight:600}
.band{position:absolute;left:0;right:0;bottom:0;height:14px;background:linear-gradient(90deg,#8C6A1E,#C9A24B 35%,#E4C77F 60%,#C9A24B)}
.ladder{background:#1C1A16;border:2px solid #3A352B;border-radius:28px;padding:1.4em 1.5em 1.1em;font-size:1em}
.lr{display:grid;grid-template-columns:3.2em 1fr 3.4em 4.6em;align-items:center;gap:.8em;margin:.55em 0;font:500 26px Inter;color:#CFC6B3}
.lr b{font:700 34px Lora;color:#fff}.lt{height:22px;border-radius:11px;background:#2B2822;overflow:hidden}
.lt i{display:block;height:100%;border-radius:11px;background:#C9A24B}
.mk{font:700 28px Lora;color:#E4C77F;text-align:center;border:2px solid #8C6A1E;border-radius:8px;padding:2px 0}.pc{text-align:right}
.cap{font:400 20px Inter;color:#9B9281;margin-top:.9em}
.units{display:grid;gap:18px}
.uc{background:#F6F1E6;color:#0F0E0C;border-radius:22px;padding:20px 24px;display:flex;flex-direction:column;gap:4px}
.uc span{font:600 22px Inter;letter-spacing:.08em;text-transform:uppercase;color:#8C6A1E}.uc b{font:700 44px/1.1 Lora}.uc small{font:400 20px Inter;color:#5A5246}
.uc:last-child{background:#C9A24B}
.drivers{display:flex;flex-direction:column;gap:16px}
.dr{display:flex;align-items:center;gap:22px;background:#1C1A16;border:2px solid #3A352B;border-radius:20px;padding:18px 24px;font:600 30px/1.2 Inter}
.dr b{flex:none;width:54px;height:54px;border-radius:50%;background:#C9A24B;color:#0F0E0C;display:grid;place-items:center;font:700 30px Lora}
.srcs{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:18px}
.srcs li{font:600 40px/1.25 Lora;padding-left:36px;position:relative}.srcs li:before{content:"";position:absolute;left:0;top:.45em;width:16px;height:16px;border-radius:50%;background:#C9A24B}
.url{font:600 34px/1.3 Inter;color:#E4C77F;word-break:break-word}
.row{display:flex;gap:48px;align-items:center}.row>div{flex:1}
.pill{display:inline-block;font:600 22px Inter;color:#0F0E0C;background:#E4C77F;border-radius:999px;padding:10px 22px;align-self:flex-start}
.big{font:700 120px/1 Lora;color:#E4C77F}
.dr b.score{width:auto;min-width:54px;padding:0 16px;border-radius:999px}
.note{font:400 22px/1.45 Inter;color:#9B9281;margin:0}
"""


def frame(w, h, inner, foot_right, pad=72, logo=60, h1=76, fact=50):
    logo_uri = "data:image/png;base64," + base64.b64encode(open(LOGO, "rb").read()).decode()
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS.replace("LORA", LORA)}'
            f'body{{width:{w}px;height:{h}px;--pad:{pad}px;--logo:{logo}px;--h1:{h1}px;--fact:{fact}px}}</style></head><body>'
            f'<div class="glow"></div><img class="logo" src="{logo_uri}" alt=""><div class="main">{inner}</div>'
            f'<div class="foot"><span><b>{SITE}</b></span><span>{E(foot_right)}</span></div><div class="band"></div></body></html>')


def compress(png):
    from PIL import Image
    im = Image.open(io.BytesIO(png)).convert("RGB")
    out = io.BytesIO()
    im.quantize(colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(out, "PNG", optimize=True)
    return out.getvalue()


def shoot(browser, w, h, doc, path):
    pg = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
    pg.set_content(doc, wait_until="load")
    pg.evaluate("document.fonts.ready.then(()=>1)")
    over = pg.evaluate("(()=>{const m=document.querySelector('.main');return m.scrollHeight>m.clientHeight+4})()")
    data = compress(pg.screenshot(type="png"))
    pg.close()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "wb").write(data)
    return len(data), over


def check_facts(slug, s):
    fp = os.path.join(ROOT, "dist", "site", s["page"].strip("/"), "index.html")
    doc = open(fp).read()
    missing = [x for x in s["check"] + s["sources"] if x not in doc]
    if missing:
        raise SystemExit(f"{slug}: not found on the published page, fix the facts first: {missing}")


def render_set(b, slug, s):
    check_facts(slug, s)
    d = os.path.join(OUT, slug)
    url = SITE + s["page"]
    vis = s["visual"]
    out = []
    slides = [
        f'<div class="kick">{E(s["kicker"])}</div><h1>{E(s["hook"])}</h1>{vis()}',
        f'<div class="kick">The answer</div><p class="fact">{E(s["facts"][0])}</p>' + (vis(0.9) if vis is not v_units else ""),
        f'<div class="kick">Good to know</div><p class="fact">{E(s["facts"][1])}</p>',
        f'<div class="kick">Sources</div><ul class="srcs">' + "".join(f"<li>{E(x)}</li>" for x in s["sources"]) + '</ul><p class="sub">Every figure on our page links to its source.</p>',
        f'<div class="kick">Read the full guide</div><h1>{E(s["title"])}</h1><p class="url">{E(url)}</p><span class="pill">Gold Tally International</span>',
    ]
    for i, inner in enumerate(slides, 1):
        out.append((f"carousel-{i}.png",) + shoot(b, 1080, 1350, frame(1080, 1350, inner, f"{i} / 5", h1=72, fact=48 if i > 1 else 50), os.path.join(d, f"carousel-{i}.png")))
    pin = f'<div class="kick">{E(s["kicker"])}</div><h1>{E(s["title"])}</h1>{vis(1.0) if vis is not v_units else v_units(1.0, 2)}<p class="sub">{E(s["facts"][1])}</p>'
    out.append(("pinterest.png",) + shoot(b, 1000, 1500, frame(1000, 1500, pin, "Gold Tally International", pad=64, h1=68), os.path.join(d, "pinterest.png")))
    vis_x = vis(0.62) if vis is v_ladder else (v_units(0.62, 2).replace("<div class=\"uc\">", "<div class=\"uc\" style=\"padding:10px 16px\">") if vis is v_units else vis(0.7))
    if vis is v_units:
        vis_x = v_units_compact()
    if vis is v_drivers:
        vis_x = v_drivers_compact()
    x = f'<div class="row"><div><div class="kick">{E(s["kicker"])}</div><h1 style="margin-top:22px">{E(s["title"])}</h1><p class="sub" style="margin-top:18px;font-size:24px">{E(url)}</p></div><div>{vis_x}</div></div>'
    out.append(("x-linkedin.png",) + shoot(b, 1200, 675, frame(1200, 675, x, "Gold Tally International", pad=56, logo=48, h1=54), os.path.join(d, "x-linkedin.png")))
    return out


def v_units_compact():
    units = [("Tola", "11.6638 g"), ("Vori", "11.664 g"), ("Tael", "37.429 g"), ("Luong", "37.5 g"), ("Baht", "15.244 g"), ("Pawn", "8 g"), ("Troy oz", "31.1035 g")]
    c = "".join(f'<div class="uc" style="padding:10px 16px;border-radius:14px"><span style="font-size:15px">{n}</span><b style="font-size:28px">{g}</b></div>' for n, g in units)
    return f'<div class="units" style="grid-template-columns:repeat(2,1fr);gap:10px">{c}</div>'


def v_drivers_compact():
    d = ["Interest rates and the Fed", "The US dollar", "Central bank buying", "Investment demand and ETFs", "Crises, inflation, uncertainty", "Local duty, tax and currency"]
    r = "".join(f'<div class="dr" style="padding:8px 14px;font-size:21px;gap:14px;border-radius:14px"><b style="width:36px;height:36px;font-size:20px">{i + 1}</b><span>{E(t)}</span></div>' for i, t in enumerate(d))
    return f'<div class="drivers" style="gap:8px">{r}</div>'


LABELS = [(-1.2, "Strong bearish"), (-0.4, "Bearish"), (0.4, "Neutral"), (1.2, "Bullish"), (99, "Strong bullish")]  # as in src/assets/js/signal.js


def render_market_note(b):
    m = json.load(open(os.path.join(ROOT, "src", "static", "data", "market-brief.json")))
    up = datetime.strptime(m["updated"], "%Y-%m-%dT%H:%M:%SZ")
    day = f"{up.day} {up.strftime('%B %Y')}"
    spot = re.search(r"Spot gold (?:was|stood) at (\$[\d,]+\.\d+)(?: an ounce)? at ([\d:]+ GMT on [A-Za-z]+ \d+ [A-Za-z]+)", m["price_note"])
    if not spot:
        raise SystemExit("market-note: no spot price with a time found in price_note; not rendering")
    price, when = spot.group(1), spot.group(2)
    sc = m["fundamental"]["score"]
    lab = next(l for t, l in LABELS if sc <= t)
    conf = m["fundamental"].get("confidence", "")
    src = f"Gold Market Signal brief, {day}, {up.strftime('%H:%M')} GMT"
    d = os.path.join(OUT, "market-note")
    stem = up.strftime("%Y-%m-%d")
    sq = (f'<div class="kick">Gold market note · {E(day)}</div>'
          f'<div><p class="note" style="font-size:26px;margin-bottom:10px">Spot gold, per troy ounce</p><div class="big">{E(price)}</div>'
          f'<p class="note" style="font-size:24px;margin-top:14px">at {E(when)}</p></div>'
          f'<div class="dr" style="font-size:30px"><b class="score">{"+" if sc > 0 else ""}{sc:.2f}</b><span>Our analysis desk reading: {E(lab)}, {E(conf.lower())} confidence</span></div>'
          f'<p class="note">Source: {E(src)}. Not a forecast and not advice to buy or sell. Live reading: {SITE}/gold-market-signal/</p>')
    out = [("square",) + shoot(b, 1080, 1080, frame(1080, 1080, sq, "Not a forecast", pad=64, logo=54), os.path.join(d, f"{stem}-square.png"))]
    xw = (f'<div class="row"><div><div class="kick">Gold market note · {E(day)}</div><div class="big" style="font-size:96px;margin-top:20px">{E(price)}</div>'
          f'<p class="note" style="margin-top:10px">Spot gold per troy ounce at {E(when)}</p></div>'
          f'<div><div class="dr" style="font-size:24px"><b class="score">{"+" if sc > 0 else ""}{sc:.2f}</b><span>Analysis desk reading: {E(lab)}, {E(conf.lower())} confidence</span></div>'
          f'<p class="note" style="margin-top:18px">Source: {E(src)}. Not a forecast and not advice to buy or sell.</p></div></div>')
    out.append(("x-linkedin",) + shoot(b, 1200, 675, frame(1200, 675, xw, "Not a forecast", pad=56, logo=48), os.path.join(d, f"{stem}-x-linkedin.png")))
    return stem, out


def main():
    want = sys.argv[1:] or list(SETS) + ["market-note"]
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for slug in want:
            if slug == "market-note":
                stem, res = render_market_note(b)
                print("market-note", stem, [(n, f"{z // 1024} KB", "OVERFLOW" if o else "ok") for n, z, o in res])
            else:
                res = render_set(b, slug, SETS[slug])
                print(slug, [(n, f"{z // 1024} KB", "OVERFLOW" if o else "ok") for n, z, o in res])
        b.close()


if __name__ == "__main__":
    main()
