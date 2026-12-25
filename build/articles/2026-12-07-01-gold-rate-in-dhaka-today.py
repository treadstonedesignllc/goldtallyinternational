# Rates come from src/static/data/bajus-history.json (A27 and A04 keep it; each row carries its report URL),
# so this page shows the newest verified BAJUS change at every build (A11 refresh, 11 Dec 2026).
import json as _dk_json, datetime as _dk_dt
_dk_hist_rows = _dk_json.load(open(_os.path.join(_os.path.dirname(__file__), "..", "src", "static", "data", "bajus-history.json"), encoding="utf-8"))["rows"]
_dk_last, _dk_prev = _dk_hist_rows[-1], _dk_hist_rows[-2]


def _dk_day(r):
    d = _dk_dt.date.fromisoformat(r["effective"])
    return f"{d.day} {d.strftime('%B %Y')}" + (f", {r['time']}" if r.get("time") else "")


_dk_date = _dk_day(_dk_last).split(",")[0]
_dk_short = _dk_dt.date.fromisoformat(_dk_last["effective"]).strftime("%d %b %Y").lstrip("0")
_dk_src = " and ".join(x["publisher"] for x in _dk_last["sources"])
_dk_vori = 11.664
_dk_now = [(lab, _dk_last[k], _dk_prev[k]) for lab, k in (("22K", "k22"), ("21K", "k21"), ("18K", "k18"), ("Traditional", "trad"))]
_dk_rows = [[k, f"Tk {p:,}", f"Tk {p - q:+,}", f"Tk {p / _dk_vori:,.0f}", f"Tk {p / 16:,.0f}"] for k, p, q in _dk_now]
_dk_hist = [[_dk_day(r), f"Tk {r['k22']:,}", "Raised" if r["k22"] > q["k22"] else "Cut"] for q, r in zip(_dk_hist_rows[-6:-1], _dk_hist_rows[-5:])]
_dk_22 = _dk_last["k22"]
_dk_bill = []
for _n, _v in (("4 ana (quarter vori)", 0.25), ("8 ana (half vori)", 0.5), ("1 vori", 1), ("2 vori", 2)):
    _gold = _dk_22 * _v
    _mk = _gold * 0.06
    _dk_bill.append([_n, f"{_v * _dk_vori:.3f} g", f"Tk {_gold:,.0f}", f"Tk {_mk:,.0f}", f"Tk {_gold + _mk:,.0f}"])

