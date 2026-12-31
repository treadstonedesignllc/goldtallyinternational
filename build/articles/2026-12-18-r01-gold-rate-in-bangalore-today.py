def _bl_inr(n):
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


def _bl_ibja():
    """Latest IBJA national benchmark from src/static/data/local-rates.json via national_rate("inr") (kept current by A04);
    empty when no dated rate is held. Excludes GST and making charges."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ""
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest national benchmark: the India Bullion and Jewellers Association (IBJA) rate on {when} was ₹{_bl_inr(g["22"])} per gram '
            f'(₹{_bl_inr(g["22"] * 10)} per 10 g) for 22K (916) and ₹{_bl_inr(g["24"])} per gram (₹{_bl_inr(g["24"] * 10)} per 10 g) for 24K (999)</strong>{cite}, '
            'before GST and making charges. Bangalore shops quote close to the national market but set their own board rates, as the dated Bangalore figures below show.</p>')


# Dated Bangalore rates reported in December 2026 (per 10 g, before GST and making charges).
_bl_rates = [("7 Dec 2026 (previous day's close)", "The Hans India", 130860, 119950, 98140),
             ("8 Dec 2026, 11:20 IST", "IIFL, from All India Bullion data", 129900, 119075, 97425),
             ("10 Dec 2026 (previous day's close)", "The Hans India", 131080, 120250, 98390)]
_bl_rows = [[d, s, f"₹{_bl_inr(a)}", f"₹{_bl_inr(b)}", f"₹{_bl_inr(c)}", f"₹{_bl_inr(b / 10)}"] for d, s, a, b, c in _bl_rates]

_bl_g22 = 12025  # The Hans India, 10 Dec 2026: 22K ₹1,20,250 per 10 g
_bl_bill = []
for _w in (4, 8, 20, 40):
    _gv = _bl_g22 * _w
    _mk = _gv * 0.12
    _gst = (_gv + _mk) * 0.03
    _bl_bill.append([f"{_w} g", f"₹{_bl_inr(_gv)}", f"₹{_bl_inr(_mk)}", f"₹{_bl_inr(_gst)}", f"₹{_bl_inr(_gv + _mk + _gst)}"])

_bl_units = [["1 gram", "1 g", f"₹{_bl_inr(_bl_g22)}"], ["8 grams (one sovereign, often called a pavan)", "8 g", f"₹{_bl_inr(_bl_g22 * 8)}"],
             ["10 grams (the unit IBJA and newspapers quote)", "10 g", f"₹{_bl_inr(_bl_g22 * 10)}"],
             ["1 tola", "11.6638 g", f"₹{_bl_inr(_bl_g22 * 11.6638)}"]]

guide("gold-rate-in-bangalore-today", "Gold Rate in Bangalore Today: 22K, 24K per Gram, JAB Rate", "Gold rate in Bangalore",
      "Gold rate in Bangalore today: 22K and 24K per gram and 10 g, the Jewellers' Association Bengaluru rate, Jayanagar and Nagarthpete markets, GST, HUID.",
      "bill", 8, live("INR", "Bangalore") + _bl_ibja() + featured("gold-rate-in-bangalore-today") + f'''
<p><strong>The Hans India reported Bangalore (Bengaluru) gold at ₹1,20,250 per 10 grams for 22K, which is ₹12,025 per gram, and ₹1,31,080 per 10 grams for 24K in its rates of 10 December 2026, quoting the previous day's close. A jeweller's bill adds a making charge and 3% GST to that rate.</strong> The local reference is the daily rate of the Jewellers' Association Bengaluru (JAB), which has asked buyers to rely on its rate rather than on rates that individual shops publish. Check the live card above for a current figure converted from the world price.</p>

<h2>Who sets the gold rate in Bangalore</h2>
<p>The Jewellers' Association Bengaluru (JAB) calls itself Karnataka's oldest gold and precious metal trade body, with members among the city's main manufacturers and sellers. In November 2025 its president, Chetan Kumar Mehta, told The Hans India that some outlets were publishing "their own arbitrary rates", which confused buyers, and the association urged the public to rely only on its official daily rates for gold. JAB gave two public numbers for its rate: 080 41276222 and 080 22211037. The same report said JAB had asked the Karnataka government for land for a dedicated jewellery park in Bengaluru.</p>
<p>The JAB rate follows the national market. Nationally, most quotes start from the India Bullion and Jewellers Association (IBJA) benchmark, which our <a href="/guides/gold-rate-in-mumbai-today/">gold rate in Mumbai</a> page explains. Bangalore newspaper and rate site figures for the same day can differ by a few hundred rupees per 10 grams, so ask the shop which rate it is using.</p>

<h2>Recent gold rates in Bangalore</h2>
<p>The table records Bangalore rates published in December 2026, per 10 grams and before GST and making charges. The Hans India publishes the previous day's closing rates each morning; IIFL quoted All India Bullion data during the trading day. The 22K per gram column is the per 10 g figure divided by 10. These are a dated record, not today's rate.</p>
{tbl(["Date", "Source", "24K per 10 g", "22K per 10 g", "18K per 10 g", "22K per gram"], _bl_rows, "Bangalore gold rates reported in December 2026, before GST and making charges")}
<p>The Hans India gave the same figures for Bengaluru and Chennai on both dates, which shows how closely the two southern markets track each other; our <a href="/guides/gold-rate-in-chennai-today/">gold rate in Chennai</a> page covers that city's own association rate. For the live national figure, see the <a href="/gold-price/inr/">gold price in India</a> page.</p>

<h2>Grams, sovereigns and tola</h2>
<p>Bangalore shops price jewellery per gram, and newspapers quote per 10 grams. Across South India gold is also counted in sovereigns, or pavan, of 8 grams; our <a href="/guides/gold-rate-in-kerala-today/">Kerala</a> page uses that unit. Older buyers sometimes use the tola of 11.6638 grams. The table converts The Hans India 22K rate of 10 December 2026 into each unit, before GST and making charges.</p>
{tbl(["Unit", "Weight", "22K at ₹12,025 per gram"], _bl_units, "Bangalore 22K rate of 10 December 2026 in common units (example, before GST and making charges)")}
<p>See <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> for exact unit conversions.</p>

<h2>Where people buy gold in Bangalore</h2>
<ul>
<li><strong>Nagarthpete and Avenue Road (the Pete).</strong> The old market area west of the city centre. Citizen Matters described Nagarthpete as full of shops displaying gold and silver ornaments, home to Raja Market and its goldsmiths, and noted that "Nagarta" is the name of a community of jewellery traders. Walking down Chickpete road towards Avenue Road, cloth and saree shops give way to jewellery. That report dates from 2008, so check the shops that trade there now.</li>
<li><strong>Jayanagar, 11th Main.</strong> A Deccan Herald column of September 2025 described 11th Main in Jayanagar 4th Block (Aurobindo Marg) and the lanes off it as home to more than a hundred jewellery stores, after buying moved from the old Pete, Commercial Street and MG Road around the turn of the millennium.</li>
<li><strong>Commercial Street and MG Road.</strong> The same column names them as the older Cantonment centres for gold, silver and platinum before Jayanagar grew.</li>
</ul>
<p>Rates between neighbouring shops are usually close. Making charges, wastage, stone weight and buy back terms are where quotes differ most, so compare those in writing.</p>

<h2>How a Bangalore jewellery bill is built</h2>
<p>A bill has four parts: net gold weight, the rate for the karat, the making charge and GST. The Central Board of Indirect Taxes and Customs applies 3% GST to the full value of gold jewellery, including the making charge. The table uses The Hans India 22K rate of 10 December 2026 and an <strong>example</strong> making charge of 12% of the gold value; shops quote making charges as a percentage or per gram, and they vary widely by design.</p>
{tbl(["Weight", "22K gold at ₹12,025/g", "Making at 12% (example)", "GST 3%", "Total"], _bl_bill, "Example 22K jewellery bills at the Bangalore rate of 10 December 2026")}
<p>Put your own shop's figures into the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and see <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> for the full method.</p>

<h2>Hallmarks and the BIS office in Bangalore</h2>
<p>Hallmarked gold jewellery in India must carry three marks: the BIS logo, the purity grade (for example 22K916) and a six character HUID. Enter the HUID in the BIS CARE app to see the jeweller's registration, the purity and the hallmarking centre that tested the piece. Our guide to <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> walks through it.</p>
<p>The Bureau of Indian Standards runs a Bengaluru Branch Office (BNBO) under its Southern Regional Office. BIS states that the office looks after product certification, the hallmarking scheme and enforcement complaints in Karnataka. Its address is in the Peenya Industrial Area, First Stage, Bangalore to Tumkur Road, Bengaluru 560058, and its email is bnbo@bis.gov.in. Complaints about a hallmarked piece that fails its purity go to BIS.</p>

<h2>Karnataka and gold mining</h2>
<p>Karnataka is the only Indian state with significant gold mining. According to the World Gold Council, the Kolar Gold Fields in Kolar district produced more than 800 tonnes over 120 years before closing in 2001, and the Hutti mine in Raichur district, owned by the Government of Karnataka through Hutti Gold Mines Company Limited, had produced some 84 tonnes by 2020. A May 2026 report put Hutti's output at roughly 1.5 to 2 tonnes a year and said it sells its gold as dore bars to refiners at IBJA weekly average rates. That is a tiny share of India's demand, so the Bangalore price is set by imports, the world price, the rupee and India's import duty, not by local mining. Owning shares in a gold miner is not the same as owning the metal; <a href="/guides/how-to-understand-gold-mining-stocks/">gold mining stocks vs gold</a> explains why a miner's costs and debts move its share price.</p>

<h2>Paying and selling</h2>
<ul>
<li><strong>Payment.</strong> Large purchases are usually paid by card, UPI or bank transfer, because Indian tax law limits cash receipts of ₹2 lakh or more; see <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> for the rule and the bill checks.</li>
<li><strong>Hallmark.</strong> Since 1 April 2023 a jeweller may only sell hallmarked gold jewellery that carries a six character HUID. Enter it in the free BIS CARE app and match the jeweller, purity and item type to the piece and the bill; see <a href="/guides/check-bis-hallmark-huid/">how to check a BIS hallmark and HUID</a>, also <a href="/hi/guides/check-bis-hallmark-huid/" hreflang="hi">in Hindi</a>.</li>
<li><strong>Selling or exchanging.</strong> Ask what the shop deducts when it buys back its own jewellery, and whether the deduction is different for cash and for exchange against new jewellery. Work out the gold value at the live rate first; <a href="/guides/selling-gold-in-india/">selling gold in India</a> explains how buyers test, weigh and deduct.</li>
<li><strong>Coming from abroad.</strong> Many Bangalore families bring gold from the Gulf. Allowances and duty are in <a href="/guides/bringing-gold-to-india-from-abroad/">how much gold you can bring to India</a>.</li>
<li><strong>Keeping it at home.</strong> No law caps the gold a family keeps at home; the 500 g, 250 g and 100 g figures are income tax search limits, explained in <a href="/guides/how-much-gold-can-you-keep-at-home-in-india/">how much gold you can keep at home in India</a>.</li>
</ul>
<p>Tax and duty rates change with budgets, so confirm current rates with CBIC and the Income Tax Department. Other Indian city pages: <a href="/guides/gold-rate-in-hyderabad-today/">Hyderabad</a>, <a href="/guides/gold-rate-in-kerala-today/">Kerala</a>, <a href="/guides/gold-rate-in-delhi-today/">Delhi</a>, <a href="/guides/gold-rate-in-ahmedabad-today/">Ahmedabad</a> and <a href="/guides/gold-rate-in-kolkata-today/">Kolkata</a>.</p>''',
      faqs=[("Who decides the gold rate in Bangalore?", "The Jewellers' Association Bengaluru (JAB) publishes a daily rate and has asked buyers to rely on it rather than on rates individual shops publish. It follows the national IBJA benchmark. Shops then add making charges and 3% GST."),
            ("What was the 22K gold rate in Bangalore on 10 December 2026?", "The Hans India reported ₹1,20,250 per 10 grams, about ₹12,025 per gram, for 22K and ₹1,31,080 per 10 grams for 24K, quoting the previous day's close, before GST and making charges."),
            ("Is the gold rate the same in Bangalore and Chennai?", "Usually very close. The Hans India gave identical Bengaluru and Chennai rates on 7 and 10 December 2026, but each city's association sets its own rate, so they can differ on some days."),
            ("Where is the main gold market in Bangalore?", "The old market is Nagarthpete and Avenue Road, near Chickpete, with Raja Market's goldsmiths. Jayanagar 11th Main, with more than a hundred jewellery stores, is the largest newer cluster.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("22K, 10 Dec 2026", "₹12,025 per gram"), ("GST on gold", "3%"), ("1 sovereign (pavan)", "8 grams")],
      date="2026-12-18",
      sources=[("Karnataka Commercial Taxes Department: Updated schedule of CGST rates on goods as on 31 March 2021, under Notification 1/2017-Central Tax (Rate) (Schedule V, 1.5% central GST: headings 7108 and 7113)", "https://gst.kar.nic.in/Documents/General/GSTratescheduleforgoodsason31032021.pdf"),
               ("The Hans India: JAB asserts authority on gold rates, push for exclusive jewellery park (1 November 2025)", "https://www.thehansindia.com/news/cities/bengaluru/jab-asserts-authority-on-gold-rates-push-for-exclusive-jewellery-park-1019477"),
               ("The Hans India: Gold and silver rates today, 10 Dec 2026, Bengaluru and Chennai", "https://www.thehansindia.com/business/market-compass/gold-and-silver-rates-today-10-dec-2026-surges-in-bengaluru-and-chennai-check-gold-prices-of-18k-22k-24k-1150086"),
               ("The Hans India: Gold and silver rates today, 7 Dec 2026, Bengaluru and Chennai", "https://www.thehansindia.com/amp/business/market-compass/gold-and-silver-rates-today-7-dec-2026-slashes-in-bengaluru-and-chennai-check-gold-prices-of-18k-22k-24k-1149173"),
               ("IIFL: Bengaluru gold rate today, 8 December 2026 (All India Bullion data)", "https://www.iifl.com/news/personal-finance/bengaluru-gold-rate-today-129900-24k-gold-8-december"),
               ("Bureau of Indian Standards: Bengaluru Branch Office", "https://www.bis.gov.in/branches/southern-region-office/bengaluru-branch-office"),
               ("Bureau of Indian Standards: Who we are, BNBO", "https://www.bis.gov.in/who-we-are-bnbo/?lang=en"),
               ("Deccan Herald: The jewels of Jayanagar (15 September 2025)", "https://www.deccanherald.com/opinion/the-jewels-of-jayanagar-3727675"),
               ("Citizen Matters: Old world charm, old world prices (Chickpete and Nagarthpete, 6 October 2008)", "https://citizenmatters.in/500-bangalore-chickpete-shopping/"),
               ("World Gold Council: Gold mining in India (17 March 2022)", "https://www.gold.org/goldhub/research/gold-mining-in-india-gold-market-series"),
               ("Drishti IAS: Hutti Gold Mines (26 May 2026)", "https://www.drishtiias.com/daily-updates/daily-news-analysis/hutti-gold-mines/print_manually")])
