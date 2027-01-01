"""More shareable graphics for A28 and A27 (owner: A14, Graphic Designer). Uses the frame and style of social_graphics.py.

    python3 tools/social_more.py                     # every set below
    python3 tools/social_more.py travel-gold bajus-gold-price-history

Sets (ops/outbox/graphics/<name>/):
    travel-gold                        5 slide carousel (1080 x 1350), pinterest.png, x-linkedin.png: UAE, India, Bangladesh, Pakistan
    how-to-pay-zakat-on-gold-step-by-step, how-to-avoid-gold-scams   carousel, pinterest, x-linkedin
    bajus-gold-price-history           step chart: square.png (1080), pinterest.png, x-linkedin.png, plus 5 slide carousel
    gold-yearly-average-2021-2025 (A27 chart), fed-rate-decision-and-gold, how-to-pay-tax-on-selling-gold-in-the-uk, -india, -us   single cards: square.png, x-linkedin.png

Every figure is checked against the built page in dist/site before rendering; a missing figure stops the run.
Only our own brand and art. Never other brands' logos, characters or designs.
"""
import os, sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(__file__))
import social_graphics as sg  # noqa: E402
import charts  # noqa: E402

E, ROOT, OUT, SITE = sg.E, sg.ROOT, sg.OUT, sg.SITE

EXTRA_CSS = """
.cc{display:grid;gap:16px}
.cty{background:#1C1A16;border:2px solid #3A352B;border-radius:22px;padding:20px 26px;display:flex;flex-direction:column;gap:6px}
.cty span{font:600 20px Inter;letter-spacing:.12em;text-transform:uppercase;color:#E4C77F}
.cty b{font:700 34px/1.15 Lora;color:#fff}.cty small{font:400 22px/1.35 Inter;color:#CFC6B3}
.flag{display:flex;align-items:center;gap:20px;background:#1C1A16;border:2px solid #3A352B;border-radius:18px;padding:16px 22px;font:600 28px/1.25 Inter}
.flag b{flex:none;width:46px;height:46px;border-radius:12px;background:#E4C77F;color:#0F0E0C;display:grid;place-items:center;font:800 30px Inter}
.bars{display:flex;flex-direction:column;gap:18px}
.bar{display:grid;grid-template-columns:7.5em 1fr;align-items:center;gap:20px;font:600 26px Inter;color:#CFC6B3}
.bar .tr{position:relative;height:64px;background:#1C1A16;border:2px solid #3A352B;border-radius:14px}
.bar .tr i{position:absolute;top:8px;bottom:8px;border-radius:9px;background:#C9A24B}.bar .tr i.neg{background:#9B9281}
.bar .tr em{position:absolute;top:50%;transform:translateY(-50%);font:700 30px Lora;font-style:normal;color:#fff}
.two{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.col{border-radius:22px;padding:24px 26px;display:flex;flex-direction:column;gap:10px}
.col.a{background:#F6F1E6;color:#0F0E0C}.col.b{background:#1C1A16;border:2px solid #3A352B}
.col span{font:600 20px Inter;letter-spacing:.12em;text-transform:uppercase}.col.a span{color:#8C6A1E}.col.b span{color:#E4C77F}
.col b{font:700 50px/1.05 Lora}.col p{margin:0;font:400 23px/1.4 Inter}.col.a p{color:#5A5246}.col.b p{color:#CFC6B3}
.chart{background:#F6F1E6;border-radius:26px;padding:18px 14px 8px}.chart svg{display:block;width:100%;height:auto}
"""
sg.CSS = sg.CSS + EXTRA_CSS


def page_text(page):
    return open(os.path.join(ROOT, "dist", "site", page.strip("/"), "index.html")).read()


def check(name, page, items):
    doc = page_text(page)
    miss = [x for x in items if x not in doc]
    if miss:
        raise SystemExit(f"{name}: not found on {page}, fix the facts first: {miss}")


def shoot(b, w, h, inner, foot, path, **kw):
    return sg.shoot(b, w, h, sg.frame(w, h, inner, foot, **kw), path)


