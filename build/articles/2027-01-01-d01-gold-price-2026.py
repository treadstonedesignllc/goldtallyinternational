# "Gold in 2026: the year in data" (A27, task 202612091837-A27; drafted 18 Dec 2026, moved into build/articles 31 Dec 2026,
# dated 1 Jan 2027 for the 1 Jan noon deploy, CEO decision 26 and A35's 20 Dec outreach plan).
# BAJUS rows are complete for 2026: no change on 31 Dec (Desh Rupantor, 31 Dec 10:35 Dhaka), "checked" is 2026-12-31.
# When the WGC publishes Q4 2026 (late January), add Q4 and the full-year average; until then keep "first three quarters".
# Rise and cut split added 26 Dec (A27): test build reads 76 rises, 83 cuts, 1 VAT to 24 Dec.
# Tested 18 Dec: copied into build/articles, build, check.py and calc tests passed, then removed.
import json as _g26_json, os as _g26_os, datetime as _g26_dt

_g26_bj = _g26_json.load(open(_g26_os.path.join(_os.path.dirname(__file__), "..", "src", "static", "data", "bajus-history.json"), encoding="utf-8"))
_g26_rows = [r for r in _g26_bj["rows"] if r["effective"].startswith("2026-")]
_g26_V = 11.664
_g26_OZ = 31.1035
_g26_AED, _g26_SAR = 3.6725, 3.75

# World Gold Council quarterly averages of the LBMA Gold Price PM, US$ per troy ounce (GDT Q2 and Q3 2026).
# Not our data: credited to the WGC and kept out of the CC BY licence line.
_g26_wgc = [("Q3 2025", 3456.5), ("Q4 2025", 4135.2), ("Q1 2026", 4872.9), ("Q2 2026", 4506.3), ("Q3 2026", 4262.2)]


def _g26_day(iso, year=False):
    d = _g26_dt.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B')}" + (f" {d.year}" if year else "")


def _g26_pc(a, b):
    return f"{(b - a) / a * 100:+.1f}%"


# world price table: US$ per oz, per gram, AED and SAR per gram at the pegs, change on the quarter
_g26_wrows = []
for _i, (_q, _v) in enumerate(_g26_wgc):
    _gr = _v / _g26_OZ
    _g26_wrows.append([_q, f"US$ {_v:,.1f}", f"US$ {_gr:,.2f}", f"AED {_gr * _g26_AED:,.2f}", f"SAR {_gr * _g26_SAR:,.2f}",
                       "" if not _i else _g26_pc(_g26_wgc[_i - 1][1], _v)])
_g26_q1 = dict(_g26_wgc)["Q1 2026"]
_g26_q3 = dict(_g26_wgc)["Q3 2026"]
_g26_q325 = dict(_g26_wgc)["Q3 2025"]

