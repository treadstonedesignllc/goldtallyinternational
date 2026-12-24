def _mb_inr(n):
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


def _mb_latest():
    """Latest IBJA national benchmark (A41, row 118), from src/static/data/local-rates.json via national_rate("inr"), kept current by A04;
    empty when no dated rate is held. Excludes GST and making charges."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ""
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest IBJA benchmark: on {when} the rate was ₹{_mb_inr(g["24"])} per gram (₹{_mb_inr(g["24"] * 10)} per 10 g) for 24K (999) '
            f'and ₹{_mb_inr(g["22"])} per gram (₹{_mb_inr(g["22"] * 10)} per 10 g) for 22K (916)</strong>{cite}, before GST and making charges. '
            'The dated IBJA report figures below show how the rate is quoted.</p>')


def _mb_lede():
    """Answer-first lede (A33, 19 Dec): the latest IBJA rate leads; the 11 December report figures stay as the dated record below."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    head = "<p><strong>The gold rate in Mumbai is usually quoted from the India Bullion and Jewellers Association (IBJA), which publishes benchmark rates from its base in Zaveri Bazaar every trading day. "
    tail = " A jeweller's bill then adds a making charge and 3% GST, so the price you pay for jewellery is higher than the benchmark.</p>"
    if not e or "22" not in g or "24" not in g:
        return (head + "IBJA's daily bullion report dated 11 December 2026 gave PM rates of ₹1,29,157 per 10 g (₹12,916 per gram) for 999 (24K) gold and ₹1,18,308 per 10 g (₹11,831 per gram) for 916 (22K) gold, before GST.</strong>" + tail)
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (head + f'On {when} the IBJA rate was ₹{_mb_inr(g["24"])} per gram (₹{_mb_inr(g["24"] * 10)} per 10 g) for 24K (999) '
            f'and ₹{_mb_inr(g["22"])} per gram (₹{_mb_inr(g["22"] * 10)} per 10 g) for 22K (916), before GST.</strong>{cite}' + tail)


_mb = [("999 (24K)", 128701, 129157), ("995", 128186, 128640), ("916 (22K)", 117890, 118308), ("750 (18K)", 96526, 96868), ("585 (14K)", 75290, 75557)]
_mb_rows = [[n, f"₹{round(a / 10):,}", f"₹{round(b / 10):,}", f"₹{b:,}"] for n, a, b in _mb]
_mb_bill = []
for _w in (5, 10, 20):
    _gv = 11831 * _w
    _mk = _gv * 0.10
    _gst = (_gv + _mk) * 0.03
    _mb_bill.append([f"{_w} g", f"₹{_gv:,.0f}", f"₹{_mk:,.0f}", f"₹{_gst:,.0f}", f"₹{_gv + _mk + _gst:,.0f}"])