def write(b, folder, files):
    d = os.path.join(OUT, folder)
    res = []
    for name, w, h, inner, foot, kw in files:
        res.append((name,) + shoot(b, w, h, inner, foot, os.path.join(d, name), **kw))
    return res


def carousel(slides):
    return [(f"carousel-{i}.png", 1080, 1350, inner, f"{i} / {len(slides)}", dict(h1=72, fact=46)) for i, inner in enumerate(slides, 1)]


# ---------- travel set ----------
TRAVEL = [
    ("/guides/dubai-gold-customs-allowance/", "Leaving the UAE", "No weight limit", "Declare cash and gold worth more than AED 60,000 in total to ICP. No tax or fee.",
     "The UAE sets no weight limit on gold that travellers take out. Cash, precious metals and valuable stones worth more than AED 60,000 in total must be declared to ICP, and the declaration carries no tax or fee.",
     "The real limit is the allowance of the country you fly to.", "UAE government portal, ICP, Dubai Customs",
     ["AED 60,000", "no weight limit", "ICP", "Dubai Customs"]),
    ("/guides/bringing-gold-to-india-from-abroad/", "Arriving in India", "40 g or 20 g of jewellery duty free", "Bars and coins: no free allowance, up to 1 kg at 10% duty after six months abroad.",
     "Under India's Baggage Rules, 2026, a woman who has lived abroad for more than a year can bring up to 40 g of gold jewellery duty free, and any other such passenger up to 20 g. Bars and coins have no free allowance: up to 1 kg at 10% duty after six months abroad.",
     "Declare gold beyond your allowance at the Red Channel.", "CBIC, Baggage Rules, 2026",
     ["40 g", "20 g", "1 kg", "10%", "Baggage Rules, 2026", "CBIC", "Red Channel"]),
    ("/guides/bringing-gold-to-bangladesh/", "Arriving in Bangladesh", "100 g of jewellery duty free", "Once a year. One bar of up to 117 g (10 bhori) once a year at Tk 5,000 duty per bhori.",
     "Up to 100 g of gold jewellery duty free once a year, with no more than 12 pieces of one type. One gold bar of up to 117 g (10 bhori) once a year, at Tk 5,000 duty per bhori of 11.664 g.",
     "Gold above 117 g is not allowed as baggage.", "NBR, Baggage Rules for Non Tourist Passengers, 2025",
     ["100 g", "117 g", "5,000", "12 pieces", "NBR"]),
    ("/guides/bringing-gold-to-pakistan/", "Arriving in Pakistan", "No gram limit in the rules", "Personal jewellery in reasonable quantity, duty free on the first visit of the year. Bars are not covered.",
     "Pakistan's Baggage Rules, 2006 allow a returning Pakistani personal jewellery in reasonable quantity duty free on the first visit of the year. The rules set no gram or tola limit, and gold bars fall outside the duty free allowances.",
     "Customs officers decide what counts as personal.", "FBR, Baggage Rules, 2006 (SRO 666(I)/2006)",
     ["reasonable quantity", "SRO 666(I)/2006", "first visit", "FBR"]),
]


def v_travel(compact=False):
    if compact:
        c = "".join(f'<div class="cty" style="padding:10px 16px;border-radius:14px;gap:2px"><span style="font-size:14px">{E(k)}</span><b style="font-size:21px">{E(h)}</b></div>' for _, k, h, *_ in TRAVEL)
        return f'<div class="cc" style="gap:10px">{c}</div>'
    c = "".join(f'<div class="cty"><span>{E(k)}</span><b>{E(h)}</b><small>{E(s)}</small></div>' for _, k, h, s, *_ in TRAVEL)
    return f'<div class="cc">{c}</div>'


