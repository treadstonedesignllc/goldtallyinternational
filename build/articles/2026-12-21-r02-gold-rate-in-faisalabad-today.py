def _fs_latest(kind="p"):
    """Latest All Pakistan Sarafa Gems and Jewellers Association rate from src/static/data/local-rates.json via national_rate("pkr"),
    kept current by A04. 22K falls back to 91.67% of 24K and is labelled when only 24K is held."""
    from content_prices import national_rate
    e, when = national_rate("pkr")
    gr = (e or {}).get("gold", {})
    if not e or "24" not in gr:
        if kind == "faq":
            return ("There are two figures. The national rate of the All Pakistan Sarafa Gems and Jewellers Association was Rs 387,536 per tola for 24K on "
                    "21 December 2026; the Karachi bazaar board that Faisalabad rate sites follow closed that day at Rs 400,500. Ask the shop which one it is using.")
        if kind == "key":
            return ("24K, 21 Dec 2026 (APGJSA)", "Rs 387,536 per tola")
        return ""
    c22 = "" if "22" in gr else " (calculated at 91.67%)"
    g22 = gr.get("22", round(gr["24"] * 0.9167))
    t24, t22 = gr["24"] * TOLA, g22 * TOLA
    if kind == "faq":
        return (f"The latest national association rate in our record, of {when}, was Rs {gr['24']:,} per gram for 24K, about Rs {t24:,.0f} per tola, and Rs {g22:,} "
                f"per gram for 22K{c22}, about Rs {t22:,.0f} per tola, before making charges and tax. Most Faisalabad rate sites show the Karachi bazaar board instead, "
                "which closed at Rs 400,500 per tola for 24K on 21 December 2026, so ask the shop which rate it is using.")
    if kind == "key":
        return (f"24K, {when} (APGJSA)", f"Rs {t24:,.0f} per tola")
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest national rate: on {when} the All Pakistan Sarafa Gems and Jewellers Association rate was Rs {gr["24"]:,} per gram for 24K, '
            f'about Rs {t24:,.0f} per tola, and Rs {g22:,} per gram for 22K{c22}, about Rs {t22:,.0f} per tola</strong>{cite}, before making charges and tax. '
            'Per tola figures are the per gram rate multiplied by 11.6638. Faisalabad shops and rate sites more often quote the higher Karachi bazaar board, explained below.</p>')


# 21 December 2026, 24K per tola. National rate: APGJSA as carried by UrduPoint, Hisaably and Grand Lines (Rs 387,536 per tola, Rs 332,249 per 10 g;
# 22K Rs 304,562 per 10 g). Board: Karachi sarafa board last rate 5:59 pm, Rs 400,500 (UrduPoint), the figure Hamariweb and PakBiz show for Faisalabad.
_fs_apg, _fs_apg10, _fs_apg22_10 = 387536, 332249, 304562
_fs_board = 400500
_fs_gap = _fs_board - _fs_apg
_fs_gap_pct = (_fs_board / _fs_apg - 1) * 100

# What rate websites showed as "the Faisalabad rate" for 24K per tola, opened 21 Dec 2026 18:00Z.
_fs_sites = [("UrduPoint (official association rate)", "21 Dec 2026", 387536, "APGJSA national rate"),
             ("Hisaably", "21 Dec 2026", 387536, "APGJSA national rate (via UrduPoint)"),
             ("Grand Lines", "21 Dec 2026", 387536, "Sarafa Association rate"),
             ("UrduPoint (market closing rate)", "21 Dec 2026, 5:59 pm", 400500, "Karachi sarafa board"),
             ("Hamariweb", "21 Dec 2026, 17:40", 400500, "labelled APGJSA; matches the Karachi board"),
             ("PakBiz", "21 Dec 2026, 10:48 pm", 400500, "labelled APGJSA; matches the Karachi board"),
             ("todaygoldrate.pk", "21 Dec 2026, 10:30 pm", 400900, "says Faisalabad sarafa rate"),
             ("MarketsHost", "21 Dec 2026, 9:30 pm", 453274, "its own estimate from the world price, duty and premium")]
_fs_site_rows = [[n, d, f"Rs {v:,}", b] for n, d, v, b in _fs_sites]
_fs_real = [v for n, _, v, _ in _fs_sites if not n.startswith("MarketsHost")]
_fs_est_gap = (453274 / _fs_board - 1) * 100

