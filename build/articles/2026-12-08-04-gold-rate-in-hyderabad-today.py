def _hy_inr(n):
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


def _hy_ibja():
    """Latest IBJA national benchmark (A41, queue row 103), from src/static/data/local-rates.json via national_rate("inr");
    empty when no dated rate is held. Excludes GST and making charges."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ""
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest national benchmark: the India Bullion and Jewellers Association (IBJA) rate on {when} was ₹{_hy_inr(g["22"])} per gram for 22K (916), '
            f'₹{_hy_inr(g["22"] * 10)} per 10 grams, and ₹{_hy_inr(g["24"])} per gram for 24K (999), ₹{_hy_inr(g["24"] * 10)} per 10 grams</strong>{cite}. '
            'These rates exclude 3% GST and making charges. Hyderabad jewellers set their board rates from the national market, so a shop quote can sit above or below IBJA. '
            'For the live 22K figure converted from the world price, see the <a href="/gold-price/22k/">22K gold price</a> page.</p>')


def _hy_faq_rate():
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    base = "Hyderabad rates follow the national market. The Hans India reported 22K gold at ₹1,18,000 per 10 g and 24K at ₹1,28,730 per 10 g on 4 December 2026, before GST and making charges."
    if e and "22" in g and "24" in g:
        base += f" The IBJA national benchmark on {when} was ₹{_hy_inr(g['22'])} per gram (₹{_hy_inr(g['22'] * 10)} per 10 g) for 22K and ₹{_hy_inr(g['24'])} per gram for 24K, before GST and making charges."
    return base + " Check the live card on this page for a current figure."


_hy_rates = [("1 December 2026", "Goodreturns, via HDFC Sky", 126000, 115500), ("3 December 2026", "The Hans India", 128240, 117550),
             ("4 December 2026", "The Hans India", 128730, 118000), ("4 December 2026", "Goodreturns, via HDFC Sky", 129940, 119110)]
_hy_rows = [[d, src, f"₹{_hy_inr(a)}", f"₹{_hy_inr(b)}", f"₹{_hy_inr(b / 10)}"] for d, src, a, b in _hy_rates]
_hy_bill = []
for _w in (5, 10, 20, 40):
    _gv = 11800 * _w
    _mk = _gv * 0.12
    _gst = (_gv + _mk) * 0.03
    _hy_bill.append([f"{_w} g", f"₹{_hy_inr(_gv)}", f"₹{_hy_inr(_mk)}", f"₹{_hy_inr(_gst)}", f"₹{_hy_inr(_gv + _mk + _gst)}"])
_hy_ts = ["Hyderabad", "Rangareddy", "Medchal-Malkajgiri", "Khammam", "Warangal (Rural)", "Warangal (Urban)", "Peddapalli", "Mancherial", "Nalgonda", "Nizamabad", "Karimnagar", "Mahbubnagar", "Bhadradri Kothagudem"]

guide("gold-rate-in-hyderabad-today", "Gold Rate in Hyderabad Today: 22K, 24K per Gram and 10 g", "Gold rate in Hyderabad",
      "Today's gold rate in Hyderabad: the IBJA benchmark for 22K (916) and 24K per gram and 10 grams, why shop rates differ, a GST bill example and HUID checks.",
      "bill", 8, live("INR", "Hyderabad") + _hy_ibja() + featured("gold-rate-in-hyderabad-today") + f'''
<p><strong>The Hans India reported the Hyderabad rate for 22K gold at ₹1,18,000 per 10 grams on 4 December 2026, which is ₹11,800 per gram, and 24K at ₹1,28,730 per 10 grams. Those figures exclude 3% GST and making charges, which the jeweller adds to the bill.</strong> Rate sites often give slightly different figures for the same day, so ask the shop which rate it is using and compare it with the live card above.</p>

<h2>Recent gold rates in Hyderabad</h2>
<p>The table records Hyderabad rates published between 1 and 4 December 2026. The Hans India publishes the previous day's closing rates each morning. Goodreturns, quoted by HDFC Sky, publishes its own city rates, which exclude taxes and making charges. The per gram column is worked out from the per 10 g figure.</p>
{tbl(["Date", "Source", "24K per 10 g", "22K per 10 g", "22K per gram (calculated)"], _hy_rows, "Hyderabad gold rates reported between 1 and 4 December 2026")}
<p>On 4 December 2026 the two sources differed by about ₹1,100 per 10 g for 22K. Neither figure is the shop price: it is a reference rate that each jeweller adjusts. These figures are a dated record, not today's rate. For a live figure converted from the world price, use our <a href="/gold-price/inr/">gold price in India</a> page or the <a href="/gold-price/24k/">24K gold price</a> page.</p>

<h2>Why the Hyderabad rate moves</h2>
<ul>
<li><strong>The world price.</strong> The rupee rate follows the international spot price in dollars. Our guide to the <a href="/guides/gold-spot-price-explained/">gold spot price</a> explains how it is set.</li>
<li><strong>The rupee.</strong> When the rupee weakens against the dollar, the same ounce costs more in rupees.</li>
<li><strong>Import duty.</strong> PTI reported that India raised the import duty on gold from 6% to 15% with effect from 13 May 2026, which raised the Indian price relative to the world price.</li>
<li><strong>The national benchmark.</strong> Many Indian jewellers check their rates against the India Bullion and Jewellers Association's benchmark. Our page on the <a href="/guides/gold-rate-in-mumbai-today/">gold rate in Mumbai</a> explains it.</li>
</ul>

<h2>22K and 24K: which rate applies to you</h2>
<p>The 22K rate applies to jewellery hallmarked 22K916, which is 91.6% gold. The 24K rate applies to 999 or 995 coins and bars. Using the 4 December 2026 figures from The Hans India, the gap between the two was ₹10,730 per 10 g. Our comparison of <a href="/guides/22k-vs-24k-gold/">22K and 24K gold</a> explains the difference in purity, colour and hardness, and the <a href="/tools/karat-purity-converter/">karat and purity converter</a> shows the gold content of each grade.</p>

<h2>How a Hyderabad jewellery bill is built</h2>
<p>A bill has four parts: the net gold weight, the rate for the karat, the making charge and GST. The GST Council's guidance on gems and jewellery sets GST at 3% of the total value of the jewellery, including the making charge whether it is shown separately or not. The table uses The Hans India's 22K rate of ₹11,800 per gram for 4 December 2026 and an example making charge of 12%.</p>
{tbl(["Weight", "22K gold at ₹11,800/g", "Making at 12% (example)", "GST 3%", "Total"], _hy_bill, "Example 22K jewellery bills in Hyderabad at the 4 December 2026 rate")}
<p>A paper presented to the India Gold Policy Centre conference at IIM Ahmedabad in 2024 put making charges in India at 6% to 25%, depending on the design. Our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> explains what to ask the shop. Enter your own quotes in the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and see <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> for the full method.</p>

<h2>Where Hyderabad buys gold and jewellery</h2>
<p>The old city around the Charminar is the historic shopping area.</p>
<ul>
<li><strong>Laad Bazaar.</strong> A market of about one kilometre on one of the four roads that lead from the Charminar, near the Mecca Masjid. It has traded since the Qutb Shahi period. Its name comes from lac, the resin used to set stones in its bangles, and it sells pearls, jewellery and semi precious stones as well as bangles. Lac bangles are not gold, so ask what each piece is made of before you agree a price.</li>
<li><strong>Pathargatti.</strong> A stone arcaded street of granite buildings built in 1911 under Mir Osman Ali Khan, the last Nizam, with shops below and homes above. It is named after the stone it is built from.</li>
</ul>
<p>Wherever you buy, the rate is only one part of the price. Compare making charges, wastage and buy back terms between shops.</p>

<h2>Hallmarking in Telangana</h2>
<p>Hallmarking is mandatory in districts notified by the Bureau of Indian Standards. BIS's phase wise list of districts, in its August 2026 edition, includes 13 districts in Telangana:</p>
<p>{", ".join(_hy_ts)}.</p>
<p>The Press Information Bureau announced that from 1 April 2023 hallmarked gold jewellery must carry a six digit HUID. A hallmark shows the BIS logo, the purity grade such as 22K916 and the HUID. Check the HUID in the BIS CARE app before you pay. Our guide on <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> shows each step, and <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> covers other tests.</p>

<h2>Before you pay</h2>
<ul>
<li><strong>The rate.</strong> Ask which rate and which time of day the bill uses.</li>
<li><strong>Weights.</strong> The bill should show gross weight, stone weight and net gold weight in grams.</li>
<li><strong>Cash limit.</strong> Under section 269ST of the Income-tax Act, 1961, a seller cannot receive ₹2 lakh or more in cash from one person for one transaction.</li>
<li><strong>Buy back.</strong> Ask what the shop deducts when it buys back its own jewellery. Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> helps you compare offers.</li>
</ul>
<p>Our guide on <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> covers the national rules, and the <a href="/guides/gold-rate-in-chennai-today/">gold rate in Chennai</a> page shows how a south Indian association rate is set. The <a href="/guides/gold-rate-in-bangalore-today/">gold rate in Bangalore</a> page covers the daily rate of the Jewellers' Association Bengaluru. GST and duty rates can change, so confirm current rates with the Central Board of Indirect Taxes and Customs.</p>''',
      faqs=[("What is the gold rate in Hyderabad today?", _hy_faq_rate()),
            ("Why do websites show different gold rates for Hyderabad?", "Each publisher collects rates at a different time and from different sources. On 4 December 2026, The Hans India and Goodreturns differed by about ₹1,100 per 10 g for 22K. Ask the shop which rate it uses."),
            ("Is hallmarking mandatory in Hyderabad?", "Yes. Hyderabad is one of 13 Telangana districts on BIS's list for mandatory hallmarking, and hallmarked jewellery must carry a six digit HUID."),
            ("How much GST is charged on gold in Hyderabad?", "GST on gold jewellery is 3% of the total value, including the making charge, according to the GST Council's guidance. The rate is the same across India.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("22K, 4 Dec 2026", "₹1,18,000 per 10 g"), ("GST on gold", "3%"), ("Telangana hallmarking districts", "13")],
      sources=[('The Hans India, 4 December 2026: Gold and Silver rates today in Hyderabad, Visakhapatnam (22K ₹1,18,000 and 24K ₹1,28,730 per 10 g)', 'https://www.thehansindia.com/business/gold-and-silver-rates-today-4-dec-2026-in-hyderabad-visakhapatnam-check-gold-prices-of-18k-22k-24k-1148324'),
               ('Karnataka Commercial Taxes Department: Schedule of CGST rates on goods as on 31 March 2021 (headings 7108 and 7113 at 1.5% CGST, 3% with SGST)', 'https://gst.kar.nic.in/Documents/General/GSTratescheduleforgoodsason31032021.pdf')],
      date="2026-12-08", updated="2026-12-14")
