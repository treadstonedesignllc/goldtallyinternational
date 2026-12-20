def _is_latest(kind="p"):
    """Latest All Pakistan Sarafa Gems and Jewellers Association rate from src/static/data/local-rates.json via national_rate("pkr"),
    kept current by A04. 22K falls back to 91.67% of 24K and is labelled when only 24K is held (A09 message 19 Dec)."""
    from content_prices import national_rate
    e, when = national_rate("pkr")
    gr = (e or {}).get("gold", {})
    if not e or "24" not in gr:
        if kind == "faq":
            return ("Shops in Islamabad start from the daily 24K rate announced by the All Pakistan Sarafa Gems and Jewellers Association. "
                    "On 19 December 2026 it was Rs 388,236 per tola. Bazaar boards in the twin cities can quote higher, so ask which rate the shop uses.")
        if kind == "key":
            return ("24K, 19 Dec 2026 (APGJSA)", "Rs 388,236 per tola")
        return ""
    c22 = "" if "22" in gr else " (calculated at 91.67%)"
    g22 = gr.get("22", round(gr["24"] * 0.9167))
    t24, t22 = gr["24"] * TOLA, g22 * TOLA
    if kind == "faq":
        return (f"The latest association rate in our record, of {when}, was Rs {gr['24']:,} per gram for 24K, about Rs {t24:,.0f} per tola, and Rs {g22:,} per gram "
                f"for 22K{c22}, about Rs {t22:,.0f} per tola, before making charges and sales tax. Bazaar boards in Islamabad and Rawalpindi can quote higher, "
                "so ask the shop which rate it is using.")
    if kind == "key":
        return (f"24K, {when} (APGJSA)", f"Rs {t24:,.0f} per tola")
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest association rate: on {when} the All Pakistan Sarafa Gems and Jewellers Association rate was Rs {gr["24"]:,} per gram for 24K, '
            f'about Rs {t24:,.0f} per tola, and Rs {g22:,} per gram for 22K{c22}, about Rs {t22:,.0f} per tola</strong>{cite}, before making charges and sales tax. '
            'Per tola figures are the per gram rate multiplied by 11.6638, so they can differ by a few rupees from the announced tola rate.</p>')


# Two rates for the same day (19 December 2026), per tola of 24K. APGJSA: The Nation, 20 Dec 2026 (Islamabad dateline).
# City boards: Pakera, 19 Dec 2026, from the Karachi Saraf Jewellers Association board as recorded by SarafaRate (buying rate).
_is_apg = 388236
_is_board = [("Islamabad", 403200), ("Rawalpindi", 403500), ("Karachi", 403300), ("Lahore", 403000), ("Peshawar", 415000)]
_is_board_rows = [[c, f"Rs {v:,}", f"Rs {v - _is_apg:,}", f"{(v / _is_apg - 1) * 100:.1f}%"] for c, v in _is_board]
_is_gap = 403200 - _is_apg

# Karats from the APGJSA 19 Dec rate: 24K and 22K per 10 g published (Rs 332,849 and Rs 305,122); 21K and 18K calculated.
_is_g10 = 332849
_is_k = [("24K", 1.0, "published"), ("22K", 305122 / 332849, "published per 10 g"), ("21K", 0.875, "calculated"), ("18K", 0.75, "calculated")]
_is_k_rows = [[k, f"Rs {_is_apg * p:,.0f}", f"Rs {_is_g10 * p:,.0f}", f"Rs {_is_g10 * p / 10:,.0f}", s] for k, p, s in _is_k]
assert abs(305122 / 332849 - 0.9167) < 0.0005

# Example 22K bill at the APGJSA 19 Dec rate with the two ends of the making charge range one rate website gives for Islamabad
# (BaKhabar Pakistan, Rs 800 to Rs 2,500 per tola) and 3% sales tax (Eighth Schedule, serial 78, as on how-to-buy-gold-in-pakistan).
_is_t22 = _is_apg * 305122 / 332849
_is_bill = []
for _t in (1, 2, 5):
    _gv = _is_t22 * _t
    for _m in (800, 2500):
        _mk = _m * _t
        _tx = (_gv + _mk) * 0.03
        _is_bill.append([f"{_t} tola ({_t * TOLA:.2f} g)", f"Rs {_m:,} per tola", f"Rs {_gv:,.0f}", f"Rs {_mk:,}", f"Rs {_tx:,.0f}", f"Rs {_gv + _mk + _tx:,.0f}"])