# Same moment, same site, five cities: todaygoldrate.pk comparison, 21 Dec 2026 10:30 am PKT.
_fs_cities = [("Lahore", 402700), ("Islamabad", 402900), ("Karachi", 403000), ("Faisalabad", 403100), ("Peshawar", 414700)]
_fs_city_rows = [[c, f"Rs {v:,}", "reference" if c == "Karachi" else (f"Rs {v - 403000:,} more" if v > 403000 else f"Rs {403000 - v:,} less")] for c, v in _fs_cities]

# Ten days of the figure Hamariweb shows for Faisalabad (24K per tola), opened 21 Dec 2026.
_fs_hist = [("21 Dec", 400500), ("20 Dec", 402700), ("19 Dec", 402700), ("18 Dec", 401700), ("17 Dec", 403200),
            ("16 Dec", 401500), ("15 Dec", 403000), ("14 Dec", 405500), ("13 Dec", 404000), ("12 Dec", 406200)]
_fs_hist_rows = [[d, f"Rs {v:,}"] for d, v in _fs_hist]
_fs_hist_lo, _fs_hist_hi = min(v for _, v in _fs_hist), max(v for _, v in _fs_hist)

# Pathoor gold on Sarafa.pk's Faisalabad page, 21 Dec 2026: pathoor Rs 369,000 against its own 24K piece gold Rs 374,600 per tola.
_fs_pt, _fs_piece = 369000, 374600
_fs_pt_pct = _fs_pt / _fs_piece * 100

# Karats: national 24K and 22K published; board 24K published; other cells calculated by purity.
_fs_r22 = _fs_apg22_10 / _fs_apg10
assert abs(_fs_r22 - 0.9167) < 0.0005
_fs_k = [("24K", 1.0, "published (both)"), ("22K", _fs_r22, "national published, board calculated"), ("21K", 0.875, "calculated"), ("18K", 0.75, "calculated")]
_fs_k_rows = [[k, f"Rs {_fs_apg * p:,.0f}", f"Rs {_fs_board * p:,.0f}", f"Rs {_fs_board * p / TOLA:,.0f}", s] for k, p, s in _fs_k]

# Example: a 2 tola 22K piece at each rate, making 10% (machine made, inside the 8 to 12% range) and 20% (handmade, inside 15 to 22%),
# per the ranges todaygoldrate.pk gives for Faisalabad. Before sales tax.
_fs_bill = []
for _lbl, _r24 in (("National rate (APGJSA)", _fs_apg), ("Karachi board", _fs_board)):
    _gv = _r24 * _fs_r22 * 2
    for _m in (10, 20):
        _mk = _gv * _m / 100
        _fs_bill.append([_lbl, f"{_m}%", f"Rs {_gv:,.0f}", f"Rs {_mk:,.0f}", f"Rs {_gv + _mk:,.0f}"])
_fs_bill_gap = (_fs_board - _fs_apg) * _fs_r22 * 2

