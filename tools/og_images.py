"""Social preview images (A14, Graphic Designer).

Renders one 1200 x 630 image per indexable page into src/static/og/<key>.png, in the brand style
(ink ground, gold accents, Lora headline as the offline stand-in for Fraunces, Inter text, our own SVG art).
build/build.py points og:image, twitter:image and Article schema "image" at the file when it exists,
and falls back to /assets/img/og-default.png when it does not.

    python3 tools/og_images.py              # render new or changed pages only (manifest in ops/data/og-manifest.json)
    python3 tools/og_images.py --limit 20   # at most 20 renders, most important and newest first
    python3 tools/og_images.py --force      # re-render everything
    python3 tools/og_images.py --only /guides/gold-karats-explained/
    python3 tools/og_images.py --skip /gold-price/brl/,/gold-price/php/   # leave frozen pages' images as they are

Only our own brand assets and art are drawn. Never other brands' logos, characters or designs.
"""
import base64, hashlib, html, io, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "build"))
sys.argv = [sys.argv[0]] + [a for a in sys.argv[1:]]
ARGS = sys.argv[1:]
sys.argv = [sys.argv[0]]  # build.py reads argv for its mode

import build  # noqa: E402  (registers helpers, prod mode)
import art  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import charts  # noqa: E402

OG_DIR = os.path.join(ROOT, "src", "static", "og")
MANIFEST = os.path.join(ROOT, "ops", "data", "og-manifest.json")
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
BENGALI = "/usr/share/fonts/truetype/freefont/FreeSerif.ttf"  # only Bengali-capable font offline; used for U+0980 to U+09FF
LOGO = os.path.join(ROOT, "brand", "logo-large.png")
TEMPLATE_VERSION = "1"

FINENESS = {"24k": "999", "22k": "916", "21k": "875", "18k": "750", "14k": "585", "10k": "417", "9k": "375"}
TOOL_ART = {"gold-value-calculator": art.art_value, "gold-unit-converter": art.art_convert, "jewellery-price-calculator": art.art_jewel,
            "zakat-on-gold-calculator": art.art_zakat, "karat-purity-converter": lambda: art.art_karat("750"),
            "dubai-vs-home-gold-price": art.art_compare, "gold-savings-planner": art.art_save, "gold-price-widget": art.art_price}
NEWS = {"reserve-bank-of-australia-gold-sale": "News · Central banks"}
GUIDE_KIND = {"tola": "Units and weights", "mark": "Hallmarks and testing", "bill": "Prices and costs", "karat": "Karats and purity",
              "sell": "Selling gold", "dubai": "Dubai gold", "zakat": "Zakat", "chain": "Jewellery"}
MONTHS = "January February March April May June July August September October November December".split()


def key_for(path):
    k = path.strip("/").replace("/", "-")
    return k or "home"


def og_file(path):
    return os.path.join(OG_DIR, key_for(path) + ".png")