def travel(b):
    for page, *_, chk in TRAVEL:
        check("travel-gold", page, chk)
    slides = [f'<div class="kick">Travelling with gold</div><h1 style="font-size:60px">How much gold can you carry?</h1>{v_travel()}']
    for page, k, head, _, long, tip, src, _ in TRAVEL:
        slides.append(f'<div class="kick">{E(k)}</div><h1 style="font-size:64px">{E(head)}</h1><p class="fact" style="font-size:38px">{E(long)}</p>'
                      f'<p class="sub">{E(tip)} Source: {E(src)}.</p><p class="url" style="font-size:28px">{E(SITE + page)}</p>')
    slides[-1] += '<p class="note">Rules change. Confirm with the customs authorities of both countries before you travel.</p>'
    pin = (f'<div class="kick">Travelling with gold</div><h1 style="font-size:62px">How much gold can you carry?</h1>{v_travel()}'
           f'<p class="note">Confirm with customs before you travel. Guides at {SITE}/guides/</p>')
    x = (f'<div class="row"><div><div class="kick">Travelling with gold</div><h1 style="margin-top:22px">How much gold can you carry?</h1>'
         f'<p class="sub" style="margin-top:18px;font-size:24px">UAE, India, Bangladesh, Pakistan: the rules with their sources.</p></div><div>{v_travel(True)}</div></div>')
    files = carousel(slides) + [("pinterest.png", 1000, 1500, pin, "Gold Tally International", dict(pad=64, h1=62)),
                                ("x-linkedin.png", 1200, 675, x, "Gold Tally International", dict(pad=56, logo=48, h1=54))]
    return write(b, "travel-gold", files)


# ---------- zakat and scams (standard carousel) ----------
ZAKAT_STEPS = ["Fix your zakat date", "List the gold you own", "Decide which jewellery counts", "Convert to pure gold",
               "Value it on your zakat date", "Add other wealth, compare with the nisab", "Pay 2.5% and record it"]


def v_steps(items, scale=1.0, compact=False):
    if compact:
        r = "".join(f'<div class="dr" style="padding:6px 14px;font-size:19px;gap:12px;border-radius:12px"><b style="width:32px;height:32px;font-size:18px">{i + 1}</b><span>{E(t)}</span></div>' for i, t in enumerate(items))
        return f'<div class="drivers" style="gap:6px">{r}</div>'
    r = "".join(f'<div class="dr" style="font-size:{28 * scale:.0f}px;padding:{14 * scale:.0f}px 22px"><b>{i + 1}</b><span>{E(t)}</span></div>' for i, t in enumerate(items))
    return f'<div class="drivers" style="gap:12px">{r}</div>'


FLAGS = ["A caller tells you to buy gold and hand it to a courier", "Pressure to act fast or keep it secret",
         "A price far below spot: often fake gold", "A price far above spot: an excessive markup",
         "“Guaranteed” or “risk free” returns", "A seller you cannot find on a regulator’s register"]


def v_flags(compact=False):
    if compact:
        r = "".join(f'<div class="flag" style="padding:7px 14px;font-size:18px;gap:12px;border-radius:12px"><b style="width:30px;height:30px;font-size:20px;border-radius:8px">!</b><span>{E(t)}</span></div>' for t in FLAGS)
        return f'<div class="drivers" style="gap:6px">{r}</div>'
    r = "".join(f'<div class="flag"><b>!</b><span>{E(t)}</span></div>' for t in FLAGS)
    return f'<div class="drivers" style="gap:12px">{r}</div>'


