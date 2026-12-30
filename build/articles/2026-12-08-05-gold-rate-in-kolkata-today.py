def _kk_inr(n):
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


def _kk_ibja():
    """Latest IBJA national benchmark (A41, queue row 72), from src/static/data/local-rates.json via national_rate("inr");
    plain fallback when no dated rate is held. Excludes GST and making charges."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ""
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest national benchmark: the India Bullion and Jewellers Association (IBJA) rate on {when} was ₹{_kk_inr(g["22"])} per gram for 22K (916), '
            f'₹{_kk_inr(g["22"] * 10)} per 10 grams, and ₹{_kk_inr(g["24"])} per gram for 24K (999), ₹{_kk_inr(g["24"] * 10)} per 10 grams</strong>{cite}. '
            'These rates exclude 3% GST and making charges. Kolkata jewellers set their own board rates from the national market, so a shop quote can sit above or below IBJA.</p>')


def _kk_weights():
    """IBJA benchmark for the weights Kolkata searchers ask about (A33, row 72, 20 Dec; 18K column and 10 g with GST 30 Dec): 1 g, 10 g, 100 g, 1 kg; calculated from the dated per gram rate."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ""
    ks = [k for k in ("24", "22", "18") if k in g]
    heads = {"24": "24K (999)", "22": "22K (916)", "18": "18K (750)"}
    rows = [[lab] + [f"₹{_kk_inr(g[k] * w)}" for k in ks] for lab, w in (("1 gram", 1), ("10 grams", 10), ("100 grams", 100), ("1 kilogram", 1000))]
    gst = ", ".join(f"{heads[k]} ₹{_kk_inr(g[k] * 10 * 1.03)}" for k in ks)
    return ('<h2>Gold rate in Kolkata for 1 gram, 10 grams and 1 kg</h2>'
            f'<p><strong>At the IBJA benchmark of {when}, 10 grams of 22K gold cost ₹{_kk_inr(g["22"] * 10)} and 10 grams of 24K gold ₹{_kk_inr(g["24"] * 10)}, before 3% GST and making charges.</strong> '
            f'The table multiplies the per gram benchmark by weight. A Kolkata shop board rate can differ from it.</p>'
            + tbl(["Weight"] + [heads[k] for k in ks], rows, f"Gold rate by weight at the IBJA benchmark of {when}, before GST and making charges (calculated)")
            + f'<p>With 3% GST added, 10 grams at the same benchmark come to {gst}. That is the gold value of the bill before any making charge, which the shop adds and on which GST is also charged (see the sample bill below).</p>')


