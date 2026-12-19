def _dl_inr(n):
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



def _dl_ibja():
    """Latest IBJA national benchmark from src/static/data/local-rates.json via national_rate("inr"), as on the Kolkata page (A11, A33 task 19 Dec).
    Empty when no dated 22K and 24K rate is held. Excludes GST and making charges."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ""
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest national benchmark: the India Bullion and Jewellers Association (IBJA) rate on {when} was ₹{_dl_inr(g["24"])} per gram for 24K (999), '
            f'₹{_dl_inr(g["24"] * 10)} per 10 grams, and ₹{_dl_inr(g["22"])} per gram for 22K (916), ₹{_dl_inr(g["22"] * 10)} per 10 grams</strong>{cite}. '
            'These rates exclude 3% GST and making charges. Delhi jewellers set their own board rates from the national market, so a shop quote can sit above or below IBJA.</p>')


def _dl_faq_rate():
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    base = ""
    if e and "22" in g and "24" in g:
        base = f"The IBJA national benchmark on {when} was ₹{_dl_inr(g['24'])} per gram for 24K and ₹{_dl_inr(g['22'])} per gram for 22K, before GST and making charges. "
    return base + "Delhi's most quoted local figure is the All India Sarafa Association rate for 99.9% gold, reported by PTI; the latest in our dated record is ₹1,34,300 per 10 g on 7 December 2026, with all taxes included. Check the live card on this page for a current figure."

_dl_sarafa = [("2 December 2026", 126700, None, 163500), ("3 December 2026", 128300, 1600, 166500), ("4 December 2026", 125500, -2800, 166500),
              ("5 December 2026", 131000, 5500, 166500), ("7 December 2026", 134300, 3300, 164300)]
_dl_rows = [[d, f"₹{_dl_inr(p)}", ("previous close" if c is None else f"{'+' if c > 0 else '−'}₹{_dl_inr(abs(c))}"), f"₹{_dl_inr(p / 10)}", f"₹{_dl_inr(s)}"] for d, p, c, s in _dl_sarafa]
_dl_cmp = [["3 December 2026", "₹1,28,300", "₹1,24,930", "₹1,14,440"], ["4 December 2026", "₹1,25,500", "₹1,27,700", "₹1,16,970"]]
_dl_bill = []
for _w in (5, 10, 20):
    _gv = 11831 * _w
    _mk = _gv * 0.12
    _gst = (_gv + _mk) * 0.03
    _dl_bill.append([f"{_w} g", f"₹{_dl_inr(_gv)}", f"₹{_dl_inr(_mk)}", f"₹{_dl_inr(_gst)}", f"₹{_dl_inr(_gv + _mk + _gst)}"])

guide("gold-rate-in-delhi-today", "Gold rate in Delhi today: Sarafa rates, GST and HUID", "Gold rate in Delhi",
      "Gold rate in Delhi today: recent All India Sarafa Association rates per 10 g, how Delhi compares with the IBJA benchmark, GST, making charges and HUID checks.",
      "bill", 8, live("INR", "Delhi") + _dl_ibja() + featured("gold-rate-in-delhi-today") + f'''
<p>The local gold rate in Delhi is most often quoted from the All India Sarafa Association, whose rate for 99.9% gold is reported each trading day by the Press Trust of India. The latest in our dated record is 7 December 2026, when that rate rose ₹3,300 to ₹1,34,300 per 10 grams, which is ₹13,430 per gram, with all taxes included. A jewellery bill in Delhi then adds a making charge, so check the shop's own board rate, its making charge and the HUID on every piece before you pay.</p>

<h2>Recent gold rates in Delhi</h2>
<p>The table records the Delhi rates for 99.9% gold that PTI reported between 2 and 7 December 2026, as published by the Free Press Journal and Asianet Newsable. PTI credited the 7 December figure to the All India Sarafa Association and the 3 and 4 December figures to local traders. The per gram column is worked out from the per 10 g figure. Silver is per kilogram; the <a href="/silver-price/inr/">silver rate today in India</a> gives the world price in rupees per gram, 10 grams and kilo, before duty and GST.</p>
{tbl(["Date", "99.9% gold per 10 g", "Change", "Per gram (calculated)", "Silver per kg"], _dl_rows, "Delhi gold and silver rates reported by PTI, 2 to 7 December 2026")}
<p>These are a dated record, not today's rate. PTI reported that wedding season buying lifted the rate on 7 December. For a live figure converted from the world price, use the card above or our <a href="/gold-price/inr/">gold price in India</a> page, and see the <a href="/gold-price/22k/">22K gold price</a> page for jewellery gold.</p>

<h2>Why the Delhi rate differs from the IBJA rate</h2>
<p>Two figures are quoted across India each day. The India Bullion and Jewellers Association (IBJA) publishes benchmark rates from Mumbai for 999, 995, 916, 750 and 585 gold, without GST. The Delhi figure reported by PTI is for 99.9% gold with all taxes included. The two are also taken at different times of day, so on a day when the world price moves sharply they can move in opposite directions. On 4 December 2026 the Delhi rate fell while IBJA's rate rose.</p>
{tbl(["Date", "Delhi 99.9% per 10 g (taxes included)", "IBJA 999 per 10 g", "IBJA 916 (22K) per 10 g"], _dl_cmp, "Delhi rate compared with IBJA benchmark rates, 3 and 4 December 2026")}
<p>The IBJA figures above are from Goodreturns, which reports them from the IBJA website, and are multiplied from the per gram rates. Retail rates also differ between Indian cities. Upstox lists local demand and supply, festivals, local levies, import duties and local jewellers' associations as the reasons, and notes that GST is the same across India. Our page on the <a href="/guides/gold-rate-in-mumbai-today/">gold rate in Mumbai</a> explains how IBJA sets its benchmark.</p>

<h2>What drives the rate in Delhi</h2>
<ul>
<li><strong>The world price in dollars.</strong> The rupee rate follows the international spot price. Our guide to the <a href="/guides/gold-spot-price-explained/">gold spot price</a> explains how that is set.</li>
<li><strong>The rupee.</strong> A weaker rupee raises the rupee price of the same ounce.</li>
<li><strong>Import duty.</strong> PTI reported that the government raised the import duty on gold from 6% to 15% with effect from 13 May 2026. The World Gold Council described it as the steepest increase on record.</li>
<li><strong>Local demand.</strong> Wedding and festival buying can lift local premiums for a time.</li>
</ul>

<h2>How a Delhi jewellery bill is built</h2>
<p>A bill has four parts: the net gold weight, the rate for the karat, the making charge and GST. The GST Council's guidance on gems and jewellery sets GST on gold at 3% and says it is charged on the total value of the jewellery, whether the making charge is shown separately or not. The 5% rate in the same guidance applies to job work done by a registered goldsmith for a jeweller, not to a retail bill. The table uses IBJA's 916 PM rate in its daily bullion report dated 11 December 2026, ₹1,18,308 per 10 g before GST (about ₹11,831 per gram), and an example making charge of 12%.</p>
{tbl(["Weight", "22K gold at ₹11,831/g", "Making at 12% (example)", "GST 3%", "Total"], _dl_bill, "Example 22K jewellery bills in Delhi at the 11 December 2026 IBJA rate")}
<p>A shop's own board rate may be above or below IBJA's, and making charges vary by design and by shop. Enter your quotes in the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and read <a href="/guides/gold-making-charges-explained/">making charges explained</a> before you compare shops.</p>

<h2>Delhi units: per 10 g, per gram and per tola</h2>
<p>Delhi rates are quoted per 10 grams, while some older family pieces are still weighed in tola. One tola is 11.6638 grams, as listed on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page. At the 7 December 2026 Delhi rate of ₹1,34,300 per 10 g, one tola of 99.9% gold works out to about ₹{_dl_inr(134300 / 10 * 11.6638)}. The <a href="/tools/gold-unit-converter/">unit converter</a> handles tola, grams and ounces, and our <a href="/guides/tola-to-grams/">tola to grams</a> guide explains the unit.</p>

<h2>Where Delhi buys gold</h2>
<p>Dariba Kalan in Chandni Chowk, Old Delhi, is the city's historic jewellery street. It dates from the 17th century, links Chandni Chowk to the Jama Masjid, and was known under Shah Jahan as a bazaar for precious stones and gold and silver jewellery. Wikipedia notes that most of its shops now sell costume jewellery, so do not assume that every shop on the street sells hallmarked gold. Wherever you buy in Delhi, the same checks apply: the karat, the HUID, the net weight, the making charge and the buy back terms.</p>

<h2>Check the hallmark and HUID</h2>
<p>The Press Information Bureau announced that from 1 April 2023 hallmarked gold jewellery and artefacts must carry a six digit alphanumeric HUID, and that pieces without one cannot be sold. A hallmark has three parts: the BIS logo, the purity grade such as 22K916, and the HUID. Enter the HUID in the BIS CARE app to see the purity, the jeweller and the hallmarking centre. Our guide on <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> walks through it, and <a href="/guides/what-is-916-gold/">what is 916 gold</a> explains the 22K mark.</p>

<h2>Paying and keeping the bill</h2>
<ul>
<li><strong>Cash limit.</strong> Under section 269ST of the Income-tax Act, 1961, a seller cannot receive ₹2 lakh or more in cash from one person for one transaction, so large bills are paid by card, UPI or bank transfer.</li>
<li><strong>The bill.</strong> It should list each piece with its net weight, karat, HUID, rate, making charge and GST.</li>
<li><strong>Buy back.</strong> Ask what the shop deducts when it buys back or exchanges its own jewellery. Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> shows how to compare offers.</li>
</ul>
<p>Our guide on <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> covers these checks in full. Duty and tax rates change with budgets and notifications, so confirm the current rates with the Central Board of Indirect Taxes and Customs before a large purchase.</p>''',
      faqs=[("What is the gold rate in Delhi today?", _dl_faq_rate()),
            ("Why is the Delhi gold rate different from Mumbai?", "The Delhi figure includes all taxes and is reported at a different time from IBJA's Mumbai benchmark, which excludes GST. Local demand, levies and jewellers' associations also cause differences between cities."),
            ("How much GST is charged on gold jewellery in Delhi?", "GST on gold jewellery is 3%, charged on the total value including the making charge, according to the GST Council's guidance: 1.5% central GST under Schedule V of Notification 1/2017-Central Tax (Rate) plus 1.5% state GST. The rate is the same across India."),
            ("What is the import duty on gold in India?", "PTI, Khaleej Times and Business Today reported that the duty was raised from 6% to 15% (10% basic customs duty plus 5% AIDC) with effect from 13 May 2026. Confirm the current rate with CBIC, as duties can change."),
            ("Is Dariba Kalan still a gold market?", "Dariba Kalan in Chandni Chowk is Delhi's historic jewellery street, but Wikipedia notes that most of its shops now sell costume jewellery. Check for a BIS hallmark and HUID wherever you buy.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("99.9%, 7 Dec 2026", "₹1,34,300 per 10 g"), ("GST on gold", "3%"), ("Import duty from May 2026", "15%")],
      date="2026-12-08", updated="2026-12-19",
      corrections=[("2026-12-19", "The page opened with the 7 December 2026 Delhi sarafa rate as if it were today's rate. It now opens with the latest dated IBJA national benchmark, and keeps the 2 to 7 December Delhi rates as a dated record.")],
      sources=[("IBJA: daily benchmark rates (excluding GST)", "https://www.ibjarates.com/"),
               ("Karnataka Commercial Taxes Department: Updated schedule of CGST rates on goods as on 31 March 2021, under Notification 1/2017-Central Tax (Rate) (Schedule V, 1.5%: headings 7108 and 7113)", "https://gst.kar.nic.in/Documents/General/GSTratescheduleforgoodsason31032021.pdf"),
               ("IBJA: Bullion Daily Report, 11 December 2026 (AM and PM rates, excluding GST)", "https://www.ibja.co/Upload/IBJA_Bullion%20Daily%20Report%20-%2011-12-2026.pdf"),
               ("Khaleej Times: India hikes gold import duty to 15% (13 May 2026)", "https://www.khaleejtimes.com/business/markets/indian-gold-silver-futures-jump-import-tariffs-raised"),
               ("Business Today: India hikes gold, silver import duty to 15% (13 May 2026)", "https://www.businesstoday.in/latest/economy/story/india-hikes-gold-silver-import-duty-to-15-to-curb-imports-but-industry-warns-grey-marketers-may-531170-2026-05-13")])