STD = {
    "how-to-pay-zakat-on-gold-step-by-step": dict(
        page="/guides/how-to-pay-zakat-on-gold-step-by-step/", kicker="Zakat on gold", title="How to pay zakat on gold, step by step",
        hook="How do you pay zakat on gold?",
        fact="Convert your gold to pure gold (22K x 91.67%, 21K x 87.5%, 18K x 75%), value it at that day's price, add your other zakatable wealth and, if the total is at or above the nisab, pay 2.5%.",
        good="Scholars differ on worn jewellery and on which nisab to use, so confirm with a trusted scholar.",
        sources=["National Zakat Foundation", "Islamic Relief", "MUIS"],
        check=["2.5%", "91.67%", "87.5%", "nisab"] + ZAKAT_STEPS[:5] + ["Pay 2.5% and record it"],
        vis=lambda: v_steps(ZAKAT_STEPS), vis_x=lambda: v_steps(ZAKAT_STEPS, compact=True)),
    "how-to-avoid-gold-scams": dict(
        page="/guides/how-to-avoid-gold-scams/", kicker="Protect your money", title="Gold scams: six red flags",
        hook="Six red flags of a gold scam",
        fact="The FBI says the US government and legitimate businesses will never ask you to buy gold. A price well below spot usually means fake gold.",
        good="Look the firm up on your regulator's register and warning list before you pay anything.",
        sources=["FBI Internet Crime Complaint Center", "CFTC and FINRA", "LBMA"],
        check=["courier", "act fast or keep it secret", "below spot", "excessive markup", "risk free", "regulator's register", "never ask you to buy gold", "LBMA", "FINRA"],
        vis=lambda: v_flags(), vis_x=lambda: v_flags(True)),
}


def std_set(b, slug, s):
    check(slug, s["page"], s["check"])
    url = SITE + s["page"]
    slides = [
        f'<div class="kick">{E(s["kicker"])}</div><h1>{E(s["hook"])}</h1>{s["vis"]()}',
        f'<div class="kick">The answer</div><p class="fact">{E(s["fact"])}</p>',
        f'<div class="kick">Good to know</div><p class="fact">{E(s["good"])}</p>',
        f'<div class="kick">Sources</div><ul class="srcs">' + "".join(f"<li>{E(x)}</li>" for x in s["sources"]) + '</ul><p class="sub">Every figure on our page links to its source.</p>',
        f'<div class="kick">Read the full guide</div><h1>{E(s["title"])}</h1><p class="url">{E(url)}</p><span class="pill">Gold Tally International</span>',
    ]
    pin = f'<div class="kick">{E(s["kicker"])}</div><h1 style="font-size:60px">{E(s["title"])}</h1>{s["vis"]()}<p class="sub">{E(s["good"])}</p>'
    x = (f'<div class="row"><div><div class="kick">{E(s["kicker"])}</div><h1 style="margin-top:22px">{E(s["title"])}</h1>'
         f'<p class="sub" style="margin-top:18px;font-size:22px">{E(url)}</p></div><div>{s["vis_x"]()}</div></div>')
    files = carousel(slides) + [("pinterest.png", 1000, 1500, pin, "Gold Tally International", dict(pad=64, h1=60)),
                                ("x-linkedin.png", 1200, 675, x, "Gold Tally International", dict(pad=56, logo=48, h1=50))]
    return write(b, slug, files)


