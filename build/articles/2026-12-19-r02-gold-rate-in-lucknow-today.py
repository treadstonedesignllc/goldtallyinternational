def _lk_inr(n):
    s = str(int(round(n)))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts) + "," + tail


def _lk_ibja():
    """Latest IBJA national benchmark from src/static/data/local-rates.json via national_rate("inr") (kept current by A04);
    empty when no dated rate is held. Excludes GST and making charges."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ""
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest national benchmark: the India Bullion and Jewellers Association (IBJA) rate on {when} was ₹{_lk_inr(g["22"])} per gram '
            f'(₹{_lk_inr(g["22"] * 10)} per 10 g) for 22K (916) and ₹{_lk_inr(g["24"])} per gram (₹{_lk_inr(g["24"] * 10)} per 10 g) for 24K (999)</strong>{cite}, '
            'before GST and making charges. The Lucknow sarafa association issues its own retail sale rates for the city, shown below.</p>')


# Lucknow sarafa association retail sale rates per 10 g, as printed by Patrika (None where not given).
# All six reports say GST, making charges and hallmark charges are extra.
_lk_rates = [("15 Mar 2026", "Sarafa Association", 163100, 149600, 124100, None),
             ("13 Aug 2026", "Lucknow Sarafa Association", 159000, 147400, 123100, None),
             ("15 Sep 2026", "Sarafa Association", 156800, 144200, 118900, 96300),
             ("20 Nov 2026", "Sarafa Association", 128200, 117900, 97500, 76770),
             ("26 Nov 2026", "Lucknow Chowk Sarafa Association", 125400, 116300, 96100, 75850),
             ("4 Dec 2026", "Sarafa Association", 131200, 121200, 100100, 79050)]


def _lk_cell(v):
    return f"₹{_lk_inr(v)}" if v else "not given"


_lk_rows = [[d, s, _lk_cell(a), _lk_cell(b), _lk_cell(c), _lk_cell(e), f"{b / a * 100:.1f}%", f"{c / a * 100:.1f}%"]
            for d, s, a, b, c, e in _lk_rates]
_lk_r22 = [b / a * 100 for _, _, a, b, _, _ in _lk_rates]
_lk_r18 = [c / a * 100 for _, _, a, _, c, _ in _lk_rates]
_lk_lo22, _lk_hi22 = min(_lk_r22), max(_lk_r22)
_lk_lo18, _lk_hi18 = min(_lk_r18), max(_lk_r18)
_lk_l24, _lk_l22 = _lk_rates[-1][2], _lk_rates[-1][3]
_lk_g22 = _lk_l22 / 10

# Lucknow figures on national rate websites, per 10 g, ex GST: (date, site, 24K, 22K).
_lk_sites = [("17 Dec 2026", "The Open Press", 127890, 117240),
             ("17 Dec 2026", "Policybazaar", 123900, 118000),
             ("19 Dec 2026", "All India Bullion (appears to include 3% GST)", 129583, 118698),
             ("19 Dec 2026", "Policybazaar", 123640, 117750)]
_lk_site_rows = [[d, s, f"₹{_lk_inr(a)}", f"₹{_lk_inr(b)}", f"{b / a * 100:.1f}%"] for d, s, a, b in _lk_sites]
_lk_gap17 = abs(_lk_sites[0][2] - _lk_sites[1][2])
_lk_gap19 = abs(_lk_sites[2][2] - _lk_sites[3][2])

_lk_bill = []
for _w in (5, 10, 20, 50):
    _gv = _lk_g22 * _w
    _mk = _gv * 0.10
    _gst = (_gv + _mk) * 0.03
    _lk_bill.append([f"{_w} g", f"₹{_lk_inr(_gv)}", f"₹{_lk_inr(_mk)}", f"₹{_lk_inr(_gst)}", f"₹{_lk_inr(_gv + _mk + _gst)}"])

guide("gold-rate-in-lucknow-today", "Gold Rate in Lucknow Today: 22K, 24K, Chowk Sarafa Rate", "Gold rate in Lucknow",
      "Gold rate in Lucknow today: 22K and 24K per gram and 10 g, the Chowk Sarafa Association retail rate before GST, Chowk and Aminabad, and BIS Lucknow.",
      "bill", 8, live("INR", "Lucknow") + _lk_ibja() + featured("gold-rate-in-lucknow-today") + f'''
<p><strong>The Lucknow sarafa association gave 22K gold at ₹{_lk_inr(_lk_l22)} and 24K at ₹{_lk_inr(_lk_l24)} per 10 grams on 4 December 2026, which is ₹{_lk_inr(_lk_g22)} per gram for 22K. These are retail sale rates before GST, making charges and hallmark charges, which a Lucknow bill adds on top.</strong> The association prices 22K at a higher share of 24K than its 91.6% gold content, so compare a Lucknow shop quote with the association rate rather than with a national website. Check the live card above for a current figure converted from the world price.</p>

<h2>Who sets the gold rate in Lucknow</h2>
<p>Lucknow's daily retail rate comes from the city's bullion traders. Patrika, which prints the rate list, credits it to the <strong>Lucknow Chowk Sarafa Association</strong> (लखनऊ चौक सर्राफा एसोसिएशन) and calls it the "Retail Sale Rate" for retail customers (26 November 2026); other reports name the issuer as the Sarafa Association or the Lucknow Sarafa Association. The list gives 24K, 22K, 18K and 14K gold per 10 grams, and silver per kilogram as 999 silver and as silver jewellery.</p>
<p>The trader most often quoted on these rates is <strong>Vinod Maheshwari</strong> (विनोद माहेश्वरी), general secretary of the Chowk Sarafa Association. Patrika named him in that post in September, November and December 2026, and on 4 December 2026 also as convenor of the CAT wing of the All India Jewellers and Gold Smiths Federation. A second body, the <strong>Lucknow Mahanagar Sarafa Association</strong>, has Manish Kumar Varma as president (The Observer Post and The Logical Indian, May 2026). Trader associations counted nearly 6,000 jewellery and sarafa establishments in Lucknow (The Observer Post, 11 May 2026).</p>

<h2>Recent gold rates in Lucknow</h2>
<p>The table records the association's retail sale rates as Patrika printed them in 2026, per 10 grams. Every one of these reports says GST, making charges and hallmark charges are extra. These are a dated record, not today's rate.</p>
{tbl(["Date", "Issued by", "24K per 10 g", "22K per 10 g", "18K per 10 g", "14K per 10 g", "22K as % of 24K", "18K as % of 24K"], _lk_rows, "Lucknow sarafa association retail sale rates reported in 2026")}
<p>The last two columns are the local point. 22K gold is 91.6% pure and 18K is 75% pure. Patrika's report of 13 August 2026 listed the Lucknow karats as 92% (22K) and 76% (18K), and the association's rates follow that: 22K sat at {_lk_lo22:.1f}% to {_lk_hi22:.1f}% of the 24K rate and 18K at {_lk_lo18:.1f}% to {_lk_hi18:.1f}% across these dates. So in Lucknow a 22K piece costs a little more per gram, compared with 24K, than its gold content alone would give. Before you pay, check that the piece is stamped 22K916 (or 18K750) and that the bill shows the per gram rate used.</p>

<h2>Why websites show different Lucknow rates</h2>
<p>National rate websites publish a "gold rate in Lucknow" too, but they do not use the association's list and they disagree with each other. The table shows the figures they gave in the week of this update. All are stated before GST except All India Bullion, whose figures sit about 3% above the IBJA national rate, which excludes GST, so they appear to include GST already.</p>
{tbl(["Date", "Website", "24K per 10 g", "22K per 10 g", "22K as % of 24K"], _lk_site_rows, "Lucknow gold rates on national websites, 17 and 19 December 2026")}
<p>On 17 December the two 24K figures were ₹{_lk_inr(_lk_gap17)} apart, and on 19 December ₹{_lk_inr(_lk_gap19)} apart, per 10 grams; about ₹3,800 of the 19 December gap is the 3% GST that the All India Bullion figure appears to include. All India Bullion, whose desk is in Zaveri Bazaar, Mumbai, put Lucknow 24K ₹305 per 10 grams above Mumbai on 19 December. None of these websites is the rate a Lucknow counter works from, so ask the shop for the day's association rate and see the <a href="/gold-price/inr/">gold price in India</a> page for the national figure.</p>

<h2>Chowk, Aminabad and the newer markets</h2>
<p><strong>Chowk</strong>, in the old city, is the centre of Lucknow's sarafa trade and gives the rate-setting association its name. <strong>Aminabad</strong> is the other old market: it took its present form and name under the Nawabs of Awadh, when the land passed to Nawab Imdad Husain Khan Aminuddaulah around the 1840s, and its shops sell gold and silver alongside everything else. Patrika (15 March 2026) quoted Aminabad sarafa trader Pradeep Agrawal saying buyers now look more closely at quality and hallmarks since hallmarking became mandatory.</p>
<p>Retail showrooms have spread beyond the old city. Patrika's 13 August 2026 report named Chowk, Aminabad, Alambagh, Aliganj, Gomti Nagar and Hazratganj as the markets where buyers were active, and advised comparing making charges at more than one shop, since they differ from shop to shop. Demand rises for festivals and the wedding season; Vinod Maheshwari told Patrika (15 March 2026) that local rates follow international prices, and that festival and wedding demand lifts them.</p>

<h2>How a Lucknow jewellery bill is built</h2>
<p>A bill has four parts: net gold weight, the association rate for the karat, the making charge and GST, with a hallmark charge as its own line where the shop adds one. GST on gold jewellery is 3% (1.5% central plus 1.5% state) of the full value, including the making charge. National rate pages put making charges anywhere from 5% to 35%; Patrika (20 November 2026) noted they vary with the design. The table uses the association 22K rate of 4 December 2026, which is before GST, and an <strong>example</strong> making charge of 10%.</p>
{tbl(["Weight", f"22K gold at ₹{_lk_inr(_lk_g22)}/g", "Making at 10% (example)", "GST 3%", "Total before hallmark charge"], _lk_bill, "Example 22K jewellery bills at the Lucknow association rate of 4 December 2026")}
<p>Put your own shop's figures into the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and see <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> for the full method. Ask for a pakka bill (पक्का बिल, a full tax invoice) showing purity, weight, the per gram rate and every extra charge: Patrika's reports advise it, and you need it to exchange the piece or complain later.</p>

<h2>Hallmarks and the BIS Lucknow Branch Office</h2>
<p>A BIS hallmark on gold jewellery has three parts: the BIS logo, the purity grade (for example 22K916) and a six character HUID. Enter the HUID in the BIS CARE app to see the jeweller's registration, the purity and the hallmarking centre that tested the piece; our guide to <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> shows each step, and is also <a href="/hi/guides/check-bis-hallmark-huid/" hreflang="hi">in Hindi</a>. On 4 December 2026 Patrika reported that BIS was preparing changes to the gold standard IS 1417 and upgrades to the XRF machines at hallmarking centres, after reports of gold mixed with rhenium and tungsten.</p>
<p>The Bureau of Indian Standards <strong>Lucknow Branch Office (LKBO)</strong> covers 54 districts of Uttar Pradesh. Its branch page, last updated 24 August 2026, gives the address as Regional Telecom Training Centre, BSNL Building, Sector G, LDA Colony, Ashiana, Lucknow 226012, phone 0522 2728808 and email lkbo@bis.gov.in; an older BIS page from 2022 still shows a Gomti Nagar address, so check before you visit. A complaint about a hallmarked piece that fails its purity goes to BIS.</p>

<h2>Paying and selling</h2>
<ul>
<li><strong>Payment.</strong> Indian tax law bars a jeweller from taking ₹2 lakh or more in cash from one customer for one transaction, and a PAN is needed above ₹2 lakh; see <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> for the bill checks.</li>
<li><strong>Tax on selling.</strong> Gains on gold held longer than 24 months are taxed at 12.5% as long term capital gains; see <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">how to pay tax on selling gold in India</a>.</li>
<li><strong>Coming from abroad.</strong> Allowances and duty for gold brought home from the Gulf and elsewhere are in <a href="/guides/bringing-gold-to-india-from-abroad/">how much gold you can bring to India</a>.</li>
</ul>
<p>Three of these guides are also in Hindi: <a href="/hi/guides/how-to-buy-gold-in-india/" hreflang="hi" lang="hi">भारत में Gold कैसे ख़रीदें</a> (the ₹2 lakh cash rule and the bill checks), <a href="/hi/guides/how-to-pay-tax-on-selling-gold-in-india/" hreflang="hi" lang="hi">Gold बेचने पर टैक्स</a> (12.5% after 24 months) and <a href="/hi/guides/bringing-gold-to-india-from-abroad/" hreflang="hi" lang="hi">विदेश से भारत कितना Gold ला सकते हैं</a> (40 g of jewellery for a woman, 20 g for a man).</p>
<p>Tax and duty rates change with budgets, so confirm current rates with CBIC and the Income Tax Department. Other Indian city pages: <a href="/guides/gold-rate-in-delhi-today/">Delhi</a>, <a href="/guides/gold-rate-in-jaipur-today/">Jaipur</a>, <a href="/guides/gold-rate-in-kolkata-today/">Kolkata</a> and <a href="/guides/gold-rate-in-mumbai-today/">Mumbai</a>.</p>''',
      faqs=[("Who decides the gold rate in Lucknow?", "The Lucknow Chowk Sarafa Association issues a daily retail sale rate for 24K, 22K, 18K and 14K gold and for silver. Its general secretary is Vinod Maheshwari. Shops add making charges, hallmark charges and 3% GST."),
            ("Does the Lucknow sarafa rate include GST?", "No. The association's retail sale rates exclude GST, making charges and hallmark charges; every 2026 report of the rate list says these are added on top."),
            ("What was the gold rate in Lucknow on 4 December 2026?", "The sarafa association gave 24K at ₹1,31,200, 22K at ₹1,21,200, 18K at ₹1,00,100 and 14K at ₹79,050 per 10 grams, with 999 silver at ₹1,65,000 per kilogram."),
            ("Where is the main gold market in Lucknow?", "Chowk in the old city, home of the Chowk Sarafa Association, and Aminabad. Showrooms are also found in Hazratganj, Gomti Nagar, Aliganj and Alambagh."),
            ("Where is the BIS office for hallmark complaints in Lucknow?", "The BIS Lucknow Branch Office, which covers 54 districts of Uttar Pradesh. Its branch page (updated 24 August 2026) gives the BSNL Building, Sector G, LDA Colony, Ashiana, Lucknow 226012, email lkbo@bis.gov.in.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("22K, 4 Dec 2026", "₹12,120 per gram"), ("Rate basis", "before GST"), ("GST on gold", "3%")],
      date="2026-12-19", updated="2026-12-20",
      corrections=[("2026-12-20", "The website table said every figure was before GST. The All India Bullion figures sit about 3% above the IBJA rate, which excludes GST, so they appear to include GST; the row is now labelled that way and the text says how much of the 19 December gap that explains.")],
      sources=[("Patrika: Lucknow gold and silver rates, BIS hallmarking update (4 December 2026)", "https://www.patrika.com/lucknow-news/gold-silver-price-lucknow-latest-rates-bis-hallmarking-update-21122878"),
               ("Patrika: Lucknow rates issued by the Lucknow Chowk Sarafa Association (26 November 2026)", "https://www.patrika.com/lucknow-news/gold-silver-price-26-november-2026-latest-gold-rate-silver-rate-lucknow-sarafa-association-21088763"),
               ("Patrika: Lucknow 24K gold and 999 silver rates (20 November 2026)", "https://www.patrika.com/lucknow-news/gold-silver-price-today-24-carat-gold-silver-latest-rates-21070796"),
               ("Patrika: Lucknow sarafa markets and footfall (15 September 2026)", "https://www.patrika.com/lucknow-news/lucknow-gold-silver-rate-sarafa-markets-customer-footfall-20908356"),
               ("Patrika: Lucknow sarafa market rates before the festivals (13 August 2026)", "https://www.patrika.com/lucknow-news/lucknow-gold-rate-today-sarafa-market-latest-price-festival-buying-guide-20827851"),
               ("Patrika: Lucknow sarafa traders announce new rates (15 March 2026)", "https://www.patrika.com/lucknow-news/gold-and-silver-prices-updated-in-lucknow-sarafa-market-traders-announce-new-rates-20425581"),
               ("The Observer Post: Lucknow jewellers and the sarafa associations (11 May 2026)", "https://theobserverpost.com/how-will-workers-survive-lucknow-jewellers-protest-pm-modis-appeal-to-avoid-gold-purchases/"),
               ("The Logical Indian: Lucknow jewellers and the Lucknow Mahanagar Sarafa Association (12 May 2026)", "https://thelogicalindian.com/250-lucknow-jewellers-protest-pm-modis-appeal-to-delay-gold-purchases-amid-rising-economic-pressure/"),
               ("The Open Press: Gold rate today in Lucknow (17 December 2026)", "https://theopenpress.in/article/gold-rate-today-in-lucknow-17-december-2026"),
               ("All India Bullion: Gold rate in Lucknow (19 December 2026)", "https://allindiabullion.com/gold-rate/uttar-pradesh/lucknow"),
               ("Policybazaar: Gold rate in Lucknow (19 December 2026)", "https://www.policybazaar.com/gold-rate/lucknow/"),
               ("Bureau of Indian Standards: Lucknow Branch Office (updated 24 August 2026)", "https://www.bis.gov.in/branches/northern-region-office/lucknow-branch-office/?lang=en"),
               ("Bureau of Indian Standards: Lucknow Branch Office (LKBO), jurisdiction", "https://www.bis.gov.in/index.php/lkbo/?lang=en"),
               ("Wikipedia: Aminabad (Amina Hamza Bazaar), Lucknow", "https://en.wikipedia.org/wiki/Amina_Hamza_Bazaar")])