guide("gold-rate-in-faisalabad-today", "Gold Rate in Faisalabad Today: 24K, 22K per Tola, Rail Bazaar", "Gold rate in Faisalabad",
      "Gold rate in Faisalabad today per tola: the association rate against the board shops quote, Rail Bazaar, pathoor gold and making charges.",
      "tola", 8, live("PKR", "Faisalabad") + featured("gold-rate-in-faisalabad-today") + EX + f'''
{_fs_latest()}
<p><strong>Faisalabad has two gold rates in daily use. On 21 December 2026 the national association rate was Rs 387,536 per tola for 24K, while the Karachi bazaar board, the figure most Faisalabad rate sites show, closed at Rs 400,500: Rs {_fs_gap:,} ({_fs_gap_pct:.1f}%) higher.</strong> Unlike Peshawar, Faisalabad has no premium of its own: on the same site at the same moment it was within Rs 400 of Karachi, Lahore and Islamabad. Before a shop weighs your gold, ask which of the two rates it is applying and for which day. The live card above is converted from the world price and is neither.</p>

<h2>Which number is "the Faisalabad rate"?</h2>
<p>These are the 24K per tola figures that eight websites showed as the Faisalabad rate for 21 December 2026, opened on 21 December 2026 (evening).</p>
{tbl(["Website", "Rate dated", "24K per tola", "What the figure is"], _fs_site_rows, "24K gold per tola shown as the Faisalabad rate by eight websites, 21 December 2026")}
<p>Leaving out the last row, the real figures fall into two groups about Rs {round((max(_fs_real) - min(_fs_real)) / 1000):,},000 apart: the national rate of the All Pakistan Sarafa Gems and Jewellers Association, issued once a day, and the Karachi bazaar board, which moves through the day. UrduPoint states plainly that both are national rates and the same in Faisalabad as across Pakistan. Two sites label the board figure as the association rate, so the label on a rate site is not proof of which one you are seeing. The last row is not a market rate at all: MarketsHost builds its own figure from the world price, an 18% import duty, a 4% retail premium, less a 2% "Faisalabad local market adjustment", which put it about {_fs_est_gap:.0f}% above the board. Ignore any Faisalabad rate that does not say which association or board it comes from.</p>

<h2>Faisalabad against other cities</h2>
<p>todaygoldrate.pk compared city rates at 10:30 am Pakistan time on 21 December 2026. Faisalabad sat with the Punjab and Karachi rates; only Peshawar stood apart.</p>
{tbl(["City", "24K per tola", "Against Karachi"], _fs_city_rows, "24K gold per tola by city on todaygoldrate.pk, 10:30 am PKT, 21 December 2026")}
<p>The same site says Faisalabad closely follows Lahore's rate and that city rates usually differ by Rs 500 to Rs 2,000 a tola, for transport, local demand and timing. PakBiz adds that Faisalabad shop owners adjust the day's rate slightly for transport and supply costs, and that wedding season and Eid push demand up in the sarafa bazaar. The Peshawar board, by contrast, runs about Rs 12,000 a tola above the rest; see the <a href="/guides/gold-rate-in-peshawar-today/">gold rate in Peshawar</a>.</p>

<h2>Ten days of the Faisalabad board figure</h2>
<p>Hamariweb keeps a daily record of the board figure it shows for Faisalabad. Over the ten days to 21 December 2026 it moved between Rs {_fs_hist_lo:,} and Rs {_fs_hist_hi:,} a tola for 24K. The association rate on 21 December was Rs {_fs_gap:,} below that day's board.</p>
{tbl(["Day (2026)", "24K per tola (board, Hamariweb)"], _fs_hist_rows, "24K gold per tola shown for Faisalabad by Hamariweb, 12 to 21 December 2026")}
<p>The board can change more than once a day, so a rate written down in the morning may not be the rate at the counter in the evening. Past rates do not indicate future prices.</p>

<h2>Pathoor gold: the cheaper raw rate</h2>
<p>Faisalabad's sarafa market also quotes pathoor (پٹھور) gold, a rate most national pages do not carry. Sarafa.pk describes pathoor as locally refined raw gold traded on a thin margin and in small volumes, usually Rs 5,000 to Rs 6,000 a tola cheaper than 24K piece gold. On its Faisalabad page for 21 December 2026 pathoor was Rs {_fs_pt:,} a tola (Rs 31,600 a gram) against its own 24K piece gold figure of Rs {_fs_piece:,}, a gap of Rs {_fs_piece - _fs_pt:,}, or {_fs_pt_pct:.1f}% of the piece gold rate. Sarafa.pk's figures run lower than the other sites above, so compare pathoor only with piece gold on the same page. The page gives no karat for pathoor; if you buy or sell it, have it tested and write the test reading on the receipt.</p>

<h2>Rates by karat, per tola and gram</h2>
<p>The national association published 24K and 22K per 10 g for 21 December 2026 (Rs {_fs_apg10:,} and Rs {_fs_apg22_10:,}). The board figure is 24K only. Every other cell is calculated by purity, so treat it as a guide, not a quote.</p>
{tbl(["Karat", "National rate per tola", "Karachi board per tola", "Board per gram", "Figure"], _fs_k_rows, "Gold rates by karat for Faisalabad, 21 December 2026: national association rate and Karachi bazaar board")}
<p>Faisalabad jewellers weigh in tola, masha and ratti: UrduPoint gives one tola as 11.664 g, 12 masha or 96 ratti. Our <a href="/guides/tola-to-grams/">tola to grams</a> guide converts all three, and the <a href="/tools/karat-purity-converter/">karat and purity converter</a> works out any other karat.</p>

<h2>Gold markets in Faisalabad</h2>
<ul>
<li><strong>Rail Bazaar, off the Clock Tower.</strong> The old trading centre of Faisalabad, once Lyallpur, is the Clock Tower (Ghanta Ghar), completed in 1905, with eight bazaars running out from it: Katchery, Chiniot, Aminpur, Bhawana, Jhang, Montgomery, Karkhana and Rail Bazaar. Each bazaar has its own trade, and Rail Bazaar is the gold and cloth market. The Friday Times described it in 2018 as the bazaar that sells jewellery, curtains and clothing.</li>
<li><strong>Susan Road and D Ground.</strong> Hisaably lists them with the Ghanta Ghar bazaars as where the city's jewellery trade is, and todaygoldrate.pk describes D Ground and Batala Colony as the area of branded jewellery showrooms. Expect showroom making charges here to differ from Rail Bazaar workshops; ask both for a written quote.</li>
</ul>
<p>PakBiz lists Faisalabad shops including Murad Jewellers and Ikram Jewellers and says their rates are usually close to the citywide rate.</p>

<h2>Who represents Faisalabad jewellers</h2>
<p>The Pakistan Gems and Jewellery Development Company lists the Gems and Jewellery Association Faisalabad in its directory of local associations, with Muhammad Ali Rana as president and an office at Farhat Ali Jewellers, Main Satiana Road. The national rate itself comes from the All Pakistan Sarafa Gems and Jewellers Association, which on Tuesday 16 June 2026 issued no daily rate at all because a nationwide strike against Federal Board of Revenue raids had suspended trading (Dawn, 17 June 2026). On such days, any "today's rate" a site shows is an older figure or a board.</p>
<p>Faisalabad jewellers are also on the tax authority's list. In September 2025 the FBR served notices on jewellers in Rawalpindi, Islamabad, Faisalabad and Multan asking them to explain their tax affairs; Daily Times reported that of about 60,000 jewellers the FBR had data on, only 21,000 were registered with it and 10,524 had filed returns, and that a first list of 900 Punjab jewellers was prepared for action. A registered shop issues a proper sales tax invoice; ask for one.</p>

<h2>Making charges and a sample bill</h2>
<p>Making charges (banwai, ujrat or mazdoori) are added to the gold rate, and no Faisalabad body publishes them. UrduPoint notes that Faisalabad jewellers add their making charges to the national rates, and Hisaably says the difference between shops is in making charges and in deductions when you sell, so ask for the gold price and the making charge separately and compare two or three jewellers. todaygoldrate.pk gives ranges of 8% to 12% for machine made jewellery, 15% to 22% for handmade pieces, 18% to 25% for bridal sets and 1% to 3% for gold bars. The table prices the same 2 tola (23.33 g) 22K piece at the national rate and at the Karachi board of 21 December 2026, with making at 10% and 20%. The figures are examples, before sales tax.</p>
{tbl(["Rate used", "Making", "22K gold value", "Making charge", "Total before tax (example)"], _fs_bill, "Example bills for a 2 tola 22K piece in Faisalabad, national rate against the Karachi board, 21 December 2026")}
<p>The choice of rate alone moves the gold value of this piece by about Rs {_fs_bill_gap:,.0f}. Sales tax on jewellery is set out in our guide to <a href="/guides/how-to-buy-gold-in-pakistan/">how to buy gold in Pakistan</a>. Compare quotes with the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>; <a href="/guides/gold-making-charges-explained/">making charges explained</a> shows how they are built.</p>

<h2>Selling gold in Faisalabad</h2>
<ul>
<li><strong>Ask which rate you are paid on.</strong> If you bought at the board, check whether the shop buys back at the board or at the lower national rate; on 21 December 2026 that difference was Rs {_fs_gap:,} a tola for 24K.</li>
<li><strong>Making charges are not paid back.</strong> You are paid for the gold content, less any deduction the shop states. Get the deduction in writing before the piece is melted or tested.</li>
<li><strong>Bring the receipt.</strong> It shows the karat, the weight and the rate you paid, and helps the shop accept the piece without a dispute.</li>
</ul>
<p>Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> shows how to check an offer against melt value.</p>

<h2>Purity and testing</h2>
<p>We found no public hallmarking or assay office for gold in Faisalabad,. Ask for an electronic or XRF test reading before you pay, have the karat written on the receipt, and for a large purchase get a second test at another shop. Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains what each test shows. If you are bringing jewellery home from the Gulf, the allowance and duty are in our guide to <a href="/guides/bringing-gold-to-pakistan/">how much gold you can bring to Pakistan</a>. Other city pages: <a href="/guides/gold-rate-in-lahore-today/">Lahore</a>, <a href="/guides/gold-rate-in-karachi-today/">Karachi</a> and <a href="/guides/gold-rate-in-islamabad-today/">Islamabad</a>.</p>''',
      faqs=[("What is the gold rate in Faisalabad today?", _fs_latest("faq")),
            ("Is gold cheaper in Faisalabad than in Lahore or Karachi?", "Not by much. On todaygoldrate.pk at 10:30 am on 21 December 2026, 24K was Rs 403,100 a tola in Faisalabad, Rs 403,000 in Karachi and Rs 402,700 in Lahore. Peshawar was the exception at Rs 414,700."),
            ("Where is the gold market in Faisalabad?", "The traditional one is Rail Bazaar, one of the eight bazaars around the Clock Tower (Ghanta Ghar). Branded showrooms are on Susan Road and around D Ground."),
            ("What is pathoor gold?", "A rate quoted in the Faisalabad sarafa market for locally refined raw gold. Sarafa.pk puts it Rs 5,000 to Rs 6,000 a tola below 24K piece gold: Rs 369,000 against Rs 374,600 on 21 December 2026. No karat is published, so have it tested."),
            ("What are making charges in Faisalabad?", "No Faisalabad body publishes them. Rate sites give 8% to 12% for machine made jewellery, 15% to 22% for handmade pieces and 18% to 25% for bridal sets. Ask for the gold price and the making charge separately, in writing.")],
      tools=[("/gold-price/pkr/", "Gold price in Pakistan"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[_fs_latest("key"), ("Karachi board, 21 Dec 2026", "Rs 400,500 per tola"), ("Pathoor gold, 21 Dec 2026", "Rs 369,000 per tola")],
      date="2026-12-21",
      sources=[("UrduPoint: Gold rate in Faisalabad (association rate and Karachi board, 21 December 2026)", "https://www.urdupoint.com/business/faisalabad-gold-rates.html"),
               ("UrduPoint (Urdu): Gold prices in Faisalabad (21 December 2026)", "https://www.urdupoint.com/business/faisalabad-gold-rates-urdu.html"),
               ("Hamariweb: Gold rate today Faisalabad (21 December 2026, ten day record)", "https://hamariweb.com/finance/gold_rate/faisalabad"),
               ("PakBiz: Gold rate in Faisalabad today (21 December 2026)", "https://pakbiz.com/gold-rate/faisalabad/"),
               ("Hisaably (Urdu): Gold rate in Faisalabad (21 December 2026; markets)", "https://hisaably.pk/ur/gold-rate/faisalabad/"),
               ("Grand Lines: Gold rate in Faisalabad today (21 December 2026)", "https://thegrandlines.com/gold-rate-faisalabad-today/"),
               ("todaygoldrate.pk: Gold rate in Faisalabad today (21 December 2026; markets and making charges)", "https://todaygoldrate.pk/gold-rate-faisalabad/"),
               ("todaygoldrate.pk: Gold rate comparison across Pakistani cities (21 December 2026, 10:30 am)", "https://todaygoldrate.pk/gold-rate-comparison/"),
               ("Sarafa.pk (Urdu): Pathoor gold rate in Faisalabad today (21 December 2026)", "https://sarafa.pk/ur/pathoor-gold-rate/faisalabad"),
               ("MarketsHost: Gold price in Faisalabad (21 December 2026; estimate method)", "https://www.marketshost.com/gold-price/pk/faisalabad/"),
               ("Pakistan Gems and Jewellery Development Company: Local associations", "https://www.pgjdc.org/gnjdata.php?cId=67"),
               ("Wikipedia: Clock Tower, Faisalabad (eight bazaars, completed 1905)", "https://en.wikipedia.org/wiki/Clock_Tower,_Faisalabad"),
               ("Wikipedia: List of places in Faisalabad (Rail Bazaar, gold and cloth market)", "https://en.wikipedia.org/wiki/List_of_places_in_Faisalabad"),
               ("The Friday Times: Broken beginning (Ghanta Ghar and its bazaars, 29 June 2018)", "https://www.thefridaytimes.com/29-Jun-2018/broken-beginning"),
               ("Dawn: Jewellers protest FBR raids (no daily rate issued, 17 June 2026)", "https://www.dawn.com/news/2008467"),
               ("Daily Times: FBR issues tax notices to jewellers across major cities (23 September 2025)", "https://dailytimes.com.pk/1372868/fbr-issues-tax-notices-to-jewellers-across-major-cities/")])
