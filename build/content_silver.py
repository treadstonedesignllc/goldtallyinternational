"""Silver price hub and 8 currency pages (A29, task 202612111733-A29-silver-price-pages, CEO decision 23).

Same live data as the gold pages: the browser reads silver spot (USD per troy ounce) from xaus.com and converts it with
ExchangeRate-API (src/assets/js/app.js paintSilver). For crawlers that do not run scripts, the HTML carries a dated
reference price from src/static/data/silver-ref.json (written every 6 hours by tools/silver_ref.py in the fx-ref Action)
and the dated exchange rates in fx-ref.json. When either is missing or stale, the cells hold "…" until the live feed loads.
Every page has its own local figures, units and one sourced local fact. Maximum 9 pages until Search Console shows impressions.
"""
import json, os, re
from datetime import datetime, timezone
from registry import page, tool_grid, CURRENCIES, OZT_G, TOLA_G, _ref_fx, REF, TOOLS
import art

SILVER_MAX_HOURS = 96  # Friday close to Monday open, plus a missed Action run
FINENESS = [(999, "Fine silver", 0.999), (958, "Britannia", 0.958), (925, "Sterling", 0.925), (900, "Coin silver", 0.9), (800, "800 silver", 0.8)]
_HM_ACT = "https://www.legislation.gov.uk/id/ukpga/1973/43/schedule/2/part/I"
_FBR_STA = "https://download1.fbr.gov.pk/Docs/20267171373418951SalesTaxAct1990updatedupto30.06.2026.pdf"


def _sref():
    try:
        with open(os.path.join(os.path.dirname(__file__), "..", "src", "static", "data", "silver-ref.json"), encoding="utf-8") as f:
            d = json.load(f)
        upd = datetime.fromisoformat(d["updated"].replace("Z", "+00:00"))
        oz = float(d["usd_oz"])
        if not (5 < oz < 500) or (datetime.now(timezone.utc) - upd).total_seconds() / 3600 > SILVER_MAX_HOURS:
            return None
        return {"oz": oz, "updated": upd, "source": d.get("source", ""), "source_url": d.get("source_url", ""), "note": d.get("note", "")}
    except Exception:
        return None


SREF = _sref()
FX = _ref_fx()


def has(cur):
    return bool(SREF) and (cur == "USD" or bool(FX and cur in FX["rates"]))


def per_g(cur, fine=1.0):
    return SREF["oz"] / OZT_G * fine * (1.0 if cur == "USD" else FX["rates"][cur])


def fmt(v, cur, dp=2):
    return f"${v:,.{dp}f}" if cur == "USD" else f"{cur} {v:,.{dp}f}"


def when():
    return SREF["updated"].strftime("%d %b %Y").lstrip("0") if SREF else ""


def stamp():
    if not SREF:
        return '<span class="badge badge-sample">Loading prices</span><span>Live silver prices load in your browser.</span>'
    src = f'<a href="{SREF["source_url"]}" rel="noopener" target="_blank">{SREF["source"]}</a>' if SREF["source_url"] else SREF["source"]
    fx = f' Currency rates: <a href="https://www.exchangerate-api.com" rel="noopener">Rates By Exchange Rate API</a>, {FX["updated"].strftime("%d %b %Y").lstrip("0")}.' if FX else ""
    note = (SREF["note"] + " ") if SREF["note"] else ""
    return (f'<span class="badge badge-sample">Last reported price</span><span>{note}Silver: {src}, '
            f'{SREF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")}.{fx} Live prices load in your browser.</span>')


def board(cur):
    name = next((n for c, n, _ in CURRENCIES if c == cur), cur)
    pre = has(cur)
    oz = g = tola = kg = "…"
    ratio = "Gold to silver ratio " + f"{REF['oz'] / SREF['oz']:,.1f}".rstrip("0").rstrip(".") if REF and SREF and REF.get("oz") and SREF.get("oz") else ""  # A34: same text as app.js, so crawlers without JS read it
    if pre:
        p = per_g(cur)
        oz, g, tola, kg = fmt(p * OZT_G, cur), fmt(p, cur), fmt(p * TOLA_G, cur), fmt(p * 1000, cur, 0)
    rows = ""
    for mark, label, fine in FINENESS:
        if pre:
            v = per_g(cur, fine)
            cells = "".join(f"<td>{x}</td>" for x in (fmt(v, cur), fmt(v * 10, cur), fmt(v * TOLA_G, cur), fmt(v * OZT_G, cur), fmt(v * 1000, cur, 0)))
        else:
            cells = "<td>…</td>" * 5
        rows += f"<tr><th scope=row>{mark} <small>{label}</small></th>{cells}</tr>"
    return f'''<section class="board board-silver" data-silver-board data-fixed-cur="{cur}" aria-label="Silver price board">
<div class="board-top"><div class="board-lbl">Silver spot price, {name} per troy ounce</div>
<div class="board-oz" data-s="oz">{oz}</div><div class="small" style="color:#B9B09E" data-s="ratio">{ratio}</div></div>
<div class="board-units"><div><span>Per gram</span><b data-s="g">{g}</b></div><div><span>Per tola</span><b data-s="tola">{tola}</b></div><div><span>Per kilo</span><b data-s="kg">{kg}</b></div></div>
<div class="tbl-scroll" style="overflow-x:auto"><table><caption class="sr">Silver price by fineness</caption><thead><tr><th scope=col>Fineness</th><th scope=col>Per gram</th><th scope=col>Per 10 g</th><th scope=col>Per tola</th><th scope=col>Per troy oz</th><th scope=col>Per kilo</th></tr></thead>
<tbody data-s="rows">{rows}</tbody></table></div>
<div class="board-foot dark"><div class="stamp" data-sstamp>{stamp()}</div></div>
</section>'''


