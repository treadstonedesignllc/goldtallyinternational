def _pk_latest():
    """Latest APGJSA rate from src/static/data/local-rates.json (kept by A04), added by A11 on 16 Dec 2026.
    Falls back to the dated Dawn record of 29 January 2026."""
    from content_prices import national_rate
    e, when = national_rate("pkr")
    gr = (e or {}).get("gold", {})
    if not e or "24" not in gr:
        return ("Dawn, for example, reported on 29 January 2026 that the All Pakistan Sarafa Gems and Jewellers Association "
                "had set 24K gold at Rs 551,662 per tola and Rs 472,961 per 10 grams.")
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    k22 = f" and Rs {gr['22']:,} per gram for 22K" if "22" in gr else ""
    return (f"The latest rate we hold from the All Pakistan Sarafa Gems and Jewellers Association, of {when}, was Rs {gr['24']:,} per gram for 24K, "
            f"about Rs {gr['24'] * TOLA:,.0f} per tola,{k22}{cite}. Per tola figures here are the per gram rate multiplied by 11.6638, "
            "so they can differ by a few rupees from the announced tola rate.")


_pk_k = [24, 22, 21, 18]
_pk_rows = [[f"{k}K", money(g(k, "PKR"), "PKR", 0), money(g(k, "PKR") * TOLA, "PKR", 0), money(g(k, "PKR") * 10, "PKR", 0)] for k in _pk_k]

_pk_steps = [
    ("Check the day's sarafa rate", "Look up the 24K rate per tola and per 10 g announced by the sarafa association, and ask the shop which rate it is applying."),
    ("Know the karat you are buying", "Ask for the karat and write it down. 22K and 21K are common for jewellery; bars and coins are usually 24K."),
    ("Watch the weighing", "Ask the shop to weigh the piece in front of you and state the weight in both tola and grams."),
    ("Agree the making charge in writing", "Ask whether it is per tola, per gram or a total, and get it on paper before you pay."),
    ("Ask for a purity test", "Ask the shop to test the piece with an electronic or XRF tester and show you the reading."),
    ("Get a full receipt", "The receipt should show the karat, weight, rate used, making charge and total, with the shop's name and address."),
    ("Ask about buy back terms", "Ask what the shop deducts when it buys back or exchanges its own pieces, and get it noted on the receipt."),
]