# BAJUS 22K record in 2026 (from 20 June, when VAT became part of the announced rate)
# The first row (20 June) is itself a change: down Tk 2,216 from Tk 228,556 (19 June), per its note and Dhaka Tribune.
_g26_PRE_K22 = 228556
_g26_ch = [_g26_rows[0]["k22"] - _g26_PRE_K22] + [b["k22"] - a["k22"] for a, b in zip(_g26_rows, _g26_rows[1:])]
_g26_n = len(_g26_rows)  # changes from 20 June, including the 20 June change (A35 decision, 21 Dec)
_g26_up = sum(1 for c in _g26_ch if c > 0)
_g26_dn = sum(1 for c in _g26_ch if c < 0)
# Full-year count (task 202612200643, A35 decision 21 Dec): BAJUS's own running total gives 77 changes from 1 January
# to 19 June (Dhaka Tribune, 22 June: 79 including our 20 and 22 June rows); checked against BAJUS totals quoted on
# 24 Jun (80), 6 Aug (98), 26 Sep (117), 13 Nov (137) and 11 Dec 10:00 (156, Daily Sun). Evidence: ops/drafts/A27/bajus-2026-full-year-count.md.
_g26_PRE = 77
_g26_total = _g26_PRE + _g26_n
# Rise and cut split for the whole year (A35 messages 26 and 28 Dec): four reports split BAJUS's running total into rises,
# cuts and one VAT adjustment; taking our rows from 20 June off each must leave the same pre-20 June split
# (38 rises, 38 cuts). If they stop agreeing, the split is hidden and the build prints a WARNING.
# Bonik Barta 5 Oct (59 rises, 62 cuts, total 121) is left out: it leaves 38 and 39, so it counts the VAT adjustment as a cut.
_g26_splits = [
    ("2026-07-21", 44, 47, "The Business Standard (UNB)", "https://www.tbsnews.net/bangladesh/bajus-raises-gold-price-tk1633-bhori-1493736"),
    ("2026-08-22", 54, 51, "UNB", "https://unb.com.bd/category/Bangladesh/bajus-hikes-gold-price-by-tk-5482-per-bhori/193610"),
    ("2026-11-26", 68, 77, "Bonik Barta", "https://en.bonikbarta.com/business/kj8dsoYeBDcuHdxM"),
    # A35, 28 Dec: Times of Bangladesh 27 Dec: "adjusted 161 times this year, including 76 increases, 84 reductions and one VAT adjustment".
    ("2026-12-27", 76, 84, "Times of Bangladesh", "https://tob.news/bajus-announces-fresh-gold-price-cut-2/"),
    # A27, 30 Dec: Jugantor 30 Dec 10:00: 163 changes this year, 76 rises, 86 cuts, 1 VAT (Asian TV prints the same).
    ("2026-12-30", 76, 86, "Jugantor", "https://www.jugantor.com/economics/1206310"),
]
def _g26_ud(_d):
    _s = [c for r, c in zip(_g26_rows, _g26_ch) if r["effective"][:10] <= _d]
    return sum(1 for c in _s if c > 0), sum(1 for c in _s if c < 0)
_g26_pres = {(_ru - _g26_ud(_d)[0], _rd - _g26_ud(_d)[1]) for _d, _ru, _rd, _p, _u in _g26_splits}
_g26_split_ok = len(_g26_pres) == 1 and sum(next(iter(_g26_pres))) + 1 == _g26_PRE
if not _g26_split_ok:
    import sys as _g26_sys
    print(f"WARNING gold-price-2026: rise and cut checkpoints imply pre-20 June splits {_g26_pres}; split hidden", file=_g26_sys.stderr)
_g26_pu, _g26_pd = next(iter(_g26_pres)) if _g26_split_ok else (0, 0)
_g26_yu, _g26_yd = _g26_pu + _g26_up, _g26_pd + _g26_dn
_g26_split_ok = _g26_split_ok and _g26_yu + _g26_yd + 1 == _g26_total
_g26_first, _g26_last = _g26_rows[0], _g26_rows[-1]
_g26_hi = max(_g26_rows, key=lambda r: r["k22"])
_g26_lo = min(_g26_rows, key=lambda r: r["k22"])
_g26_bu = max(range(1, len(_g26_rows)), key=lambda i: _g26_ch[i])
_g26_bd = min(range(1, len(_g26_rows)), key=lambda i: _g26_ch[i])
_g26_months = {}
for _r in _g26_rows:
    _m = _g26_dt.date.fromisoformat(_r["effective"]).strftime("%B")
    _m = "20 to 30 June" if _m == "June" else _m
    _g26_months[_m] = _g26_months.get(_m, 0) + 1
# Jan, Feb, Mar from bdnews24 (22 Oct 2026, "BAJUS data show"); 1 Apr to 19 Jun derived as 77 minus 45; no estimates.
_g26_mrows = [["January", "20", "BAJUS data reported by bdnews24"], ["February", "15", "BAJUS data reported by bdnews24"],
              ["March", "10", "BAJUS data reported by bdnews24"],
              ["1 April to 19 June", str(_g26_PRE - 45), "Derived: BAJUS count of 77 to 19 June, minus 45"]]