def items_table(cur, items):
    """Value of the silver in common local pieces at the reference price. items: [(name, grams, fineness)]."""
    if not has(cur):
        return ""
    rows = "".join(f"<tr><td>{n}</td><td>{gr:,.2f} g</td><td>{round(f * 1000)}</td><td>{fmt(per_g(cur, f) * gr, cur, 0 if per_g(cur) * gr * f >= 10000 else 2)}</td></tr>" for n, gr, f in items)
    return (f'<h3 id="silver-items">Silver value of common pieces ({when()})</h3><div class="tbl-scroll" style="overflow-x:auto"><table class="tbl"><thead><tr><th>Piece</th><th>Weight</th><th>Fineness</th><th>Silver value</th></tr></thead>'
            f"<tbody>{rows}</tbody></table></div><p class='small muted'>Silver value only, at the last reported price ({when()}). Coins and bars sell above it, and buyers pay below it.</p>")


A = lambda url, label: f"<a href='{url}' rel='noopener' target='_blank'>{label}</a>"  # noqa: E731

# slug, code, place, title, h1, desc, lede(fn), local fact paragraphs, items, faqs(fn)
PAGES_ = []


def add(slug, code, place, title, h1, desc, lede, paras, items, faqs):
    PAGES_.append(dict(slug=slug, code=code, place=place, title=title, h1=h1, desc=desc, lede=lede, paras=paras, items=items, faqs=faqs))


def _d():
    return SREF["updated"].strftime("%d %b %Y").lstrip("0")


# ---------- USD ----------
add("usd", "USD", "the USA", "Silver Price Today in the USA: Ounce, Gram, Sterling 925",
    "Silver price today in the USA (per ounce, gram and kilo, USD)",
    "Silver price today in US dollars per troy ounce, gram and kilo, for 999, 925 sterling and 900 coin silver, with the date and source of every figure.",
    lambda: (f"<strong>Silver price today in the USA: at the last reported price ({_d()}), spot silver was {fmt(SREF['oz'], 'USD')} per troy ounce, "
             f"{fmt(per_g('USD'), 'USD')} per gram and {fmt(per_g('USD') * 1000, 'USD', 0)} per kilo of pure silver.</strong> "
             f"Sterling silver (925) holds {fmt(per_g('USD', .925), 'USD')} of silver per gram and 90% US coin silver {fmt(per_g('USD', .9), 'USD')}. "
             "The board below updates live with the time of each price. These are spot figures, before dealer premiums and any state sales tax."),
    [f"Silver is priced in US dollars per troy ounce (31.1035 g) worldwide, so the US price is the reference every other currency on this site is converted from. Coins and bars sell above spot because dealers add a premium; dealers buy back below the selling price. For how silver and gold differ as holdings, see <a href='/guides/how-to-buy-silver-vs-gold/'>silver vs gold</a>.",
     f"<strong>Federal tax.</strong> IRS Publication 550 lists metal such as gold, silver and platinum bullion as collectibles, and according to {A('https://www.irs.gov/taxtopics/tc409', 'IRS Topic 409')} net capital gains from selling collectibles held more than one year are taxed at a maximum rate of 28%. State sales tax on bullion differs by state: see <a href='/gold-price/usd/#us-sales-tax'>state sales tax on bullion</a> on our US gold page."],
    [("1 oz silver coin or round, 999", 31.1035, .999), ("10 oz silver bar, 999", 311.035, .999), ("100 oz silver bar, 999", 3110.35, .999), ("1 kilo silver bar, 999", 1000, .999), ("Sterling teaspoon, 25 g", 25, .925)],
    lambda: [("What is the price of silver per ounce today?", f"At the last reported price ({_d()}), spot silver was {fmt(SREF['oz'], 'USD')} per troy ounce of pure silver. The board on this page shows the live figure with its time. Coins and bars sell above spot."),
             ("What is silver worth per gram?", f"{fmt(per_g('USD'), 'USD')} per gram of pure silver at the last reported price ({_d()}), {fmt(per_g('USD', .925), 'USD')} for sterling (925) and {fmt(per_g('USD', .9), 'USD')} for 90% coin silver."),
             ("What is the spot price of sterling silver?", f"There is no separate spot market for sterling. Sterling silver is 92.5% silver, so its metal value is the spot price times 0.925: {fmt(SREF['oz'] * .925, 'USD')} per troy ounce and {fmt(per_g('USD', .925), 'USD')} per gram at the last reported price ({_d()}). A troy ounce is 31.1035 g, heavier than the 28.35 g ounce on a kitchen scale (see <a href='/guides/troy-ounce-vs-ounce/'>troy ounce vs ounce</a>). Buyers of used sterling pay below this metal value.")])

