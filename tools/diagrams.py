"""Original explanatory diagrams for guides (A14, Graphic Designer).

Renders each diagram from HTML with Playwright into src/static/img/diagrams/<name>.webp and .png (fallback),
1200 px wide. Guides embed them with figure() below: <picture>, width and height, alt text and a visible caption.

    python3 tools/diagrams.py          # render all
    python3 tools/diagrams.py karat    # render names containing "karat"

Schematic drawings only: no official logos, assay office symbols or other brands' designs are drawn.
Figures must match the guide text (karat chart: build/articles/2026-12-09-01-gold-karats-explained.py;
hallmarks: build/content_guides.py gold-hallmarks-explained; 916: build/articles/2026-12-06-02-what-is-916-gold.py).
"""
import io, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "src", "static", "img", "diagrams")
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"

BASE = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Lora;src:url(file://{LORA});font-weight:400 700}}
*{{box-sizing:border-box}}
body{{margin:0;width:1200px;background:#F6F1E6;font-family:Inter,sans-serif;color:#1C1A16}}
.wrap{{padding:48px 56px 34px}}
h1{{font:700 40px/1.15 Lora;margin:0;letter-spacing:-.3px}}
.sub{{font:400 21px/1.4 Inter;color:#5B5447;margin:10px 0 0}}
.foot{{display:flex;justify-content:space-between;margin-top:30px;padding-top:16px;border-top:2px solid #E4D8BE;font:500 17px Inter;color:#7A7060}}
.foot b{{color:#8C6A1E;font-weight:600}}
"""

KARATS = [(24, "999 / 999.9", "99.9%+"), (23, "958", "95.8%"), (22, "916", "91.6%"), (21, "875", "87.5%"), (20, "833", "83.3%"),
          (18, "750", "75%"), (14, "585", "58.5%"), (10, "417", "41.7%"), (9, "375", "37.5%")]


def karat_chart():
    rows = ""
    for k, mark, pct in KARATS:
        cells = "".join(f'<i class="{"g" if n < k else "o"}"></i>' for n in range(24))
        rows += f'<div class="r"><div class="k">{k}K</div><div class="cells">{cells}</div><div class="m">{mark}</div><div class="p">{pct}</div></div>'
    css = """
.hd,.r{display:grid;grid-template-columns:90px 1fr 150px 160px;align-items:center;gap:18px}
.hd{margin-top:30px;font:600 15px Inter;letter-spacing:.1em;text-transform:uppercase;color:#7A7060;padding-bottom:8px}
.r{padding:9px 0;border-top:1px solid #E9DFCA}
.k{font:700 30px Lora}
.cells{display:grid;grid-template-columns:repeat(24,1fr);gap:3px}
.cells i{display:block;height:30px;border-radius:4px}
.cells i.g{background:linear-gradient(180deg,#E4C77F,#C9A24B)}
.cells i.o{background:#D9D2C3}
.m{font:600 26px Inter;color:#1C1A16;font-variant-numeric:tabular-nums}
.p{font:500 24px Inter;color:#5B5447;text-align:right;font-variant-numeric:tabular-nums}
.key{display:flex;gap:26px;margin-top:18px;font:500 18px Inter;color:#5B5447}
.key span{display:inline-flex;align-items:center;gap:8px}.key i{width:22px;height:18px;border-radius:4px;display:inline-block}
"""
    body = f"""<div class="wrap"><h1>Gold karat chart: 24K to 9K</h1>
<p class="sub">Each row is 24 parts. The gold squares are the parts of pure gold. The fineness mark is the same purity in parts per 1,000.</p>
<div class="hd"><div>Karat</div><div>Parts of pure gold in 24</div><div>Fineness mark</div><div style="text-align:right">Pure gold</div></div>
{rows}
<div class="key"><span><i style="background:#C9A24B"></i>Pure gold</span><span><i style="background:#D9D2C3"></i>Other metals (silver, copper, zinc and others)</span></div>
<div class="foot"><span><b>goldtallyinternational.com</b>/guides/gold-karats-explained/</span><span>Fineness = karat ÷ 24 × 1,000. 23K is also sold as 965 in Thailand.</span></div></div>"""
    return BASE + css + "</style></head><body>" + body + "</body></html>"


MARK_CSS = """
.band{margin:34px auto 0;width:1000px;height:150px;border-radius:75px;background:linear-gradient(180deg,#F1DB9E,#C9A24B 45%,#A8812D);
 display:flex;align-items:center;justify-content:center;gap:34px;box-shadow:inset 0 -10px 18px rgba(0,0,0,.18),inset 0 8px 14px rgba(255,255,255,.35)}
.st{height:76px;min-width:76px;padding:0 18px;border:3px solid #5E4512;border-radius:10px;display:grid;place-items:center;
 font:700 34px Inter;color:#4A360C;background:rgba(255,255,255,.12);letter-spacing:.04em;position:relative}
.st .n{position:absolute;top:-58px;left:50%;transform:translateX(-50%);width:40px;height:40px;border-radius:50%;background:#1C1A16;color:#fff;font:700 21px Inter;display:grid;place-items:center;letter-spacing:0}
.st.shield{border-radius:10px 10px 38px 38px}
.st.oval{border-radius:40px}
.st.dash{border-style:dashed}
.ex{font:500 16px Inter;color:#7A7060;text-align:center;margin-top:12px}
.parts{display:grid;gap:18px;margin-top:30px}
.pt{display:grid;grid-template-columns:44px 1fr;gap:16px;align-items:start;background:#fff;border:1px solid #E4D8BE;border-radius:16px;padding:18px 20px}
.pt .n{width:40px;height:40px;border-radius:50%;background:#1C1A16;color:#fff;font:700 21px Inter;display:grid;place-items:center}
.pt h3{font:700 24px Lora;margin:2px 0 4px}.pt p{font:400 19px/1.4 Inter;color:#4A4438;margin:0}
.opt{font:600 13px Inter;letter-spacing:.08em;text-transform:uppercase;color:#8C6A1E;margin-left:8px}
"""


def mark_page(title, sub, stamps, parts, cols, note, url):
    st = "".join(f'<div class="st {c}"><span class="n">{i + 1}</span>{t}</div>' for i, (t, c) in enumerate(stamps))
    pts = "".join(f'<div class="pt"><span class="n">{i + 1}</span><div><h3>{h}{"<span class=opt>optional</span>" if o else ""}</h3><p>{p}</p></div></div>'
                  for i, (h, p, o) in enumerate(parts))
    body = f"""<div class="wrap"><h1>{title}</h1><p class="sub">{sub}</p>
<div class="band">{st}</div><div class="ex">Schematic drawing, enlarged and not to scale. Letters and codes shown are examples.</div>
<div class="parts" style="grid-template-columns:repeat({cols},1fr)">{pts}</div>
<div class="foot"><span><b>goldtallyinternational.com</b></span><span>{note}</span></div></div>"""
    return BASE + MARK_CSS + "</style></head><body>" + body + "</body></html>"


def hallmark_916():
    return mark_page(
        "Parts of a 916 (22K) hallmark in India",
        "Hallmarked 22K jewellery sold in India carries three marks under the Bureau of Indian Standards (BIS) scheme.",
        [("BIS", "oval"), ("22K916", ""), ("AB12C3", "dash")],
        [("BIS standard mark", "Shows the piece was tested and hallmarked under the BIS scheme.", False),
         ("Purity grade", "22K916: 22 karat, 916 parts pure gold per 1,000 (91.6%). 18K jewellery shows 18K750.", False),
         ("HUID code", "A six-character letter and number code unique to the piece. Check it with Verify HUID in the BIS Care app.", False)],
        3, "In the UK, UAE and Saudi Arabia 22K is stamped 916 with that country's other marks.", "/guides/what-is-916-gold/")


def hallmark_parts():
    return mark_page(
        "The parts of a gold hallmark",
        "A full UK hallmark, the classic example. Marks 1 to 3 are compulsory on gold items over 1 gram; the date letter is optional.",
        [("ABC", "shield"), ("750", ""), ("&#9670;", "oval"), ("a", "")],
        [("Sponsor's mark", "The initials of the maker or importer, inside a shield. Says who is responsible for the piece.", False),
         ("Fineness mark", "The purity in parts per 1,000: 375 is 9K, 585 is 14K, 750 is 18K, 916 is 22K, 999 is 24K.", False),
         ("Assay office mark", "The symbol of the office that tested the metal: London, Birmingham, Sheffield or Edinburgh.", False),
         ("Date letter", "A letter that shows the year the piece was hallmarked.", True)],
        2, "India: BIS mark, purity grade and HUID. US: karat mark and maker's trademark.", "/guides/gold-hallmarks-explained/")


DIAGRAMS = {"gold-karat-chart": karat_chart, "916-hallmark-parts": hallmark_916, "gold-hallmark-parts": hallmark_parts}


def main():
    from PIL import Image
    from playwright.sync_api import sync_playwright
    os.makedirs(OUT, exist_ok=True)
    want = sys.argv[1] if len(sys.argv) > 1 else ""
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 600}, device_scale_factor=1)
        for name, fn in DIAGRAMS.items():
            if want not in name:
                continue
            pg.set_content(fn(), wait_until="load")
            pg.evaluate("document.fonts.ready")
            png = pg.screenshot(type="png", full_page=True)
            im = Image.open(io.BytesIO(png)).convert("RGB")
            q = im.quantize(colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
            q.convert("RGB").save(os.path.join(OUT, name + ".webp"), "WEBP", lossless=True, method=6)  # flat art: lossless beats lossy
            q.save(os.path.join(OUT, name + ".png"), "PNG", optimize=True)
            sz = [os.path.getsize(os.path.join(OUT, name + e)) // 1024 for e in (".webp", ".png")]
            print(f"{name}: {im.size[0]}x{im.size[1]}, webp {sz[0]} KB, png {sz[1]} KB")
        b.close()


if __name__ == "__main__":
    main()