guide("gold-rate-in-mumbai-today", "Gold rate in Mumbai today: IBJA rates, GST and HUID", "Gold rate in Mumbai",
      "Gold rate in Mumbai today: how IBJA sets the benchmark from Zaveri Bazaar, recent 24K and 22K rates per gram, how GST and making charges build the bill.",
      "bill", 8, live("INR", "Mumbai") + featured("gold-rate-in-mumbai-today") + f'''
{_mb_lede()}

<h2>Who sets the gold rate in Mumbai</h2>
<p>IBJA describes itself as the apex association for bullion and jewellery associations in India. It traces its history to 1919, has offices in 29 states, and its head office is on 2nd Agiary Lane in Zaveri Bazaar, Mumbai. IBJA publishes gold rates twice a day, labelled AM and PM, for five purities: 999, 995, 916, 750 and 585, quoted per 10 grams, plus silver 999 per kilogram. It does not publish rates on Saturdays, Sundays or exchange holidays.</p>
<p>The rates carry official weight. IBJA states that they are the benchmark for issuing sovereign gold bonds under Ministry of Finance and Reserve Bank of India notifications, and for lending against jewellery by banks and non bank lenders under RBI rules. A jeweller's retail rate is its own decision, so ask which rate the shop is using and how it compares with IBJA's latest figure.</p>

<h2>Recent IBJA rates</h2>
<p>The table shows IBJA PM (closing) rates from its daily bullion reports dated 10 and 11 December 2026. IBJA quotes per 10 g and states that the rates exclude GST; the per gram figures are the per 10 g rate divided by 10 and rounded. They are a dated record, not today's rate. On 11 December 2026 the PM rate was ₹1,29,157 per 10 g (₹12,916 per gram) for 999 (24K) and ₹1,18,308 per 10 g (₹11,831 per gram) for 916 (22K).</p>
{tbl(["Purity", "10 Dec 2026 PM, per gram", "11 Dec 2026 PM, per gram", "11 Dec 2026 PM, per 10 g"], _mb_rows, "IBJA gold rates, 10 and 11 December 2026 (PM, excluding GST)")}
<p>The rate moves with the international price, the rupee and import duty. From 13 May 2026 India raised the import duty on gold from 6% to 15% (10% basic customs duty plus 5% agriculture infrastructure and development cess), Khaleej Times and Business Today reported, citing a CBIC notification. That lifted the Indian price relative to the world price. For a live figure, see the card above or our <a href="/gold-price/inr/">gold price in India</a> page; the <a href="/hi/gold-price/inr/" hreflang="hi">Hindi gold rate page</a> gives the IBJA rate per gram and per 10 g in Hindi. Duty also applies to gold that travellers bring in above their allowance; see <a href="/guides/bringing-gold-to-india-from-abroad/">how much gold you can bring to India</a>.</p>

<h2>Zaveri Bazaar</h2>
<p>Zaveri Bazaar is Mumbai's main jewellery market. It lies in Bhuleshwar in South Mumbai, just north of Crawford Market, and is a tight grid of narrow lanes with hundreds of jewellery shops serving both trade and retail buyers. It is a hub for the trade as well as for shoppers, and IBJA's own head office is in its lanes. When comparing shops there or elsewhere in the city, the gold rate is the easiest part to check; making charges, wastage and buy back terms are where quotes differ most.</p>

<h2>How a Mumbai jewellery bill is built</h2>
<p>A jewellery bill in Mumbai has four parts: the net gold weight, the rate for the karat, the making charge and GST. The Central Board of Indirect Taxes and Customs explains that 3% GST applies to the full value of gold jewellery, including the making charge. The table uses IBJA's 916 PM rate of 11 December 2026 and an example making charge of 10% of the gold value.</p>
{tbl(["Weight", "22K gold at ₹11,831/g", "Making at 10% (example)", "GST 3%", "Total"], _mb_bill, "Example 22K jewellery bills in Mumbai at the 11 December 2026 IBJA rate")}
<p>A jeweller's own board rate may sit above IBJA's, and making charges vary widely by design. Put your own figures into the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and see <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> for the full method.</p>

<h2>Check the hallmark and HUID</h2>
<p>Hallmarking is mandatory for gold jewellery in districts notified by the government. Since 1 April 2023, hallmarked jewellery must carry three marks: the BIS logo, the purity grade (for example 22K916) and a six character HUID. Enter the HUID in the BIS CARE app to see the jeweller's registration, the purity and the hallmarking centre. Our guide to <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> walks through it, and <a href="/guides/what-is-916-gold/">what is 916 gold</a> explains the 22K mark.</p>

<h2>Paying and keeping the bill</h2>
<ul>
<li><strong>Cash limit.</strong> Under section 269ST of the Income-tax Act, 1961, a person cannot receive ₹2 lakh or more in cash from one person in a day, for one transaction, or for transactions relating to one event, and the Income Tax Department lists the penalty as 100% of the amount received. The Income-tax Act, 2025 replaced the 1961 Act on 1 April 2026 and renumbered its sections, so confirm the current provision with the department. Expect to pay large bills by card, UPI or bank transfer.</li>
<li><strong>The bill.</strong> It should show each item with its net weight, karat, HUID, rate, making charge, hallmarking charge and GST.</li>
<li><strong>Buy back.</strong> Ask what the shop deducts when it buys back or exchanges its own jewellery, and whether the deduction differs for cash.</li>
</ul>
<p>Our guide on <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> covers these checks in more detail. Tax rules and duty rates change with budgets, so confirm current rates with CBIC and the Income Tax Department.</p>
<p>Other Indian city pages: <a href="/guides/gold-rate-in-delhi-today/">Delhi</a>, <a href="/guides/gold-rate-in-chennai-today/">Chennai</a>, <a href="/guides/gold-rate-in-kerala-today/">Kerala</a>, <a href="/guides/gold-rate-in-hyderabad-today/">Hyderabad</a>, <a href="/guides/gold-rate-in-bangalore-today/">Bangalore</a>, <a href="/guides/gold-rate-in-ahmedabad-today/">Ahmedabad</a>, <a href="/guides/gold-rate-in-pune-today/">Pune</a>, <a href="/guides/gold-rate-in-jaipur-today/">Jaipur</a>, <a href="/guides/gold-rate-in-lucknow-today/">Lucknow</a> and <a href="/guides/gold-rate-in-kolkata-today/">Kolkata</a>.</p>''',
      faqs=[("Who decides the gold rate in Mumbai?", "Most quotes start from the India Bullion and Jewellers Association (IBJA), based in Zaveri Bazaar, which publishes AM and PM benchmark rates for 999, 995, 916, 750 and 585 gold. Jewellers add their margin, making charges and GST."),
            ("What was the 22K gold rate in Mumbai on 11 December 2026?", "IBJA's 916 (22K) PM rate in its report dated 11 December 2026 was ₹1,18,308 per 10 g, about ₹11,831 per gram, before making charges and GST."),
            ("Is GST charged on making charges in Mumbai?", "Yes. GST of 3% applies to the full value of gold jewellery, including the making charge."),
            ("Does IBJA publish rates on weekends?", "No. IBJA does not publish rates on Saturdays, Sundays or exchange holidays, so a weekend quote is not a fresh IBJA rate. Ask the jeweller which rate it is using.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("22K, 11 Dec 2026 PM", "₹11,831 per gram"), ("GST on gold", "3%"), ("Import duty from May 2026", "15%")],
      date="2026-12-07", updated="2026-12-19",
      corrections=[("2026-12-15", "The cash limit cited only the Income-tax Act, 1961; it now notes that the Income-tax Act, 2025 replaced it on 1 April 2026. The opening answer now also shows the latest IBJA benchmark, updated with each new rate, as well as the dated 11 December report.")],
      sources=[("IBJA: Bullion Daily Report, 11 December 2026 (AM and PM rates, excluding GST)", "https://www.ibja.co/Upload/IBJA_Bullion%20Daily%20Report%20-%2011-12-2026.pdf"),
               ("IBJA: Bullion Daily Report, 10 December 2026", "https://www.ibja.co/Upload/IBJA_Bullion%20Daily%20Report%20-%2010-12-2026.pdf"),
               ("Income Tax Department: Mode of receipts and payments (section 269ST, penalty under section 271DA)", "https://www.incometaxindia.gov.in/w/mode-of-receipts-and-payments"),
               ("Income Tax Department: Income-tax Act, 2025 comes into force from 1 April 2026 (press release)", "https://www.incometaxindia.gov.in/documents/d/guest/press-release-income-tax-act-2025-comes-into-force-from-01-april-2026-pdf"),
               ("Khaleej Times: India hikes gold import duty to 15% (13 May 2026)", "https://www.khaleejtimes.com/business/markets/indian-gold-silver-futures-jump-import-tariffs-raised"),
               ("Business Today: India hikes gold, silver import duty to 15% (13 May 2026)", "https://www.businesstoday.in/latest/economy/story/india-hikes-gold-silver-import-duty-to-15-to-curb-imports-but-industry-warns-grey-marketers-may-531170-2026-05-13")])