# ---------- INR ----------
add("inr", "INR", "India", "Silver Rate Today in India: Per Gram, 10 g and Kg",
    "Silver rate today in India (per gram, 10 grams and kg, INR)",
    "Silver rate today in rupees per gram, 10 grams and kilo, for 999 and 925 silver, with import duty explained and the date and source of every figure.",
    lambda: (f"<strong>Silver rate today in India: at the last reported price ({_d()}), the world price of silver converted to rupees was {fmt(per_g('INR'), 'INR')} per gram, "
             f"{fmt(per_g('INR') * 10, 'INR')} per 10 grams and {fmt(per_g('INR') * 1000, 'INR', 0)} per kilo of pure silver.</strong> "
             f"Add the 15% import duty and it is about {fmt(per_g('INR') * 1000 * 1.15, 'INR', 0)} per kilo; 3% GST on a sale takes that to about {fmt(per_g('INR') * 1000 * 1.15 * 1.03, 'INR', 0)} (our calculation, not a quoted rate). "
             "Dealer and MCX prices differ from this by the dealer's margin and the tariff value customs uses. The board below updates live with the time of each price."),
    [f"<strong>Import duty on silver is 15%.</strong> On 13 May 2026 India raised the import tariff on gold and silver to 15%, made up of a 10% basic customs duty and a 5% Agriculture Infrastructure and Development Cess, reversing the 2024 duty cuts ({A('https://www.kitco.com/news/article/2026-05-13/indias-15-import-tariffs-gold-and-silver-will-impact-precious-metals-demand', 'Kitco, 13 May 2026')}; {A('https://www.businesstoday.in/latest/economy/story/india-hikes-gold-silver-import-duty-to-15-to-curb-imports-but-industry-warns-grey-marketers-may-531170-2026-05-13', 'Business Today')}). So the Indian silver rate is roughly the world price in rupees plus that duty, plus GST and the dealer's margin. Gold carries the same 15% import tariff; for what a traveller may bring in, see <a href='/guides/bringing-gold-to-india-from-abroad/'>how much gold you can bring to India</a>.",
     f"Indian silver is quoted per kilogram on MCX and by bullion dealers, and per 10 grams or per gram in shops. A shop price per gram also carries 3% GST ({A('https://gstcouncil.gov.in/sites/default/files/2024-02/sectoral-fq-gems-jewellery.pdf', 'GST Council, Gems and Jewellery FAQ')}) and the shop's margin, so it sits above the bullion rate per kilogram divided by 1,000. If you are choosing between the two metals, see <a href='/guides/how-to-buy-silver-vs-gold/'>silver vs gold</a>.",
     "Silver jewellery and articles are commonly 925 (sterling) or 999; the board's rows give the silver value per gram of each grade."],
    [("10 g silver coin, 999", 10, .999), ("100 g silver bar, 999", 100, .999), ("1 kg silver bar, 999", 1000, .999), ("Silver anklets (payal) pair, 50 g, 925", 50, .925)],
    lambda: [("What is the silver rate per kg in India today?", f"The world price of silver converted to rupees was {fmt(per_g('INR') * 1000, 'INR', 0)} per kilo at the last reported price ({_d()}). With the 15% import duty that is about {fmt(per_g('INR') * 1000 * 1.15, 'INR', 0)}, and about {fmt(per_g('INR') * 1000 * 1.15 * 1.03, 'INR', 0)} with 3% GST (our calculation). Dealer and MCX prices also carry a margin and use the customs tariff value, so they differ from this."),
             ("What is the 1 gram silver rate in India?", f"{fmt(per_g('INR'), 'INR')} per gram of pure silver and {fmt(per_g('INR', .925), 'INR')} per gram of 925 silver, world price in rupees, at the last reported price ({_d()}), before duty and GST.")])

# ---------- PKR ----------
add("pkr", "PKR", "Pakistan", "Silver Rate Today in Pakistan: Per Tola and 10 Gram",
    "Silver rate today in Pakistan (per tola and 10 grams, PKR)",
    "Silver rate today in Pakistani rupees per tola, 10 grams and kilo, with the sarafa rate explained and the date and source of every figure.",
    lambda: (f"<strong>Silver rate today in Pakistan: at the last reported price ({_d()}), the world price of silver converted to rupees was {fmt(per_g('PKR') * TOLA_G, 'PKR')} per tola, "
             f"{fmt(per_g('PKR') * 10, 'PKR')} per 10 grams and {fmt(per_g('PKR'), 'PKR')} per gram of pure silver.</strong> "
             "The sarafa (bullion market) rate in Pakistani cities is set from this world price and the rupee rate and can sit above it. The board below updates live."),
    [f"<strong>Pakistan quotes silver per tola.</strong> Bullion dealers announce silver per tola (11.6638 g) and per 10 grams alongside gold. On 22 December 2026, for example, the All Pakistan Sarafa Gems and Jewellers Association rate put one tola of silver at Rs. 4,605 and 10 grams at Rs. 3,948, down Rs. 151 per tola from the day before ({A('https://mmnews.tv/gold-prices-fall-rs5900-per-tola-in-pakistan-as-silver-drops/', 'MM News, 22 Dec 2026')}). On 3 December 2026 the same rate was Rs. 5,200 per tola ({A('https://bolnews.com/business/silver-prices-hold-steady-across-pakistan', 'Bol News, 3 Dec 2026')}), which shows how far the tola rate can move in a few weeks. Compare any quote with the tola column on the board.",
     f"<strong>Sales tax on silver jewellery.</strong> Under serial 78 of the Eighth Schedule of Pakistan's Sales Tax Act 1990, the supply of locally made jewellery of precious metal (customs heading 71.13, which covers silver as well as gold) is taxed at a reduced rate of 3%, with no input tax adjusted. Silver in unworked condition, such as bars and grain, is listed among the goods excluded from the 3% value addition tax that the Twelfth Schedule charges on imports ({A(_FBR_STA, 'FBR, Sales Tax Act 1990 updated to 30 June 2026')}). Rates change with each budget, so confirm the current rate with the Federal Board of Revenue.",
     "Jewellery silver in Pakistan is often below 999; the board's rows show the silver value per tola for 925 and lower grades."],
    [("1 tola silver, 999", TOLA_G, .999), ("5 tola silver bar, 999", TOLA_G * 5, .999), ("10 tola silver bar, 999", TOLA_G * 10, .999), ("Silver ring, 5 g, 925", 5, .925)],
    lambda: [("What is the silver rate per tola in Pakistan today?", f"The world price converted to rupees was {fmt(per_g('PKR') * TOLA_G, 'PKR')} per tola of pure silver at the last reported price ({_d()}). The sarafa rate in your city may be higher; the board shows the live world figure."),
             ("What is the 10 gram silver rate in Pakistan?", f"{fmt(per_g('PKR') * 10, 'PKR')} for 10 grams of pure silver, world price in rupees, at the last reported price ({_d()}).")])

