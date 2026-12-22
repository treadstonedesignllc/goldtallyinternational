_in_g = g(24, "INR")
_in_rows = []
for _w in (10, 20, 50, 100):
    _v = _w * _in_g
    _in_rows.append([f"{_w} g bar or coin, 999", money(_v, "INR", 0), money(_v * 0.10, "INR", 0)])


def _bi_inr(n):
    s = str(int(round(n)))
    if len(s) <= 3:
        return "₹" + s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return "₹" + ",".join(parts) + "," + tail


def _bi_rates():
    """(22K, 24K per gram, date text) from the latest IBJA rate in local-rates.json, or (None, None, None)."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    gold = (e or {}).get("gold") or {}
    if not gold.get("22") or not gold.get("24"):
        return None, None, None
    return gold["22"], gold["24"], when


def _bi_lede():
    """Dated rupee value of the duty free jewellery allowance and the duty on 10 g and 100 g bars (A41, 13 Dec)."""
    g22, g24, when = _bi_rates()
    if not g22:
        return ""
    return (f'<p><strong>In rupees:</strong> at the India Bullion and Jewellers Association (IBJA) rate of {when} ({_bi_inr(g22)} per gram for 22K, {_bi_inr(g24)} for 24K), '
            f'40 g of 22K jewellery is worth about {_bi_inr(40 * g22)} and 20 g about {_bi_inr(20 * g22)}. '
            f'The 10% basic customs duty on a 10 g bar of 24K gold comes to about {_bi_inr(g24)}, and on a 100 g bar about {_bi_inr(10 * g24)}; '
            f'if the 5% cess is also charged (15% in all), about {_bi_inr(1.5 * g24)} and {_bi_inr(15 * g24)}. '
            'Customs assesses its own value, so treat these as a guide to the size of the bill.</p>')


def _bi_duty_table():
    """Duty table at the dated IBJA 24K rate; falls back to the example price table."""
    g22, g24, when = _bi_rates()
    if not g24:
        return (f'<p>The table applies the 10% basic customs duty to bars and coins at our <strong>example</strong> price of {money(_in_g, "INR")} per gram of 24K gold. Customs officers decide the value they assess, so your bill can differ. The table shows basic customs duty only; ask customs whether any other levy applies on the day you land.</p>'
                + tbl(["What you bring", "Example value", "Basic customs duty at 10%"], _in_rows, "Example customs duty on gold bars and coins brought to India"))
    rows = [[f"{w:,} g bar or coin, 999", _bi_inr(w * g24), _bi_inr(w * g24 * 0.10), _bi_inr(w * g24 * 0.15)] for w in (10, 20, 50, 100, 1000)]
    return (f'<p>The table applies the 10% basic customs duty to bars and coins at the IBJA 24K rate of {_bi_inr(g24)} per gram on {when}. Customs officers decide the value they assess, so your bill can differ. The last column adds the 5% cess (15% in all), the total to expect if customs charges it on passenger gold.</p>'
            + tbl(["What you bring", f"Value at the IBJA rate of {when}", "Basic customs duty at 10%", "With 5% cess, 15%"], rows, f"Customs duty on gold bars and coins brought to India at the IBJA rate of {when}"))


def _bi_faq_duty():
    g22, g24, when = _bi_rates()
    if not g24:
        return ""
    return f" At the IBJA 24K rate of {_bi_inr(g24)} per gram on {when}, that is about {_bi_inr(g24)} on a 10 g bar and {_bi_inr(10 * g24)} on 100 g. Customs may assess a different value."


guide("bringing-gold-to-india-from-abroad", "How Much Gold Can I Bring to India? 2026 Duty Free Limit", "Gold allowance India",
      "Duty free gold limit for India in 2026: 40 g or 20 g of jewellery, up to 1 kg of bars or coins at 10% duty, the duty in rupees today, and how to declare.",
      "dubai", 8, EX + f'''
<p><strong>Under India's Baggage Rules, 2026, a resident or tourist of Indian origin who has lived abroad for more than one year can bring in up to 40 grams of gold jewellery duty free if the passenger is a woman, and up to 20 grams if not. Gold bars and coins are not covered by any free allowance: an eligible passenger can bring up to 1 kg of gold after at least six months abroad by paying customs duty: 10% basic customs duty since 13 May 2026, plus a 5% cess where customs charges it, so budget for up to 15%.</strong> These are the Indian customs rules for gold in 2026, and they are the same whichever country you fly from (Dubai, Singapore, Thailand, the US or anywhere else). Gold beyond your allowance must be declared at the Red Channel.</p>
{_bi_lede()}
<p>The rules were issued as Notification No. 14/2026-Customs (N.T.) on 1 February 2026 and came into force on 2 February 2026, replacing the Baggage Rules, 2016. Customs rules change, so confirm the current position with the Central Board of Indirect Taxes and Customs (CBIC) before you fly.</p>

<h2>The gold allowances at a glance</h2>
{tbl(["What you carry", "Who it applies to", "Rule in 2026"], [
    ["Jewellery, duty free", "Woman resident or tourist of Indian origin, abroad more than one year", "Up to 40 g"],
    ["Jewellery, duty free", "Any other resident or tourist of Indian origin, abroad more than one year", "Up to 20 g"],
    ["Gold bars and coins", "Every passenger", "Not part of any free allowance; must be declared"],
    ["Gold bars, coins or ornaments at the passenger rate", "Eligible passenger: Indian passport holder or person of Indian origin, abroad at least six months", "Up to 1 kg, basic customs duty 10%, paid in convertible foreign currency"],
    ["General free allowance for other goods", "Resident, tourist of Indian origin, or foreigner on a visa other than a tourist visa, arriving by air or sea", "Value up to ₹75,000"],
    ["General free allowance for other goods", "Tourist of foreign origin", "Value up to ₹25,000"],
], "Indian customs gold allowances under the Baggage Rules, 2026")}
<p class="sm">Sources: Baggage Rules, 2026, Rules 5 and 6 and Annexure I; the 2026 passenger FAQ published by Bangalore Customs; Notification 15/2026-Customs.</p>

<h2>What changed in 2026</h2>
<p>The old rules capped duty free jewellery by value as well as weight. The Press Information Bureau said the new jewellery limits are set "solely on weight basis", with the outdated value caps removed. The general free allowance for other goods rose to ₹75,000 for residents and tourists of Indian origin. Passengers arriving by land receive only used personal effects needed for daily life.</p>
<p>Rule 2 of the 2026 rules defines jewellery as articles of adornment ordinarily worn by a person. That is why a bar or coin does not count as jewellery, even when it is small. Annexure I goes further and lists "gold or silver, in any form, other than ornaments" among the goods excluded from every free allowance.</p>

<h2>Who counts as an eligible passenger for gold bars?</h2>
<p>The customs passenger FAQ for the 2026 rules says an eligible passenger of Indian origin, or one holding a valid Indian passport, may bring gold and ornaments under Notification No. 45/2025-Customs of 24 October 2025, provided that:</p>
<ul>
<li>the passenger is returning after a stay abroad of not less than six months;</li>
<li>the duty is paid in convertible foreign currency; and</li>
<li>the quantity does not exceed one kilogram of gold per eligible passenger.</li>
</ul>
<p>Two entries in that notification cover passengers. Serial number 194(i) covers gold bars, other than tola bars, that carry the refiner's engraved serial number and weight in metric units, and gold coins of at least 99.5% purity. Serial number 194(ii) covers gold in any other form, including tola bars and ornaments, but not ornaments studded with stones or pearls. Notification No. 15/2026-Customs raised the rate for both from 5% to 10% with effect from 13 May 2026. Notification No. 02/2026-Customs added a line saying these entries have no effect after 31 March 2027, so check the rate again if you travel after that date.</p>
<h2>Is the duty on passenger gold 10% or 15%?</h2>
<p>Two different notifications are involved, and news reports often merge them. <strong>Basic customs duty</strong> on gold brought by an eligible passenger is 10%: Notification No. 15/2026-Customs of 12 May 2026 replaced "5%" with "10%" against serial number 194, in force from 13 May 2026. The <strong>15% figure</strong> reported for gold imports, as <a href="https://english.news.cn/asiapacific/20260513/1a86f0de8f6e48ab831e6bf605695390/c.html">Xinhua reported on 13 May 2026</a>, is that 10% plus a 5% Agriculture Infrastructure and Development Cess (AIDC) set by Notification No. 16/2026-Customs of the same date.</p>
<p>Mumbai Customs Zone III's import guidelines for gold (page updated 14 December 2026) say an eligible passenger may bring gold "in accordance with Notification 45/2025-customs dated 24.10.2025 read with Notification No. 15/2026-Customs dated 12.05.2026 and Notification 16/2026-customs dated 12.05.2026". Because the cess notification is listed for passengers too, expect the cess on top of the 10% and plan for a total of up to 15% of the value customs assesses. We could not open the text of Notification 16/2026 itself, so ask the customs officer for the total rate before you pay.</p>
{tbl(["Charge", "Rate from 13 May 2026", "Set by"], [
    ["Basic customs duty, eligible passenger gold (bars, coins, ornaments)", "10%", "Notification 45/2025-Customs, serial 194, as amended by Notification 15/2026-Customs"],
    ["Agriculture Infrastructure and Development Cess (AIDC) on gold", "5% (news reports)", "Notification 16/2026-Customs"],
    ["Total to plan for", "Up to 15%", "Both, where customs charges the cess on passenger gold"],
], "Customs duty on gold brought to India by passengers, 2026")}
<p><strong>Tariff value.</strong> Duty on gold that claims serial number 194 is worked out on a tariff value that CBIC fixes in US dollars and revises about every two weeks, not on the price on your receipt. Notification No. 107/2026-Customs (N.T.), dated 15 December 2026, set the tariff value at US$1,185 per 10 grams for gold in any form under serial number 194 and for gold bars and coins, in force from 16 December 2026. That was US$16 more than the previous value. Check the latest notification before you travel, because the figure changes with the world price.</p>

<h2>How much duty on gold bars? Worked examples</h2>
{_bi_duty_table()}
<p>For today's rupee figures, see the <a href="/gold-price/inr/">gold rate in India</a> page; to compare with the shop rate in the UAE, see the <a href="/gold-price/aed/">gold rate in Dubai today</a>. Bringing a full kilo? Our guide to the <a href="/guides/how-to-buy-1-kg-gold-bar/">1 kg gold bar</a> covers its size, fineness and value. Convert grams, tolas and ounces with the <a href="/tools/gold-unit-converter/">gold unit converter</a>. Standard weights and purities are listed in <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>.</p>

<h2>Does the jewellery allowance include gold worn on the body?</h2>
<p>The rule refers to jewellery "in bona fide baggage", and CBIC's FAQ explains that used personal jewellery a passenger may reasonably require is cleared duty free, while bona fide personal jewellery beyond that is cleared on payment of duty. The rules do not set a separate jewellery limit for children. Allowances cannot be pooled: each passenger's free allowance is their own and cannot be combined with another passenger's.</p>

<h2>How to declare gold at an Indian airport</h2>
<ol>
<li><strong>File the declaration.</strong> Passengers carrying dutiable or prohibited goods must declare them electronically in Form CBD-I, through ICEGATE or the Atithi app, up to three days before arrival.</li>
<li><strong>Use the Red Channel.</strong> CBIC's FAQ lists gold bullion among the items that send you to the Red Channel. The Green Channel is only for passengers with nothing to report.</li>
<li><strong>Pay the duty.</strong> Eligible passengers pay duty on gold in convertible foreign currency, so carry enough foreign currency or check the payment options before you travel.</li>
<li><strong>Keep the receipt.</strong> Keep the customs receipt together with the shop invoice showing weight and purity.</li>
</ol>
<p>Minors' declarations are filed by a family member or legal guardian. If you carry foreign currency notes above US$5,000, or currency notes and travellers' cheques together above US$10,000, a separate Currency Declaration Form applies.</p>

<h2>Taking your own gold abroad and back</h2>
<p>If you travel out of India wearing valuable jewellery and plan to bring it home, CBIC's FAQ says you can obtain an Export Certificate in Form CBD-III before departure so it is cleared without question on return. The certificate is valid until your first return to India or for six months, whichever comes first.</p>

<h2>What happens if you do not declare gold?</h2>
<p>CBIC's FAQ says undeclared or misdeclared goods may be detained and are dealt with under the Customs Act, 1962. Detained dutiable goods can be cleared on payment of duty, interest and storage charges. Goods in commercial quantities are not treated as baggage at all. Our step by step guide on <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a> covers the red and green channels and the receipts to carry on any trip.</p>

<h2>Is it worth buying gold abroad for India?</h2>
<p>That depends on the price difference, the duty and your allowance, not on the headline rate alone. Our <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a> compares the total cost, and <a href="/guides/is-gold-cheaper-in-dubai/">is gold cheaper in Dubai</a> explains the costs that can cancel a saving. For the UAE side of the trip, read <a href="/guides/dubai-gold-customs-allowance/">how much gold you can take from Dubai</a>, and for buying at home see <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> and <a href="/guides/check-bis-hallmark-huid/">how to check a BIS hallmark</a>. This page explains the rules; it is not advice to buy, and you should confirm the current rates with customs before you travel.</p>''',
      faqs=[("What are the Indian customs rules for gold in 2026?", "Under the Baggage Rules, 2026, in force from 2 February 2026, a passenger of Indian origin who has lived abroad for more than one year can bring 40 g of gold jewellery duty free (women) or 20 g (others). Bars and coins have no free allowance. An eligible passenger can bring up to 1 kg of gold after six months abroad at 10% basic customs duty, plus a 5% cess where charged. Gold above the free limit must be declared at the Red Channel."),
            ("How much gold jewellery can a woman bring to India duty free?", "Up to 40 grams, if she is a resident or tourist of Indian origin who has lived abroad for more than one year, under Rule 6 of the Baggage Rules, 2026."),
            ("How much gold can a man bring from Dubai to India?", "Up to 20 grams of jewellery duty free after more than one year abroad. An eligible passenger can also bring up to 1 kg of gold, including bars and coins, on payment of 10% basic customs duty after at least six months abroad."),
            ("Can I bring gold coins or bars to India duty free?", "No. The Baggage Rules, 2026 exclude gold or silver in any form other than ornaments from every free allowance. Bars and coins must be declared and duty paid."),
            ("What is the customs duty on gold for passengers in India?", "Basic customs duty for eligible passengers is 10% under Notification 45/2025-Customs as amended by Notification 15/2026-Customs, in force from 13 May 2026. Mumbai Customs also lists Notification 16/2026-Customs, which sets a 5% cess on gold, for passenger gold, so plan for up to 15% in all. Duty is paid in convertible foreign currency." + _bi_faq_duty()),
            ("Is there a gold limit for tourists visiting India?", "The 40 g and 20 g duty free jewellery limits apply to residents and tourists of Indian origin who have lived abroad for more than one year. A tourist of foreign origin has a general free allowance of goods worth up to ₹25,000. Gold or silver in any form other than ornaments is outside every free allowance, so bars and coins must be declared."),
            ("How much gold is allowed from Singapore to India?", "The same as from any other country: 40 g of jewellery duty free for a woman and 20 g for others, after more than one year abroad, and up to 1 kg of gold for an eligible passenger after six months abroad on payment of duty. The country you fly from does not change India's limits."),
            ("When did the new Indian baggage rules start?", "The Baggage Rules, 2026 came into force on 2 February 2026 under Notification No. 14/2026-Customs (N.T.) dated 1 February 2026.")],
      tools=[("/tools/dubai-vs-home-gold-price/", "Dubai vs Home"), ("/gold-price/inr/", "Gold rate in India"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("Jewellery, women", "40 g duty free"), ("Jewellery, others", "20 g duty free"), ("Passenger duty on gold", "10% plus 5% cess, up to 1 kg")],
      date="2026-12-10", updated="2026-12-23",
      sources=[("Union Budget 2026: Baggage Rules, 2026, Notification No. 14/2026-Customs (N.T.)", "https://www.indiabudget.gov.in/doc/cen/cus1426.pdf"),
               ("TaxGuru: text of Notification No. 107/2026-Customs (N.T.), tariff values from 16 December 2026 (gold US$1,185 per 10 g)", "https://taxguru.in/custom-duty/cbic-revises-customs-tariff-values-gold-silver-oils-areca-nuts-16-december-2026.html"),
               ("Press Information Bureau: Baggage Rules, 2026 notified, 2 February 2026", "https://pib.gov.in/PressReleasePage.aspx?PRID=2222384"),
               ("Bangalore Customs: Passenger FAQ under the Baggage Rules, 2026", "https://bangalorecustoms.gov.in/wp-content/uploads/2026/02/cco_faq_2026.pdf"),
               ("Union Budget 2026: Notification No. 02/2026-Customs", "https://www.indiabudget.gov.in/doc/cen/cus0226.pdf"),
               ("TaxGuru: text of Notification No. 15/2026-Customs raising gold duty to 10%", "https://taxguru.in/custom-duty/customs-duty-gold-silver-increased-10-percent.html"),
               ("Mumbai Customs Zone III: Import guidelines for gold and valuables (updated 14 December 2026)", "https://mumbaicustomszone3.gov.in/import-guidelines-for-gold-valuable"),
               ("Xinhua: India hikes import duty on gold, silver, 13 May 2026", "https://english.news.cn/asiapacific/20260513/1a86f0de8f6e48ab831e6bf605695390/c.html")])
