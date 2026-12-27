# 916 gold rate page (A44, 27 Dec 2026 UTC, expansion-plan "Weekly review 27 Dec" item 0, CEO decision 102 of the weekly review).
# Every published rate below was read in this run (27 Dec 2026 UTC) from the sources listed at the end.
from registry import ref_mk, ref_has, money_ref, ref_karat_g, REF

_c916 = (("INR", "India"), ("AED", "UAE"), ("SAR", "Saudi Arabia"), ("QAR", "Qatar"), ("KWD", "Kuwait"), ("OMR", "Oman"), ("MYR", "Malaysia"), ("SGD", "Singapore"))
_m916 = "".join(f'<a class="mk" href="{{CURBASE}}{c.lower()}/{{CURSUFFIX}}">{ref_mk(c, n, 22)}</a>' for c, n in _c916)
_m916 = f'<div class="markets" data-markets="{",".join(c for c, _ in _c916)}" data-base="{{CURBASE}}" data-suffix="{{CURSUFFIX}}" style="margin:18px 0">{_m916}</div>'

# Reference table from the build's dated reference price (the live cards update in the browser).
_dp916 = {"KWD": 3, "OMR": 3}
_r916 = [[n + f" ({c})", money_ref(ref_karat_g(22), c, _dp916.get(c, 2)), money_ref(ref_karat_g(22) * 8, c, _dp916.get(c, 2)), money_ref(ref_karat_g(22) * 10, c, _dp916.get(c, 2))]
         for c, n in _c916 if ref_has(c)]
_ref_day = REF["updated"].strftime("%-d %B %Y, %H:%M UTC") if REF else ""
_ref_tbl = (tbl(["Market", "22K per gram", "Per 8 g (sovereign, pavan)", "Per 10 g"], _r916, "World value of 916 gold by currency at the reference price")
            + f'<p class="sm">World value of the gold in 916 (91.67%) gold at the reference price of {_ref_day} and that day\'s exchange rates. It is the metal only: no making charge, tax or shop margin.</p>') if _r916 else ""

# Fixed comparison: published 22K rates against the world value of 22K gold on the same days.
_oz = 31.1034768
def _w22(spot, fx):
    return spot / _oz * 0.9167 * fx
# (market, who publishes, stamp, 22K rate, unit cur, 24K rate, spot used, fx used, fx note)
_pub = [("Dubai", "Dubai Gold and Jewellery Group rate (Gulf News)", "25 Dec 2026", 406.00, "AED", 438.50, 3635.80, 3.6725, "AED peg 3.6725"),
        ("Dubai", "Same rate at the market open (Khaleej Times)", "22 Dec 2026, 9:12 am", 401.25, "AED", 433.25, 3600.84, 3.6725, "AED peg 3.6725"),
        ("Saudi Arabia", "Joyalukkas Saudi board, before 15% VAT (MeltValue)", "24 Dec 2026, 6:40 pm", 414.00, "SAR", 453.00, 3635.80, 3.75, "SAR peg 3.75"),
        ("Kerala, India", "AKGSMA state rate, Kochi board (MeltValue)", "25 Dec 2026", 11640, "INR", 12698, 3635.80, 92.87, "INR 92.87 per US dollar (MeltValue)")]
_pub_rows = []
for m, who, d, r, cur, r24, sp, fx, fxn in _pub:
    w = _w22(sp, fx)
    dp = 0 if cur == "INR" else 2
    _pub_rows.append([m, who, d, f"{cur} {r:,.{dp}f}", f"{cur} {w:,.{dp}f}", f"{(r / w - 1) * 100:+.1f}%", f"{r / r24 * 100:.2f}%"])
_dxb = _pub[0]
_dxb_gap = (_dxb[3] / _w22(_dxb[6], _dxb[7]) - 1) * 100
_dxb22_gap = (_pub[1][3] / _w22(_pub[1][6], _pub[1][7]) - 1) * 100
_ker = _pub[3]
_ker_gap = (_ker[3] / _w22(_ker[6], _ker[7]) - 1) * 100
_ker_pavan = _ker[3] * 8

# Spot-only 916 figures (no shop rate is published by a trade body in these two markets).
_my916, _my999 = 445.75, 486.25   # MeltValue Malaysia, 25 Dec 2026 3:02 am MYT
_sg916, _sg999 = 139.06, 151.66   # MeltValue Singapore, 25 Dec 2026 2:51 am SGT

# Worked example: 8 g (one sovereign or pavan) of 22K at the Dubai rate of 25 Dec, with a labelled example making charge.
_ex_g, _ex_mk = 8, 0.10
_ex_gold = _ex_g * _dxb[3]