# ---------- PHP ----------
add("php", "PHP", "the Philippines", "Silver Price Today in the Philippines: Per Gram, PHP",
    "Silver price today in the Philippines (per gram and ounce, PHP)",
    "Silver price today in Philippine pesos per gram, ounce and kilo, for 999 and 925 silver, with the date and source of every figure.",
    lambda: (f"<strong>Silver price today in the Philippines: at the last reported price ({_d()}), silver was {fmt(per_g('PHP'), 'PHP')} per gram of pure silver, "
             f"{fmt(per_g('PHP', .925), 'PHP')} per gram of 925 silver and {fmt(SREF['oz'] * FX['rates']['PHP'], 'PHP')} per troy ounce.</strong> "
             "These are world prices in pesos, before VAT and the shop's margin. The board below updates live with the time of each price."),
    [f"<strong>VAT is 12%.</strong> The Philippines charges value added tax at a uniform rate of 12% on sales by VAT-registered sellers ({A('https://taxsummaries.pwc.com/Philippines/Corporate/Other-taxes', 'PwC Worldwide Tax Summaries, reviewed 1 August 2026')}), so a shop's price for silver jewellery includes VAT on top of the silver and the workmanship.",
     f"<strong>Silver must carry its fineness mark to cross the border.</strong> Section 118(d) of the Customs Modernization and Tariff Act (Republic Act No. 10863) prohibits importing or exporting goods made wholly or partly of gold, silver or other precious metals without a mark of their fineness or quality, as the Philippines records in its notification to the World Trade Organization ({A('https://qr.wto.org/en/qrs/767/10670', 'WTO, Philippines measure 767, in force since 2016')}). A stamp such as 925 or 999 on a piece is that mark; read it, then use the matching row on the board.",
     "Most silver jewellery sold in the Philippines is 925 (sterling). Weigh a piece, multiply by the 925 row and you have its silver value; a buyer pays below it."],
    [("Silver ring, 5 g, 925", 5, .925), ("Silver necklace, 20 g, 925", 20, .925), ("1 oz silver coin, 999", 31.1035, .999), ("1 kilo silver bar, 999", 1000, .999)],
    lambda: [("How much is silver per gram in the Philippines today?", f"{fmt(per_g('PHP'), 'PHP')} per gram of pure silver and {fmt(per_g('PHP', .925), 'PHP')} per gram of 925 silver at the last reported price ({_d()}), before VAT and the shop's margin."),
             ("How much is 925 silver worth per gram?", f"925 silver is 92.5% silver, so one gram holds 0.925 g of pure silver: {fmt(per_g('PHP', .925), 'PHP')} at the last reported price ({_d()}).")])

# ---------- AED ----------
# A32 20 Dec (task 202612190535): title, H1, lede and FAQs on the words Dubai searchers use (Dubai, UAE, per gram, per kg, 1 kg);
# unsourced "shops quote per tola" line replaced by the sourced Dubai per kilo quoting and premium (Khaleej Times, 31 Jan 2026).
_KT_SILVER = "https://www.khaleejtimes.com/uae/silver-shortage-dubai-buyers-pay-premium"
add("aed", "AED", "Dubai and the UAE", "Silver Price in Dubai and UAE Today: Per Gram and 1 Kg",
    "Silver price in Dubai and the UAE today (per gram and kg, AED)",
    "Silver price in Dubai and the UAE today in dirhams per gram and per kg, for 999 and 925 silver, with VAT rules and the date and source of every figure.",
    lambda: (f"<strong>Silver price in Dubai and the UAE today: at the last reported price ({_d()}), pure silver was {fmt(per_g('AED'), 'AED')} per gram "
             f"and {fmt(per_g('AED') * 1000, 'AED', 0)} per kg (1 kilo); 925 silver held {fmt(per_g('AED', .925), 'AED')} of silver per gram.</strong> "
             "These are spot values in dirhams, before VAT and the dealer's premium. The dirham is pegged at 3.6725 to the US dollar, so the figures follow the dollar spot price. The board below updates live."),
    [f"<strong>How Dubai dealers quote silver.</strong> Bullion dealers in Dubai quote silver bars per kilogram against the market rate, and add a premium for the physical bar. When bars ran short in January 2026, Khaleej Times reported buyers in Dubai paying premiums of up to AED 2,000 per kg over the market rate, with a Gold Souk salesman putting it at up to AED 1,500 per kg ({A(_KT_SILVER, 'Khaleej Times, 31 Jan 2026')}). To see the premium in any quote, subtract the per kilo figure on the board from the dealer's price for a 1 kg bar.",
     f"<strong>VAT on silver.</strong> Under Article 36 of the UAE VAT Executive Regulation (Cabinet Decision No. 52 of 2017), the supply or import of investment precious metals is zero rated, and investment precious metals means gold, silver and platinum of 99% purity or more in a form tradeable in global bullion markets ({A('https://mof.gov.ae/wp-content/uploads/2026/10/Cabinet-Decision-No.-52-of-2017-of-the-Executive-Regulation-of-Federal-Decree-Law-No-8-of-2017-and-its-amendments_En.pdf', 'UAE Ministry of Finance, Executive Regulation with amendments to October 2026')}). Silver below 99% purity and silver jewellery do not meet that test and carry the standard 5% VAT. So a 999 silver bar is priced without VAT, and a 925 silver bracelet with it. Confirm the current rule with the Federal Tax Authority.",
     "The board also gives the tola (11.6638 g), the unit used for gold across South Asia, for visitors comparing with prices at home."],
    [("1 tola silver bar, 999", TOLA_G, .999), ("100 g silver bar, 999", 100, .999), ("1 kilo silver bar, 999", 1000, .999), ("Silver bracelet, 30 g, 925", 30, .925)],
    lambda: [("What is the silver price per gram in Dubai today?", f"{fmt(per_g('AED'), 'AED')} per gram of pure silver and {fmt(per_g('AED', .925), 'AED')} per gram of 925 silver at the last reported price ({_d()}), the silver value before VAT and the shop's margin."),
             ("What is the price of 1 kg silver in Dubai?", f"{fmt(per_g('AED', .999) * 1000, 'AED', 0)} for the silver in a 1 kilo 999 bar at the last reported price ({_d()}). Dubai dealers quote bars per kg above this market rate; in January 2026 buyers paid premiums of up to AED 2,000 per kg when bars were short (Khaleej Times). 99% pure bars are zero rated for VAT."),
             ("Is there VAT on silver in the UAE?", "Silver of 99% purity or more in a form traded on global bullion markets, such as a 999 bar, is zero rated under Article 36 of the UAE VAT Executive Regulation. Silver jewellery and silver below 99% carry 5% VAT.")])