_g26_mrows += [[m, str(n), "Our record"] for m, n in _g26_months.items()]
_g26_upd = _g26_bj["checked"]
_g26_pub = "2027-01-01"  # set to the publish day
# Once the record is checked to 31 December, every count covers the whole year (A27, 31 Dec).
_g26_full = _g26_upd >= "2026-12-31"
_g26_to = "" if _g26_full else " to " + _g26_day(_g26_upd)
_g26_nochg = ("https://www.deshrupantor.com/746759/%E0%A6%9F%E0%A6%BE%E0%A6%A8%E0%A6%BE-%E0%A7%A9-%E0%A6%A6%E0%A6%AB%E0%A6%BE-%E0%A6%95%E0%A6%AE%E0%A7%87-%E0%A6%AC%E0%A6%9B%E0%A6%B0%E0%A7%87%E0%A6%B0-%E0%A6%B6%E0%A7%87%E0%A6%B7-%E0%A6%A6%E0%A6%BF%E0%A6%A8%E0%A7%87-%E0%A6%B8%E0%A7%8B%E0%A6%A8%E0%A6%BE%E0%A6%B0-%E0%A6%AD%E0%A6%B0%E0%A6%BF-%E0%A6%95%E0%A6%A4")

# local units: 2026 high and low for every grade, per bhori, per gram and per 10 g (per bhori / 11.664)
_g26_lrows = []
for _k, _lab in [("k22", "22K"), ("k21", "21K"), ("k18", "18K"), ("trad", "Traditional")]:
    _vals = [r[_k] for r in _g26_rows if r[_k]]
    _h, _l = max(_vals), min(_vals)
    _g26_lrows.append([_lab, f"Tk {_h:,}", f"Tk {_l:,}", f"Tk {round(_h / _g26_V):,}", f"Tk {round(_l / _g26_V):,}",
                       f"Tk {round(_h / _g26_V) * 10:,}", f"Tk {round(_l / _g26_V) * 10:,}"])


def _g26_src(r):
    return r["sources"][0]["publisher"]


