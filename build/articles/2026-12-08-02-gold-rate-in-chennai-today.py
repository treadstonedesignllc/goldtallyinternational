def _ch_inr(n):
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


def _ch_ibja():
    """Latest IBJA national benchmark per gram and per sovereign (A33, 15 Dec), from local-rates.json via national_rate("inr"); empty without a dated rate."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ""
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest national benchmark: the India Bullion and Jewellers Association (IBJA) rate on {when} was ₹{_ch_inr(g["22"])} per gram for 22K, '
            f'₹{_ch_inr(g["22"] * 8)} per sovereign of 8 g, and ₹{_ch_inr(g["24"])} per gram for 24K</strong>{cite}. '
            'IBJA rates exclude 3% GST and making charges. Chennai shops quote the Madras association rate, which follows the national market but can sit above or below IBJA on the day.</p>')


def _ch_faq_rate():
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    extra = ""
    if e and "22" in g:
        extra = f" The IBJA national benchmark on {when} was ₹{_ch_inr(g['22'])} per gram for 22K, or ₹{_ch_inr(g['22'] * 8)} per sovereign, before GST and making charges."
    return ("Chennai uses the rate announced twice a day by The Jewellers and Diamond Traders' Association, Madras. On 22 December 2026, DT Next reported 22K gold at ₹11,540 per gram, or ₹92,320 per sovereign, before making charges and GST."
            + extra + " Check the live card on this page for a current figure.")


def _ch_desc():
    """A41 (22 Dec): meta description opens with the dated IBJA 22K and 24K benchmark (rebuilt each day from local-rates.json)."""
    from content_prices import national_rate
    import datetime
    e, _ = national_rate("inr")
    g = (e or {}).get("gold", {})
    if e and "22" in g and "24" in g:
        d = datetime.date.fromisoformat(e["announced"])
        return (f"IBJA rate {d.day} {d.strftime('%b')}: 22K gold ₹{_ch_inr(g['22'])} a gram, ₹{_ch_inr(g['22'] * 8)} a sovereign; 24K ₹{_ch_inr(g['24'])} a gram. "
                "How Chennai's twice daily rate is set, GST and making charges.")
    return "Gold rate in Chennai today: 22K and 24K per gram and per 8 g sovereign, how the twice daily rate is set, GST, making charges and T. Nagar shopping."


_ch_days = [("1 December 2026", 11670, 12731, 170), ("2 December 2026", 11615, 12671, 170), ("3 December 2026", 11900, 12982, 180),
            ("4 December 2026", 11655, 12715, 175), ("5 December 2026", 12100, 13200, 175), ("6 December 2026", 12100, 13200, 175),
            ("7 December 2026", 11995, 13085, 175)]
_ch_rows = [[d, f"₹{_ch_inr(a)}", f"₹{_ch_inr(a * 8)}", f"₹{_ch_inr(b)}", f"₹{c}"] for d, a, b, c in _ch_days]
_ch_twice = [["2 December 2026", "₹91,920", "₹92,920"], ["3 December 2026", "₹94,040", "₹95,200"], ["4 December 2026", "₹94,400", "₹93,240"]]
_ch_bill = []
for _n, _sv in (("Half sovereign", 0.5), ("1 sovereign", 1), ("2 sovereigns", 2), ("5 sovereigns", 5)):
    _gv = 11995 * 8 * _sv
    _mk = _gv * 0.10
    _gst = (_gv + _mk) * 0.03
    _ch_bill.append([_n, f"{8 * _sv:g} g", f"₹{_ch_inr(_gv)}", f"₹{_ch_inr(_mk)}", f"₹{_ch_inr(_gst)}", f"₹{_ch_inr(_gv + _mk + _gst)}"])

guide("gold-rate-in-chennai-today", "Gold Rate in Chennai Today: 22K, 24K per Sovereign and Gram", "Gold rate in Chennai",
      _ch_desc(),
      "tola", 8, live("INR", "Chennai") + featured("gold-rate-in-chennai-today") + f'''
<p><strong>In Chennai, 22K gold is quoted per gram and per sovereign, and one sovereign is 8 grams. On 22 December 2026 the Chennai rate for 22K gold was ₹11,540 per gram, or ₹92,320 per sovereign, before making charges and 3% GST, as reported by DT Next.</strong> (<a href="https://www.dtnext.in/news/chennai/chennai-gold-price-falls-by-rs-215-per-sovereign-on-december-22-2026-check-todays-gold-silver-rate" rel="noopener" target="_blank">source</a>) The rate is announced twice a day, so a quote from the morning can differ from the one you are given in the afternoon.</p>
{_ch_ibja()}

<h2>Recent gold rates in Chennai</h2>
<p>The table shows the closing Chennai rate for each day from 1 to 7 December 2026, as listed by LiveChennai and matched against DT Next's daily reports. The sovereign column is the gram rate multiplied by 8. Silver is per gram.</p>
{tbl(["Date", "22K per gram", "22K per sovereign (8 g)", "24K per gram", "Silver per gram"], _ch_rows, "Chennai gold and silver rates, 1 to 7 December 2026")}
<p>These are a dated record, not today's rate. The 22 December 2026 rate in the answer above was down ₹105 per gram (₹840 per sovereign) from ₹11,645 on 21 December, and silver was ₹160 per gram, <a href="https://www.dtnext.in/news/chennai/chennai-gold-price-falls-by-rs-215-per-sovereign-on-december-22-2026-check-todays-gold-silver-rate" rel="noopener" target="_blank">DT Next reported</a>. On 18 December 2026 <a href="https://www.dtnext.in/news/chennai/chennai-gold-price-fall-by-rs-200-per-sovereign-on-december-18-2026-check-todays-gold-silver-rate" rel="noopener" target="_blank">DT Next reported</a> ₹11,675 per gram, or ₹93,400 per sovereign. On 10 December 2026 <a href="https://www.dtnext.in/news/chennai/chennai-gold-price-rises-by-rs-120-on-december-10-2026-check-todays-gold-silver-rate" rel="noopener" target="_blank">DT Next reported</a> ₹12,025 per gram, or ₹96,200 per sovereign. On 5 December 2026 DT Next reported that the 22K rate rose ₹3,560 per sovereign in one day. For a live figure converted from the world price, use the card above, our <a href="/gold-price/inr/">gold price in India</a> page or the <a href="/gold-price/22k/">22K gold price</a> page.</p>

<h2>Who sets the Chennai gold rate</h2>
<p>Chennai jewellers quote the rate announced by The Jewellers and Diamond Traders' Association, Madras. The association's website says it announces gold and silver rates twice a day, at 9:30 am and 3:30 pm Indian time. DT Next's daily reports show how much the afternoon rate can move.</p>
{tbl(["Date", "22K per sovereign, morning", "22K per sovereign, afternoon"], _ch_twice, "Chennai morning and afternoon 22K rates reported by DT Next, 2 to 4 December 2026")}
<p>If you agree a price in the morning and pay in the afternoon, ask which rate the shop will use. The association's rate is the starting point; a shop's making charge and wastage are its own.</p>

<h2>What is a sovereign of gold?</h2>
<p>A sovereign in Tamil Nadu is a weight of 8 grams of gold, and Chennai rates are quoted per sovereign as well as per gram. The word is shared with the British gold sovereign coin, which the Royal Mint lists at 7.98 grams of 22 carat gold, 916.7 parts per thousand, close to the 8 gram unit and the same purity as 22K jewellery. Our guide on <a href="/guides/what-is-916-gold/">what is 916 gold</a> explains the mark, and our page on <a href="/guides/sovereign-gold-weight/">sovereign gold weight</a> sets the 7.98 g coin beside the 8 g unit. Sri Lanka uses the same 8 gram unit, called a pawn, and Colombo traders quote 22K and 24K per pawn: see the <a href="/guides/gold-rate-in-colombo-today/">gold rate in Colombo today</a>.</p>
{tbl(["Unit", "Grams", "22K value at ₹11,995/g (7 Dec 2026)"], [["Half sovereign", "4 g", f"₹{_ch_inr(11995 * 4)}"], ["1 sovereign", "8 g", "₹95,960"], ["1 tola", "11.6638 g", f"₹{_ch_inr(11995 * 11.6638)}"], ["10 grams", "10 g", f"₹{_ch_inr(119950)}"]], "Chennai gold units and their 22K value on 7 December 2026")}
<p>The tola figure uses the standard listed on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page. The <a href="/tools/gold-unit-converter/">unit converter</a> turns sovereigns, tola and grams into each other.</p>

<h2>How high has the Chennai rate been?</h2>
<p>DT Next reported a record 22K rate of ₹1,22,640 per sovereign, ₹15,330 per gram, on 28 January 2026, and a rate of ₹1,34,400 per sovereign on 29 January 2026, when silver was ₹425 per gram. By early December 2026 the rate was below ₹1,00,000 per sovereign. Past rates are a record only and say nothing about where the price will go next.</p>

<h2>How a Chennai jewellery bill is built</h2>
<p>A bill has four parts: the net gold weight, the rate for 22K, the making charge (sometimes shown with a separate wastage figure) and GST. The GST Council's guidance on gems and jewellery sets GST at 3% of the total value of the jewellery, including the making charge whether it is shown separately or not. The table uses the 7 December 2026 rate and an example making charge of 10%.</p>
{tbl(["Weight", "Grams", "22K gold", "Making at 10% (example)", "GST 3%", "Total"], _ch_bill, "Example 22K jewellery bills in Chennai at the 7 December 2026 rate")}
<p>A paper presented to the India Gold Policy Centre conference at IIM Ahmedabad in 2024 put making charges in India at 6% to 25%, depending on the design. Put each shop's quote into the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> to compare totals, and read <a href="/guides/gold-making-charges-explained/">making charges explained</a> for what to ask.</p>

<h2>T. Nagar, Chennai's jewellery district</h2>
<p>Thyagaraya Nagar, known as T. Nagar, is the city's main shopping district and is known for its many saree and jewellery shops. It is named after Sir Pitty Theagaraya Chetty. Usman Road is described as the costliest commercial stretch in Chennai, and Pondy Bazaar is a second commercial hub beside it. Because every shop starts from the same association rate, the useful comparison between T. Nagar shops is the making charge, wastage and buy back terms.</p>

<h2>Check the hallmark and HUID</h2>
<p>The Press Information Bureau announced that from 1 April 2023 hallmarked gold jewellery must carry a six digit HUID, and that pieces without one cannot be sold. Look for the BIS logo, the purity grade such as 22K916 and the HUID, then check the HUID in the BIS CARE app. Our guide on <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> shows each step.</p>

<h2>Before you pay</h2>
<ul>
<li><strong>Rate and time.</strong> Ask whether the bill uses the 9:30 am or 3:30 pm rate.</li>
<li><strong>Weights.</strong> The bill should show gross weight, stone weight and net gold weight in grams.</li>
<li><strong>Cash limit.</strong> Under section 269ST of the Income-tax Act, 1961, a seller cannot receive ₹2 lakh or more in cash from one person for one transaction.</li>
<li><strong>Buy back.</strong> Ask what the shop deducts when it buys back or exchanges its own jewellery. Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> helps you compare offers.</li>
</ul>
<p>For the national picture, including import duty, read <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a>. Buyers in Kerala use the same 8 gram unit, called a pavan; see our page on the <a href="/guides/gold-rate-in-kerala-today/">gold rate in Kerala</a>. In Bengaluru, shops follow the daily rate of their own jewellers' association; our page on the <a href="/guides/gold-rate-in-bangalore-today/">gold rate in Bangalore</a> compares it with Chennai. In Coimbatore, the Coimbatore Jewellers Association publishes a sovereign rate and a return rate for gold sold back; see the <a href="/guides/gold-rate-in-coimbatore-today/">gold rate in Coimbatore</a>. Tax rates change, so confirm current GST and duty with the Central Board of Indirect Taxes and Customs.</p>''',
      faqs=[("What is the gold rate in Chennai today?", _ch_faq_rate()),
            ("What is the 1 sovereign gold rate in Chennai?", "One sovereign is 8 g, so the sovereign rate is the 22K rate per gram multiplied by 8. At ₹11,540 per gram on 22 December 2026, as reported by DT Next, one sovereign of 22K was ₹92,320 before making charges and 3% GST. A half sovereign (4 g) was ₹46,160."),
            ("How many grams is one sovereign of gold?", "One sovereign is 8 grams of gold in Tamil Nadu. The British sovereign coin weighs 7.98 grams of 22 carat gold."),
            ("What time is the Chennai gold rate announced?", "The association says it announces rates twice a day, at 9:30 am and 3:30 pm Indian time. The afternoon rate can be higher or lower than the morning rate."),
            ("Is GST charged on making charges in Chennai?", "Yes. GST of 3% is charged on the full value of gold jewellery, including the making charge, according to the GST Council's guidance."),
            ("What was the highest gold rate in Chennai in 2026?", "DT Next reported ₹1,34,400 per sovereign for 22K gold on 29 January 2026, after a record of ₹1,22,640 the day before.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("22K, 7 Dec 2026", "₹95,960 per sovereign"), ("1 sovereign", "8 g"), ("GST on gold", "3%")],
      date="2026-12-08", updated="2026-12-22",
      sources=[("The Jewellers and Diamond Traders' Association, Madras: gold and silver rates (published at 9:30 am and 3:30 pm IST)", "https://thejewellersassociation.org/gold-silver-priceapi.php"),
               ("The Royal Mint: The Sovereign 2022 gold proof coin (22 carat, 7.98 g)", "https://royalmint.com/sovereign/sovereign-2022-gold-coin"),
               ("LiveChennai: Chennai gold rate news (daily association rates)", "https://www.livechennai.com/Gold_Rate_news_chennai.asp")],
      corrections=[("2026-12-19", "The opening answer and the sovereign FAQ gave the 7 December rate on a page about today's rate. They now give the latest dated Chennai rate we have checked (18 December, DT Next); the 1 to 7 December table and the bill examples stay as a dated record.")])