# Dated description for the UAE page (A32, 20 Dec): built each day from the reference price.
PAGES_[-1]["ddesc"] = lambda: (
    f"{SREF['updated'].strftime('%d %b').lstrip('0')}: silver {fmt(per_g('AED'), 'AED')} a gram, {fmt(per_g('AED') * 1000, 'AED', 0)} per kg, 925 {fmt(per_g('AED', .925), 'AED')} a gram. "
    "Live silver price in Dubai and the UAE in dirhams, with VAT rules.")

# ---------- GBP ----------
add("gbp", "GBP", "the UK", "Silver Price UK Today: Per Gram, Ounce and Sterling (GBP)",
    "Silver price in the UK today (per gram, ounce, kilo and sterling, GBP)",
    "Silver price today in pounds per gram, troy ounce and kilo, for 999, Britannia and sterling silver, with UK VAT and the date and source of every figure.",
    lambda: (f"<strong>Silver price today in the UK: at the last reported price ({_d()}), silver was {fmt(SREF['oz'] * FX['rates']['GBP'], 'GBP')} per troy ounce, "
             f"{fmt(per_g('GBP'), 'GBP')} per gram and {fmt(per_g('GBP') * 1000, 'GBP', 0)} per kilo of pure silver; sterling (925) holds {fmt(per_g('GBP', .925), 'GBP')} of silver per gram.</strong> "
             "The board below updates live with the time of each price. These are spot figures, before VAT and the dealer's margin."),
    [f"<strong>No VAT exemption for silver.</strong> The UK VAT exemption for investment gold covers gold only: bars or wafers of at least 995 fineness and gold coins of at least 900 fineness minted after 1800 ({A('https://www.gov.uk/guidance/gold-acquisitions-imports-investments-and-vat-notice-70121', 'HMRC VAT Notice 701/21')}). Silver bars and most silver coins bought in the UK carry VAT, which is why dealers quote them well above spot.",
     f"<strong>UK silver hallmarks.</strong> The Hallmarking Act 1973 sets four standards of fineness for silver: 999, 958 (Britannia), 925 (sterling) and 800 ({A(_HM_ACT, 'Hallmarking Act 1973, Schedule 2')}). Read the number in the hallmark and use the matching row on the board; <a href='/guides/gold-hallmarks-explained/'>gold stamps and hallmarks</a> explains why 925 on a gold-coloured piece means sterling silver, not gold.",
     "Silver costs more than spot in the UK mainly because of that VAT; <a href='/guides/how-to-buy-silver-vs-gold/'>buying silver or gold</a> compares how the two metals are taxed, priced and held."],
    [("Sterling silver spoon, 40 g, 925", 40, .925), ("Britannia 1 oz coin, 999", 31.1035, .999), ("1 kilo silver bar, 999", 1000, .999), ("Sterling silver tray, 500 g, 925", 500, .925)],
    lambda: [("What is silver worth per gram in the UK today?", f"{fmt(per_g('GBP'), 'GBP')} per gram of pure silver, {fmt(per_g('GBP', .958), 'GBP')} for Britannia (958) and {fmt(per_g('GBP', .925), 'GBP')} for sterling (925), at the last reported price ({_d()})."),
             ("How much is sterling silver worth?", f"Sterling silver is 92.5% silver, so one gram holds {fmt(per_g('GBP', .925), 'GBP')} of silver at the last reported price ({_d()}), and a 100 g sterling piece holds {fmt(per_g('GBP', .925) * 100, 'GBP')}. Check for 925 in the hallmark, weigh the piece and multiply. Buyers of second-hand or scrap silver pay below this silver value. <a href='/guides/sterling-silver-value/'>How much sterling silver is worth</a> shows the value by weight and what buyers pay."),
             ("Is there VAT on silver in the UK?", "Yes for most purchases. The VAT exemption for investment gold does not cover silver, so silver bars and most silver coins carry VAT at the standard rate. Check the dealer's price includes it.")])