# ---------- BAJUS step chart ----------
def bajus(b):
    s = charts.bajus_summary()
    page = "/guides/bajus-gold-price-history/"
    check("bajus", page, [f"{s['high']:,}", f"{s['low']:,}", f"{s['last']:,}", f"{s['per_gram']:,}"])
    period = f"{charts.day(s['first'])} to {charts.day(s['checked'])} 2026"
    # counts cover the changes after the baseline row, so they run from the day after it to the last change
    after = (datetime.strptime(s["first"], "%Y-%m-%d") + timedelta(days=1)).strftime("%Y-%m-%d")
    counted = f"{s['changes']} changes from {charts.day(after)} to {charts.day(s['last_day'])} 2026"
    src = "Source: news reports of BAJUS announcements, compiled by Gold Tally International"
    head = "BAJUS 22K gold price per bhori"
    chart = lambda w, h, f: f'<div class="chart">{charts.bajus_step_svg(w, h, font=f)}</div>'
    sq = (f'<div class="kick">Bangladesh · {E(period)}</div><h1 style="font-size:58px">{E(head)}</h1>{chart(920, 520, 1.0)}'
          f'<p class="note">{E(src)}. Tk per bhori (11.664 g), VAT included. Full table: {SITE}{page}</p>')
    pin = (f'<div class="kick">Bangladesh · {E(period)}</div><h1 style="font-size:62px">{E(head)}</h1>{chart(860, 620, 1.05)}'
           f'<p class="sub">{E(counted)}. Now {charts.tk(s["last"])} per bhori from {charts.day(s["last_day"])}, {charts.tk(s["per_gram"])} per gram.</p>'
           f'<p class="note">{E(src)}. Free CSV and JSON on the page.</p>')
    x = (f'<div class="row" style="gap:36px"><div style="flex:.72"><div class="kick">Bangladesh</div><h1 style="margin-top:18px;font-size:46px">{E(head)}</h1>'
         f'<p class="sub" style="margin-top:14px;font-size:22px">{E(period)}. {E(counted)}, every one sourced.</p></div>'
         f'<div style="flex:1.28">{chart(680, 400, 0.95)}</div></div><p class="note" style="font-size:17px">{E(src)}.</p>')
    slides = [
        f'<div class="kick">Bangladesh</div><h1>BAJUS gold price history</h1><p class="fact">{E(counted)}.</p>{chart(936, 520, 1.0)}',
        f'<div class="kick">22K per bhori</div><p class="fact">High {charts.tk(s["high"])} (from {charts.day(s["high_day"])}). Low {charts.tk(s["low"])} (from {charts.day(s["low_day"])}).</p>{chart(936, 520, 1.0)}',
        f'<div class="kick">Now</div><div class="big">{charts.tk(s["last"])}</div><p class="fact">per bhori from {charts.day(s["last_day"])}. That is {charts.tk(s["per_gram"])} per gram (1 bhori = 11.664 g).</p>',
        f'<div class="kick">Sources</div><p class="fact">Every row names the news report it came from. Free CSV and JSON.</p><p class="sub">{E(src)}.</p>',
        f'<div class="kick">See the full table</div><h1>BAJUS gold price history</h1><p class="url">{E(SITE + page)}</p><span class="pill">Gold Tally International</span>',
    ]
    files = [("square.png", 1080, 1080, sq, "Gold Tally International", dict(pad=64, logo=54)),
             ("pinterest.png", 1000, 1500, pin, "Gold Tally International", dict(pad=64)),
             ("x-linkedin.png", 1200, 675, x, "Gold Tally International", dict(pad=52, logo=46))] + carousel(slides)
    return write(b, "bajus-gold-price-history", files)


# ---------- single cards ----------
def v_fed(scale=1.0):
    rows = [("Rising", -1.34), ("On hold", 6.84), ("Falling", 4.33)]
    zero, span = 20, 60  # zero line at 22% of the track, 70% of track width = 7 points
    out = []
    for name, v in rows:
        w = abs(v) / 7.0 * span
        left = zero if v >= 0 else zero - w
        lab = ("minus " if v < 0 else "") + f"{abs(v):.2f}%"
        pos = f"left:{zero + w + 2:.1f}%" if v >= 0 else f"left:{zero + 2:.1f}%"
        out.append(f'<div class="bar" style="font-size:{26 * scale:.0f}px"><span>Yield {name.lower()}</span><div class="tr"><i class="{"neg" if v < 0 else ""}" style="left:{left:.1f}%;width:{w:.1f}%"></i><em style="{pos}">{lab}</em></div></div>')
    return f'<div class="bars">{"".join(out)}</div>'


def v_years(scale=1.0, h=50, gap=12):
    """Yearly average gold price 2021 to 2025, World Gold Council (A27, 15 Dec). Bars start at zero."""
    rows = [("2021", 1799, "$1,799"), ("2022", 1800.09, "$1,800.09"), ("2023", 1940.54, "$1,940.54"),
            ("2024", 2386.2, "$2,386.2"), ("2025", 3431.5, "$3,431.5")]
    out = []
    for name, v, lab in rows:
        w = v / 3431.5 * 70
        out.append(f'<div class="bar" style="font-size:{26 * scale:.0f}px;grid-template-columns:3.2em 1fr"><span>{name}</span><div class="tr" style="height:{h}px">'
                   f'<i style="top:{h // 8}px;bottom:{h // 8}px;left:1%;width:{w:.1f}%"></i><em style="left:{w + 3:.1f}%">{lab}</em></div></div>')
    return f'<div class="bars" style="gap:{gap}px">{"".join(out)}</div>'