guide("gold-price-2026", "Gold price in 2026: the year in data, USD and BAJUS", "Gold in 2026: the year in data",
      "Gold in 2026 in sourced figures: World Gold Council quarterly averages in US dollars, dirhams and riyals per gram, and every BAJUS 22K change in Bangladesh.",
      "karat", 8, f'''
<p><strong>The LBMA gold price averaged US$ {_g26_q1:,.1f} an ounce in the first quarter of 2026, the highest quarterly average on record, according to the World Gold Council. It averaged US$ {_g26_q3:,.1f} in the third quarter, {_g26_pc(_g26_q325, _g26_q3)} on a year earlier.</strong> In Bangladesh, BAJUS changed its gold rates {_g26_total} times in 2026{_g26_to}, including one VAT adjustment: {_g26_PRE} times from 1 January to 19 June by BAJUS's own count (Dhaka Tribune, 22 June), and {_g26_n} times since in our record. Since 20 June, 22K has ranged from a high of Tk {_g26_hi["k22"]:,} per bhori on {_g26_day(_g26_hi["effective"])} to a low of Tk {_g26_lo["k22"]:,} on {_g26_day(_g26_lo["effective"])}.</p>
<p>This page records what happened to the gold price in 2026, with a source for every figure. It does not say where the price will go next. For today's price, see the <a href="/gold-price/">gold price today</a>; for earlier years, see our <a href="/guides/gold-price-history-explained/">gold price history</a>.</p>

<h2>World gold price in 2026, by quarter</h2>
<p>The World Gold Council publishes the average of the LBMA Gold Price PM for each quarter in its Gold Demand Trends reports. The table gives those averages for the first three quarters of 2026 and the two quarters before, converted to grams by us (1 troy ounce is {_g26_OZ} g). Dirham and riyal figures use the fixed rates of {_g26_AED} dirhams and {_g26_SAR} riyals per US dollar set by the Central Bank of the UAE and the Saudi Central Bank, so they are exact quarterly averages in those currencies.</p>
{tbl(["Quarter", "Average, US$ per oz (WGC)", "US$ per gram", "AED per gram", "SAR per gram", "Change on previous quarter"], _g26_wrows, "LBMA Gold Price PM quarterly averages, World Gold Council; per gram and pegged columns are our calculation")}
<p class="sm">All figures are for 24K pure gold before VAT, making charges and dealer premiums, so shop prices are higher. The fourth quarter and full-year 2026 averages appear in the World Gold Council's report for the fourth quarter, published late in January.</p>
<ul>
<li>The second quarter average, US$ {dict(_g26_wgc)["Q2 2026"]:,.1f}, was 8% lower than the first quarter record, the World Gold Council reported.</li>
<li>The World Gold Council called the third quarter average "the third strongest quarterly average price on record and 23% higher y/y".</li>
<li>Total gold demand in the third quarter, including over-the-counter trading, was 1,369 tonnes, 1% lower than a year earlier, and demand in the first three quarters was worth US$ 566 billion (World Gold Council).</li>
</ul>

<h2>Bangladesh: every BAJUS 22K change in 2026</h2>
<p>The Bangladesh Jewellers Association (BAJUS) sets one retail rate for the whole country. Our record starts on {_g26_day(_g26_first["effective"], True)}: from 18 June 2026 the announced rates include VAT, a fixed Tk 2,500 per bhori, while earlier announcements added VAT on top, so rates from before and after that date cannot be compared. All figures are per bhori (11.664 g), VAT included, making charges extra.</p>
{tbl(["Figure", "22K per bhori", "In force from", "Reported by"], [
    ["Rate at the start of the record", f"Tk {_g26_first['k22']:,}", _g26_day(_g26_first["effective"], True), _g26_src(_g26_first)],
    ["Highest rate", f"Tk {_g26_hi['k22']:,}", _g26_day(_g26_hi["effective"], True), _g26_src(_g26_hi)],
    ["Lowest rate", f"Tk {_g26_lo['k22']:,}", _g26_day(_g26_lo["effective"], True), _g26_src(_g26_lo)],
    ["Latest rate", f"Tk {_g26_last['k22']:,}", _g26_day(_g26_last["effective"], True), _g26_src(_g26_last)],
    ["Largest rise", f"up Tk {_g26_ch[_g26_bu]:,}", _g26_day(_g26_rows[_g26_bu]["effective"], True), _g26_src(_g26_rows[_g26_bu])],
    ["Largest cut", f"down Tk {-_g26_ch[_g26_bd]:,}", _g26_day(_g26_rows[_g26_bd]["effective"], True), _g26_src(_g26_rows[_g26_bd])],
], "BAJUS 22K gold rate in 2026, key figures")}
<ul>
<li>From {_g26_day(_g26_first["effective"])} to {_g26_day(_g26_upd)}, BAJUS changed the rate {_g26_n} times: {_g26_up} rises and {_g26_dn} cuts.</li>
<li>Across the whole of 2026{_g26_to}, BAJUS changed its rates {_g26_total} times, including one VAT adjustment. The {_g26_PRE} changes from 1 January to 19 June are BAJUS's own count, as reported by the Dhaka Tribune on 22 June 2026. BAJUS's running totals reported on 24 June, 6 August, 26 September, 13 November, 11 December, 27 December and 30 December match that count plus our record exactly.{f' BAJUS made no further change on 31 December, so the latest rate stayed in force to the end of the year (<a href="{_g26_nochg}" rel="noopener">Desh Rupantor</a>, 31 December, in Bangla).' if _g26_full and _g26_last['effective'] < '2026-12-31' else ''}</li>{f"<li>Across the whole year that makes {_g26_yu} rises, {_g26_yd} cuts and one VAT adjustment. " + {2: "Two", 3: "Three", 4: "Four", 5: "Five"}.get(len(_g26_splits), str(len(_g26_splits))) + " reports split BAJUS's running total into rises and cuts (" + "; ".join(f'<a href="{u}" rel="noopener">{p}</a>, {_g26_day(d)}: {ru} rises, {rd} cuts' for d, ru, rd, p, u in _g26_splits) + f"); taking our record from 20 June off each leaves the same {_g26_pu} rises and {_g26_pd} cuts for 1 January to 19 June every time.</li>" if _g26_split_ok else ""}
<li>From the high to the low, 22K fell by Tk {_g26_hi["k22"] - _g26_lo["k22"]:,} per bhori ({_g26_pc(_g26_hi["k22"], _g26_lo["k22"])}).</li>
<li>The latest rate is Tk {abs(_g26_last["k22"] - _g26_first["k22"]):,} ({_g26_pc(_g26_first["k22"], _g26_last["k22"])}) {"below" if _g26_last["k22"] < _g26_first["k22"] else "above"} the rate at the start of the record.</li>
</ul>
<p>Every change, with all four grades and a link to the news report for each, is in our <a href="/guides/bajus-gold-price-history/">BAJUS gold price history</a>.</p>
<p>We give rates only from 20 June, because earlier announcements added VAT on top, but a count of changes does not depend on how VAT was shown. The months below add up to the full-year count.</p>
{tbl(["Period", "BAJUS changes", "Basis"], _g26_mrows, "Number of BAJUS gold rate changes in 2026" + _g26_to)}

<h2>2026 high and low in local units</h2>
<p>Per gram is the per bhori rate divided by 11.664 and rounded to the nearest taka; per 10 g is that per gram figure times 10. One tola is 11.6638 g and one bhori 11.664 g, so the per bhori columns also serve as per tola figures. See <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> for the units.</p>
{tbl(["Grade", "High per bhori", "Low per bhori", "High per gram", "Low per gram", "High per 10 g", "Low per 10 g"], _g26_lrows, "BAJUS 2026 high and low by grade, VAT included")}

<h2>Download and reuse the data</h2>
<p>The BAJUS record behind this page is free to download as <a href="/data/bajus-history.json">JSON</a> or <a href="/data/bajus-history.csv">CSV</a> under the <a href="https://creativecommons.org/licenses/by/4.0/" rel="license noopener" target="_blank">Creative Commons Attribution 4.0 licence (CC BY 4.0)</a>. Suggested credit: Source: Gold Tally International, https://www.goldtallyinternational.com/guides/gold-price-2026/. The quarterly US dollar averages belong to the World Gold Council: credit the World Gold Council for them. The per gram, dirham and riyal columns are our calculation from those averages.</p>

<h2>How we compiled these figures</h2>
<p>The US dollar averages are copied from the World Gold Council's Gold Demand Trends reports for the second and third quarters of 2026, which we opened and checked against each other. We do not average the three quarters into a 2026 figure, because the World Gold Council publishes its own full-year average. The BAJUS figures come from national news reports of each announcement, one row per change, last checked on {_g26_day(_g26_upd, True)}. Spotted an error? Tell us through the <a href="/contact/">contact page</a> and we will correct it under our <a href="/editorial-policy/#corrections">corrections policy</a>.</p>''',
      faqs=[("What was the average gold price in 2026?", f"The World Gold Council's quarterly averages of the LBMA Gold Price PM were US$ {_g26_q1:,.1f} an ounce in the first quarter, US$ {dict(_g26_wgc)['Q2 2026']:,.1f} in the second and US$ {_g26_q3:,.1f} in the third. The full-year average comes with its fourth quarter report in late January."),
            ("What was the highest gold price in Bangladesh in 2026?", f"The highest BAJUS 22K rate since VAT became part of the announced rate on 18 June was Tk {_g26_hi['k22']:,} per bhori, in force from {_g26_day(_g26_hi['effective'], True)}."),
            ("How many times did BAJUS change the gold price in 2026?", f"BAJUS changed its gold rates {_g26_total} times in 2026{_g26_to}, including one VAT adjustment: {_g26_PRE} times from 1 January to 19 June by BAJUS's own count (Dhaka Tribune, 22 June), and {_g26_n} times since in our record, {_g26_up} rises and {_g26_dn} cuts." + (f" Across the whole year that makes {_g26_yu} rises, {_g26_yd} cuts and one VAT adjustment. BAJUS's own rise and cut tally, as reported on " + ", ".join(_g26_day(d) for d, *_x in _g26_splits[:-1]) + " and " + _g26_day(_g26_splits[-1][0]) + f", leaves the same {_g26_pu} rises and {_g26_pd} cuts before 20 June each time." if _g26_split_ok else "")),
            ("What was gold per gram in dirhams and riyals in 2026?", f"At the fixed rates, the first quarter average was AED {_g26_q1 / _g26_OZ * _g26_AED:,.2f} and SAR {_g26_q1 / _g26_OZ * _g26_SAR:,.2f} per gram of pure gold, before VAT and making charges.")],
      tools=[("/gold-price/", "Gold price today"), ("/gold-price/bdt/", "Gold price in Bangladesh"), ("/my-gold/", "My Gold Vault")],
      keyfigs=[("Q1 2026 average (WGC)", f"US$ {_g26_q1:,.1f}/oz"), ("Q3 2026 vs Q3 2025", _g26_pc(_g26_q325, _g26_q3)), ("BAJUS changes in 2026", str(_g26_total))],
      date=_g26_pub, updated=max(_g26_pub, _g26_upd),
      sources=[
          ("World Gold Council: Gold Demand Trends Q3 2026, executive summary", "https://www.gold.org/download/file/21338/Executive-summary.pdf"),
          ("World Gold Council: Gold Demand Trends Q2 2026, executive summary", "https://www.gold.org/download/file/20967/GDT-Q2-2026-Executive-Summary.pdf"),
          ("Central Bank of the UAE: exchange rates against the UAE dirham for VAT related obligations, April 2026", "https://centralbank.ae/media/umjbieyr/fx_apr26_en.pdf"),
          ("Saudi Central Bank: SAMA affirms commitment to exchange rate policy (4 May 2020)", "https://sama.gov.sa/en-US/MediaCenter/News/Pages/news-557.aspx"),
          ("The Business Standard: Gold price falls Tk 7,115 per bhori after four hikes (29 August 2026)", "https://www.tbsnews.net/bangladesh/gold-price-falls-tk-7115-bhori-after-four-hikes-1527536"),
          ("Dhaka Tribune: Gold prices rise again after consecutive declines (22 June 2026, BAJUS count of 79 changes)", "https://www.dhakatribune.com/business/413290/gold-prices-rise-again-after-consecutive-declines"),
          ("Dhaka Tribune: Gold prices see sharp drop, down Tk5,482 per bhori (24 June 2026, BAJUS count of 80)", "https://www.dhakatribune.com/bangladesh/413478/gold-prices-see-sharp-drop-down-tk5-482-per-bhori"),
          ("The Business Standard: Gold price jumps Tk 9,856 per bhori (6 August 2026, BAJUS count of 98)", "https://www.tbsnews.net/bangladesh/gold-price-jumps-tk9856-bhori-1507891"),
          ("The Business Standard: Gold prices cut again after two consecutive hikes (26 September 2026, BAJUS count of 117)", "https://www.tbsnews.net/economy/gold-prices-cut-again-after-two-consecutive-hikes-1554531"),
          ("Dhaka Tribune: Gold prices fall for third straight day (13 November 2026, BAJUS count of 137)", "https://www.dhakatribune.com/bangladesh/424484/gold-prices-fall-for-third-straight-day"),
          ("Daily Sun: Gold prices drop by Tk5,252 per bhori in Bangladesh (11 December 2026, BAJUS count of 156)", "https://www.daily-sun.com/business/914287"),
          ("The Business Standard (UNB): Bajus raises gold price by Tk1,633 per bhori (21 July 2026, BAJUS count of 92: 44 rises, 47 cuts)", "https://www.tbsnews.net/bangladesh/bajus-raises-gold-price-tk1633-bhori-1493736"),
          ("UNB: report of 22 August 2026 (BAJUS count of 106: 54 rises, 51 cuts)", "https://unb.com.bd/category/Bangladesh/bajus-hikes-gold-price-by-tk-5482-per-bhori/193610"),
          ("Bonik Barta: report of 26 November 2026 (BAJUS count of 146: 68 rises, 77 cuts)", "https://en.bonikbarta.com/business/kj8dsoYeBDcuHdxM"),
          ("Times of Bangladesh: BAJUS announces fresh gold price cut (27 December 2026, BAJUS count of 161: 76 rises, 84 cuts)", "https://tob.news/bajus-announces-fresh-gold-price-cut-2/"),
          ("Jugantor: Gold prices fall further in the local market (30 December 2026, in Bangla, BAJUS count of 163: 76 rises, 86 cuts)", "https://www.jugantor.com/economics/1206310"),
          ("Desh Rupantor: gold price per bhori on the last day of the year (31 December 2026, in Bangla, no new change; BAJUS count of 163: 76 rises, 86 cuts)", _g26_nochg),
          ("bdnews24: BAJUS monthly change counts for January, February and March 2026 (22 October 2026)", "https://bdnews24.com/business/z0ac0ea9n4"),
          ("bdnews24: Gold prices plunge, fall by Tk 10,964 per Bhori in a day (20 November 2026)", "https://bdnews24.com/business/avhsllim7i"),
      ])


