def _lh_latest(kind="p"):
    """Latest sarafa association rate (A41, row 127), from src/static/data/local-rates.json via national_rate("pkr"), kept current by A04.
    kind "p": answer paragraph; "faq": FAQ answer; "key": key figure. Falls back to the dated 12 December record."""
    from content_prices import national_rate
    e, when = national_rate("pkr")
    gr = (e or {}).get("gold", {})
    if not e or "24" not in gr:
        if kind == "faq":
            return "Lahore shops quote from the daily 24K rate announced by the All Pakistan Sarafa Gems and Jewellers Association. On 12 December 2026 it was Rs 395,536 per tola. Check the day's rate before you buy."
        if kind == "key":
            return ("24K, 12 Dec 2026", "Rs 395,536 per tola")
        return ""
    calc = "22" not in gr
    if calc:
        # A33 19 Dec: A04 now stores only the announced 24K rate for PK; 22K is calculated at 91.67%, as on /gold-price/pkr/.
        gr = dict(gr, **{"22": round(gr["24"] * 0.9167)})
    c22 = " (calculated at 91.67%)" if calc else ""
    t24, t22 = gr["24"] * TOLA, gr["22"] * TOLA
    if kind == "faq":
        return (f"Lahore shops quote from the daily rate announced by the All Pakistan Sarafa Gems and Jewellers Association. The latest rate, of {when}, "
                f"was Rs {gr['24']:,} per gram for 24K (about Rs {t24:,.0f} per tola) and Rs {gr['22']:,} per gram for 22K{c22} (about Rs {t22:,.0f} per tola), "
                "before sales tax and making charges. Check the day's rate before you buy.")
    if kind == "key":
        return (f"24K, {when}", f"Rs {t24:,.0f} per tola")
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest association rate: on {when} it was Rs {gr["24"]:,} per gram for 24K, about Rs {t24:,.0f} per tola, '
            f'and Rs {gr["22"]:,} per gram for 22K{c22}, about Rs {t22:,.0f} per tola</strong>{cite}, before sales tax and making charges. '
            'Per tola figures are the per gram rate multiplied by 11.6638, so they can differ by a few rupees from the announced tola rate. '
            'The 12 December figures below are a dated record of how the rate is quoted.</p>')


_lh_t24 = 395536
_lh_k = [(24, 1.0), (22, 0.9167), (21, 0.875), (18, 0.75)]
_lh_rows = [[f"{k}K", f"{p * 100:.2f}%", f"Rs {_lh_t24 * p:,.0f}", f"Rs {_lh_t24 * p / 2:,.0f}"] for k, p in _lh_k]
_lh_bill = []
for _t in (0.5, 1, 2, 5):
    _gv = g(22, "PKR") * TOLA * _t
    _mk = 5000 * _t
    _lh_bill.append([f"{_t:g} tola", f"{_t * TOLA:.2f} g", money(_gv, "PKR", 0), money(_mk, "PKR", 0), money(_gv + _mk, "PKR", 0)])