# ---------- EUR ----------
add("eur", "EUR", "euros", "Silver Price Today in Euros: Per Gram, Ounce and Kilo",
    "Silver price today in euros (per gram, ounce and kilo)",
    "Silver price today in euros per gram, troy ounce and kilo, for 999, 925 and 800 silver, with EU VAT rules and the date and source of every figure.",
    lambda: (f"<strong>Silver price today in euros: at the last reported price ({_d()}), silver was {fmt(SREF['oz'] * FX['rates']['EUR'], 'EUR')} per troy ounce, "
             f"{fmt(per_g('EUR'), 'EUR')} per gram and {fmt(per_g('EUR') * 1000, 'EUR', 0)} per kilo of pure silver.</strong> "
             "The board below updates live with the time of each price. These are spot figures, before VAT and the dealer's margin."),
    [f"<strong>EU VAT treats silver differently from gold.</strong> The EU special VAT scheme for investment gold (Article 344 of Council Directive 2006/112/EC) covers gold bars of at least 995 fineness and gold coins of at least 900 fineness only; it does not mention silver ({A('https://www.legislation.gov.uk/eudr/2006/112/article/344/2020-01-01/data.htm', 'Directive 2006/112/EC, Article 344')}). Silver bars and coins therefore carry VAT under each member state's own rules, so euro prices from dealers sit well above spot.",
     f"<strong>The VAT rate differs by country.</strong> Each euro area country sets its own standard rate of VAT. The VAT Directive only says that the standard rate may not be lower than 15% (Article 97), and that a country may apply one or two reduced rates to the categories of goods and services listed in Annex III (Article 98) ({A('https://www.legislation.gov.uk/eudr/2006/112/title/VIII/chapter/2', 'Directive 2006/112/EC, Articles 96 to 98')}). So the same silver bar, at the same spot price, costs a different amount in Germany, France or Italy. The board gives the silver value before VAT; add your country's rate to compare it with a dealer's price.",
     "European silver is stamped with its fineness in thousandths: 999, 925 and 800 are common, and 800 is widely seen on older German and Italian cutlery."],
    [("1 oz silver coin, 999", 31.1035, .999), ("1 kilo silver bar, 999", 1000, .999), ("800 silver spoon, 50 g", 50, .8), ("925 silver chain, 15 g", 15, .925)],
    lambda: [("What is the silver price per gram in euros today?", f"{fmt(per_g('EUR'), 'EUR')} per gram of pure silver, {fmt(per_g('EUR', .925), 'EUR')} for 925 and {fmt(per_g('EUR', .8), 'EUR')} for 800 silver, at the last reported price ({_d()})."),
             ("Is silver VAT free in the EU?", "No. The EU VAT exemption for investment gold covers gold only, so silver bars and coins carry VAT under each country's rules. Some dealers use special margin schemes for coins; ask how VAT is charged.")])

# ---------- SGD ----------
add("sgd", "SGD", "Singapore", "Silver Price Today in Singapore: Per Ounce and Kilo",
    "Silver price today in Singapore (per ounce, gram and kilo, SGD)",
    "Silver price today in Singapore dollars per troy ounce, gram and kilo, for 999 and 925 silver, with GST rules and the date and source of every figure.",
    lambda: (f"<strong>Silver price today in Singapore: at the last reported price ({_d()}), silver was {fmt(SREF['oz'] * FX['rates']['SGD'], 'SGD')} per troy ounce, "
             f"{fmt(per_g('SGD'), 'SGD')} per gram and {fmt(per_g('SGD') * 1000, 'SGD', 0)} per kilo of pure silver.</strong> "
             "The board below updates live with the time of each price. These are spot figures, before any GST and the dealer's margin."),
    [f"<strong>GST on silver.</strong> Investment precious metals are exempt from GST in Singapore: refined gold, silver or platinum of a specified purity in the form of ingots, bars, wafers or coins meeting approved international standards. Singapore Customs gives silver bars with a purity of 99.9% or higher as an example; collectible and commemorative coins and metal below the required purity are not exempt ({A('https://www.customs.gov.sg/at-customs/arriving-in-singapore/gst-exemption-for-investment-precious-metals/', 'Singapore Customs, updated 20 May 2026')}). Silver jewellery carries GST.",
     f"<strong>Silver dealers must be registered.</strong> Under the Precious Stones and Precious Metals (Prevention of Money Laundering, Terrorism Financing and Proliferation Financing) Act 2019, a business that deals in precious metals in Singapore must register with the Registrar of Regulated Dealers before it starts, and the Ministry of Law lists silver among the precious metals covered; pawnbrokers and firms regulated by the Monetary Authority of Singapore are exempt ({A('https://acd.mlaw.gov.sg/regulated-dealers/regulatory-regime/', 'Ministry of Law, regulatory regime, updated 23 October 2026')}). A registered dealer must file a cash transaction report with the Suspicious Transaction Reporting Office within 15 business days for any cash transaction above S$20,000 ({A('https://acd.mlaw.gov.sg/compliance/transaction-based-requirements/', 'Ministry of Law, transaction requirements, updated 23 May 2026')}). So a cash purchase of silver bars above S$20,000 is reported.",
     "Dealers in Singapore quote silver per troy ounce and per kilo bar; the board shows both."],
    [("1 oz silver coin, 999", 31.1035, .999), ("1 kilo silver bar, 999", 1000, .999), ("925 silver bracelet, 25 g", 25, .925)],
    lambda: [("What is the silver price per ounce in Singapore today?", f"{fmt(SREF['oz'] * FX['rates']['SGD'], 'SGD')} per troy ounce of pure silver at the last reported price ({_d()}). The board shows the live figure."),
             ("Is silver GST exempt in Singapore?", "Investment-grade silver is: bars, ingots, wafers and approved coins of the required purity (Singapore Customs gives 99.9% bars as an example). Silver jewellery and collectible coins carry GST.")])

