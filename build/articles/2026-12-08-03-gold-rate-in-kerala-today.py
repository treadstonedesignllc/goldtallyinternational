def _kl_inr(n):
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


# 16 to 25 Dec 2026: Goodreturns last-10-days table, matched day by day against KeralaGold's per gram and pavan lists (A11, 25 Dec)
_kl_days = [("16 December 2026", 11710, 12775), ("17 December 2026", 11700, 12764), ("18 December 2026", 11675, 12737),
            ("19 December 2026", 11685, 12748), ("20 December 2026", 11685, 12748), ("21 December 2026", 11645, 12704),
            ("22 December 2026", 11540, 12589), ("23 December 2026", 11560, 12611), ("24 December 2026", 11640, 12698),
            ("25 December 2026", 11665, 12726)]
_kl_g = _kl_days[-1][1]
_kl_d = _kl_days[-1][0]
_kl_ds = "25 Dec 2026"
_kl_rows = [[d, f"₹{_kl_inr(a)}", f"₹{_kl_inr(a * 8)}", f"₹{_kl_inr(b)}"] for d, a, b in _kl_days]
_kl_bill = []
for _n, _pv in (("Half pavan", 0.5), ("1 pavan", 1), ("2 pavan", 2), ("5 pavan", 5)):
    _gv = _kl_g * 8 * _pv
    _mk = _gv * 0.08
    _gst = (_gv + _mk) * 0.03
    _kl_bill.append([_n, f"{8 * _pv:g} g", f"₹{_kl_inr(_gv)}", f"₹{_kl_inr(_mk)}", f"₹{_kl_inr(_gst)}", f"₹{_kl_inr(_gv + _mk + _gst)}"])


def _kl_dated(faq=False):
    """Dated 22K benchmark per pavan and per gram from local-rates.json "IN" (IBJA, kept by A04) for the Kerala lede
    (A41, queue row 25). Plain fallback when the file is missing or the rate is more than 4 days old."""
    import json as _j, os as _o, datetime as _dt
    try:
        ind = _j.load(open(_o.path.join(_o.path.dirname(__file__), "..", "src", "static", "data", "local-rates.json"), encoding="utf-8"))["IN"]
        d = _dt.date.fromisoformat(ind["announced"])
        g22 = float(ind["gold"]["22"])
        g24 = ind["gold"].get("24")
        assert g22 > 0 and (_dt.date.today() - d).days <= 4
    except Exception:
        return ("Kerala uses the AKGSMA board rate per pavan of 8 grams; for a live figure see our <a href=\"/gold-price/inr/\">gold price in India</a> page." if not faq
                else "Kerala uses the daily board rate set by the All Kerala Gold and Silver Merchants Association, quoted per pavan of 8 grams. The gold price in India page on this site shows a live 22K figure per gram.")
    when = f"{d.day} {d.strftime('%B %Y')}"
    pv = f"₹{_kl_inr(g22 * 8)}"
    if faq:
        return (f"The latest national benchmark, the IBJA rate of {when}, was ₹{_kl_inr(g22)} per gram for 22K gold, which is {pv} per pavan of 8 grams. "
                "Kerala shops use the AKGSMA board rate, which is built from the same world price and checked against the Mumbai market, so it can differ by a small margin. "
                "GST at 3% and the making charge are added on top.")
    t24 = f", with 24K gold at ₹{_kl_inr(g24)} per gram" if g24 else ""
    return (f"<strong>The latest national benchmark in our data, the IBJA rate of {when}, puts 22K gold at ₹{_kl_inr(g22)} per gram, "
            f"which is {pv} per pavan{t24}.</strong> Kerala's own board rate, set by the AKGSMA, is checked against this Mumbai benchmark "
            "and can differ by a small margin, so ask the shop for its rate of the day.")