# Dataset node (A35, 19 Dec 2026): the 2026 slice of our BAJUS record, published by our Organization under CC BY 4.0.
# Scoped to the BAJUS figures only: the WGC quarterly averages are not ours to license, so they stay out of this node.
# isBasedOn points to the full record's Dataset on /guides/bajus-gold-price-history/ so search engines see one series, not two.
import registry as _g26_r
_g26_r.PAGES[-1]["schema"].append({
    "@context": "https://schema.org", "@type": "Dataset",
    "@id": _g26_r.DOMAIN + "/guides/gold-price-2026/#dataset",
    "name": "BAJUS gold price changes in 2026",
    "description": ("Every retail gold price change announced by the Bangladesh Jewellers Association (BAJUS) from "
                    + _g26_day(_g26_first["effective"], True) + ", with the 22K, 21K, 18K and traditional gold rates in Bangladeshi taka per bhori "
                    "(11.664 g, VAT included), the date each rate took effect, and a link to the news report each row was read from."),
    "url": _g26_r.DOMAIN + "/guides/gold-price-2026/",
    "creator": _g26_r.ORG_REF, "publisher": _g26_r.ORG_REF,
    "isAccessibleForFree": True, "inLanguage": "en",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "creditText": "Source: Gold Tally International, " + _g26_r.DOMAIN + "/guides/gold-price-2026/",
    "isBasedOn": {"@id": _g26_r.DOMAIN + "/guides/bajus-gold-price-history/#dataset"},
    "datePublished": _g26_pub, "dateModified": max(_g26_pub, _g26_upd),
    "temporalCoverage": _g26_first["effective"] + "/" + _g26_last["effective"],
    "spatialCoverage": {"@type": "Country", "name": "Bangladesh"},
    "keywords": ["BAJUS", "gold price 2026", "Bangladesh", "bhori", "22 carat"],
    "variableMeasured": ["22K gold rate, BDT per bhori", "21K gold rate, BDT per bhori", "18K gold rate, BDT per bhori",
                         "Traditional gold rate, BDT per bhori"],
    "distribution": [
        {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": _g26_r.DOMAIN + "/data/bajus-history.csv"},
        {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": _g26_r.DOMAIN + "/data/bajus-history.json"},
    ],
})