def human(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {MONTHS[int(m) - 1]} {y}"


def travel_art():
    """Our own travel emblem (A14, 19 Dec): a carry-on case holding a gold bar, beside a globe. No real place or brand."""
    p = "gtrv"
    body = ('<defs><linearGradient id="gtrvgf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E4C77F"/>'
            '<stop offset="1" stop-color="#A8822F"/></linearGradient></defs>'
            '<rect x="112" y="44" width="36" height="22" rx="8" fill="none" stroke="#C9A24B" stroke-width="6"/>'
            '<rect x="70" y="62" width="120" height="130" rx="16" fill="none" stroke="#C9A24B" stroke-width="6"/>'
            '<line x1="70" y1="100" x2="190" y2="100" stroke="#C9A24B" stroke-width="4"/>'
            '<path d="M96 160 l10 -22 h48 l10 22 Z" fill="url(#gtrvgf)"/>'
            '<circle cx="92" cy="200" r="7" fill="#E4C77F"/><circle cx="168" cy="200" r="7" fill="#E4C77F"/>'
            '<circle cx="290" cy="118" r="56" fill="none" stroke="#E4C77F" stroke-width="4"/>'
            '<ellipse cx="290" cy="118" rx="22" ry="56" fill="none" stroke="#E4C77F" stroke-width="3"/>'
            '<line x1="234" y1="118" x2="346" y2="118" stroke="#E4C77F" stroke-width="3"/>'
            '<path d="M240 90 Q290 80 340 90 M240 146 Q290 156 340 146" fill="none" stroke="#E4C77F" stroke-width="2.5"/>')
    return art.svg(p, body, "0 0 400 225", cls="")


def mark_art(mark, sub="14 karat · 58.5%"):
    """A hallmark fineness stamp in a frame, our own drawing (A14, 21 Dec; sub line added 22 Dec)."""
    return art.svg("gmk", '<rect x="120" y="50" width="160" height="110" rx="18" fill="none" stroke="#C9A24B" stroke-width="4"/>'
                   f'<text x="200" y="128" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="56" fill="#E4C77F">{mark}</text>'
                   f'<text x="200" y="196" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="600" font-size="18" fill="#C9A24B">{sub}</text>',
                   "0 0 400 225", cls="")


def coin_weight_art(weight, sub):
    """A plain gold coin with a milled rim and its weight, beside a pan of a balance; our own drawing, no mint's design (A14, 23 Dec)."""
    ticks = "".join(f'<line x1="200" y1="34" x2="200" y2="42" stroke="#A8822F" stroke-width="3" transform="rotate({i*10} 200 112)"/>' for i in range(36))
    return art.svg("gsv", '<defs><radialGradient id="gsvg" cx="0.4" cy="0.35" r="0.75"><stop offset="0" stop-color="#F1DC9E"/>'
                   '<stop offset="1" stop-color="#B38A35"/></radialGradient></defs>'
                   '<circle cx="200" cy="112" r="80" fill="url(#gsvg)"/>' + ticks +
                   '<circle cx="200" cy="112" r="64" fill="none" stroke="#8A6A24" stroke-width="2.5"/>'
                   f'<text x="200" y="126" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="40" fill="#3A2C0E">{weight}</text>'
                   f'<text x="200" y="218" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="600" font-size="18" fill="#C9A24B">{sub}</text>',
                   "0 0 400 225", cls="")


def locker_art():
    """A wall of safe deposit lockers, one open with a gold bar inside; our own drawing, no bank's design (A14, 21 Dec)."""
    doors = "".join(f'<rect x="{70+c*66}" y="{24+r*60}" width="58" height="52" rx="6" fill="none" stroke="#C9A24B" stroke-width="3"/>'
                    f'<circle cx="{110+c*66}" cy="{50+r*60}" r="4" fill="#C9A24B"/>' for r in range(3) for c in range(4) if (r, c) != (1, 2))
    open_box = ('<rect x="202" y="84" width="58" height="52" rx="6" fill="#1C1A16" stroke="#E4C77F" stroke-width="3"/>'
                '<rect x="214" y="110" width="34" height="18" rx="3" fill="#E4C77F"/>'
                '<path d="M260 84 l26 -8 v68 l-26 -8 Z" fill="none" stroke="#E4C77F" stroke-width="3" stroke-linejoin="round"/>')
    return art.svg("glk", doors + open_box, "0 0 400 225", cls="")


def describe(p, guides):
    """Kicker, footer note, art HTML and art ground ('ink' or 'cream') for a page."""
    path = p["path"]
    parts = [x for x in path.strip("/").split("/") if x]
    if parts and parts[0] == "bn":
        if path == "/bn/gold-price/bdt/":
            return "বাংলা · BAJUS", "প্রতি ভরি ও গ্রাম · উৎস ও সময় সহ", art.art_price(), "cream"
        if path == "/bn/my-gold/":
            return "বাংলা · My Gold Vault", "বিনামূল্যে, বাংলায়", art.art_save(), "cream"
        if "bringing-gold" in path:  # Bangla travel guide: travel kicker and emblem (A14, 22 Dec)
            return "বাংলা · ভ্রমণ ও কাস্টমস", "সীমা ও শুল্ক · উৎস ও তারিখ সহ", travel_art(), "ink big"
        if "karats" in path:  # Bangla karat guide: karat emblem, not the generic board (A14, 1 Jan)
            return "বাংলা · ক্যারেট ও বিশুদ্ধতা", "BAJUS রেটে হিসাব · উৎস ও তারিখ সহ", art.art_guide("karat"), "ink big"
        if "zakat" in path:
            return "বাংলা · যাকাত", "BAJUS রেটে পূর্ণ উদাহরণ", art.art_guide("zakat"), "ink big"
        return "বাংলা", "প্রতিটি দামের সাথে উৎস ও সময়", art.board_art(), "ink"
    if parts and parts[0] == "ar":  # Arabic pages: Arabic kicker and note, right to left (A14, 13 Dec)
        cur = parts[2].upper() if len(parts) > 2 else ""
        return ("العربية · " + cur).strip(" ·"), "مباشر لكل غرام · مع المصدر والوقت", art.art_price(), "cream"
    if parts and parts[0] == "ur":  # Urdu pages: Urdu kicker and note, right to left (A14, 15 Dec)
        cur = parts[2].upper() if len(parts) > 2 else ""
        return ("اردو · " + cur).strip(" ·"), "فی تولہ اور گرام · ماخذ اور وقت کے ساتھ", art.art_price(), "cream"
    if parts and parts[0] == "hi" and len(parts) > 1 and parts[1] == "guides":  # Hindi guides (A14, 24 Dec)
        if "bringing-gold" in path:
            return "हिन्दी · यात्रा और कस्टम", "सीमा और शुल्क · स्रोत और तारीख के साथ", travel_art(), "ink big"
        if "what-is-916-gold" in path:  # Hindi 916 guide: our own 916 stamp, not the generic board (A14, 2 Jan)
            return "हिन्दी · कैरेट और शुद्धता", "22 कैरेट · 91.6% · स्रोत और तारीख के साथ", mark_art("916", "22 karat · 91.6%"), "ink big"
        if "hallmark" in path:  # Hindi BIS hallmark and HUID guide: our own 916 stamp drawing (A14, 29 Dec)
            return "हिन्दी · हॉलमार्क", "BIS हॉलमार्क · स्रोत और तारीख के साथ", mark_art("916", "22 karat · BIS · HUID"), "ink big"
        return "हिन्दी · गाइड", "स्रोत और तारीख के साथ", art.board_art(), "ink"
    if parts and parts[0] == "hi":  # Hindi pages: Hindi kicker and note (A14, 16 Dec)
        cur = parts[2].upper() if len(parts) > 2 else ""
        return ("हिन्दी · IBJA · " + cur).strip(" ·"), "प्रति ग्राम और 10 ग्राम · स्रोत और समय के साथ", art.art_price(), "cream"
    if parts and parts[0] == "newsletter":
        if len(parts) == 2:
            return "The Weekly Gold Tally", "Issue · " + human(parts[1]) + " · no predictions", art.art_price(), "cream"
        return "Newsletter archive", "Weekly, sourced, no advice", art.art_price(), "cream"
    if path == "/":
        return "Free gold tools and live prices", "Prices in 36 currencies", art.board_art(), "ink"
    if path == "/guides/bajus-gold-price-history/":
        s = charts.bajus_summary()
        return ("Data · Bangladesh", f"22K latest Tk {s['last']:,} per bhori · to {human(s['checked'])}",
                charts.bajus_step_svg(740, 660, font=1.9, labels=False), "cream")
    if parts[0] == "guides" and len(parts) == 2:
        g = guides.get(parts[1])
        if g and parts[1] in NEWS:  # news pages whose guide kind is only a fallback (A14, 15 Dec)
            return NEWS[parts[1]], f'{g["minutes"]} min read · {human(g["date"])}', art.art_price(), "cream"
        if g and parts[1] == "gold-price-2026":  # year in data: our BAJUS step chart, not the 22K and 24K karat bars (A14, 1 Jan)
            return "Guide · Year in data", f'{g["minutes"]} min read · {human(g["date"])}', charts.bajus_step_svg(740, 660, font=1.9, labels=False), "cream"
        if g and "price-history" in parts[1]:
            return "Guide · Price history", f'{g["minutes"]} min read · {human(g["date"])}', art.art_price(), "cream"
        if g and (any(w in parts[1] for w in ("bringing-gold-to", "leaving-", "declare-gold", "travelling"))
                  or ("customs" in parts[1] and "dubai" not in parts[1])):  # travel guides are not "Dubai gold" (A14, 18 and 19 Dec)
            kick = ("How-to guide" if g["cat"] == "howto" else "Guide") + " · Travel and customs"
            return kick, f'{g["minutes"]} min read · {human(g["date"])}', travel_art(), "ink big"
        if g and parts[1].startswith("gold-rate-in-"):  # city rate pages: one kicker; tola art only where the tola or bhori is the unit (A14, 21 Dec)
            tola = any(c in parts[1] for c in ("dhaka", "chattogram", "karachi", "lahore", "islamabad"))
            a = art.art_guide("dubai") if g["kind"] == "dubai" else art.art_guide("tola" if tola else "bill")
            return "Guide · City gold rate", f'{g["minutes"]} min read · {human(g["date"])}', a, "ink big"
        if g and parts[1] == "what-is-585-gold":  # 585 stamp, not the 22K and 24K bars of the karat emblem (A14, 21 Dec)
            return "Guide · Karats and purity", f'{g["minutes"]} min read · {human(g["date"])}', mark_art("585"), "ink big"
        if g and parts[1] == "14k-gold-stamp-meaning":  # the 14K stamp itself, with its 585 fineness (A14, 22 Dec)
            return "Guide · Hallmarks and stamps", f'{g["minutes"]} min read · {human(g["date"])}', mark_art("14K", "585 · 58.5% gold"), "ink big"
        if g and parts[1] == "sovereign-gold-weight":  # coin weight and pure gold content as the guide states them (A14, 23 Dec)
            return "Guide · Coins and weights", f'{g["minutes"]} min read · {human(g["date"])}', coin_weight_art("7.98 g", "22K · 7.322 g pure gold"), "ink big"
        if g and parts[1] == "how-to-buy-gold-sovereigns":  # a coin guide, not the 22K and 24K bars of the karat emblem (A14, 25 Dec)
            return "How-to guide · Buying coins", f'{g["minutes"]} min read · {human(g["date"])}', coin_weight_art("7.98 g", "Full sovereign · 22K"), "ink big"
        if g and parts[1] == "how-to-buy-krugerrands":  # a 1 oz coin as the guide states it, not the karat bars (A14, 26 Dec)
            return "How-to guide · Buying coins", f'{g["minutes"]} min read · {human(g["date"])}', coin_weight_art("33.93 g", "1 oz coin · 22K"), "ink big"
        if g and parts[1] == "sterling-silver-value":  # a silver page: the 925 stamp, not a gold bar on the scale (A14, 28 Dec)
            return "Guide · Sterling silver", f'{g["minutes"]} min read · {human(g["date"])}', mark_art("925", "Sterling · 92.5% silver"), "ink big"
        if g and parts[1].startswith("how-to-sell-") and g["kind"] != "sell":  # sell gold bars had "Units and weights" and the tola emblem (A14, 28 Dec)
            kick = ("How-to guide" if g["cat"] == "howto" else "Guide") + " · Selling gold"
            return kick, f'{g["minutes"]} min read · {human(g["date"])}', art.art_guide("sell"), "ink big"
        if g and parts[1] == "how-to-buy-gold-in-ghana":  # GoldBod raw gold and approved prices, not the 916 jewellery stamp (A14, 31 Dec)
            return "How-to guide · Buying gold", f'{g["minutes"]} min read · {human(g["date"])}', art.art_guide("bill"), "ink big"
        if g and parts[1].startswith("how-to-buy-gold-in-") and g["kind"] != "dubai" and parts[1] != "how-to-buy-gold-in-instalments":
            # country buying guides read "Buying gold", not the art kind's label such as "Hallmarks and testing" (A14, 22 Dec)
            kick = ("How-to guide" if g["cat"] == "howto" else "Guide") + " · Buying gold"
            return kick, f'{g["minutes"]} min read · {human(g["date"])}', art.art_guide(g["kind"]), "ink big"
        if g and ("locker" in parts[1] or "store-gold" in parts[1]):  # storage guides are not "Selling gold" (A14, 21 Dec)
            kick = ("How-to guide" if g["cat"] == "howto" else "Guide") + " · Storing gold"
            return kick, f'{g["minutes"]} min read · {human(g["date"])}', locker_art(), "ink big"
        if g and ("futures" in parts[1] or "invest" in parts[1] or "etf" in parts[1] or "mining-stocks" in parts[1]):  # mining stocks had "Karats and purity" and the 22K/24K bars (A14, 30 Dec); investing guides (incl. halal investing) got tola or hallmark emblems (A14, 27 Dec)
            kick = ("How-to guide" if g["cat"] == "howto" else "Guide") + " · Investing in gold"
            return kick, f'{g["minutes"]} min read · {human(g["date"])}', art.art_price(), "cream"
        if g:
            kick = ("How-to guide" if g["cat"] == "howto" else "Guide") + " · " + GUIDE_KIND.get(g["kind"], "Gold")
            return kick, f'{g["minutes"]} min read · {human(g["date"])}', art.art_guide(g["kind"]), "ink big"
    if parts[0] == "guides" and "storing" in parts[-1]:  # storing and inheriting hub: the locker wall, not the tola emblem (A14, 27 Dec)
        return "Guides · Storing and inheriting", "Sourced, dated, no predictions", locker_art(), "ink big"
    if parts[0] == "guides" and parts[-1] == "travelling-with-gold":
        return "Guides · Travel and customs", "Allowances by country, sourced and dated", travel_art(), "ink big"
    if parts[0] == "guides":
        return "Guides", "Sourced, dated, no predictions", art.art_guide("tola"), "ink big"
    if parts[0] == "gold-price":
        if len(parts) == 1:
            return "Live gold price", "36 currencies, every karat", art.art_price(), "cream"
        s = parts[1]
        if s in FINENESS:
            return f"{s.upper()} gold price", f"Fineness {FINENESS[s]} · live, per gram", art.art_karat(FINENESS[s]), "cream"
        if len(parts) == 3:
            return f"Gold rate · {s.upper()}", "Spot based, with source and time", art.art_price(), "cream"
        return f"Gold price in {s.upper()}", "Live, per gram, tola and ounce", art.art_price(), "cream"
    if parts[0] == "silver-price":
        if len(parts) == 1:
            return "Live silver price", "36 currencies, 999 to 800 fine", art.art_price(), "cream"
        return f"Silver price in {parts[1].upper()}", "Live, per gram, ounce and kilo", art.art_price(), "cream"
    if parts[0] == "tools":
        a = TOOL_ART.get(parts[1] if len(parts) > 1 else "", art.art_value)
        return "Free gold tool", "Formula shown, no sign-up", a(), "cream"
    if parts[0] == "my-gold":
        return "Free tool · My Gold Vault", "Vori, tola, grams · 15 languages", art.art_save(), "cream"
    if parts[0] == "gold-market-signal":
        return "Gold Market Signal", "Updated four times a day · not a forecast", art.board_art(), "ink"
    if parts[0] == "gold-market-report":
        if len(parts) == 2:
            return "Daily gold market report", human(parts[1]) + " · not a forecast", art.art_price(), "cream"
        return "Daily gold market reports", "What moved gold each day", art.art_price(), "cream"
    if parts[0] == "alerts":
        return "Free tool · Price alerts", "Gold price alerts", art.art_price(), "cream"
    if parts[0] == "partners":
        return "Partner with us", "Labelled placements only", art.board_art(), "ink"
    return "Gold Tally International", "Methodology, sources and policies", art.art_guide("mark"), "ink big"


def page_html(p, kicker, note, art_svg, ground, logo_uri):
    title = html.escape(p["title"])
    desc = html.escape(p["desc"])
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Lora;src:url(file://{LORA});font-weight:400 700}}
@font-face{{font-family:Fraunces;src:url(file://{LORA});font-weight:400 700}}
@font-face{{font-family:Bn;src:url(file://{BENGALI});unicode-range:U+0980-09FF,U+200C-200D;size-adjust:112%}}
*{{box-sizing:border-box}}
body{{margin:0;width:1200px;height:630px;overflow:hidden;position:relative;background:#0F0E0C;font-family:Inter,sans-serif;color:#fff}}
.glow{{position:absolute;right:-180px;top:-160px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(201,162,75,.16),rgba(201,162,75,0) 60%)}}
.logo{{position:absolute;left:72px;top:52px;height:58px;width:auto}}
.l{{position:absolute;left:72px;top:126px;width:670px;height:400px;display:flex;flex-direction:column;justify-content:center}}
.kick{{font:600 19px/1 Inter,Bn;letter-spacing:.14em;text-transform:uppercase;color:#E4C77F}}
h1{{font:700 62px/1.08 Lora,Bn;letter-spacing:-.5px;margin:18px 0 0;color:#fff}}
p{{font:400 23px/1.42 Inter,Bn;color:#CFC6B3;margin:20px 0 0;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}
.card{{position:absolute;right:64px;top:150px;width:370px;height:330px;border-radius:26px;display:grid;place-items:center;padding:22px}}
.card.cream{{background:#F6F1E6;box-shadow:0 30px 60px -30px rgba(0,0,0,.8)}}
.card.ink{{background:#1C1A16;border:2px solid #3A352B}}
.card svg{{width:100%;height:auto}}
.card.ink{{overflow:hidden}}.card.ink.big svg{{transform:scale(1.32)}}
.foot{{position:absolute;left:72px;right:64px;bottom:40px;display:flex;justify-content:space-between;font:500 20px Inter,Bn;color:#9B9281}}
.foot b{{color:#E4C77F;font-weight:600}}
[dir=rtl] .kick,[dir=rtl] h1{{letter-spacing:0}}
.band{{position:absolute;left:0;right:0;bottom:0;height:14px;background:linear-gradient(90deg,#8C6A1E,#C9A24B 35%,#E4C77F 60%,#C9A24B)}}
</style></head><body><div class="glow"></div>
<img class="logo" src="{logo_uri}" alt=""><div class="l"{' dir="rtl" style="text-align:right"' if p["path"].startswith(("/ar/", "/ur/")) else ""}><div class="kick">{html.escape(kicker)}</div><h1 id="t">{title}</h1><p id="d">{desc}</p></div>
<div class="card {ground}">{art_svg}</div>
<div class="foot"><span><b>goldtallyinternational.com</b></span><span>{html.escape(note)}</span></div>
<div class="band"></div>
</body></html>"""


FIT = """async () => {
  await document.fonts.ready;
  const t = document.getElementById('t'), d = document.getElementById('d');
  let s = 62;
  const lines = () => Math.round(t.offsetHeight / (s * 1.08));
  while (lines() > 3 && s > 40) { s -= 2; t.style.fontSize = s + 'px'; }
  d.style.webkitLineClamp = lines() >= 3 ? '2' : '3';
  return [s, lines()];
}"""


def compress(png_bytes):
    from PIL import Image
    im = Image.open(io.BytesIO(png_bytes)).convert("RGB")
    q = im.quantize(colors=64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    out = io.BytesIO()
    q.save(out, "PNG", optimize=True)
    return out.getvalue()


def main():
    import content_home, content_tools, content_prices, content_guides, content_pages, content_vault, content_signal, content_reports, content_partners, content_local, content_newsletter  # noqa
    import content_silver  # noqa  (silver hub and currency pages, A14 14 Dec)
    from registry import PAGES
    guides = {g["slug"]: g for g in content_guides.G}
    force = "--force" in ARGS
    limit = int(ARGS[ARGS.index("--limit") + 1]) if "--limit" in ARGS else None
    only = ARGS[ARGS.index("--only") + 1] if "--only" in ARGS else None
    skip = set(ARGS[ARGS.index("--skip") + 1].split(",")) if "--skip" in ARGS else set()  # frozen pages, comma separated paths
    man = json.load(open(MANIFEST)) if os.path.exists(MANIFEST) else {}
    os.makedirs(OG_DIR, exist_ok=True)

    def rank(p):
        g = guides.get(p["path"].strip("/").split("/")[-1]) if p["path"].startswith("/guides/") else None
        d = g["date"] if g else (p["path"].split("/")[2] if p["path"].startswith("/gold-market-report/2") else "2026-12-06")
        return (-float(p["priority"]), "".join(chr(255 - ord(c)) for c in d))

    todo = []
    for p in sorted(PAGES, key=rank):
        if p["noindex"] or p["path"] == "/404.html" or (only and p["path"] != only) or p["path"] in skip:
            continue
        kicker, note, a, ground = describe(p, guides)
        sig = hashlib.sha1("|".join([TEMPLATE_VERSION, p["title"], p["desc"], kicker, note]).encode()).hexdigest()[:12]
        k = key_for(p["path"])
        if not force and man.get(k) == sig and os.path.exists(og_file(p["path"])):
            continue
        todo.append((p, kicker, note, a, ground, sig))
    if limit is not None:
        todo = todo[:limit]
    if not todo:
        print("og: nothing to render")
        return
    logo_uri = "data:image/png;base64," + base64.b64encode(open(LOGO, "rb").read()).decode()
    from playwright.sync_api import sync_playwright
    total = 0
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        for p, kicker, note, a, ground, sig in todo:
            a = a.replace('class="anim"', "")
            pg.set_content(page_html(p, kicker, note, a, ground, logo_uri), wait_until="load")
            pg.evaluate(FIT)
            data = compress(pg.screenshot(type="png"))
            open(og_file(p["path"]), "wb").write(data)
            man[key_for(p["path"])] = sig
            total += len(data)
        b.close()
    json.dump(dict(sorted(man.items())), open(MANIFEST, "w"), indent=0)
    print(f"og: rendered {len(todo)} images, {total // 1024} KB total, avg {total // len(todo) // 1024} KB")


if __name__ == "__main__":
    main()