guide("gold-rate-in-dhaka-today", "Gold price in Dhaka today: BAJUS rates per vori and gram", "Gold price in Dhaka",
      "Gold price in Dhaka today: the latest BAJUS rates per vori and gram for 22K, 21K, 18K and traditional gold, VAT, making charges and where Dhaka buys gold.",
      "tola", 8, live("BDT", "Dhaka") + featured("gold-rate-in-dhaka-today") + f'''
<p><strong>The gold price in Dhaka is the rate set by the Bangladesh Jewellers Association (BAJUS), which applies across the country. In its latest change in our record, effective {_dk_date}, BAJUS set 22K gold at Tk {_dk_22:,} per vori (bhori), which is about Tk {_dk_22 / _dk_vori:,.0f} per gram, with VAT included and making charges extra.</strong> BAJUS changes its rates often, sometimes twice in one day, so check the latest announcement before you buy. For a live figure based on the world price in taka, use the card above or our <a href="/gold-price/bdt/">gold price in Bangladesh today</a> page.</p>

<h2>Latest BAJUS gold rates</h2>
<p>{_dk_src} reported the rates below, which took effect nationwide on {_dk_day(_dk_last)}. BAJUS usually links each change to the price of local pure gold, which traders call tejabi gold. The change column compares each rate with the one it replaced, and the per gram and per ana figures are worked out from the per vori rate, using 1 vori = 11.664 g = 16 ana.</p>
{tbl(["Grade", "Per vori, " + _dk_short, "Change (calculated)", "Per gram (calculated)", "Per ana (calculated)"], _dk_rows, "BAJUS gold rates effective " + _dk_date + ", VAT included")}
<p>These are a dated record. Dhaka shops follow the newest BAJUS announcement, which may be newer than the figures here.</p>

<h2>How often the Dhaka rate changes</h2>
<p>BAJUS reviews its rates against the local pure gold price and the world market, and it moves quickly. The Daily Sun reported on 11 December 2026, citing BAJUS data, that gold prices had been adjusted 156 times in the year so far: 74 rises, 81 cuts and one VAT adjustment, compared with 93 changes in the whole of 2025. In early December 2026 BAJUS changed the 22K rate six times in five days, twice on 2 December and twice on 4 December. The table shows the last five changes in our record.</p>
{tbl(["Rate in force", "22K per vori", "Direction"], _dk_hist, "The last five BAJUS 22K gold rate changes in our record")}
<p>For context, bdnews24.com reported that 22K reached a record Tk 286,001 per vori on 29 January 2026 and fell below Tk 200,000 on 22 November 2026. Past rates say nothing about where the price will go next. Every BAJUS change since November 2026 is listed, with sources, in our <a href="/guides/bajus-gold-price-history/">BAJUS gold price history</a>.</p>

<h2>VAT is inside the rate</h2>
<p>Since 18 June 2026 BAJUS has announced gold prices with VAT already included. The 2026 budget replaced the old 5% VAT on gold with a fixed VAT of Tk 2,500 per vori, and UNB reported BAJUS's statement that jewellers cannot collect VAT separately from customers. If a Dhaka shop adds a VAT line on top of the gold price, ask why. Budgets can change this, so confirm the current rule with the National Board of Revenue. Our guide on <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a> explains the change in more detail.</p>

<h2>Making charges in Dhaka</h2>
<p>BAJUS announcements say making charges (often called mojuri or wages) are added depending on the design. At the end of 2025, The Business Standard reported a minimum making charge of 6% set by the association. Ask each shop for its making charge as a total in taka, and check whether the 6% minimum still applies. The table below shows the method using the {_dk_date} rate for 22K and an example making charge of 6%.</p>
{tbl(["Weight", "Grams", f"Gold at Tk {_dk_22:,} per vori", "Making at 6% (example)", "Total"], _dk_bill, "Example 22K jewellery bills in Dhaka at the " + _dk_date + " BAJUS rate")}
<p>A detailed or handmade piece will usually carry a higher making charge than a plain chain. Our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> shows how to compare quotes, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> builds a bill from weight, rate and making charge.</p>

<h2>Where Dhaka buys gold</h2>
<ul>
<li><strong>Baitul Mukarram.</strong> The market at the national mosque complex in central Dhaka. Prothom Alo reported 120 jewellery establishments there in January 2026.</li>
<li><strong>Tantibazar, Old Dhaka.</strong> The historic centre of gold making in the city. The Business Standard reported in April 2026 that Tantibazar has more than 2,500 gold shops, most staffed by sellers rather than craftsmen. It also reported, citing BAJUS, that Dhaka once had about 15,000 gold artisans and now has 4,000 to 5,000.</li>
<li><strong>Elsewhere in the city.</strong> Wherever you buy in Dhaka, ask which BAJUS announcement the shop is using, because the rate can change during the day. Then compare making charges and buy back terms, which are where shops differ.</li>
</ul>

<h2>Checking weight and purity</h2>
<p>Ask the shop to weigh the piece in front of you and to write the weight in grams as well as vori and ana; our <a href="/guides/vori-to-gram/">vori, ana and rati table</a> shows each in grams. Ask for the karat on the receipt, and ask whether the shop can test the piece with an electronic or XRF tester. A written karat matters most for traditional gold, which BAJUS prices below 18K. Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains what each test shows, and the <a href="/tools/gold-unit-converter/">unit converter</a> turns vori and ana into grams.</p>

<h2>Selling or exchanging gold in Dhaka</h2>
<p>When you sell, Dhaka jewellers price your piece from the BAJUS rate and then make a deduction. Prothom Alo reported in September 2025 that jewellers deduct around 17% of the weight when working out resale value. Deductions vary by shop and between cash sales and exchanges, so ask for both figures and bring your original receipt. Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> shows how to compare offers. You can keep a record of what you own by weight and karat in <a href="/my-gold/">My Gold Vault</a>.</p>

<h2>What your Dhaka receipt should show</h2>
<ul>
<li>The shop's name, address and VAT registration.</li>
<li>The karat or grade of each piece.</li>
<li>The weight in grams and in vori and ana.</li>
<li>The BAJUS rate used and the date.</li>
<li>The making charge as an amount, and the total paid.</li>
</ul>
<p>For buyers in Bangladesh's second city, our page on the <a href="/guides/gold-rate-in-chattogram-today/">gold price in Chattogram</a> covers the local markets there, and the <a href="/guides/gold-rate-in-sylhet-today/">gold price in Sylhet</a> covers Zindabazar's jewellers and gold arriving through Osmani airport.</p>''',
      faqs=[("What is the gold price in Dhaka today?", f"Dhaka uses the national rate set by BAJUS. In the latest change in our record, effective {_dk_date}, 22K gold was Tk {_dk_22:,} per vori, about Tk {_dk_22 / _dk_vori:,.0f} per gram, VAT included. Check the latest BAJUS announcement, as rates change often."),
            ("Is the gold price the same in Dhaka and the rest of Bangladesh?", "Yes. BAJUS rates take effect nationwide, so shops in Dhaka, Chattogram and other cities start from the same rate. Making charges and buy back deductions differ by shop."),
            ("Do Dhaka jewellers add VAT to the gold price?", "No. Since 18 June 2026 BAJUS rates include VAT, which is a fixed Tk 2,500 per vori on gold, and jewellers may not collect VAT separately. Making charges are extra."),
            ("How much is 1 vori of gold in grams?", "One vori (bhori) is 11.664 g, divided into 16 ana. One ana is about 0.729 g."),
            ("Where is the main gold market in Dhaka?", "Baitul Mukarram in central Dhaka has about 120 jewellery establishments, and Tantibazar in Old Dhaka is the historic centre of gold making.")],
      tools=[("/gold-price/bdt/", "Gold price in Bangladesh"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/my-gold/", "My Gold Vault")],
      keyfigs=[("22K, " + _dk_short, f"Tk {_dk_22:,} per vori"), ("1 vori", "11.664 g"), ("VAT on gold", "Included in rate")],
      sources=[('UNB, 18 June 2026: Gold ornament prices fall as BAJUS adopts new VAT-inclusive pricing system (fixed VAT of Tk 2,500 per bhori, no separate VAT)', 'https://unb.com.bd/category/Business/gold-ornament-prices-fall-as-bajus-adopts-new-vat-inclusive-pricing-system/188524'),
               ('The Daily Star, 30 June 2026: Govt fixes flat VAT on gold, diamonds, silver (Tk 2,500 per bhori, Finance Bill passed)', 'https://www.thedailystar.net/business/news/govt-fixes-flat-vat-gold-diamonds-silver-4212521'),
               ('Daily Sun, 11 December 2026: Gold prices drop by Tk5,252 per bhori in Bangladesh (156 adjustments in 2026: 74 rises, 81 cuts, one VAT adjustment; 93 in 2025)', 'https://www.daily-sun.com/business/914287'),
               ('Dhaka Tribune, 29 January 2026: Gold price crosses Tk286,000 per bhori in Bangladesh, hits fresh record (22K Tk 286,001)', 'https://www.dhakatribune.com/bangladesh/402078/gold-price-crosses-tk286-000-per-bhori-in')],
      date="2026-12-07", updated="2026-12-25",
      corrections=[("2026-12-11", "The page gave the 4 December 2026 morning rate (22K Tk 204,703 per vori) as the latest BAJUS rate. BAJUS cut it to Tk 202,604 at 14:30 the same day and raised it to Tk 209,427 on 5 December. The rate tables, bills and answers now use the newest change in our verified BAJUS record.")])