guide("916-gold-rate-today", "916 Gold Rate Today: 22K Price Per Gram and Per 8 g", "916 gold rate today",
      "916 gold rate today: 22K price per gram and per 8 g sovereign in INR, AED, SAR, QAR, KWD, OMR, MYR and SGD, and how far shop rates sit from the gold value.",
      "karat", 7, f'''
<p><strong>916 gold is 22 karat gold, 91.67% pure, so the 916 gold rate is the 22K rate. The cards below show today's value of one gram of 916 gold in eight currencies, worked out from the world gold price.</strong> Shop and association rates are higher: on 24 and 25 December 2026 the published 22K rate was about 3% above that value in Dubai and Saudi Arabia and about 17% above it in Kerala, before making charges and tax.</p>
{_m916}

<h2>916 gold rate per gram and per 8 grams</h2>
<p>Much 22K jewellery in South India and the Gulf is sold by the sovereign or pavan, which is 8 grams. This table gives the gold value of 1 g, 8 g and 10 g of 916 gold in each currency.</p>
{_ref_tbl}
<p>For 36 currencies and per tola, see the <a href="/gold-price/22k/">22K gold price</a> page. For India's daily trade rates, see <a href="/gold-price/inr/">gold rate in India</a>; for the Gulf, <a href="/gold-price/aed/">gold rate in the UAE</a>.</p>

<h2>Published 916 rates against the gold value</h2>
<p>A "916 rate today" on a shop board or in a newspaper is not the same figure as the gold value. We set four published 22K rates against the world value of 22K gold on the same day, using the spot price the same reports quoted (US$3,635.80 an ounce late on 24 December, Gulf News; US$3,600.84 at 9:12 am UAE time on 22 December, Khaleej Times):</p>
{tbl(["Market", "Rate and who publishes it", "Date", "Published 22K per gram", "World value of 22K", "Above world value", "22K as share of 24K"], _pub_rows, "Published 22K gold rates against the world value of 22K gold, 22 to 25 December 2026")}
<p class="sm">World value is our calculation: spot divided by 31.1035 grams, times 0.9167, times the exchange rate shown in the source list. The last column divides each board's 22K rate by its own 24K rate.</p>
<p>Three things stand out:</p>
<ul><li><strong>Dubai and Saudi boards sit about 3% above the gold value.</strong> Dubai's 22K was {_dxb_gap:+.1f}% on 25 December and {_dxb22_gap:+.1f}% at the 22 December open, so the gap is steady rather than a one day quirk.</li>
<li><strong>Kerala sits about {_ker_gap:.0f}% above it.</strong> India charges customs duty on imported gold, so the rate shops quote starts from a landed price, not from the world price. MeltValue worked out that the Kochi board rate on 25 December was 1.7% above that landed rate. GST of 3% is then added on the whole bill, making charge included. Three days earlier, on 22 December, the Kerala 22K rate was ₹11,540 a gram (Goodreturns). One pavan at the 25 December rate was ₹{_ker_pavan:,.0f} before GST and making charge.</li>
<li><strong>A board's 22K is not always 91.67% of its own 24K.</strong> Kerala's was 91.67%, Saudi Arabia's 91.39%, and Dubai's 92.59%. In Dubai, 22K costs a little more per gram of pure gold than 24K does. If you compare a 22K quote with a 24K quote, work from the 22K rate itself, not from 24K times 0.916.</li></ul>

<h2>916 in Malaysia and Singapore</h2>
<p>Malaysia's jewellery trade runs on 916 gold, and Singapore jewellers post their own 916 and 999 rates each morning. We found no trade body in either country that publishes one daily 916 rate (eCentral notes that Poh Kong and other Malaysian jewellers set their own), so most 916 figures you see online are gold values, not shop prices. On 25 December 2026 MeltValue gave 916 at RM {_my916:,.2f} a gram in Malaysia and S${_sg916:,.2f} in Singapore, the metal value at spot before tax, margin or workmanship.</p>
{tbl(["Country", "916 per gram, 25 Dec 2026", "999 per gram", "Tax on 916 jewellery", "What shops add"], [["Malaysia", f"RM {_my916:,.2f}", f"RM {_my999:,.2f}", "No SST on gold purchases", "Workmanship charge (upah), not refunded when you sell"], ["Singapore", f"S${_sg916:,.2f}", f"S${_sg999:,.2f}", "9% GST: 916 jewellery is not investment gold", "Workmanship on top of the rate"]], "916 gold value and tax in Malaysia and Singapore")}
<p>Singapore's GST exemption covers only investment precious metals, such as bars and wafers of at least 99.5% purity that meet the rules; a 999 stamp on jewellery does not qualify, and 916 jewellery never does (SmartCalculator.sg, updated 26 December 2026). When selling, both countries' jewellers buy back by weight and purity below their selling rate. One Singapore guide warns that a buyback rate already quoted for 916 must not be multiplied by 0.916 again. More detail is in <a href="/guides/how-to-buy-gold-in-malaysia/">how to buy gold in Malaysia</a> and <a href="/guides/how-to-buy-gold-in-singapore/">how to buy gold in Singapore</a>.</p>

<h2>From the 916 rate to the price you pay</h2>
<p>The 22K rate covers the gold only. A jewellery bill adds a making charge and the local tax, and the order in which they are added matters: in India, GST is charged on the gold and the making charge together; in Saudi Arabia, the 15% VAT applies to gold below 99% purity, which covers all 22K jewellery.</p>
{tbl(["Step", "8 g 22K chain, Dubai rate of 25 Dec 2026"], [["Gold at AED 406.00 a gram", f"AED {_ex_gold:,.2f}"], [f"Making charge, example only: {_ex_mk * 100:.0f}% of the gold", f"AED {_ex_gold * _ex_mk:,.2f}"], ["Before tax", f"AED {_ex_gold * (1 + _ex_mk):,.2f}"]], "Worked example: 8 grams of 22K gold at the Dubai rate")}
<p class="sm">The 10% making charge is an example to show the method, not a quoted rate. Each shop sets its own; see <a href="/guides/gold-making-charges-explained/">gold making charges explained</a>.</p>
<p>What makes a piece 916 in the first place, and how to read 22K916 with a HUID in India or 916 in a Gulf hallmark, is covered in <a href="/guides/what-is-916-gold/">what is 916 gold</a>. Whether 22K or 24K suits you is in <a href="/guides/22k-vs-24k-gold/">22K vs 24K gold</a>, and the 8 g unit is explained in <a href="/guides/sovereign-gold-weight/">sovereign gold weight</a>. City rates: <a href="/guides/gold-rate-in-mumbai-today/">Mumbai</a> and <a href="/guides/gold-rate-in-chennai-today/">Chennai</a>.</p>''',
      faqs=[("What is the 916 gold rate today?", "916 is 22 karat gold, so the 916 rate is the 22K rate. The cards on this page show today's value of a gram of 916 gold in eight currencies. Shop rates are higher: on 24 and 25 December 2026 they were about 3% above that value in Dubai and Saudi Arabia and about 17% above it in Kerala."),
            ("Is 916 gold the same as 22K?", "Yes. 22 divided by 24 is 0.9167, written as 916 (sometimes 917) in parts per thousand."),
            ("What is the price of 8 grams of 916 gold?", "Multiply the 22K rate per gram by 8. The table on this page gives the gold value of 8 g in each currency; a shop adds its making charge and the local tax."),
            ("Why is the 916 rate in India higher than in Dubai?", "India charges customs duty on imported gold, so Indian shop rates start from a landed price. On 25 December 2026 Kerala's 22K rate was about 17% above the world value of 22K gold, against about 3% for Dubai's.")],
      tools=[("/gold-price/22k/", "22K gold price today"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("916 gold", "22K, 91.67% pure"), ("Dubai 22K over gold value, 25 Dec", f"{_dxb_gap:+.1f}%"), ("Kerala 22K over gold value, 25 Dec", f"{_ker_gap:+.0f}%")],
      date="2026-12-27",
      sources=[("Gulf News: UAE gold prices head for worst year since 2013 (25 December 2026; Dubai Gold and Jewellery Group rates, 22K Dh406, spot US$3,635.80)", "https://gulfnews.com/business/markets/uae-gold-prices-head-for-worst-year-since-2013-will-2027-bring-more-relief-1.500795692"),
               ("Khaleej Times: Dubai gold prices drop to lowest in three weeks (22 December 2026, 9:48 AM; 22K Dh401.25, 24K Dh433.25, spot US$3,600.84)", "https://www.khaleejtimes.com/business/markets/dubai-gold-rate-dec-22-2026-prices-drop-lowest-3-weeks"),
               ("MeltValue: 22K gold rate in Saudi Arabia (Joyalukkas board, 24 December 2026, 6:40 PM; 15% VAT below 99%)", "https://meltvalue.com/sa/22k-gold-rate"),
               ("MeltValue: Gold rate today in Kerala (AKGSMA rate, 25 December 2026; landed rate and GST method)", "https://meltvalue.com/in/gold-rate/kerala"),
               ("Goodreturns: Kerala gold rate today, 22 December 2026 (22K Rs 11,540 a gram, Rs 92,320 for 8 g)", "https://www.goodreturns.in/news/kerala-gold-rate-today-december-22-2026-24k-22k-18k-gold-price-falls-by-rs-11-500-latest-gold-rates-1555755.html"),
               ("MeltValue: Gold price in Malaysia (25 December 2026, 3:02 AM MYT; upah and SST)", "https://meltvalue.com/my/gold-price"),
               ("MeltValue: Gold rate in Singapore, 916 and 999 per gram (25 December 2026, 2:51 AM SGT; GST)", "https://meltvalue.com/sg/gold-rate"),
               ("eCentral: Gold price Malaysia, Emas 916 and 999 (26 December 2026, 6:19 am; jewellers set their own 916 prices)", "https://ecentral.my/gold-price-malaysia/"),
               ("SmartCalculator.sg: 916 gold price Singapore, how 22K prices work (updated 26 December 2026)", "https://www.smartcalculator.sg/articles/916-gold-price-singapore-guide")])