def v_quarters(scale=1.0, h=50, gap=12):
    """WGC quarterly averages of the LBMA Gold Price PM, Q3 2025 to Q3 2026 (A27, 31 Dec; page /guides/gold-price-2026/). Bars start at zero."""
    rows = [("Q3 2025", 3456.5), ("Q4 2025", 4135.2), ("Q1 2026", 4872.9), ("Q2 2026", 4506.3), ("Q3 2026", 4262.2)]
    out = []
    for name, v in rows:
        w = v / 4872.9 * 66
        out.append(f'<div class="bar" style="font-size:{26 * scale:.0f}px;grid-template-columns:5.2em 1fr"><span>{name}</span><div class="tr" style="height:{h}px">'
                   f'<i style="top:{h // 8}px;bottom:{h // 8}px;left:1%;width:{w:.1f}%"></i><em style="left:{w + 3:.1f}%">${v:,.1f}</em></div></div>')
    return f'<div class="bars" style="gap:{gap}px">{"".join(out)}</div>'


CARDS = {
    "gold-yearly-average-2021-2025": dict(
        page="/guides/gold-price-history-explained/", kicker="Gold price history",
        title="Yearly average gold price, 2021 to 2025",
        xbody=lambda: v_years(0.9, 38, 6) + '<p class="note">USD per troy ounce, LBMA Gold Price PM annual average. Source: World Gold Council. Not a forecast.</p>',
        body=lambda: v_years() + '<p class="note">US dollars per troy ounce, annual average of the LBMA Gold Price PM. Source: World Gold Council, Gold Demand Trends full year reports. Past averages, not a forecast.</p>',
        extra="The 2025 average was nearly twice the 2021 one. Per gram of 24K: $57.84 in 2021, $110.33 in 2025.",
        check=["$1,799", "$1,800.09", "$1,940.54", "$2,386.2", "$3,431.5", "$57.84", "$110.33", "World Gold Council", "LBMA Gold Price PM", "nearly twice"]),
    "gold-price-2026": dict(
        page="/guides/gold-price-2026/", kicker="Gold in 2026",
        title="Quarterly average gold price, Q3 2025 to Q3 2026",
        xbody=lambda: v_quarters(0.9, 38, 6) + '<p class="note">USD per troy ounce, LBMA Gold Price PM quarterly average. Source: World Gold Council. Not a forecast.</p>',
        body=lambda: v_quarters() + '<p class="note">US dollars per troy ounce, quarterly average of the LBMA Gold Price PM. Source: World Gold Council, Gold Demand Trends. Past averages, not a forecast.</p>',
        extra="Q1 2026 was the highest quarterly average on record. Q3 2026 was 23.3% above Q3 2025. Q4 comes in late January.",
        check=["3,456.5", "4,135.2", "4,872.9", "4,506.3", "4,262.2", "highest quarterly average on record", "23.3%", "World Gold Council", "LBMA Gold Price PM"]),
    "fed-rate-decision-and-gold": dict(
        page="/guides/fed-rate-decision-and-gold/", kicker="Gold and the Fed",
        title="Gold's average real return a year, by US 10-year yield trend",
        body=lambda: v_fed() + '<p class="note">World Gold Council, periods grouped by the US 10-year Treasury yield, 1970 to March 2021. Past averages, not a forecast.</p>',
        extra="The Fed raised its target range to 4.00% to 4.25% on 9 December 2026. Next decision: 27 January 2027.",
        check=["4.00% to 4.25%", "10-year Treasury yield", "minus 1.34%", "6.84%", "4.33%", "World Gold Council", "27 January 2027", "1970"]),
    "how-to-pay-tax-on-selling-gold-in-the-uk": dict(
        page="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/", kicker="UK capital gains tax",
        title="Capital gains tax on gold in the UK",
        body=lambda: ('<div class="two"><div class="col a"><span>Exempt</span><b>No CGT</b><p>Gold sovereigns minted in 1837 or later and Britannia gold coins: HMRC treats them as sterling currency.</p></div>'
                      '<div class="col b"><span>Taxable</span><b>18% or 24%</b><p>Bars, foreign coins such as the Krugerrand, and jewellery outside the personal possessions rules, once total gains pass the £3,000 annual exempt amount.</p></div></div>'),
        extra="Jewellery sold for £6,000 or less is covered by the personal possessions rules. Source: HMRC, GOV.UK. Confirm current rates before you report.",
        check=["1837", "Britannia", "18%", "24%", "£3,000", "£6,000", "Krugerrand", "HMRC"]),
    "how-to-pay-tax-on-selling-gold-in-india": dict(
        page="/guides/how-to-pay-tax-on-selling-gold-in-india/", kicker="Tax on selling gold in India",
        title="Long term capital gains tax on physical gold",
        body=lambda: ('<div class="two"><div class="col b"><span>Sold before 23 July 2024</span><b>20%</b><p>Long term after more than 36 months. Indexation allowed.</p></div>'
                      '<div class="col a"><span>Sold on or after 23 July 2024</span><b>12.5%</b><p>Long term after more than 24 months. No indexation.</p></div></div>'),
        extra="A gain on gold held 24 months or less is added to your income and taxed at your slab rate. Source: Income Tax Department.",
        check=["23 July 2024", "36 months", "24 months", "12.5%", "20%", "indexation", "slab", "Income Tax Department"]),
    "how-to-pay-tax-on-selling-gold-in-the-us": dict(
        page="/guides/how-to-pay-tax-on-selling-gold-in-the-us/", kicker="US tax on selling gold",
        title="How the IRS taxes a gain on gold",
        body=lambda: ('<div class="two"><div class="col a"><span>Held more than one year</span><b>Up to 28%</b><p>A collectibles gain, at a maximum federal rate of 28%.</p></div>'
                      '<div class="col b"><span>Held one year or less</span><b>Ordinary income</b><p>Taxed at your ordinary income tax rate.</p></div></div>'),
        extra="Tax is on the gain only: sale price minus cost basis, which includes premium and commissions. Report on Form 8949 and Schedule D. Source: IRS.",
        check=["28%", "collectibles", "ordinary income", "Form 8949", "Schedule D", "Topic 409"]),
}


