def _ah_inr(n):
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


def _ah_ibja():
    """Latest IBJA national benchmark from src/static/data/local-rates.json via national_rate("inr") (kept current by A04);
    empty when no dated rate is held. Excludes GST and making charges."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ""
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest national benchmark: the India Bullion and Jewellers Association (IBJA) rate on {when} was ₹{_ah_inr(g["22"])} per gram '
            f'(₹{_ah_inr(g["22"] * 10)} per 10 g) for 22K (916) and ₹{_ah_inr(g["24"])} per gram (₹{_ah_inr(g["24"] * 10)} per 10 g) for 24K (999)</strong>{cite}, '
            'before GST and making charges. Ahmedabad shops start from the national market and set their own counter rates, as the dated Ahmedabad figures below show.</p>')


# Dated Ahmedabad rates reported in November and December 2026 (per 10 g, before GST and making charges).
_ah_rates = [("4 Nov 2026", "Upstox (Ahmedabad and Surat table)", 139650, 128010, 104738),
             ("8 Dec 2026", "The Open Press (Goodreturns city data)", 131000, 119990, 98180),
             ("17 Dec 2026, 19:39 IST", "The Open Press", 127690, 117050, 95780),
             ("17 Dec 2026, 20:51 IST", "All India Bullion reference rate", 129679, 118786, 97259)]
_ah_rows = [[d, s, f"₹{_ah_inr(a)}", f"₹{_ah_inr(b)}", f"₹{_ah_inr(c)}", f"₹{_ah_inr(b / 10)}"] for d, s, a, b, c in _ah_rates]

_ah_g22 = 11879  # All India Bullion, 17 Dec 2026: 22K ₹11,879 per gram
_ah_bill = []
for _w in (5, 10, 25, 50):
    _gv = _ah_g22 * _w
    _mk = _gv * 0.11
    _gst = (_gv + _mk) * 0.03
    _ah_bill.append([f"{_w} g", f"₹{_ah_inr(_gv)}", f"₹{_ah_inr(_mk)}", f"₹{_ah_inr(_gst)}", f"₹{_ah_inr(_gv + _mk + _gst)}"])

_ah_units = [["1 gram", "1 g", f"₹{_ah_inr(_ah_g22)}"],
             ["10 grams (the unit IBJA and newspapers quote)", "10 g", f"₹{_ah_inr(_ah_g22 * 10)}"],
             ["1 tola", "11.6638 g", f"₹{_ah_inr(_ah_g22 * 11.6638)}"],
             ["1 kilogram (bullion trade)", "1,000 g", f"₹{_ah_inr(_ah_g22 * 1000)}"]]

guide("gold-rate-in-ahmedabad-today", "Gold Rate in Ahmedabad Today: 22K, 24K per Gram, Manek Chowk", "Gold rate in Ahmedabad",
      "Gold rate in Ahmedabad today: 22K and 24K per gram and 10 g, dated Ahmedabad rates, Manek Chowk and its Choksi Mahajan, BIS Ahmedabad, GST.",
      "bill", 8, live("INR", "Ahmedabad") + _ah_ibja() + featured("gold-rate-in-ahmedabad-today") + f'''
<p><strong>All India Bullion gave Ahmedabad gold at ₹1,18,786 per 10 grams for 22K, which is ₹11,879 per gram, and ₹1,29,679 per 10 grams for 24K on the evening of 17 December 2026. A jeweller's bill adds a making charge and 3% GST to that rate.</strong> Another rate page gave ₹1,17,050 for 22K the same evening, so Ahmedabad quotes for one day can differ by about ₹1,700 per 10 grams: always ask the shop which rate it is using. Check the live card above for a current figure converted from the world price.</p>

<h2>Who sets the gold rate in Ahmedabad</h2>
<p>Ahmedabad has no single official board rate of the kind Kerala or Chennai publish. Shops start from the national bullion market, which follows the IBJA benchmark explained on our <a href="/guides/gold-rate-in-mumbai-today/">gold rate in Mumbai</a> page. Upstox reported in November 2026 that local jewellers usually reset their rates with the Ahmedabad bullion trade's morning rate rather than the national one. All India Bullion said on 17 December 2026 that its Ahmedabad rate stood ₹100 per 10 grams above Mumbai, a gap it put down to local transport, insurance and dealer margins.</p>
<p>Two trade bodies speak for the city's gold trade in the press:</p>
<ul>
<li><strong>Manek Chowk Choksi Mahajan.</strong> The guild of the old city bullion and jewellery traders. In November 2025 its general secretary, Hemant Choksi, told The Times of India that 14 and 18 carat jewellery was holding the market together while gold was near ₹1.26 lakh per 10 grams in Ahmedabad.</li>
<li><strong>Jewellers' Association of Ahmedabad (JAA).</strong> Its president in 2025, Jigar Soni, said in the same report that buyers had shifted towards bullion and coins. In May 2025 he asked for a fairer share of the India and UAE trade agreement's gold import quota, which lets up to 200 tonnes a year enter at a 1% duty concession but sets a turnover threshold that small Ahmedabad jewellers and bullion traders said kept them out.</li>
</ul>

<h2>Recent gold rates in Ahmedabad</h2>
<p>The table records Ahmedabad rates published in November and December 2026, per 10 grams and before GST and making charges. The 22K per gram column is the per 10 g figure divided by 10. These are a dated record, not today's rate.</p>
{tbl(["Date", "Source", "24K per 10 g", "22K per 10 g", "18K per 10 g", "22K per gram"], _ah_rows, "Ahmedabad gold rates reported in November and December 2026, before GST and making charges")}
<p>The two 17 December rows show how far published Ahmedabad rates can sit apart on the same day. All India Bullion, which works from Zaveri Bazar in Mumbai, describes its karat figures as reference rates derived from its 999 rate. For the live national figure, see the <a href="/gold-price/inr/">gold price in India</a> page.</p>

<h2>Grams, 10 grams and tola</h2>
<p>Ahmedabad shops price jewellery per gram, and newspapers quote per 10 grams. Older family buyers still talk in tola, 11.6638 grams. The table converts the All India Bullion 22K rate of 17 December 2026 into each unit, before GST and making charges.</p>
{tbl(["Unit", "Weight", "22K at ₹11,879 per gram"], _ah_units, "Ahmedabad 22K rate of 17 December 2026 in common units (example, before GST and making charges)")}
<p>See <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> for exact unit conversions.</p>

<h2>Manek Chowk, the old gold market</h2>
<p>Manek Chowk lies in the walled city of old Ahmedabad, near Bhadra Fort. It is named after Baba Maneknath, linked by tradition to the building of the fort under Ahmed Shah I in 1411. The square changes three times a day: a vegetable market in the morning, a bullion and jewellery market from about noon, and a street food market from around 9:30 in the evening. The Ahmedabad Stock Exchange, founded in 1894, worked from here until 1996.</p>
<p>Manek Chowk is where the city's wholesale gold trade and its Choksi Mahajan are based. In 2013 traders there told DNA that business had fallen as buyers moved to showrooms in newer parts of the city, and the president of the Ahmedabad Chokshi Mahajan said showroom making charges were at least 20% higher than theirs, with some Manek Chowk shops sometimes charging no making charge at all. Retail now spreads across the city, so compare a Manek Chowk quote with a showroom quote for the same weight and karat.</p>

<h2>Dhanteras in Ahmedabad</h2>
<p>Dhanteras is the busiest gold day of the year in Gujarat. Gujarat Samachar reported, from wholesale trade estimates, that about 150 kg of gold changed hands across Gujarat on Dhanteras 2026 (6 November), worth about ₹210 crore at the IBJA rate, and that Ahmedabad alone took 60 to 80 kg of it. Trade associations in Ahmedabad, Surat, Rajkot and Vadodara ran advance booking schemes before the day. Rates on and around Dhanteras are the same market rate as any other day; the difference is in queues, booking offers and making charge discounts.</p>

<h2>How an Ahmedabad jewellery bill is built</h2>
<p>A bill has four parts: net gold weight, the rate for the karat, the making charge and GST. GST on gold jewellery is 3% of the full value, including the making charge. Gujarat Samachar put making charges at typically 8% to 20% of the metal price in November 2026. The table uses the All India Bullion 22K rate of 17 December 2026 and an <strong>example</strong> making charge of 11%, the figure Upstox used in its Ahmedabad example; shops quote making charges as a percentage or per gram, and they vary by design.</p>
{tbl(["Weight", "22K gold at ₹11,879/g", "Making at 11% (example)", "GST 3%", "Total"], _ah_bill, "Example 22K jewellery bills at the Ahmedabad rate of 17 December 2026")}
<p>Put your own shop's figures into the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and see <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> for the full method.</p>

<h2>Hallmarks and the BIS offices in Ahmedabad</h2>
<p>Ahmedabad is a district where HUID hallmarking is mandatory, so gold jewellery sold there must carry the BIS logo, the purity grade (for example 22K916) and a six character HUID, and the jeweller must be registered with BIS. Enter the HUID in the BIS CARE app to see the jeweller's registration, the purity and the hallmarking centre that tested the piece. Our guide to <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> walks through it.</p>
<p>The Bureau of Indian Standards runs two branch offices in Ahmedabad under its Western Regional Office, both on the 3rd floor of Navjeevan Amrut Jayanti Bhawan, behind Gujarat Vidyapeeth, off Ashram Road, Usmanpura, Ahmedabad 380014. BIS lists hallmarking registrations and monitoring among the work of each:</p>
<ul>
<li><strong>Ahmedabad Branch Office I (AHBO-I)</strong>: Ahmedabad, Sabarkantha, Patan and Mahisagar districts; email ahbo1@bis.gov.in.</li>
<li><strong>Ahmedabad Branch Office II (AHBO-II)</strong>: Mehsana, Gandhinagar, Anand, Kheda, Panchmahal, Aravalli, Dahod, Banaskantha, Vadodara and Narmada; email ahbo-2@bis.gov.in.</li>
</ul>
<p>South Gujarat, including Surat, is served by the BIS Surat Branch Office. A complaint about a hallmarked piece that fails its purity goes to BIS.</p>

<h2>Paying and selling</h2>
<ul>
<li><strong>Payment.</strong> Indian tax law bars a jeweller from taking ₹2 lakh or more in cash from one customer for one transaction, and asks for PAN above that, so large purchases are paid by card, UPI or bank transfer; see <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> for the bill checks.</li>
<li><strong>Selling or exchanging.</strong> Ask what the shop deducts when it buys back its own jewellery, and whether the deduction differs for cash and for exchange against new pieces. Work out the gold value at the live rate first.</li>
<li><strong>Tax on selling.</strong> Gains on gold held longer than 24 months are taxed at 12.5% as long term capital gains; see <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">how to pay tax on selling gold in India</a>.</li>
<li><strong>Coming from abroad.</strong> Many Gujarati families bring gold from the Gulf and beyond. Allowances and duty are in <a href="/guides/bringing-gold-to-india-from-abroad/">how much gold you can bring to India</a>.</li>
</ul>
<p>Tax and duty rates change with budgets, so confirm current rates with CBIC and the Income Tax Department. Other Indian city pages: <a href="/guides/gold-rate-in-mumbai-today/">Mumbai</a>, <a href="/guides/gold-rate-in-delhi-today/">Delhi</a>, <a href="/guides/gold-rate-in-bangalore-today/">Bangalore</a>, <a href="/guides/gold-rate-in-pune-today/">Pune</a>, <a href="/guides/gold-rate-in-jaipur-today/">Jaipur</a>, <a href="/guides/gold-rate-in-hyderabad-today/">Hyderabad</a> and <a href="/guides/gold-rate-in-chennai-today/">Chennai</a>.</p>''',
      faqs=[("What was the 22K gold rate in Ahmedabad on 17 December 2026?", "All India Bullion gave ₹1,18,786 per 10 grams, about ₹11,879 per gram, for 22K and ₹1,29,679 per 10 grams for 24K, before GST and making charges. Another rate page gave ₹1,17,050 for 22K the same evening."),
            ("Is gold cheaper in Ahmedabad than in Mumbai?", "Not usually. All India Bullion put its Ahmedabad rate ₹100 per 10 grams above Mumbai on 17 December 2026, because of transport, insurance and dealer margins. Making charges matter far more to the final bill."),
            ("Where is the main gold market in Ahmedabad?", "Manek Chowk in the old walled city, near Bhadra Fort. It works as a bullion and jewellery market from about noon and becomes a street food market at night. Its traders' guild is the Manek Chowk Choksi Mahajan."),
            ("How much gold does Ahmedabad buy on Dhanteras?", "Gujarat Samachar reported, from wholesale trade estimates, that Ahmedabad bought 60 to 80 kg of the roughly 150 kg traded across Gujarat on Dhanteras 2026.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("22K, 17 Dec 2026", "₹11,879 per gram"), ("GST on gold", "3%"), ("1 tola", "11.6638 grams")],
      date="2026-12-18",
      updated="2026-12-19",
      corrections=[("2026-12-19", "The opening said two Ahmedabad 22K quotes of 17 December 2026 differed by about ₹1,000 per 10 grams. The quotes were ₹1,18,786 and ₹1,17,050, a gap of ₹1,736, so it now says about ₹1,700.")],
      sources=[("All India Bullion: Gold rate today in Ahmedabad (17 December 2026, 20:51 IST)", "https://allindiabullion.com/gold-rate/gujarat/ahmedabad"),
               ("The Open Press: Gold rate today in Ahmedabad, 17 December 2026", "https://theopenpress.in/article/gold-rate-today-ahmedabad-17-december-2026"),
               ("The Open Press: Gold rate today in Ahmedabad, 8 December 2026", "https://theopenpress.in/article/gold-rate-today-ahmedabad-december-2026"),
               ("Upstox: Gold rates in Ahmedabad and Surat on 4 November 2026", "https://upstox.com/news/personal-finance/commodities/gold-rates-in-ahmedabad-surat-on-november-4-prices-rise-before-dhanteras-and-diwali-2026/article-202988/"),
               ("Gujarat Samachar: Dhanteras gold rush, Gujarat buys 150 kg, Ahmedabad up to 80 kg (6 November 2026)", "https://english.gujaratsamachar.com/news/business/dhanteras-gold-rush-gujarat-buys-150-kg-worth-indian-rupee210-crore-ahmedabad-alone-takes-up-to-80-kg-16610140801"),
               ("Art of Jewellery, from The Times of India: Demand for gold jewellery drops 31% in Q3 (24 November 2025)", "https://artofjewellery.com/NewsMore?id=750"),
               ("Art of Jewellery, from The Times of India: Ahmedabad jewellers seek transparency in gold TRQ allocation (26 May 2025)", "https://artofjewellery.com/NewsMore?id=348"),
               ("DNA: Ahmedabad, glitter's there, but the gold is missing (26 November 2013)", "https://www.dnaindia.com/ahmedabad/report-ahmedabad-glitter-s-there-but-the-gold-is-missing-1912316"),
               ("Wikipedia: Manek Chowk (Ahmedabad), read 18 December 2026", "https://en.wikipedia.org/wiki/Manek_Chowk_(Ahmedabad)"),
               ("Bureau of Indian Standards: Ahmedabad Branch Office I", "https://www.bis.gov.in/ahbo1"),
               ("Bureau of Indian Standards: Ahmedabad Branch Office II", "https://www.bis.gov.in/ahbo2/?lang=en"),
               ("Bureau of Indian Standards: Surat Branch Office", "https://www.bis.gov.in/subo/?lang=en"),
               ("TAXAJ: GST on gold jewellery in Ahmedabad, Manek Chowk (1 December 2026)", "https://www.taxaj.com/learn/gold-jewellery-ahmedabad-manek-chowk-gst/")])