guide("how-to-buy-gold-in-pakistan", "How to buy gold in Pakistan: tola rates and testing", "Buying gold in Pakistan",
      "How to buy gold in Pakistan: reading the sarafa rate per tola and 10 g, checking karat and weight, testing purity, making charges and the receipt to keep.",
      "tola", 8, live("PKR", "Pakistan") + EX + f'''
<p><strong>To buy gold in Pakistan, check the day's sarafa rate per tola for 24K gold, confirm the karat of the piece, watch it being weighed, agree the making charge in writing and keep a receipt that shows karat, weight, rate and total.</strong> Ask for a purity test before you pay, because hallmarking is not consistently applied in Pakistan. Bars and coins are priced closer to the daily rate than jewellery.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _pk_steps)}</ol>

<h2>How the daily gold rate is set</h2>
<p>The daily gold rate in Pakistan is announced by sarafa (bullion trader) associations, and newspapers report it each day. {_pk_latest()} The Competition Commission of Pakistan, in its competition assessment study of the gold market (November 2025), describes the Karachi Sarafa Association as playing a pivotal role in the daily rate announcements. The rate moves with the international price per ounce and the rupee exchange rate. Our city pages cover the <a href="/guides/gold-rate-in-karachi-today/">gold rate in Karachi</a> the <a href="/guides/gold-rate-in-lahore-today/">gold rate in Lahore</a> and the <a href="/guides/gold-rate-in-islamabad-today/">gold rate in Islamabad</a>, which compares the bazaar board with the association rate, the <a href="/guides/gold-rate-in-peshawar-today/">gold rate in Peshawar</a>, where the board runs highest, and the <a href="/guides/gold-rate-in-faisalabad-today/">gold rate in Faisalabad</a>, which shows eight rate sites disagreeing.</p>

<h2>Tola, grams and the rate</h2>
<p>One tola is 11.6638 g. The rate is quoted for 24K gold; lower karats are priced from it by purity. The table shows the method using our example price, not today's Pakistani rate.</p>
{tbl(["Karat", "Per gram (example)", "Per tola (example)", "Per 10 g (example)"], _pk_rows, "Example gold value per gram, tola and 10 g by karat")}
<p>For the live figure, see the <a href="/gold-price/pkr/">gold price in Pakistan</a> page. Our <a href="/guides/tola-to-grams/">tola to grams</a> guide explains the unit, and the <a href="/tools/gold-unit-converter/">unit converter</a> converts tola, grams and ounces. The same sarafa rate per tola, per gram and per 10 g, with the 3% sales tax and a making charge example, is on our <a href="/ur/gold-price/pkr/" hreflang="ur">Urdu gold rate page for Pakistan</a>.</p>

<h2>Why testing matters in Pakistan</h2>
<p>The Competition Commission of Pakistan reports that more than 90% of gold trading in the country takes place outside formal channels, and it points to inadequate compliance with hallmarking and quality standards. In practice, this means the karat a shop states is not always independently checked. Protect yourself by:</p>
<ul>
<li>Asking for an electronic or XRF test reading before you pay.</li>
<li>Having the karat written on the receipt.</li>
<li>Getting a second test from another shop or a testing laboratory for large purchases.</li>
</ul>
<p>Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains what each test shows, and <a href="/guides/gold-hallmarks-explained/">gold hallmarks explained</a> lists the purity stamps you may see.</p>

<h2>Making charges</h2>
<p>Jewellers add a making charge (often called labour or mazdoori) for design and work. It can be quoted per tola, per gram or as a total. Convert each quote to a total for the piece and compare it as a share of the gold value. Ask too what the shop deducts if you later sell or exchange the piece, because that deduction decides what you get back. Our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> shows how to compare quotes.</p>

<h2>Bars and coins</h2>
<p>Gold bars, including the 10 tola bar, are sold by bullion traders and some jewellers. They are priced close to the day's 24K rate plus a premium. Check the refiner's name, weight, fineness and serial number on the bar, and keep the receipt. Our guide on <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a> covers sizes and marks. If you plan to bring a bar or jewellery from abroad, read <a href="/guides/bringing-gold-to-pakistan/">what Pakistan's baggage rules say about gold</a> first.</p>

<h2>Sales tax on gold jewellery</h2>
<p>Sales tax on locally made gold jewellery in Pakistan is 3%, with no input tax adjustment, under serial 78 of Table 1 of the Eighth Schedule to the Sales Tax Act, 1990, according to the Act as published by the <a href="https://download1.fbr.gov.pk/Docs/20267171373418951SalesTaxAct1990updatedupto30.06.2026.pdf" rel="noopener" target="_blank">Federal Board of Revenue</a> and updated to 30 June 2026. Monetary gold is exempt under the Sixth Schedule. The rate can change with each Finance Act, so confirm the current rate with the FBR and check that your receipt shows the tax as a separate line.</p>

<h2>Paying and keeping records</h2>
<p>For large purchases, a bank transfer or card payment leaves a record that supports your receipt. Keep the receipt, a photo of the piece and the test reading together. To track what you own by weight and karat, use <a href="/my-gold/">My Gold Vault</a>. The same records give the weights and karats you need for zakat; <a href="/guides/zakat-deduction-from-bank-accounts-in-pakistan/">zakat deduction from bank accounts in Pakistan</a> explains why the bank nisab is a different test from the nisab for gold.</p>''',
      faqs=[("Who sets the gold rate in Pakistan?", "Sarafa associations announce the daily rate per tola and per 10 g. Newspapers such as Dawn report the rate set by the All Pakistan Sarafa Gems and Jewellers Association."),
            ("How many grams is 1 tola of gold?", "One tola is 11.6638 g. The daily rate per 10 g is the tola rate divided by 1.16638."),
            ("Is gold hallmarked in Pakistan?", "Hallmarking is not consistently applied. The Competition Commission of Pakistan points to inadequate compliance with hallmarking and quality standards, so ask for a purity test and a written karat on your receipt."),
            ("What should a gold receipt in Pakistan show?", "The karat, weight, rate per tola or gram, making charge, total price, date and the shop's name and address.")],
      tools=[("/gold-price/pkr/", "Gold price in Pakistan"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator")],
      keyfigs=[("1 tola", "11.6638 g"), ("10 g", "0.857 tola"), ("Rate quoted for", "24K gold")],
      howto=_pk_steps, date="2026-12-07", updated="2026-12-16", cat="howto",
      sources=[("Federal Board of Revenue: Sales Tax Act, 1990, updated up to 30 June 2026", "https://download1.fbr.gov.pk/Docs/20267171373418951SalesTaxAct1990updatedupto30.06.2026.pdf"),
               ("Competition Commission of Pakistan: CCP issues first-ever comprehensive report on Pakistan's gold market (26 November 2025)", "https://cc.gov.pk/home/viewpressreleases/704"),
               ("Competition Commission of Pakistan: Competition Assessment Study of Pakistan's Gold Market (over 90% of trading outside formal channels; Karachi Sarafa Association and daily rates)", "https://cc.gov.pk/assets/images/Downloads/assessment_studies/Gold%20Report.pdf")])
