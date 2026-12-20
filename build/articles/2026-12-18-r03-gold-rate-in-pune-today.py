def _pn_inr(n):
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


def _pn_ibja():
    """Latest IBJA national benchmark from src/static/data/local-rates.json via national_rate("inr") (kept current by A04);
    empty when no dated rate is held. Excludes GST and making charges."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ""
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest national benchmark: the India Bullion and Jewellers Association (IBJA) rate on {when} was ₹{_pn_inr(g["22"])} per gram '
            f'(₹{_pn_inr(g["22"] * 10)} per 10 g) for 22K (916) and ₹{_pn_inr(g["24"])} per gram (₹{_pn_inr(g["24"] * 10)} per 10 g) for 24K (999)</strong>{cite}, '
            'before GST and making charges. Pune shops start from the national market and set their own counter rates, as the dated Pune figures below show.</p>')


# Dated Pune rates reported in December 2026 (per 10 g; the All India Bullion row appears to include 3% GST, see the text).
# IBJA national closing rate of 17 Dec 2026 (The Open Press, read 20 Dec 2026; excludes GST and making charges), per 10 g.
_pn_ibja17 = (125548, 115002, 94161)
_pn_rates = [("9 Dec 2026", "Pune City Live", 131030, 120110, 98270),
             ("12 Dec 2026, 16:28 IST", "The Open Press", 127750, 117104, 95813),
             ("16 Dec 2026, 08:16 IST", "The Open Press", 127900, 117240, 95920),
             ("18 Dec 2026", "Goodreturns", 127370, 116750, 95530),
             ("18 Dec 2026, 23:20 IST", "All India Bullion reference rate (appears to include 3% GST)", 129344, 118479, 97008)]
_pn_rows = [[d, s, f"₹{_pn_inr(a)}", f"₹{_pn_inr(b)}", f"₹{_pn_inr(c)}", f"₹{_pn_inr(b / 10)}"] for d, s, a, b, c in _pn_rates]

_pn_g22 = 11500  # IBJA closing rate, 17 Dec 2026: 22K (916) ₹11,500.20 per gram, excludes GST (A44 correction 20 Dec 2026)
_pn_bill = []
for _w in (5, 10, 20, 40):
    _gv = _pn_g22 * _w
    _mk = _gv * 0.10
    _gst = (_gv + _mk) * 0.03
    _pn_bill.append([f"{_w} g", f"₹{_pn_inr(_gv)}", f"₹{_pn_inr(_mk)}", f"₹{_pn_inr(_gst)}", f"₹{_pn_inr(_gv + _mk + _gst)}"])

# Free Press Journal, 6 Nov 2026 (Dhanteras): Ranka Jewellers, Kothrud, rate and "sale rate" per 10 g.
_pn_dh = [["24K coin or vedhani", 141000, 145230], ["22K", 130400, 134312]]
_pn_dh_rows = [[n, f"₹{_pn_inr(a)}", f"₹{_pn_inr(b)}", f"₹{_pn_inr(b - a)} ({(b - a) / a * 100:.0f}%)"] for n, a, b in _pn_dh]

guide("gold-rate-in-pune-today", "Gold Rate in Pune Today: 22K, 24K per Gram, Laxmi Road", "Gold rate in Pune",
      "Gold rate in Pune today: 22K and 24K per gram and 10 g, dated Pune rates, Laxmi Road and Ravivar Peth, the Pune Saraf Association, vedhani, BIS Pune.",
      "bill", 8, live("INR", "Pune") + _pn_ibja() + featured("gold-rate-in-pune-today") + f'''
<p><strong>Goodreturns gave Pune 22K gold at ₹1,16,750 per 10 grams, which is ₹11,675 per gram, and 24K at ₹1,27,370 per 10 grams on 18 December 2026, before GST and making charges. The national IBJA closing rate on 17 December 2026 was ₹1,15,002 per 10 grams for 22K, also before GST. A Pune jeweller's bill adds a making charge and 3% GST to the gold value.</strong> All India Bullion gave ₹1,18,479 for 22K at 23:20 IST on 18 December, about 3% above the IBJA rate, which suggests its figure already includes GST: ask the shop whether a rate it quotes is before or after GST. Check the live card above for a current figure converted from the world price.</p>

<h2>Who sets the gold rate in Pune</h2>
<p>Pune has no single official daily board rate of the kind Kerala or Chennai publish. Shops start from the national bullion market, which follows the IBJA benchmark explained on our <a href="/guides/gold-rate-in-mumbai-today/">gold rate in Mumbai</a> page, and add their own margin. All India Bullion, which quotes from Zaveri Bazar in Mumbai, put Pune 24K just ₹40 per 10 grams above Mumbai on 18 December 2026 and said a city price differs by the local premium a dealer applies there.</p>
<p>The city's trade body is the <strong>Pune Saraf Association</strong> (saraf is the Marathi and Hindi word for a gold dealer). In October 2024 it re-elected Fatehchand Ranka as president for his eighth term in a row, with Abhay Gadgil as vice president, The Bridge Chronicle reported. The association publishes a quarterly magazine, Suvarnapatra, and runs seminars for members on hallmarking, HUID, GST and anti money laundering rules. Its president is the voice reporters quote on Pune festival demand.</p>

<h2>Recent gold rates in Pune</h2>
<p>The table records Pune rates published in December 2026, per 10 grams and before making charges. All rows except All India Bullion are stated before GST. The 22K per gram column is the per 10 g figure divided by 10. These are a dated record, not today's rate.</p>
{tbl(["Date", "Source", "24K per 10 g", "22K per 10 g", "18K per 10 g", "22K per gram"], _pn_rows, "Pune gold rates reported in December 2026, before making charges")}
<p>The two 18 December rows sit about ₹1,700 per 10 grams apart, and most of that gap is tax. The IBJA national closing rate on 17 December 2026 was ₹{_pn_inr(_pn_ibja17[0])} for 24K and ₹{_pn_inr(_pn_ibja17[1])} for 22K per 10 grams, excluding GST and making charges, as The Open Press reported. The All India Bullion figures are about 3.0% above those IBJA rates for both 24K and 22K, so we treat them as GST-inclusive. All India Bullion describes its figures as reference rates built from the international price plus the local premium. For the live national figure, see the <a href="/gold-price/inr/">gold price in India</a> page.</p>

<h2>Vedhani and the "sale rate" on a Pune counter</h2>
<p>Pune counters list small 24K coins and pieces as <strong>vedhani</strong> (वेढणी), the Marathi word used alongside "coin" on local rate boards. Many counters quote two figures: the rate, and a "sale rate" that already includes 3% GST. On Dhanteras, 6 November 2026, Ranka Jewellers in Kothrud quoted the figures below to the Free Press Journal, with a making charge of ₹8 per gram on coins and chips.</p>
{tbl(["Item, per 10 g", "Rate", "Sale rate", "Difference"], _pn_dh_rows, "Pune counter rates on Dhanteras, 6 November 2026 (Free Press Journal): the sale rate is the rate plus 3% GST")}
<p>The difference in both rows is exactly 3%, the GST on gold. When you compare Pune shops, compare like with like: a rate before GST against a rate before GST. The same jeweller said buyers that Dhanteras wanted 9K and 14K lightweight jewellery, temple jewellery, mangalsutras and necklaces, and that rates were the lowest in nine months after gold had reached ₹1.8 lakh per 10 grams in January. Older buyers also still use the tola, 11.6638 grams; at the IBJA 22K closing rate of 17 December 2026, one tola of 22K was worth ₹{_pn_inr(_pn_g22 * 11.6638)} before GST and making charges. See <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> for exact unit conversions.</p>

<h2>Laxmi Road and Ravivar Peth, the old gold market</h2>
<p>Pune's traditional gold trade sits in the old city, in the lanes of Ravivar Peth around Sonya Maruti Chowk and along Laxmi Road through Narayan and Sadashiv Peth. P. N. Gadgil &amp; Sons, which dates its business to 29 November 1832 in Sangli, says the traditional market was confined to the Sonya Maruti Chowk area of Ravivar Peth when the family moved to Pune in 1958 and opened its first showroom on Laxmi Road. Laxmi Road became the city's jewellery street; P. N. Gadgil &amp; Sons opened a new 5,000 square foot showroom there, at Saraswati Sadan near Kunte Chowk, on 30 March 2025.</p>
<p>On Gudi Padwa, the Marathi new year and one of Maharashtra's main gold buying days, The Bridge Chronicle found jewellery shops on Laxmi Road, Kumthekar Road, Tulshibaug, Appa Balwant Chowk, Sonya Maruti Chowk, Deccan and Kothrud packed through the day in March 2025. Retail now also spreads to showrooms in Kothrud, Aundh, Camp, Hadapsar and Pimpri-Chinchwad, so compare an old city quote with a showroom quote for the same weight and karat.</p>

<h2>How a Pune jewellery bill is built</h2>
<p>A bill has four parts: net gold weight, the rate for the karat, the making charge and GST. GST on gold jewellery is 3% of the full value, including the making charge. Pune City Live put Pune making charges at typically 8% to 18% in December 2026, and coins and vedhani carry much lower charges. The table uses the IBJA 22K closing rate of 17 December 2026, which excludes GST, and an <strong>example</strong> making charge of 10%; shops quote making charges as a percentage or per gram, and they vary by design.</p>
{tbl(["Weight", "22K gold at ₹11,500/g", "Making at 10% (example)", "GST 3%", "Total"], _pn_bill, "Example 22K jewellery bills at the IBJA 22K closing rate of 17 December 2026")}
<p>Put your own shop's figures into the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and see <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> for the full method.</p>

<h2>Hallmarks and the BIS Pune Branch Office</h2>
<p>Pune is a district where HUID hallmarking is mandatory, so gold jewellery sold there must carry the BIS logo, the purity grade (for example 22K916) and a six character HUID, and the jeweller must be registered with BIS. Enter the HUID in the BIS CARE app to see the jeweller's registration, the purity and the hallmarking centre that tested the piece. Our guide to <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> walks through it.</p>
<p>The Bureau of Indian Standards Pune Branch Office (PNBO), under the Western Regional Office, looks after product certification and hallmarking. It is at 657 to 660, MAIDC Building, Market Yard, Gultekdi, Pune 411037 (email pnbo@bis.gov.in, phone 020 24274803). BIS lists Pune, Ahmednagar, Aurangabad, Beed, Kolhapur, Latur, Osmanabad, Sangli, Satara and Solapur districts under this office. A complaint about a hallmarked piece that fails its purity goes to BIS.</p>

<h2>Paying and selling</h2>
<ul>
<li><strong>Payment.</strong> Indian tax law bars a jeweller from taking ₹2 lakh or more in cash from one customer for one transaction, so large purchases are paid by card, UPI or bank transfer; see <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> for the bill checks.</li>
<li><strong>Selling or exchanging.</strong> Ask what the shop deducts when it buys back its own jewellery, and whether the deduction differs for cash and for exchange against new pieces. Work out the gold value at the live rate first.</li>
<li><strong>Tax on selling.</strong> Gains on gold held longer than 24 months are taxed at 12.5% as long term capital gains; see <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">how to pay tax on selling gold in India</a>.</li>
<li><strong>Coming from abroad.</strong> Allowances and duty for gold brought home from the Gulf and elsewhere are in <a href="/guides/bringing-gold-to-india-from-abroad/">how much gold you can bring to India</a>.</li>
</ul>
<p>Tax and duty rates change with budgets, so confirm current rates with CBIC and the Income Tax Department. Other Indian city pages: <a href="/guides/gold-rate-in-mumbai-today/">Mumbai</a>, <a href="/guides/gold-rate-in-ahmedabad-today/">Ahmedabad</a>, <a href="/guides/gold-rate-in-jaipur-today/">Jaipur</a>, <a href="/guides/gold-rate-in-bangalore-today/">Bangalore</a>, <a href="/guides/gold-rate-in-hyderabad-today/">Hyderabad</a> and <a href="/guides/gold-rate-in-delhi-today/">Delhi</a>.</p>''',
      faqs=[("What was the 22K gold rate in Pune on 18 December 2026?", "Goodreturns gave ₹1,16,750 per 10 grams, about ₹11,675 per gram, for 22K and ₹1,27,370 per 10 grams for 24K, before GST and making charges. All India Bullion gave ₹1,18,479 for 22K, a figure about 3% higher that appears to include GST."),
            ("Is gold cheaper in Pune than in Mumbai?", "Hardly different. All India Bullion put Pune 24K only ₹40 per 10 grams above Mumbai on 18 December 2026. Making charges matter far more to the final bill."),
            ("What is vedhani?", "The Marathi word Pune counters use, alongside coin, for small 24K gold pieces. They carry a far lower making charge than jewellery; one Kothrud jeweller charged ₹8 per gram on coins and chips on Dhanteras 2026."),
            ("Where is the main gold market in Pune?", "Laxmi Road and the lanes of Ravivar Peth around Sonya Maruti Chowk in the old city. The city's trade body is the Pune Saraf Association.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("22K, 18 Dec 2026", "₹11,675 per gram"), ("GST on gold", "3%"), ("Pune vs Mumbai, 24K", "+₹40 per 10 g")],
      date="2026-12-18", updated="2026-12-20",
      corrections=[("2026-12-20", "The lead, the bill table, the tola figure and the first FAQ used the All India Bullion rate of 18 December 2026 as a rate before GST. Those figures sit about 3% above the IBJA rate, which excludes GST, so they appear to include GST already and the bill table counted GST twice. The bill table and tola figure now use the IBJA 22K closing rate of 17 December 2026 (₹11,500 per gram), and the All India Bullion row is labelled as appearing to include GST.")],
      sources=[("The Open Press: Gold rate today in India, 18 December 2026 (IBJA closing rates of 17 December, excluding GST)", "https://theopenpress.in/article/gold-rate-today-india-december-18-2026"),
               ("All India Bullion: Gold rate today in Pune (18 December 2026, 23:20 IST)", "https://allindiabullion.com/gold-rate/maharashtra/pune"),
               ("Goodreturns: Gold rate in Pune, 18 December 2026", "https://www.goodreturns.in/gold-rates/pune.html"),
               ("The Open Press: Pune gold rate today, 16 December 2026", "https://theopenpress.in/article/pune-gold-rate-today-16-december-2026"),
               ("The Open Press: Gold rate today in Pune, 12 December 2026", "https://theopenpress.in/article/gold-rate-today-in-pune-december-12-2026"),
               ("Pune City Live: 22 carat gold rate today in Pune, 9 December 2026", "https://punecitylive.in/central-pune/22-carat-gold-rate-today-in-pune-december-9-2026/"),
               ("Pune City Live: Pune gold rate today, 16 December 2026", "https://punecitylive.in/central-pune/pune-gold-rate-today-december-16-2026-22k-24k-price/"),
               ("Free Press Journal: Pune Dhanteras buying picks up as gold, silver rates fall (6 November 2026)", "https://www.freepressjournal.in/pune/pune-dhanteras-buying-picks-up-as-gold-silver-rates-fall"),
               ("The Bridge Chronicle: Fatehchand Ranka re-elected president of Pune Saraf Association (12 October 2024)", "https://www.thebridgechronicle.com/news/fatehchand-ranka-re-elected-as-president-of-pune-saraf-association"),
               ("The Bridge Chronicle: Pune jewellery markets witness huge gold sales on Gudi Padwa (30 March 2025)", "https://www.thebridgechronicle.com/news/pune-jewelry-markets-witness-huge-gold-sales-on-gudi-padwa"),
               ("P. N. Gadgil & Sons: About us (company history), read 18 December 2026", "https://pngadgilandsons.com/about"),
               ("Indian Jeweller: P. N. Gadgil & Sons reopens on Pune's Laxmi Road (9 April 2025)", "https://www.indianjeweller.in/Indian-Jewellery-News/15390/index.php"),
               ("Bureau of Indian Standards: Pune Branch Office, contact", "https://www.bis.gov.in/branches/western-region-office/pune-branch-office/?lang=en"),
               ("Bureau of Indian Standards: Who we are, Pune Branch Office", "https://www.bis.gov.in/who-we-are-pnbo/?lang=en")])