guide("gold-rate-in-lahore-today", "Gold rate in Lahore today: tola rates and markets", "Gold rate in Lahore",
      "Gold rate in Lahore today: the daily sarafa rate per tola by karat, Sooha Bazar and the Walled City markets, making charges and the rules for selling gold.",
      "tola", 8, live("PKR", "Lahore") + featured("gold-rate-in-lahore-today") + EX + f'''
{_lh_latest()}
<p><strong>The gold rate in Lahore starts from the daily sarafa rate for 24K gold announced by the All Pakistan Sarafa Gems and Jewellers Association, quoted per tola and per 10 grams. On 12 December 2026 that rate was Rs 395,536 per tola for 24K, which works out to about Rs 362,600 per tola for 22K and Rs 346,100 for 21K.</strong> Lahore jewellers add a making charge on top, and the karat of the piece decides how much of the 24K rate you pay for.</p>


<h2>How the Lahore rate is set</h2>
<p>Pakistan's daily gold rate is announced in Karachi and reported nationally by newspapers including Dawn and ARY News. Lahore shops quote from that rate. The city's trade body is the Lahore Division Sarafa and Jewelers Association, which asked the police for the procedures described further down this page. For the live figure converted from the world price, use the card above or our <a href="/gold-price/pkr/">gold price in Pakistan</a> page. Our <a href="/guides/gold-rate-in-karachi-today/">gold rate in Karachi</a> page shows the recent run of published rates, and the <a href="/guides/gold-rate-in-islamabad-today/">gold rate in Islamabad</a> page compares city bazaar boards with the association rate. Faisalabad shops quote within a few hundred rupees of Lahore; the <a href="/guides/gold-rate-in-faisalabad-today/">gold rate in Faisalabad</a> page covers Rail Bazaar and the pathoor rate.</p>

<h2>Rates by karat, per tola</h2>
<p>Most jewellery is made in a lower karat than 24K, because pure gold is soft. To price a lower karat, multiply the 24K rate by the karat's purity. The table applies this to the 24K rate of 12 December 2026. Only the 24K rate was published; the other rows are calculated, and the half tola column helps with rings and earrings.</p>
{tbl(["Karat", "Purity", "Per tola", "Per half tola"], _lh_rows, "Gold rates by karat calculated from the 12 December 2026 24K rate")}
<p>This is a dated record, not today's rate. The <a href="/tools/karat-purity-converter/">karat and purity converter</a> does the same calculation for any karat, and our guide to <a href="/guides/21k-gold-explained/">21K gold</a> explains that karat in detail.</p>

<h2>Lahore's gold markets</h2>
<p>The centre of the gold trade is in the Walled City. According to the Walled City of Lahore Authority:</p>
<ul>
<li><strong>Sarafa Bazaar, also called Sooha Bazar,</strong> is at Rang Mahal Chowk. It has more than 500 shops dealing in bullion and in buying and selling gold, with design and melting workshops, and it sells both machine made and traditional handmade jewellery.</li>
<li><strong>Wacho Wali Bazaar,</strong> near Rang Mahal Chowk at the end of the Sarafa Bazaar, begins with a row of silver jewellery shops.</li>
<li><strong>The Gem Stone Market,</strong> between Shah Alam Gate and Lohari Gate, has about 55 shops.</li>
</ul>
<p>The Authority notes that most shops in the gold market were owned by Hindu families before Partition, and that jewellery became its main trade after 1960. Outside the Walled City, Ichhra has a busy jewellery market, as Pakistan Observer reported in January 2026.</p>

<h2>Making charges in Lahore</h2>
<p>Lahore jewellers charge for making (labour, or mazdoori) per tola, per gram or as a total for the piece. The table shows a 22K bill using our example price and an example making charge of Rs 5,000 per tola. It shows the method only.</p>
{tbl(["Weight", "Grams", "22K gold value (example)", "Making at Rs 5,000 per tola (example)", "Total (example)"], _lh_bill, "Example 22K jewellery bills in Lahore")}
<p>Ask for the making charge as a total in writing, then compare it across shops as a share of the gold value. Our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> explains how, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> adds the parts for you.</p>

<h2>Selling gold in Lahore: bring your CNIC</h2>
<p>In January 2026, Lahore police issued standard operating procedures for investigations involving jewellers, at the request of the Lahore Division Sarafa and Jewelers Association. Pakistan Observer reported that, under these procedures, association members must record the particulars of anyone who sells them gold: a copy of the seller's CNIC, the seller's photograph, the signature of someone who can identify the seller, and an entry in the association's jewellery purchase register. In practice:</p>
<ul>
<li>Take your CNIC when you sell or exchange gold in Lahore.</li>
<li>Expect the shop to photograph you and record the sale.</li>
<li>Bring the original receipt if you have it, which also helps the shop confirm the karat.</li>
<li>Ask for the deduction in writing and compare two or three offers.</li>
</ul>
<p>Our guide to <a href="/guides/how-to-sell-gold-safely/">selling gold safely</a> covers what to expect, and <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> shows how to check an offer against melt value.</p>

<h2>Checking purity before you buy</h2>
<p>Hallmarking is not consistently applied in Pakistan: the Competition Commission of Pakistan points to weak compliance with hallmarking and quality standards in the gold trade. Ask for an electronic or XRF test reading before you pay, and have the karat written on the receipt. For a large purchase, get a second test elsewhere. Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains what each test shows, and <a href="/guides/how-to-buy-gold-in-pakistan/">how to buy gold in Pakistan</a> covers the receipt to keep.</p>''',
      faqs=[("What is the gold rate in Lahore today?", _lh_latest("faq")),
            ("Where is the gold market in Lahore?", "Sarafa Bazaar, also called Sooha Bazar, is at Rang Mahal Chowk in the Walled City and has more than 500 shops, according to the Walled City of Lahore Authority. Ichhra also has a jewellery market."),
            ("Do I need my CNIC to sell gold in Lahore?", "Yes, expect to show it. Under procedures issued in January 2026, association jewellers record a copy of the seller's CNIC, a photograph and an entry in a purchase register."),
            ("How do I work out the 22K rate per tola?", "Multiply the 24K rate per tola by 0.9167. At the 12 December 2026 rate of Rs 395,536, that gives about Rs 362,600 per tola.")],
      tools=[("/gold-price/pkr/", "Gold price in Pakistan"), ("/tools/karat-purity-converter/", "Karat and Purity Converter"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator")],
      keyfigs=[_lh_latest("key"), ("Sooha Bazar", "500+ shops"), ("1 tola", "11.6638 g")],
      sources=[("The Nation, 13 December 2026: Gold price surges by Rs6,400 per tola (APGJSA rate, 24K Rs395,536 per tola, Rs339,108 per 10 g)", "https://www.nation.com.pk/13-Dec-2026/gold-price-surges-rs6-400-per-tola")],
      corrections=[("2026-12-16", "The opening answer, the first FAQ and the key figure gave only the 12 December rate on a page about today's rate. They now show the latest rate announced by the association, updated with each new announcement; the 12 December figures stay as a dated record.")],
      updated="2026-12-16", date="2026-12-07")
