def _jp_inr(n):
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


def _jp_ibja():
    """Latest IBJA national benchmark from src/static/data/local-rates.json via national_rate("inr") (kept current by A04);
    empty when no dated rate is held. Excludes GST and making charges."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ""
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest national benchmark: the India Bullion and Jewellers Association (IBJA) rate on {when} was ₹{_jp_inr(g["22"])} per gram '
            f'(₹{_jp_inr(g["22"] * 10)} per 10 g) for 22K (916) and ₹{_jp_inr(g["24"])} per gram (₹{_jp_inr(g["24"] * 10)} per 10 g) for 24K (999)</strong>{cite}, '
            'before GST and making charges. The Jaipur Sarafa Traders Committee issues its own daily rates for the city, shown below.</p>')


# Jaipur bullion market rates reported in November and December 2026, per 10 g (None where not reported).
# Source names match the sources list. The 11 Dec committee rates were published per gram and are shown here x10.
_jp_rates = [("6 Nov 2026 (Dhanteras)", "ETV Bharat, Committee rate", 145000, 134000, None, None),
             ("25 Nov 2026", "ETV Bharat, Committee rate", 125000, 116200, 97500, 77500),
             ("4 Dec 2026", "Dainik Navajyoti", 128600, 119600, 100300, 79800),
             ("5 Dec 2026", "Jaivardhan News", 133200, 123900, 103900, 82600),
             ("7 Dec 2026", "Dainik Navajyoti", 132000, 122800, 103000, 81900),
             ("11 Dec 2026", "Sanjeevni Today, Committee rate", 128800, 119800, 100500, 79900)]


def _jp_cell(v):
    return f"₹{_jp_inr(v)}" if v else "not given"


_jp_rows = [[d, s, _jp_cell(a), _jp_cell(b), _jp_cell(c), _jp_cell(e), f"{b / a * 100:.1f}%"] for d, s, a, b, c, e in _jp_rates]
_jp_ratios = [b / a * 100 for _, _, a, b, _, _ in _jp_rates]
_jp_lo, _jp_hi = min(_jp_ratios), max(_jp_ratios)

# Aaj Tak (data credited to nixinfo), 19 Dec 2026: indicative Jaipur 24K and 22K per 10 g.
_jp_at24, _jp_at22 = 127520, 116890
_jp_at_ratio = _jp_at22 / _jp_at24 * 100

# Committee rate of 11 Dec 2026, per gram, and its buy back note (₹500 per gram less on 22K, 18K and 14K returned).
_jp_c22 = 11980
_jp_buyback = [[k, f"₹{_jp_inr(r)}", f"₹{_jp_inr(r - 500)}", f"₹{_jp_inr((r - 500) * 10)}"]
               for k, r in (("22K", 11980), ("18K", 10050), ("14K", 7990))]

_jp_bill = []
for _w in (5, 10, 20, 40):
    _gv = _jp_c22 * _w
    _mk = _gv * 0.10
    _gst = (_gv + _mk) * 0.03
    _jp_bill.append([f"{_w} g", f"₹{_jp_inr(_gv)}", f"₹{_jp_inr(_mk)}", f"₹{_jp_inr(_gst)}", f"₹{_jp_inr(_gv + _mk + _gst)}"])

guide("gold-rate-in-jaipur-today", "Gold Rate in Jaipur Today: 22K, 24K, Sarafa Committee Rate", "Gold rate in Jaipur",
      "Gold rate in Jaipur today: 22K and 24K per gram and 10 g, the Jaipur Sarafa Traders Committee rate, buy back terms, Johari Bazaar and BIS Jaipur.",
      "bill", 8, live("INR", "Jaipur") + _jp_ibja() + featured("gold-rate-in-jaipur-today") + f'''
<p><strong>The Jaipur Sarafa Traders Committee gave 22K gold at ₹11,980 per gram and 24K at ₹12,880 per gram on 11 December 2026, which is ₹1,19,800 and ₹1,28,800 per 10 grams. A Jaipur jeweller's bill adds a making charge and 3% GST to the gold value.</strong> The committee's 22K rate is higher in proportion to 24K than the national rate pages show, so compare a Jaipur counter quote with the committee rate, not with a national website. Check the live card above for a current figure converted from the world price.</p>

<h2>Who sets the gold rate in Jaipur</h2>
<p>Jaipur's bullion market, the sarafa bazaar, has its own daily rate. Local papers print it as the rate "issued by the Jaipur Sarafa Traders Committee" (जयपुर सर्राफा ट्रेडर्स कमेटी). Its president, Kailash Mittal, is the trader reporters quote on the market: ETV Bharat named him as president in April 2025, on Dhanteras in November 2026 and again on 25 November 2026. Its rates move with the national and international market: Dainik Navajyoti tied the falls of 4 and 7 December 2026 to a weaker international market and a weaker futures market.</p>
<p>Two naming styles appear in Jaipur reports. Dainik Navajyoti prints <strong>shuddh sona</strong> (शुद्ध सोना, pure gold) and <strong>jevrati sona</strong> (जेवराती सोना, jewellery gold) per 10 grams, with silver per kilogram and 18K and 14K under "approximate rates" (अनुमानित भाव). Other reports, and the committee's own list of 11 December 2026, use karats: 24K, 22K, 18K and 14K. The figures line up: on 4 December the shuddh rate of ₹1,28,600 matched the 24K rate other reports gave for that day.</p>

<h2>Recent gold rates in Jaipur</h2>
<p>The table records Jaipur sarafa rates reported in November and December 2026, per 10 grams. For 4 and 7 December the 24K and 22K columns are Dainik Navajyoti's shuddh and jevrati rates. None of the reports says whether GST is included. These are a dated record, not today's rate.</p>
{tbl(["Date", "Reported by", "24K per 10 g", "22K per 10 g", "18K per 10 g", "14K per 10 g", "22K as % of 24K"], _jp_rows, "Jaipur sarafa gold rates reported in November and December 2026")}
<p>The last column is the local point to notice. 22K gold is 91.6% gold, and national rate pages price it close to that share: Aaj Tak, using nixinfo data, gave Jaipur 22K at ₹{_jp_inr(_jp_at22)} and 24K at ₹{_jp_inr(_jp_at24)} per 10 grams on 19 December 2026, a ratio of {_jp_at_ratio:.1f}%. The Jaipur committee rates in the table put 22K at {_jp_lo:.1f}% to {_jp_hi:.1f}% of 24K. So when a Jaipur shop quotes "today's 22K rate", ask which rate it means, and check that the piece carries the 22K916 hallmark it is priced as. For the live national figure, see the <a href="/gold-price/inr/">gold price in India</a> page.</p>

<h2>Selling gold back: ₹500 a gram less</h2>
<p>The committee's list of 11 December 2026 carried a note: on returning 22K, 18K or 14K gold, the seller gets ₹500 per gram less than the day's rate. The table applies that note to the same day's rates.</p>
{tbl(["Karat", "Committee rate per gram", "Return rate per gram", "Return value of 10 g"], _jp_buyback, "Jaipur return rates on 11 December 2026: committee rate less ₹500 per gram")}
<p>That deduction is before any further cut a shop makes for stones, enamel or solder in the piece, which matters in Jaipur because so much local jewellery is set with stones or enamelled. Ask the shop to weigh the gold and state the deduction in writing before you agree. Our guide to <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> shows how to confirm the karat first.</p>

<h2>Johari Bazaar and the walled city</h2>
<p>Jaipur's gold and jewellery trade grew with the city, which Maharaja Sawai Jai Singh II founded in 1727. <strong>Johari Bazaar</strong> (johari means jeweller) runs near the Hawa Mahal in the walled city, at the junction of Haldiyon ka Rasta and Gopalji ka Rasta, the lanes of gem and jewellery dealers. Maps of India (updated 6 May 2026) lists more than 400 shops and stalls and timings of 10 AM to 8:30 PM; Outlook Traveller (12 June 2025) describes the market as about two kilometres long. Retail showrooms have also spread to M.I. Road and the newer suburbs, so compare a walled city quote with a showroom quote for the same weight and karat.</p>
<p>Jaipur is known for <strong>kundan</strong> (gold foil setting stones), <strong>meenakari</strong> (enamel work, often on the back of kundan pieces), <strong>polki</strong> (uncut diamonds set in gold) and <strong>thewa</strong> (gold sheet worked onto glass). Jaipur is also India's main centre for cutting and polishing coloured gemstones, with workshops in the old city. For a buyer this changes the bill: in a kundan or polki piece much of the weight is stones, lac and enamel rather than gold, so ask for the net gold weight and the stone charge as separate lines.</p>
<p>Demand peaks on Dhanteras and in the wedding season. On Dhanteras 2026 (6 November), committee president Kailash Mittal expected about 30% more business than the year before, with 24K at ₹1,45,000 per 10 grams; on 25 November he expected wedding buying to add about 20%, after 24K had fallen to ₹1,25,000. In April 2025 Jaipur's 24K rate passed ₹1 lakh per 10 grams for the first time, at ₹1,01,800 on 22 April.</p>

<h2>How a Jaipur jewellery bill is built</h2>
<p>A bill has four parts: net gold weight, the rate for the karat, the making charge and GST. GST on gold jewellery is 3% (1.5% central plus 1.5% state) of the full value, including the making charge. Jaipur rate pages put making charges anywhere from 5% to 35% in December 2026; plain chains sit at the low end and kundan, meenakari and polki work at the high end. The table uses the committee 22K rate of 11 December 2026, treats it as before GST, and uses an <strong>example</strong> making charge of 10%.</p>
{tbl(["Weight", "22K gold at ₹11,980/g", "Making at 10% (example)", "GST 3%", "Total"], _jp_bill, "Example 22K jewellery bills at the Jaipur committee rate of 11 December 2026")}
<p>Put your own shop's figures into the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and see <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> for the full method. For unit conversions, see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>.</p>

<h2>Hallmarks and the BIS Jaipur Branch Office</h2>
<p>A BIS hallmark on gold jewellery has three parts: the BIS logo, the purity grade (for example 22K916) and a six character HUID, and the jeweller selling it must be registered with BIS. Enter the HUID in the BIS CARE app to see the jeweller's registration, the purity and the hallmarking centre that tested the piece. Each step is in our guide to <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a>, which is also <a href="/hi/guides/check-bis-hallmark-huid/" hreflang="hi">in Hindi</a>.</p>
<p>The Bureau of Indian Standards Jaipur Branch Office (JPBO), set up on 15 September 1977, is on Prithviraj Road, opposite Bharat Overseas Bank, C-Scheme, Jaipur 302001 (email jpbo@bis.gov.in, phone 0141 2223282). It covers 26 districts of Rajasthan, among them Jaipur, Ajmer, Alwar, Bikaner, Jodhpur, Kota and Udaipur. BIS's page for the office, last updated 20 May 2026, counts more than 9,572 hallmarking registrations and 92 Assaying and Hallmarking Centres in its districts. A complaint about a hallmarked piece that fails its purity goes to BIS.</p>

<h2>Paying and selling</h2>
<ul>
<li><strong>Payment.</strong> Indian tax law bars a jeweller from taking ₹2 lakh or more in cash from one customer for one transaction, so large purchases are paid by card, UPI or bank transfer; see <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> for the bill checks.</li>
<li><strong>Tax on selling.</strong> Gains on gold held longer than 24 months are taxed at 12.5% as long term capital gains; see <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">how to pay tax on selling gold in India</a>.</li>
<li><strong>Coming from abroad.</strong> Allowances and duty for gold brought home from the Gulf and elsewhere are in <a href="/guides/bringing-gold-to-india-from-abroad/">how much gold you can bring to India</a>.</li>
</ul>
<p>Three of these guides are also in Hindi: <a href="/hi/guides/how-to-buy-gold-in-india/" hreflang="hi" lang="hi">भारत में Gold कैसे ख़रीदें</a> (the ₹2 lakh cash rule and the bill checks), <a href="/hi/guides/how-to-pay-tax-on-selling-gold-in-india/" hreflang="hi" lang="hi">Gold बेचने पर टैक्स</a> (12.5% after 24 months) and <a href="/hi/guides/bringing-gold-to-india-from-abroad/" hreflang="hi" lang="hi">विदेश से भारत कितना Gold ला सकते हैं</a> (40 g of jewellery for a woman, 20 g for a man).</p>
<p>Tax and duty rates change with budgets, so confirm current rates with CBIC and the Income Tax Department. Other Indian city pages: <a href="/guides/gold-rate-in-delhi-today/">Delhi</a>, <a href="/guides/gold-rate-in-ahmedabad-today/">Ahmedabad</a>, <a href="/guides/gold-rate-in-lucknow-today/">Lucknow</a>, <a href="/guides/gold-rate-in-mumbai-today/">Mumbai</a> and <a href="/guides/gold-rate-in-pune-today/">Pune</a>.</p>''',
      faqs=[("Who decides the gold rate in Jaipur?", "The Jaipur Sarafa Traders Committee issues the city's daily bullion market rates for 24K, 22K, 18K and 14K gold and for silver. Its president is Kailash Mittal. Shops add making charges and 3% GST."),
            ("What was the gold rate in Jaipur on 11 December 2026?", "The Jaipur Sarafa Traders Committee gave 24K at ₹12,880 per gram, 22K at ₹11,980, 18K at ₹10,050 and 14K at ₹7,990, with silver at about ₹154 per gram."),
            ("What is jevrati sona?", "Jewellery gold. Jaipur papers such as Dainik Navajyoti print the bullion market rate as shuddh sona (pure gold) and jevrati sona (jewellery gold) per 10 grams; in December 2026 the shuddh figure matched the 24K rate."),
            ("How much less do I get when I sell gold back in Jaipur?", "The committee's rate list of 11 December 2026 said 22K, 18K and 14K gold returned gets ₹500 per gram less than the day's rate. Shops may deduct more for stones or enamel, so ask before you agree."),
            ("Where is the main gold market in Jaipur?", "Johari Bazaar in the walled city near the Hawa Mahal, around Haldiyon ka Rasta and Gopalji ka Rasta, known for kundan, meenakari and polki jewellery.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("22K, 11 Dec 2026", "₹11,980 per gram"), ("Buy back", "₹500/g below rate"), ("GST on gold", "3%")],
      date="2026-12-19",
      sources=[("Sanjeevni Today: Gold and silver prices fall in Jaipur, Sarafa Traders Committee rates (11 December 2026)", "https://sanjeevnitoday.com/82939/"),
               ("Dainik Navajyoti: Jaipur sarafa bazaar, silver down ₹6,800, pure and jewellery gold cheaper (4 December 2026)", "https://dainiknavajyoti.com/rajasthan/jaipur/in-jaipur-bullion-market-silver-fell-by-rs-6800-pure/article-173865"),
               ("Dainik Navajyoti: Futures market softness, silver and gold cheaper (7 December 2026)", "https://dainiknavajyoti.com/rajasthan/jaipur/silver-fell-by-rs-2-thousand-and-pure-gold-by/article-174185"),
               ("Jaivardhan News: Gold up ₹4,600 in Jaipur (6 December 2026)", "https://jaivardhannews.com/aaj-sone-chandi-ka-bhav/"),
               ("ETV Bharat: Gold and silver prices fall, Jaipur Sarafa Traders Committee (25 November 2026)", "https://www.etvbharat.com/hi/state/gold-silver-rate-today-price-drop-24-22-carat-latest-update-rjs26112503492"),
               ("ETV Bharat: Gold and silver fall on Dhanteras in Jaipur (6 November 2026)", "https://www.etvbharat.com/hi/state/jewellery-business-in-jaipur-sarafa-market-decline-in-gold-and-silver-prices-rjs26110602851"),
               ("ETV Bharat: Gold crosses ₹1 lakh in Jaipur (22 April 2025)", "https://www.etvbharat.com/hi/!state/gold-crosses-rs-1-lakh-in-jaipur-new-record-so-far-rajasthan-news-rjs25042202294"),
               ("Aaj Tak: Gold rate in Jaipur today (19 December 2026)", "https://www.aajtak.in/commodity/gold-rate-in-jaipur-today"),
               ("Policybazaar: Gold rate in Jaipur (19 December 2026)", "https://www.policybazaar.com/gold-rate/jaipur/"),
               ("Bureau of Indian Standards: Who we are, Jaipur Branch Office", "https://www.bis.gov.in/who-we-are-jpbo/?lang=en"),
               ("Bureau of Indian Standards: Jaipur Branch Office, contact", "https://www.bis.gov.in/branches/central-region-office/jaipur-branch-office/?lang=en"),
               ("Maps of India: Johari Bazaar, Jaipur (updated 6 May 2026)", "https://www.mapsofindia.com/jaipur/places-of-interest/johari-bazaar.html"),
               ("Outlook Traveller: Guide to Johari Bazaar, Jaipur (12 June 2025)", "https://www.outlooktraveller.com/experiences/shopping/guide-to-johari-bazaar-jaipur-what-to-buy-when-to-visit-and-insider-tips"),
               ("MeMeraki: The cultural roots of Johari Bazaar in Jaipur (updated 30 August 2026)", "https://www.memeraki.com/blogs/posts/the-cultural-roots-of-johari-bazaar-in-jaipur"),
               ("Indian Jeweller: Jaipur's jewellery trade, kundan meena and gemstone cutting (read 19 December 2026)", "https://www.indianjeweller.in/Indian-Jewellery-News/6085/index.php")])