def _kk_faq_10g():
    """FAQ for the 10 gram query forms (A33, 30 Dec, GSC rows "10 gm gold price in kolkata" and "22 carat ... per 10 gram")."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ("Multiply the per gram rate by 10. A bill then adds the making charge and 3% GST on the total. "
                "Check the live card on this page for a current figure.")
    return (f"At the IBJA national benchmark of {when}, 10 grams of 22K (916) gold cost ₹{_kk_inr(g['22'] * 10)} and 10 grams of 24K (999) gold ₹{_kk_inr(g['24'] * 10)}, "
            f"before GST and making charges. With 3% GST, 10 grams of 22K come to ₹{_kk_inr(g['22'] * 10 * 1.03)}. "
            "A Kolkata jeweller's board rate can sit above or below the benchmark, and a jewellery bill also adds the making charge.")


def _kk_faq_rate():
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    base = "Kolkata jewellers set their own board rates from the national market. On 7 December 2026 one Kolkata retailer listed 22K at ₹1,21,440 and 24K (995) at ₹1,31,604 per 10 g, before GST."
    if e and "22" in g and "24" in g:
        base += f" The IBJA national benchmark on {when} was ₹{_kk_inr(g['22'])} per gram (₹{_kk_inr(g['22'] * 10)} per 10 g) for 22K and ₹{_kk_inr(g['24'])} per gram for 24K, before GST and making charges."
    return base + " Check the live card on this page for a current figure."


_kk_rates = [("1 December 2026", "Goodreturns, via HDFC Sky", 126000, 115500), ("2 December 2026", "Business Today", 125020, 114602),
             ("4 December 2026", "Goodreturns, via HDFC Sky", 129940, 119110), ("7 December 2026", "Goenka Jewellers (excluding GST)", 131604, 121440),
             ("22 December 2026", "5paisa and Groww", 125890, 115400), ("23 December 2026", "5paisa and Groww", 126110, 115600)]
_kk_rows = [[d, src, f"₹{_kk_inr(a)}", f"₹{_kk_inr(b)}", f"₹{_kk_inr(b / 10)}"] for d, src, a, b in _kk_rates]
_kk_bill = []
for _w in (4, 8, 10, 20):
    _gv = 12144 * _w
    _mk = _gv * 0.10
    _gst = (_gv + _mk) * 0.03
    _kk_bill.append([f"{_w} g", f"₹{_kk_inr(_gv)}", f"₹{_kk_inr(_mk)}", f"₹{_kk_inr(_gst)}", f"₹{_kk_inr(_gv + _mk + _gst)}"])

guide("gold-rate-in-kolkata-today", "Gold Rate in Kolkata Today: 22K, 24K per Gram and 10 Grams", "Gold rate in Kolkata",
      "Today's gold rate in Kolkata: the IBJA benchmark for 22K (916) and 24K per gram and 10 grams, why shop rates differ, a sample bill with GST, and Bowbazar.",
      "bill", 8, live("INR", "Kolkata") + _kk_ibja() + featured("gold-rate-in-kolkata-today") + f'''

{_kk_weights()}
<p>Kolkata does not have one rate that every shop must follow, so quotes differ between jewellers. For example, on 7 December 2026 Goenka Jewellers, a Kolkata retailer, listed 22K (916) gold at ₹1,21,440 per 10 grams, which is ₹12,144 per gram, and 24K (995) gold at ₹1,31,604 per 10 grams, both before GST. A bill adds a making charge and 3% GST to the gold value.</p>

<h2>Recent gold rates in Kolkata</h2>
<p>The table records Kolkata rates published between 1 and 23 December 2026 by news and finance sites and one Kolkata jeweller. The per gram column is worked out from the per 10 g figure.</p>
{tbl(["Date", "Source", "24K per 10 g", "22K per 10 g", "22K per gram (calculated)"], _kk_rows, "Kolkata gold rates published between 1 and 23 December 2026")}
<p>Goodreturns, Business Today, 5paisa and Groww publish reference rates for Indian cities that exclude taxes and making charges. A jeweller's board rate is set by the shop, so treat a reference rate as a check on the shop's figure rather than the price you will pay. They show how the Kolkata reference rate moved in December. For the benchmark in force, read the IBJA line at the top of this page, which follows each new IBJA figure we record. For a live figure converted from the world price, use the card above, our <a href="/gold-price/inr/">gold price in India</a> page or the <a href="/gold-price/22k/">22K gold price</a> page.</p>

<h2>Who sets the gold rate in Kolkata?</h2>
<p>In Chennai and Kerala, a jewellers' association announces the daily rate that shops quote. We found no association that publishes a rate binding on every Kolkata shop, so each jeweller sets its own board rate from the national market. In July 2024 ThePrint, reporting a PTI story, said the Swarna Silpa Bachao Committee planned to launch a single gold rate for West Bengal and eastern India from August 2024, as a first step towards one rate for the whole country. Ask any Kolkata shop where its rate comes from and compare it with the national benchmark. Our page on the <a href="/guides/gold-rate-in-mumbai-today/">gold rate in Mumbai</a> explains the India Bullion and Jewellers Association benchmark, and the <a href="/guides/gold-rate-in-delhi-today/">gold rate in Delhi</a> page shows how a tax inclusive city rate compares with it.</p>

<h2>What moves the Kolkata rate</h2>
<ul>
<li><strong>The world price in dollars.</strong> The rupee rate follows the international spot price, explained in our <a href="/guides/gold-spot-price-explained/">gold spot price</a> guide.</li>
<li><strong>The rupee.</strong> A weaker rupee raises the rupee cost of the same ounce.</li>
<li><strong>Import duty.</strong> PTI reported that India raised the import duty on gold from 6% to 15% with effect from 13 May 2026.</li>
<li><strong>Festival demand.</strong> Goodreturns reported brisk Dhanteras sales across Bengal in October 2025, with queues at jewellers in Gariahat and Burrabazar.</li>
</ul>

<h2>How a Kolkata jewellery bill is built</h2>
<p>A bill has four parts: the net gold weight, the rate for the karat, the making charge and GST. The GST Council's guidance on gems and jewellery sets GST on gold at 3% of the total value of the jewellery, including the making charge whether it is shown separately or not. The table uses Goenka Jewellers' 22K rate of ₹12,144 per gram for 7 December 2026 and an example making charge of 10%.</p>
{tbl(["Weight", "22K gold at ₹12,144/g", "Making at 10% (example)", "GST 3%", "Total"], _kk_bill, "Example 22K jewellery bills in Kolkata at a 7 December 2026 shop rate")}
<p>A paper presented to the India Gold Policy Centre conference at IIM Ahmedabad in 2024 put making charges in India at 6% to 25%, depending on the design. Ask for the making charge as a rupee amount, then compare totals in the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>. Our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> explains what to ask.</p>

<h2>Bowbazar, Kolkata's gold market</h2>
<p>Bowbazar, near Sealdah in central Kolkata, is the city's traditional gold quarter. Local Samosa described it in 2025 as lanes of jewellery shops and gold melting workshops that go back generations, and reported that a single ornament can pass through about 15 stages and a necklace can take about two weeks to make. It also noted that the 916 hallmark has made purity clearer for buyers.</p>
<p>Kolkata's goldsmiths are known well beyond the city. The Economic Times reported during the Covid lockdowns that about 3.5 lakh Bengali gold artisans were returning to West Bengal from states such as Tamil Nadu, Kerala and Karnataka, and that their work is sold elsewhere as Kolkatti or Calcutta jewellery.</p>

<h2>Check the hallmark and HUID</h2>
<p>The Press Information Bureau announced that from 1 April 2023 hallmarked gold jewellery must carry a six digit HUID, and that pieces without one cannot be sold. A hallmark shows the BIS logo, the purity grade such as 22K916 and the HUID. Check the HUID in the BIS CARE app before you pay. Our guide on <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> walks through it, and <a href="/guides/what-is-916-gold/">what is 916 gold</a> explains the 22K grade.</p>

<h2>Grades you will see on Kolkata rate boards</h2>
{tbl(["Grade", "Gold content", "Pure gold in 10 g"], [["24K (999)", "99.9%", "9.99 g"], ["24K (995)", "99.5%", "9.95 g"], ["22K (916)", "91.6%", "9.16 g"], ["18K (750)", "75.0%", "7.50 g"]], "Gold grades and their purity")}
<p>The purity figures are the standard values listed on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page, and the <a href="/tools/karat-purity-converter/">karat and purity converter</a> shows the gold content of any weight.</p>

<h2>Before you pay</h2>
<ul>
<li><strong>The rate.</strong> Ask for the shop's board rate for the grade you are buying, and the time it was set.</li>
<li><strong>Weights.</strong> The bill should show gross weight, stone weight and net gold weight in grams.</li>
<li><strong>Cash limit.</strong> Under section 269ST of the Income-tax Act, 1961, a seller cannot receive ₹2 lakh or more in cash from one person in a day, for one transaction or for one event, so pay a large bill by card, UPI or bank transfer.</li>
<li><strong>Buy back.</strong> Ask what the shop deducts when it buys back its own jewellery, and read our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a>.</li>
</ul>
<p>Our guide on <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> covers the national rules. Confirm current GST and duty rates with the Central Board of Indirect Taxes and Customs before a large purchase.</p>''',
      faqs=[("What is the gold rate in Kolkata today?", _kk_faq_rate()),
            ("What is the price of 10 grams of 22 carat gold in Kolkata?", _kk_faq_10g()),
            ("Why do Kolkata jewellers quote different gold rates?", "We found no single binding daily rate for Kolkata, so each shop sets its own board rate from the national market price. Compare the board rate, making charge and buy back terms together."),
            ("Where is the main gold market in Kolkata?", "Bowbazar, near Sealdah in central Kolkata, is the traditional gold quarter, with jewellery shops and gold workshops that go back generations."),
            ("How much GST is charged on gold jewellery in Kolkata?", "GST is 3% of the total value of the jewellery, including the making charge, according to the GST Council's guidance. The rate is the same across India.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("22K reference rate, 23 Dec 2026", "₹1,15,600 per 10 g"), ("GST on gold", "3%"), ("Import duty from May 2026", "15%")],
      date="2026-12-08", updated="2026-12-30",
      sources=[("Central Board of Excise and Customs: GST sectoral FAQ, Gems and Jewellery (Q7, 3% on total value)", "https://gstcouncil.gov.in/sites/default/files/2024-02/sectoral-fq-gems-jewellery.pdf"),
               ("Press Information Bureau, 4 March 2023: six-digit HUID compulsory for sale of hallmarked gold jewellery", "https://pib.gov.in/PressReleasePage.aspx?PRID=1904262"),
               ("Bureau of Indian Standards: hallmarking FAQ (IS 1417 grades 22K916 and 24K, HUID)", "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/hallmarking-faq"),
               ("Business Today, 13 May 2026: India raises gold and silver import duty to 15%", "https://www.businesstoday.in/latest/economy/story/india-hikes-gold-silver-import-duty-to-15-to-curb-imports-but-industry-warns-grey-marketers-may-531170-2026-05-13"),
               ("Income Tax Department: Mode of receipts and payments (section 269ST)", "https://www.incometaxindia.gov.in/w/mode-of-receipts-and-payments"),
               ("India Bullion and Jewellers Association: daily rates", "https://www.ibjarates.com/"),
               ("5paisa: gold rate in Kolkata, last 10 days (22 and 23 December 2026)", "https://www.5paisa.com/commodity-trading/gold/kolkata"),
               ("Groww: gold rate today in Kolkata, last 10 days (22 and 23 December 2026)", "https://groww.in/gold-rates/gold-rate-today-in-kolkata")])