# Dated description for the US page (A41, 21 Dec, queue row 137): built each day from the reference price.
PAGES_[[x["slug"] for x in PAGES_].index("usd")]["ddesc"] = lambda: (
    f"{SREF['updated'].strftime('%d %b').lstrip('0')}: spot silver {fmt(SREF['oz'], 'USD')} an ounce, {fmt(per_g('USD'), 'USD')} a gram, "
    f"sterling 925 {fmt(per_g('USD', .925), 'USD')} a gram. Live US silver price in dollars, with coin and bar values and IRS tax.")

# Dated description for the UK page (A41, 19 Dec, queue row 135): built each day from the reference price.
PAGES_[[x["slug"] for x in PAGES_].index("gbp")]["ddesc"] = lambda: (
    f"{SREF['updated'].strftime('%d %b').lstrip('0')}: silver {fmt(SREF['oz'] * FX['rates']['GBP'], 'GBP')} an ounce, {fmt(per_g('GBP'), 'GBP')} a gram, "
    f"sterling 925 {fmt(per_g('GBP', .925), 'GBP')} a gram. Live UK silver price in pounds, with VAT and hallmark rules.")

GENERIC_FAQ = [("How is the silver price on this page worked out?",
                "Gold Tally International takes the spot price of silver in US dollars per troy ounce from xaus.com, converts it at the latest exchange rate from ExchangeRate-API, divides by 31.1034768 for one gram and multiplies by fineness (0.925 for sterling). Live figures show their update time."),
               ("Do these prices include tax or a dealer premium?", "No. They are spot-based values of the silver alone, before any VAT, GST, duty, dealer premium or making charge.")]


# Tools that take silver (A29, 23 Dec, task 202612220525): the currency pages list these three, not all 12 gold tools,
# so the shared template text on each page stays small next to its own local facts. The hub keeps the full grid.
SILVER_TOOLS = [
    ("/tools/zakat-on-gold-calculator/", "Zakat calculator", "Silver nisab of 595 g, silver you own and 2.5% due.", "zakat"),
    ("/tools/gold-unit-converter/", "Unit Converter", "Grams, troy ounces, tola and kilos, for any metal.", "convert"),
    ("/gold-price/", "Live Gold Price", "Gold in the same currencies, for the gold to silver ratio.", "price"),
]


def _silver_tools():
    return '<div class="tgrid">' + "".join(f'<a class="tcard" href="{h}"><span class="ic">{art.icon(ic)}</span><h3>{n}</h3><p>{d}</p><span class="go arrow">Open tool </span></a>' for h, n, d, ic in SILVER_TOOLS) + "</div>"


def _faq_html(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"


def _schema(faqs):
    return [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]}]


def _chips(skip=None):
    return '<div class="chipgrid">' + "".join(f'<a class="chip" href="/silver-price/{p["slug"]}/">{p["code"]}</a>' for p in PAGES_ if p["slug"] != skip) + "</div>"