def card(b, slug, c):
    check(slug, c["page"], c["check"])
    url = SITE + c["page"]
    sq = (f'<div class="kick">{E(c["kicker"])}</div><h1 style="font-size:56px">{E(c["title"])}</h1>{c["body"]()}'
          f'<p class="sub" style="font-size:25px">{E(c["extra"])}</p><p class="url" style="font-size:26px">{E(url)}</p>')
    x = (f'<div class="kick">{E(c["kicker"])}</div><h1 style="font-size:42px">{E(c["title"])}</h1>'
         f'<div style="font-size:.8em;zoom:.78">{c.get("xbody", c["body"])()}</div><p class="note" style="font-size:19px">{E(c["extra"])} {E(url)}</p>')
    files = [("square.png", 1080, 1080, sq, "Gold Tally International", dict(pad=64, logo=54)),
             ("x-linkedin.png", 1200, 675, x, "Gold Tally International", dict(pad=52, logo=44))]
    return write(b, slug, files)


def main():
    names = ["travel-gold", "bajus-gold-price-history"] + list(STD) + list(CARDS)
    want = sys.argv[1:] or names
    from playwright.sync_api import sync_playwright
    bad = 0
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for n in want:
            if n == "travel-gold":
                res = travel(b)
            elif n == "bajus-gold-price-history":
                res = bajus(b)
            elif n in STD:
                res = std_set(b, n, STD[n])
            else:
                res = card(b, n, CARDS[n])
            bad += sum(1 for r in res if r[2])
            print(n, [(r[0], f"{r[1] // 1024} KB", "OVERFLOW" if r[2] else "ok") for r in res])
        b.close()
    if bad:
        print(f"{bad} image(s) overflow their frame")


if __name__ == "__main__":
    main()