guide("gold-rate-in-islamabad-today", "Gold Rate in Islamabad Today: 24K, 22K per Tola and 10 Gram", "Gold rate in Islamabad",
      "Gold rate in Islamabad today per tola: the association rate against the twin cities bazaar board, Rawalpindi's Sarafa Bazaar, making charges and tax.",
      "tola", 8, live("PKR", "Islamabad") + featured("gold-rate-in-islamabad-today") + EX + f'''
{_is_latest()}
<p><strong>Islamabad has two gold rates to know. The newspaper rate is the one announced by the All Pakistan Sarafa Gems and Jewellers Association: on 19 December 2026 it was Rs 388,236 per tola for 24K and Rs 305,122 per 10 g for 22K. The bazaar board quoted in the twin cities that day was higher: Rs 403,200 per tola in Islamabad and Rs 403,500 in Rawalpindi, a gap of about Rs {_is_gap:,} a tola.</strong> Ask any shop which of the two it is applying before it weighs your gold. The live card above shows a figure converted from the world price.</p>

<h2>Where the Islamabad rate comes from</h2>
<p>Pakistan's daily rate is announced from Karachi. The Competition Commission of Pakistan, in its November 2025 study of the gold market, says the Karachi Sarafa Association, though unofficial, effectively serves as a centralised price setting body whose daily rates are followed across the country, and that its announcements are not subject to audit or market validation. Newspapers carry the figure with an Islamabad dateline too: The Nation's report of the 19 December 2026 rate, filed from Islamabad, gives Rs 388,236 per tola, Rs 332,849 per 10 g for 24K and gold at $3,657 an ounce.</p>
<p>The capital is also where the trade meets the state over that rate. Dawn reported in July 2025 that senior security officials met bullion traders in Islamabad over price speculation and suspected smuggling, asked them to form a 15 member national committee to report daily rate movements, and urged them to resume the daily rate announcement by 2 pm. Our <a href="/gold-price/pkr/">gold price in Pakistan</a> page tracks the national rate, and the <a href="/guides/gold-rate-in-karachi-today/">gold rate in Karachi</a> page records how the association quotes it.</p>

<h2>The association rate against the bazaar board</h2>
<p>Pakera, a Pakistani news site, compared the city boards on 19 December 2026 using the Karachi Saraf Jewellers Association board as recorded by the rate service SarafaRate. It found that each city's bazaar quotes its own price around a Karachi reference, and that every city board was well above the association's newspaper rate. The table sets the 24K buying rate per tola for each city against the Rs 388,236 association rate for the same day.</p>
{tbl(["City board, 19 Dec 2026", "24K per tola", "Above the APGJSA rate (Rs)", "Above the APGJSA rate (%)"], _is_board_rows, "24K gold per tola on city bazaar boards against the All Pakistan Sarafa Gems and Jewellers Association rate, 19 December 2026")}
<p>Three points stand out for the capital. Islamabad and Rawalpindi were within Rs 300 of each other and of Karachi, so the twin cities do not carry a premium over Karachi the way Peshawar did. The gap to the newspaper rate, about 3.9%, is far larger than any gap between cities. And Pakera reports that the board's selling figure was Rs 1,000 a tola above its buying figure in every city. Rate websites for Islamabad disagree as well: on 20 December 2026 BaKhabar Pakistan showed 24K at Rs 402,700 per tola and PakGold Rs 398,100. Write the rate the shop uses, and its date, on your receipt.</p>

<h2>Rates by karat, per tola and 10 grams</h2>
<p>The association published 24K per tola and per 10 g, and 22K per 10 g, for 19 December 2026. The published 22K figure is 91.67% of 24K, the purity of 22K gold. The 21K and 18K rows are calculated by purity in the same way. This is a dated record of the association rate, not a bazaar quote.</p>
{tbl(["Karat", "Per tola", "Per 10 g", "Per gram", "Figure"], _is_k_rows, "Gold rates by karat from the All Pakistan Sarafa Gems and Jewellers Association rate of 19 December 2026")}
<p>One tola is 11.6638 g; our <a href="/guides/tola-to-grams/">tola to grams</a> guide explains the unit, and the <a href="/tools/karat-purity-converter/">karat and purity converter</a> works out any other karat.</p>

<h2>Gold markets in Islamabad and Rawalpindi</h2>
<p>Most of the capital's gold trade is in Rawalpindi's old city, a short drive from Islamabad, with smaller clusters in Islamabad's sector markets.</p>
<ul>
<li><strong>Sarafa Bazaar, Rawalpindi.</strong> Part of the Raja Bazaar area of the old city. Abrar Sheikh, general secretary of Raja Bazaar's Central Traders Association, called it the area's house of jewellery (APP, October 2024). Dawn reported in 2016 that Sarafa Bazaar and the neighbouring Purana Qila Bazaar connect to Jamia Masjid Road and Murree Road, and that workshops in the upper storeys of Purana Qila's old houses fashion gold into jewellery.</li>
<li><strong>Murree Road and New Sarafa Bazaar, Rawalpindi.</strong> Both have their own traders' bodies: the Murree Road Jewellers Association and the New Sarafa Bazaar Rawalpindi association.</li>
<li><strong>Jinnah Super Market, F-7, Islamabad.</strong> Dawn's 2010 guide to shopping in the capital listed a row of jewellers there, and The Express Tribune described the round Gol Market nearby as a doughnut of jewellers in 2011.</li>
</ul>
<p>Wherever you buy, the rate question is the same: association rate or bazaar board, and of which day.</p>

<h2>Who represents twin cities jewellers</h2>
<p>The <strong>Central Sarafa Union Rawalpindi Islamabad</strong> speaks for the trade in both cities. In May 2026 its president, Sheikh Asif Idris, led a protest on Murree Road against a raid on a Karachi jeweller by FIA and FBR officials, joined by Fayyaz Qureshi, president of New Sarafa Bazaar Rawalpindi, Rana Abdul Quddus, president of the Murree Road Jewellers Association, senior vice president Raja Farzand Ali, and jewellers from Taxila, Attock, Kahuta, Dina and Jhelum (Islamabad Mail, 18 May 2026). Later that month the union called for a fixed tax scheme for jewellers.</p>
<p>Tax enforcement is the trade's main dispute with the state. The Express Tribune reported in September 2025 that the FBR had served notices on jewellers in Islamabad, Rawalpindi, Faisalabad and Multan, and that 50 jewellers in Islamabad alone had returns that did not match their shops or lifestyles. In April 2026, talks at FBR headquarters in Islamabad with jewellers' delegations from Karachi, Lahore and Rawalpindi over the inspection powers of Section 175C ended without agreement, ProPakistani reported. For a buyer, the practical point is a proper receipt: the shop's name, the karat, the weight, the rate and its date, the making charge and the sales tax.</p>

<h2>Making charges, sales tax and a sample bill</h2>
<p>Making charges (mazdoori) are added to the gold rate. BaKhabar Pakistan puts them for Islamabad at typically Rs 800 to Rs 2,500 per tola and notes they are not part of the published sarafa rate; intricate or branded pieces can cost more. Sales tax on locally made gold jewellery is 3% under serial 78 of the Eighth Schedule to the Sales Tax Act, 1990, as published by the FBR to 30 June 2026. The table applies both ends of that making range to 22K at the association rate of 19 December 2026. The figures are examples.</p>
{tbl(["Weight", "Making charge", "22K gold value", "Making", "Sales tax 3%", "Total (example)"], _is_bill, "Example 22K jewellery bills at the association rate of 19 December 2026, with making at Rs 800 and Rs 2,500 per tola")}
<p>At a bazaar board rate about 3.9% higher, the gold value rises by the same share. Ask for the making charge as a total in writing and compare it across shops; the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> builds a bill from your own figures, and <a href="/guides/gold-making-charges-explained/">making charges explained</a> shows how to compare quotes.</p>

<h2>Selling gold in the twin cities</h2>
<ul>
<li><strong>Making charges are not paid back.</strong> When you sell jewellery you are paid for the gold, and Pakera notes the shop may also cut for impurity.</li>
<li><strong>Ask for the selling rate.</strong> The board's two figures were Rs 1,000 a tola apart on 19 December 2026; ask which applies to you and what deduction is made, in writing.</li>
<li><strong>Bring the receipt.</strong> It helps the shop confirm the karat and the weight you paid for.</li>
</ul>
<p>Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> shows how to check an offer against melt value.</p>

<h2>Testing purity</h2>
<p>Do not rely on a stamp alone. The Competition Commission of Pakistan finds that the sector suffers from inadequate compliance with hallmarking and quality standards, that hallmarking protocols introduced by PSQCA and the Bureau of Standards and Metrology are enforced in a limited and geographically uneven way, and it recommends mandatory assaying and hallmarking. We found no public assay or hallmarking office for gold in Islamabad or Rawalpindi. Ask for an electronic or XRF test reading before you pay, have the karat written on the receipt, and for a large purchase get a second test at another shop. Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains what each test shows.</p>

<h2>Bringing gold to Islamabad</h2>
<p>If you fly into Islamabad with jewellery bought abroad, the allowance, the duty and how to declare are in our guide to <a href="/guides/bringing-gold-to-pakistan/">how much gold you can bring to Pakistan</a>, and <a href="/guides/how-to-buy-gold-in-pakistan/">how to buy gold in Pakistan</a> covers the full buying process. Other city pages: <a href="/guides/gold-rate-in-karachi-today/">Karachi</a> and <a href="/guides/gold-rate-in-lahore-today/">Lahore</a>. Past rates do not indicate future prices.</p>''',
      faqs=[("What is the gold rate in Islamabad today?", _is_latest("faq")),
            ("Why is the Islamabad bazaar rate higher than the newspaper rate?", f"The newspaper rate is the All Pakistan Sarafa Gems and Jewellers Association rate; shops quote from a bazaar board set around a Karachi reference. On 19 December 2026 the Islamabad board was Rs 403,200 per tola for 24K, about Rs {_is_gap:,} above the association's Rs 388,236 (Pakera). Ask which rate the shop applies."),
            ("Is gold cheaper in Rawalpindi than in Islamabad?", "Not by much on the board. On 19 December 2026 the 24K board rate was Rs 403,200 per tola in Islamabad and Rs 403,500 in Rawalpindi, according to Pakera. Making charges differ more between shops than the rate does between the two cities."),
            ("Where is the gold market in Rawalpindi?", "Sarafa Bazaar, in the Raja Bazaar area of the old city, next to Purana Qila Bazaar, which connects to Jamia Masjid Road and Murree Road. Murree Road and New Sarafa Bazaar have their own jewellers' associations."),
            ("What are making charges in Islamabad?", "BaKhabar Pakistan puts them at typically Rs 800 to Rs 2,500 per tola, added on top of the gold rate, with 3% sales tax on locally made jewellery. Get the total in writing.")],
      tools=[("/gold-price/pkr/", "Gold price in Pakistan"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[_is_latest("key"), ("Islamabad board, 19 Dec 2026", "Rs 403,200 per tola"), ("1 tola", "11.6638 g")],
      date="2026-12-20",
      sources=[("The Nation: Gold price rises by Rs900 per tola (APGJSA rate for 19 December 2026; Islamabad, 20 December 2026)", "https://www.nation.com.pk/20-Dec-2026/gold-price-rises-rs900-per-tola"),
               ("Pakera: Why the gold rate is not the same in every Pakistani city (city boards and APGJSA rate, 19 December 2026)", "https://pakera.pk/gold-rate-difference-cities-pakistan/"),
               ("Competition Commission of Pakistan: Competition Assessment Study of Pakistan's Gold Market (rate setting, hallmarking)", "https://cc.gov.pk/assets/images/Downloads/assessment_studies/Gold%20Report.pdf"),
               ("Dawn: Transparency in gold trade sought (Islamabad meeting, 29 July 2025)", "https://www.dawn.com/news/1927246/transparency-in-gold-trade-sought"),
               ("Islamabad Mail: Jewellers condemn Karachi raid as illegal (Central Sarafa Union Rawalpindi Islamabad, 18 May 2026)", "https://islamabadmail.com/jewellers-condemn-karachi-raid-illegal/"),
               ("Islamabad Mail: Sarafa Union calls for fixed tax scheme for jewellers (23 May 2026)", "https://islamabadmail.com/sarafa-union-fixed-tax-jewellers/"),
               ("The Express Tribune: FBR cracks down nationwide on tax-evading jewellers (22 September 2025)", "https://tribune.com.pk/story/2568279/fbr-cracks-down-nationwide-on-tax-evading-jewellers"),
               ("ProPakistani: Jewelers could shutdown gold sales all over Pakistan this week (April 2026)", "https://propakistani.pk/2026/04/02/jewelers-could-shutdown-gold-sales-all-over-pakistan-this-week/"),
               ("APP: Raja Bazar, a colonial era business legacy (October 2024)", "https://www.app.com.pk/features/raja-bazar-a-colonial-era-business-legacy/"),
               ("Dawn: Purana Qila, the old city's commercial hub (1 May 2016)", "https://www.dawn.com/news/1255580/purana-qila-the-old-citys-commercial-hub"),
               ("Dawn: Islamabad, capital shopping (7 February 2010)", "https://www.dawn.com/news/518747"),
               ("The Express Tribune: Jinnah Super Market, Islamabad's neglected heart, sweat and soul (7 August 2011)", "https://tribune.com.pk/story/226189/entertainment"),
               ("BaKhabar Pakistan: Gold rate in Islamabad today (20 December 2026; making charges)", "https://bakhabarpakistan.com/en/finance/gold-rates/islamabad/"),
               ("PakGold: Gold rate today Islamabad and Rawalpindi (20 December 2026)", "https://www.pakgold.net/gold-rate-islamabad-rawalpindi"),
               ("Federal Board of Revenue: Sales Tax Act, 1990, updated up to 30 June 2026", "https://download1.fbr.gov.pk/Docs/20267171373418951SalesTaxAct1990updatedupto30.06.2026.pdf")])