guide("gold-rate-in-kerala-today", "Gold Rate in Kerala Today: 22K per Pavan (8 g) and Gram", "Gold rate in Kerala",
      "Gold rate in Kerala today: the dated 22K rate per pavan (8 g) and per gram, recent AKGSMA board rates, and how making charges and 3% GST build the bill.",
      "tola", 8, live("INR", "Kerala") + featured("gold-rate-in-kerala-today") + f'''
<p>In Kerala, gold is priced per pavan, and one pavan (also called a sovereign) is 8 grams. The daily rate is set by the All Kerala Gold and Silver Merchants Association (AKGSMA), can change more than once a day, and excludes GST, making charges and hallmarking fees.</p>
<p>{_kl_dated()}</p>
<p>The last Kerala board rate recorded on this page, for {_kl_d}, was ₹{_kl_inr(_kl_g * 8)} per pavan of 22K gold, or ₹{_kl_inr(_kl_g)} per gram.</p>

<h2>Recent gold rates in Kerala</h2>
<p>The table shows the Kerala rate for each day from 16 to 25 December 2026, as listed by Goodreturns and matched against the daily list on KeralaGold, which gave one rate for each of these days. The pavan column is the gram rate multiplied by 8.</p>
{tbl(["Date", "22K per gram", "22K per pavan (8 g)", "24K per gram"], _kl_rows, "Kerala gold rates, 16 to 25 December 2026")}
<p>These are a dated record, not today's rate. Over these ten days the 22K rate moved within ₹170 per gram; the largest one day move was a cut of ₹105 per gram (₹840 per pavan) on 22 December. On 25 December Goodreturns gave 18K at ₹9,544 per gram. Earlier in the month the rate moved much faster: Kerala9 reported a rise of ₹3,560 per pavan on 5 December 2026. For a live figure, use the card above, our <a href="/gold-price/inr/">gold price in India</a> page or the <a href="/gold-price/22k/">22K gold price</a> page.</p>

<h2>How the AKGSMA sets the Kerala rate</h2>
<p>Onmanorama and BankBazaar both describe a single daily state rate set by the All Kerala Gold and Silver Merchants Association. In a 2022 statement reported by Asianet News, the association explained its method:</p>
<ul>
<li>It takes the international gold price in dollars published by the LBMA around 9:30 am Indian time.</li>
<li>It converts that price to rupees at the Reserve Bank of India's exchange rate around 9:35 am.</li>
<li>It adds import duty to reach a price for 995 gold, then converts that to 916, which is 22K.</li>
<li>It checks the result against the Mumbai market and bank rates in Kerala and adds a small margin, which Asianet reported as up to 2%.</li>
</ul>
<p>Because import duty is built into the rate, a change in duty moves the Kerala price at once. PTI reported that India raised the import duty on gold from 6% to 15% with effect from 13 May 2026. Our page on the <a href="/guides/gold-rate-in-mumbai-today/">gold rate in Mumbai</a> explains the IBJA benchmark that Kerala checks against.</p>

<h2>Why two Kerala rates sometimes appear</h2>
<p>The association has had a public split. Dhanam Online reported in 2025 that two factions of the AKGSMA, one led by its president Justin Palathra and the other by its treasurer S. Abdul Nazar, published different rates on the same day, with a gap of ₹80 per sovereign in the example it gave. Asianet also reported in 2022 that some large jewellers sold below the association's rate. If two shops quote different board rates, ask which announcement each one is using.</p>

<h2>What is a pavan of gold?</h2>
<p>A pavan is 8 grams of gold. Kerala Kaumudi, Kerala9 and Oneindia all quote Kerala rates per pavan or per sovereign of 8 grams, and Tamil Nadu uses the same 8 gram sovereign. The table converts the {_kl_d} rate into the units Kerala buyers use.</p>
{tbl(["Unit", "Grams", f"22K value at ₹{_kl_inr(_kl_g)}/g ({_kl_ds})"], [[_u, _gr, f"₹{_kl_inr(_kl_g * _m)}"] for _u, _gr, _m in (("1 gram", "1 g", 1), ("Half pavan", "4 g", 4), ("1 pavan", "8 g", 8), ("10 grams", "10 g", 10), ("1 tola", "11.6638 g", 11.6638))], "Kerala gold units and their 22K value on " + _kl_d)}
<p>The tola figure uses the standard on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page, and the <a href="/tools/gold-unit-converter/">unit converter</a> handles all of these units.</p>

<h2>Kerala's 2026 record</h2>
<p>Kerala Kaumudi reported that the 22K rate reached a record ₹1,31,160 per sovereign, ₹16,395 per gram, on 29 January 2026, and Onmanorama reported the same peak. Manorama News reported that the rate first passed ₹1.2 lakh per pavan on 28 January 2026. Kerala Kaumudi reported in mid November 2026 that the rate had fallen below ₹1 lakh per sovereign. These figures are history only and do not indicate where the price will go.</p>

<h2>How a Kerala jewellery bill is built</h2>
<p>Kerala9 notes that the board rate excludes GST, making charges and hallmarking fees. The GST Council's guidance sets GST on gold jewellery at 3% of the total value, including the making charge. A paper presented to the India Gold Policy Centre conference at IIM Ahmedabad in 2024 put making charges in India at 6% to 25% and noted that Kerala designs such as the nagapadam and palakka mala carry higher charges. The table uses the {_kl_d} rate and an example making charge of 8%.</p>
{tbl(["Weight", "Grams", "22K gold", "Making at 8% (example)", "GST 3%", "Total"], _kl_bill, "Example 22K jewellery bills in Kerala at the " + _kl_d + " rate")}
<p>Ask each shop for its making charge as a total in rupees so you can compare like with like. The <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> builds the bill from your figures, <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> walks through the formula line by line, and <a href="/guides/gold-making-charges-explained/">making charges explained</a> covers what to ask.</p>

<h2>Thrissur and Kerala's gold trade</h2>
<p>Thrissur is known as the centre of gold jewellery making in Kerala. Wikipedia's article on the gold business in Thrissur describes the city as a hub for South India, citing earlier estimates of about 3,000 manufacturing units and 40,000 artisans. The Week reported in 2024 that South India is the country's largest gold consuming zone and that the World Gold Council's India chief described Kerala as the heart of the gold business.</p>

<h2>Check the hallmark and HUID</h2>
<p>The Press Information Bureau announced that from 1 April 2023 hallmarked gold jewellery must carry a six digit HUID. Look for the BIS logo, the purity grade such as 22K916 and the HUID, then check it in the BIS CARE app. Our guide on <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> explains each step, and <a href="/guides/what-is-916-gold/">what is 916 gold</a> covers the 22K mark.</p>

<h2>Before you pay</h2>
<ul>
<li><strong>Rate and time.</strong> Ask which AKGSMA announcement the bill uses, as the rate can change during the day.</li>
<li><strong>Weights.</strong> Ask for gross weight, stone weight and net gold weight in grams on the bill.</li>
<li><strong>Cash limit.</strong> Under section 269ST of the Income-tax Act, 1961, a seller cannot receive ₹2 lakh or more in cash from one person for one transaction.</li>
<li><strong>Buy back.</strong> Ask what the shop deducts when it buys back its own jewellery, and read our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a>.</li>
</ul>
<p>Buyers in Tamil Nadu use the same 8 gram unit, called a sovereign; see the <a href="/guides/gold-rate-in-chennai-today/">gold rate in Chennai</a> and, across the border from Palakkad, the <a href="/guides/gold-rate-in-coimbatore-today/">gold rate in Coimbatore</a>. Shops in Karnataka's capital price per gram and per 10 grams; see the <a href="/guides/gold-rate-in-bangalore-today/">gold rate in Bangalore</a>. Our guide on <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> covers the national rules. Confirm current GST and duty rates with the Central Board of Indirect Taxes and Customs before a large purchase.</p>''',
      faqs=[("What is the gold rate in Kerala today?", _kl_dated(faq=True)),
            ("What is the price of 1 pavan of gold in Kerala?", f"Multiply the 22K rate per gram by 8. At the Kerala board rate of {_kl_d}, ₹{_kl_inr(_kl_g)} per gram, one pavan was ₹{_kl_inr(_kl_g * 8)} before 3% GST and the making charge; with an 8% example making charge the bill comes to about ₹{_kl_inr(_kl_g * 8 * 1.08 * 1.03)}."),
            ("How many grams is one pavan of gold?", "One pavan, also called a sovereign, is 8 grams of gold. Half a pavan is 4 grams."),
            ("How does the AKGSMA fix the gold rate?", "According to the association's 2022 statement, it converts the LBMA dollar price to rupees at the RBI rate, adds import duty, converts 995 gold to 916, checks the Mumbai market and adds a small margin."),
            ("Why do some Kerala shops show different gold rates?", "Two factions of the AKGSMA have at times published separate rates, and some large jewellers price below the association's rate. Ask which announcement the shop is using."),
            ("What was Kerala's highest gold rate in 2026?", "Kerala Kaumudi reported a record of ₹1,31,160 per sovereign, ₹16,395 per gram, for 22K gold on 29 January 2026.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("22K, " + _kl_ds, f"₹{_kl_inr(_kl_g * 8)} per pavan"), ("1 pavan", "8 g"), ("GST on gold", "3%")],
      sources=[('Goodreturns: Gold rate in Kerala, last 10 days (22K and 24K per gram, 16 to 25 December 2026; 18K ₹9,544 per gram on 25 December)', 'https://www.goodreturns.in/gold-rates/kerala.html'),
               ('KeralaGold: Kerala gold rate per gram and daily pavan rates (22K, December 2026)', 'https://www.keralagold.com/kerala-gold-rate-per-gram.htm'),
               ('Onmanorama, 2 February 2026: Kerala gold prices swing wildly, drop ₹9,800 (Kerala rate above ₹1.31 lakh per sovereign at the January peak)', 'https://www.onmanorama.com/news/business/2026/02/02/kerala-gold-rates-volatility.html'),
               ('Karnataka Commercial Taxes Department: Schedule of CGST rates on goods as on 31 March 2021 (headings 7108 and 7113 at 1.5% CGST, 3% with SGST)', 'https://gst.kar.nic.in/Documents/General/GSTratescheduleforgoodsason31032021.pdf')],
      date="2026-12-08", updated="2026-12-25")