def silver_page(p):
    code, ok = p["code"], has(p["code"])
    lede = p["lede"]() if ok else f"{p['desc']} Spot-based figures, before tax and dealer premiums."
    faqs = (p["faqs"]() if ok else []) + GENERIC_FAQ
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>{p["h1"]}</h1><p class="lede">{lede}</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap" style="display:grid;gap:20px">{board(code)}</div></section>
<section class="band band-cream2"><div class="wrap two"><div class="prose"><h2>Silver prices in {p["place"]}</h2>{"".join(f"<p>{x}</p>" for x in p["paras"])}{items_table(code, p["items"])}
<p>The fineness rows multiply the price of pure silver by the share of silver in the alloy: 999 fine silver, 958 Britannia, 925 sterling, 900 coin silver and 800. For gold in the same currency see the <a href="/gold-price/{p["slug"]}/">gold price in {code}</a>, and for every currency the <a href="/silver-price/">silver price hub</a>.</p></div>
<div><h2 style="margin-bottom:12px">Questions</h2>{_faq_html(faqs)}</div></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><div><h2>Silver price in other currencies</h2><p>Or see <a href="/silver-price/">all 36 currencies</a> on one page.</p></div></div>
{_chips(p["slug"])}
<div class="sec-head mt2"><div><h2>Tools for silver</h2></div></div>{_silver_tools()}</div></section>'''
    desc = p["ddesc"]() if ok and "ddesc" in p else p["desc"]
    page(f"/silver-price/{p['slug']}/", p["title"], desc, body, schema=_schema(faqs),
         crumbs=[("/silver-price/", "Silver price"), (None, code)], nav="price", priority="0.8")


def hub():
    ok = has("USD")
    ratio = ""
    if ok and REF:
        ratio = f" The gold to silver ratio was about {REF['oz'] / SREF['oz']:.0f}: one ounce of gold bought that many ounces of silver."
    lede = (f"<strong>Silver price today: at the last reported price ({_d()}), spot silver was {fmt(SREF['oz'], 'USD')} per troy ounce, "
            f"{fmt(per_g('USD'), 'USD')} per gram and {fmt(per_g('USD') * 1000, 'USD', 0)} per kilo of pure silver.</strong>{ratio} "
            "The table below gives silver per gram and per ounce in 36 currencies and updates live in your browser." if ok else
            "Live silver price per gram, troy ounce and kilo in 36 currencies, for 999 and 925 silver, with the time and source of every figure.")
    rows = ""
    for c, n, country in CURRENCIES:
        nm = f'<a href="/silver-price/{c.lower()}/">{country}</a>' if any(p["code"] == c for p in PAGES_) else country
        if has(c):
            g = per_g(c)
            cells = f"<td>{fmt(g, c)}</td><td>{fmt(g * .925, c)}</td><td>{fmt(g * OZT_G, c)}</td><td>{fmt(g * 1000, c, 0)}</td>"
        else:
            cells = "<td>…</td>" * 4
        rows += f"<tr><th scope=row><b>{c}</b> {nm} <small>{n}</small></th>{cells}</tr>"
    table = (f'<div class="card"><h2 style="margin-bottom:8px">Silver price in 36 currencies</h2><p class="muted small">Pure silver per gram, sterling (925) per gram, per troy ounce and per kilo. <span data-sstamp-text></span></p>'
             f'<div class="tbl-scroll" style="overflow-x:auto"><table class="tbl" data-silver-table><thead><tr><th scope=col>Country</th><th scope=col>999 per gram</th><th scope=col>925 per gram</th><th scope=col>Per troy oz</th><th scope=col>Per kilo</th></tr></thead><tbody>{rows}</tbody></table></div></div>')
    faqs = ([("What is the silver rate today per ounce, gram and kilo?", f"At the last reported price ({_d()}), spot silver was {fmt(SREF['oz'], 'USD')} per troy ounce of pure silver, {fmt(per_g('USD'), 'USD')} per gram and {fmt(per_g('USD') * 1000, 'USD', 0)} per kilo. The board on this page shows the live figure with its time, and the table gives it in 36 currencies.")] if ok else []) + [
        ("What is the difference between 999 and 925 silver?", "999 (fine silver) is 99.9% silver and is used for bars and bullion coins. 925 (sterling) is 92.5% silver with copper or other metals for strength, and is used for jewellery and cutlery. Per gram, 925 holds 7.4% less silver than 999."),
        ("Why is the silver price in shops higher than spot?", "Spot is the price of the metal alone. Shops and dealers add a premium for making, distribution and their margin, and many countries add VAT or GST on silver, which unlike investment gold is often not exempt.")] + GENERIC_FAQ
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Silver price today (per gram, ounce and kilo)</h1><p class="lede">{lede}</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap" style="display:grid;gap:20px">{board("USD")}{table}</div></section>
<section class="band band-cream2"><div class="wrap two"><div class="prose"><h2>How the silver price works</h2>
<p>Silver is traded worldwide in US dollars per troy ounce (31.1035 g). The spot price moves almost around the clock with trading in London, New York and Asia; every local price starts from it, converted at the exchange rate of the day.</p>
<p>Spot is the value of pure silver. An item's silver value is its weight times its fineness times the price per gram: a 100 g sterling (925) piece holds 92.5 g of silver. Hallmarks state fineness in thousandths; the UK Hallmarking Act 1973, for example, sets 999, 958, 925 and 800 as its silver standards ({A(_HM_ACT, 'Hallmarking Act 1973, Schedule 2')}).</p>
<p>Taxes differ by country and often treat silver differently from gold: the EU and UK VAT exemptions for investment gold do not cover silver, while the UAE zero rates silver of 99% purity and Singapore exempts investment-grade silver from GST. Each country page explains its own rule with the source.</p>
<p>For gold, see the <a href="/gold-price/">live gold price in 36 currencies</a>. To compare the two metals as an investment, see <a href="/guides/how-to-buy-silver-vs-gold/">buying silver or gold</a>. For zakat on silver you own, see <a href="/guides/zakat-on-silver/">zakat on silver</a> and the <a href="/tools/zakat-on-gold-calculator/">zakat calculator</a>, which uses the 595 g silver nisab.</p></div>
<div><h2 style="margin-bottom:12px">Questions</h2>{_faq_html(faqs)}</div></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><div><h2>Silver price by country</h2></div></div>{_chips()}
<div class="sec-head mt2"><div><h2>Gold tools</h2></div></div>{tool_grid(lambda x: x)}</div></section>'''
    # Dated description (A41, 21 Dec, queue row 139): built each day from the reference price.
    desc = (f"{SREF['updated'].strftime('%d %b').lstrip('0')}: spot silver {fmt(SREF['oz'], 'USD')} an ounce, {fmt(per_g('USD'), 'USD')} a gram, "
            f"{fmt(per_g('USD') * 1000, 'USD', 0)} a kilo. Silver rate today in 36 currencies, 999 and 925 per gram, with source and time.") if ok else \
        "Silver price today per gram, troy ounce and kilo in 36 currencies, for 999 and 925 silver, updated live with the time and source of every figure."
    page("/silver-price/", "Silver Price Today: Silver Rate Per Ounce, Gram and Kilo",
         desc,
         body, schema=_schema(faqs), crumbs=[(None, "Silver price")], nav="price", priority="0.9")


hub()
for _p in PAGES_:
    silver_page(_p)
