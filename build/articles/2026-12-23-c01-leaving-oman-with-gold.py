_OMR_PEG = 0.3845  # rials per US dollar, the fixed peg (see /gold-price/omr/)


def _om_g(k):
    """Example gold value per gram in rials, from the site's example spot price and the dollar peg."""
    return SPOT / OZT * {24: 1.0, 22: 0.9167, 21: 0.875, 18: 0.75}[k] * _OMR_PEG


def _om(v, dp=0):
    return f"OMR {v:,.{dp}f}"


_om_rows = [[f"{_k}K", _om(_om_g(_k), 2), f"{6000 / _om_g(_k):,.0f} g"] for _k in (24, 22, 21, 18)]

_om_wife_worn = 110 * _om_g(22)
_om_wife_new = 40 * _om_g(22)
_om_husband = 10 * _om_g(22) + 2500


def _omr6k_dated(faq=False):
    """Dated grams of gold worth OMR 6,000 from the reference spot price (A43, 23 Dec); plain fallback without it."""
    from registry import REF, REF_FX, ref_has, ref_karat_g
    if not REF or not ref_has("OMR"):
        if faq:
            return ("It depends on the day's price. Divide OMR 6,000 by the rial price per gram for your karat, shown on the gold price in "
                    "Oman page on this site. Cash you carry counts towards the same total.")
        return ('<p>The grams that add up to OMR 6,000 depend on the day\'s price; the table below shows them at an example price, and the '
                '<a href="/gold-price/omr/">gold price in Oman</a> page has today\'s rate.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    k24, k22, k21, k18 = (6000 / (ref_karat_g(k) * REF_FX["rates"]["OMR"]) for k in (24, 22, 21, 18))
    if faq:
        return (f"At the last reported world price ({when}), OMR 6,000 was the gold value of about {k22:,.0f} g of 22K, {k21:,.0f} g of 21K "
                f"or {k24:,.0f} g of 24K. Cash and gemstones you carry count towards the same total, so the weight you can carry without "
                "declaring is lower if you also carry cash.")
    return (f"<p><strong>At the last reported world price ({when}), OMR 6,000 was the gold value of about {k22:,.0f} g of 22K, "
            f"{k21:,.0f} g of 21K, {k24:,.0f} g of 24K or {k18:,.0f} g of 18K.</strong> Cash you carry is added to the same total, "
            "and a shop invoice that includes making charges and VAT shows a higher value than the gold alone.</p>")


guide("leaving-oman-with-gold", "Leaving Oman With Gold: The OMR 6,000 Declaration Rule", "Leaving Oman with gold",
      "Taking gold out of Oman: no gram limit, but gold, gemstones and cash worth OMR 6,000 or more must be declared. The law, penalties, grams and an example.",
      "dubai", 7, f'''
<p><strong>Oman sets no gram limit on gold a traveller takes out of the country, but anyone entering, leaving or transiting Oman with cash, precious metals or gemstones worth OMR 6,000 or more in total must declare them to Oman Customs. Gold counts whether it is jewellery or bars. Failing to declare is a criminal offence under the Anti-Money Laundering Law, punishable by up to three years in prison, a fine of up to OMR 10,000, or both.</strong></p>
<p>The rule comes from Article 53 of the Law on Combating Money Laundering and Terrorism Financing (Royal Decree No. 30/2016), with the OMR 6,000 figure set by the National Committee in Decision No. 1/2017. Oman Customs' traveller services page, opened on 23 December 2026, says travellers declare currencies, bearer securities, banknotes and "precious metals or gemstones convertible into cash" above six thousand rials, and its declaration form is for anyone carrying "6,000 (six thousand) Omani Rials or more". On 29 October 2025 Oman Customs told the Oman Observer that gold follows the same rule "whether manufactured or in bars".</p>
{_omr6k_dated()}

<h2>The rules in one table</h2>
{tbl(["What you carry out", "Rule", "Source"], [
    ["Gold jewellery and gold bars", "No gram limit; declare if your total of gold, gems and cash reaches OMR 6,000", "Oman Customs traveller services; Oman Customs via Oman Observer, 29 October 2025"],
    ["Gemstones (diamonds, pearls and others)", "Added to the same OMR 6,000 total", "Oman Customs traveller services"],
    ["Cash, cheques and other bearer instruments", "Added to the same total, in any currency", "AML Law, Article 53; Oman Customs traveller services"],
    ["Direction", "Entering, leaving and transiting Oman", "AML Law, Article 53; Oman Customs via Times of Oman, 30 October 2025"],
    ["Questions about the source", "Customs may ask where the money or gold came from and what it is for", "AML Law, Article 53"],
    ["Not declaring or declaring falsely", "Customs seizes the undeclared cash for up to 45 days, extendable once by the Public Prosecution", "AML Law, Article 55"],
    ["Penalty for an individual", "Up to 3 years in prison, a fine of up to OMR 10,000, or both", "AML Law, Article 98"],
], "Oman customs rules for gold carried out of the country by travellers")}

<h2>How much gold is OMR 6,000?</h2>
{EX}
{tbl(["Karat", "Example gold value per gram", "Grams worth OMR 6,000"], _om_rows, "Grams of gold worth OMR 6,000 at an example price")}
<p>These figures use the site's example world price and the rial's fixed rate of 0.3845 to the US dollar. They are the gold value only. The <a href="/gold-price/omr/">gold price in Oman</a> page gives today's rial rate per gram, and the <a href="/tools/gold-value-calculator/">gold value calculator</a> works out each piece from its weight and karat. Most jewellery sold in Oman is 22K or 21K; Muttrah Souq traders quote the gram price "without workmanship" and add the making charge on top. Keep the shop's official invoice for the declaration; <a href="/guides/how-to-buy-gold-in-oman/">how to buy gold in Oman</a> covers the stamp, the 5% VAT and the OMR 5,000 card payment rule.</p>

<h2>Does jewellery you wear count?</h2>
<p>Oman's published texts do not say. The customs page covers "precious metals or gemstones convertible into cash" with no exception for pieces on the body, and Oman Customs said in October 2025 that manufactured gold follows the same rule as bars. Saudi Arabia, by contrast, states outright that worn jewellery counts. The safe reading in Oman is to add what you wear to what is in your bag. If you are unsure, declaring costs nothing; not declaring a large amount risks seizure and prosecution.</p>
<p>The texts also differ on the exact boundary. The customs page says amounts that "exceed" OMR 6,000 in one place and "6,000 or more" on the form, and Oman Customs told the Times of Oman "equal to or exceeding". Treat OMR 6,000 itself as declarable.</p>

<h2>How to declare when you leave</h2>
<ol>
<li><strong>Add up everything you carry.</strong> Gold at today's rate, gemstones, and cash in every currency. Use the day's price, not the price on an old receipt.</li>
<li><strong>Fill in the currency declaration.</strong> Oman Customs runs an electronic cash declaration system: its traveller services page links to the declaration form, and Oman Customs told the Times of Oman that travellers can file before they reach the border. Otherwise declare to the customs officer at the airport or land border.</li>
<li><strong>Bring proof.</strong> Oman Customs lists identification and proof of the source of the funds; for gold, the purchase invoice is the usual proof, and for family jewellery whatever record you have, such as old invoices or a valuation.</li>
<li><strong>Answer questions about the source.</strong> Article 53 lets customs ask where the money or gold came from and what it is for. Article 54 has customs keep each declaration for at least five years.</li>
<li><strong>Keep your copy.</strong> It shows the gold left Oman legally, and helps if the customs where you land asks where it came from.</li>
</ol>

<h2>Worked example: a couple flying from Muscat to Kochi</h2>
<p>A couple living in Muscat fly home to Kerala. The wife wears 110 g of 22K jewellery bought over the years and carries a new 40 g 22K set bought in Muttrah for her daughter's wedding, with its invoice. The husband wears a 10 g 22K ring and carries OMR 2,500 in cash.</p>
{tbl(["Traveller", "What they carry", "Value at the example price", "Declare in Oman?"], [
    ["Wife", "110 g of worn 22K jewellery and a new 40 g 22K set", _om(_om_wife_worn + _om_wife_new), "Yes: OMR 6,000 or more"],
    ["Husband", "10 g 22K ring and OMR 2,500 cash", _om(_om_husband), "No: below OMR 6,000"],
], "Worked example: how the Oman OMR 6,000 declaration applies to a couple leaving with gold")}
<p>The worn jewellery alone is worth {_om(_om_wife_worn)} at the example price, so the new set is what takes the wife over the line. At any 22K rate above about {_om(6000 / 110, 2)} a gram, her worn pieces alone reach OMR 6,000. Declaring in Muscat is separate from what she owes on landing: India's duty free allowance for a woman is 40 g of jewellery after more than a year abroad, so the Indian side needs its own check in <a href="/guides/bringing-gold-to-india-from-abroad/">how much gold you can bring to India</a>.</p>

<h2>Where you land: one line per country</h2>
<p>Oman Customs only checks that you declare. What you pay depends on where you arrive:</p>
<ul>
<li><strong>India:</strong> 40 g of jewellery duty free for a woman and 20 g for anyone else, after more than a year abroad; bars and coins always pay duty. See <a href="/guides/bringing-gold-to-india-from-abroad/">bringing gold to India</a> (also <a href="/hi/guides/bringing-gold-to-india-from-abroad/" hreflang="hi">in Hindi</a>), and <a href="/guides/how-much-gold-can-you-keep-at-home-in-india/">how much gold you can keep at home in India</a> for the income tax search limits once it is there; <a href="/guides/selling-gold-in-india/">selling gold in India</a> explains what a buyer deducts if you sell it later.</li>
<li><strong>Pakistan:</strong> personal jewellery in reasonable quantity, with no gram or tola limit in the Baggage Rules. See <a href="/guides/bringing-gold-to-pakistan/">bringing gold to Pakistan</a>.</li>
<li><strong>Bangladesh:</strong> 100 g of jewellery duty free once a year, plus one bar of up to 117 g with duty. See <a href="/guides/bringing-gold-to-bangladesh/">bringing gold to Bangladesh</a>.</li>
<li><strong>Nepal:</strong> 25 g duty free for a man and 50 g for a woman, up to 100 g more with duty. See <a href="/guides/bringing-gold-to-nepal/">bringing gold to Nepal</a>.</li>
<li><strong>Sri Lanka:</strong> worn personal jewellery is not taxed, other jewellery is declared and taxed, and gold biscuits are refused. See <a href="/guides/bringing-gold-to-sri-lanka/">bringing gold to Sri Lanka</a>.</li>
<li><strong>Philippines:</strong> only PHP 10,000 of new goods enters tax free, and every piece needs a true fineness stamp. See <a href="/guides/bringing-gold-to-the-philippines/">bringing gold to the Philippines</a>, and the <a href="/guides/gold-rate-in-manila-today/">gold rate in Manila</a> for what the same karat costs at home.</li>
<li><strong>United Arab Emirates, by road or air:</strong> declare gold and cash over AED 60,000 on arrival. See <a href="/guides/dubai-gold-customs-allowance/">the UAE gold customs rule</a>.</li>
<li><strong>Saudi Arabia:</strong> declare gold, worn jewellery included, and cash worth SAR 40,000 or more. See <a href="/guides/leaving-saudi-arabia-with-gold/">the Saudi declaration rule</a>.</li>
<li><strong>Qatar, by road or air:</strong> declare gold, precious stones and cash worth QAR 50,000 or more on arrival. See <a href="/guides/leaving-qatar-with-gold/">the Qatar declaration rule</a>.</li>
<li><strong>Kenya:</strong> jewellery you already own and wear pays no duty; new jewellery above the passenger allowance pays 25% import duty and 16% VAT, and gold bars are declared. See <a href="/guides/bringing-gold-to-kenya/">bringing gold to Kenya</a>.</li>
<li><strong>Indonesia:</strong> gold bought abroad shares each passenger's USD 500 duty-free allowance, and above it pays 10% import duty plus VAT. See <a href="/guides/bringing-gold-to-indonesia/">bringing gold to Indonesia</a>; <a href="/guides/how-to-buy-gold-in-indonesia/">how to buy gold in Indonesia</a> covers bars, jewellery and the tax on each there.</li>
</ul>

<h2>Coming back into Oman</h2>
<p>The OMR 6,000 declaration applies on arrival too. Separately, new goods you bring in are free of customs duty only within the traveller exemption, which Royal Oman Police Decision No. 110/2026 rewrote. Published in the Official Gazette (issue 1659) on 2 August 2026 and in force from 3 August 2026, its Article 19 exempts personal effects and gifts only if their total value is no more than OMR 300, they are in non-commercial quantities, the traveller is not a frequent visitor to customs offices or a trader in the goods, and cigarettes do not exceed 200. The decision does not mention jewellery, so new gold bought abroad above OMR 300 should be expected to be dutiable; keep invoices for jewellery you take out and bring back, so you can show it left with you. Article 30 of the same decision sets fines of OMR 50 to OMR 1,000 for a declaration that misstates value, type, weight or origin.</p>
<p>Oman Customs' own traveller page still lists 400 cigarettes, the limit before the August 2026 change, so check the Gazette text when the two disagree.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Counting cash only.</strong> The OMR 6,000 total includes precious metals and gemstones as well as cash.</li>
<li><strong>Thinking bars and jewellery are treated differently.</strong> Oman Customs says gold follows the same rule, manufactured or in bars.</li>
<li><strong>Leaving out worn jewellery.</strong> Nothing in the published texts exempts it; count it.</li>
<li><strong>Valuing old jewellery at its old price.</strong> Gold bought at a lower price may now be worth far more; use today's rate.</li>
<li><strong>Assuming a family shares one threshold.</strong> Article 53 applies to each person entering or leaving with the cash or gold they carry, so declare each piece with the person carrying it, with its invoice.</li>
<li><strong>Treating a declaration in Muscat as an allowance at home.</strong> It does not reduce the duty owed where you land.</li>
</ul>
<p>For declaring in other countries, see <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>. This page explains the published rules; it is not advice to buy or move gold. Confirm the current position with Oman Customs before you travel.</p>''',
      faqs=[("How much gold can I take out of Oman?", "There is no gram limit. Anyone leaving, entering or transiting Oman with cash, precious metals or gemstones worth OMR 6,000 or more in total must declare them to Oman Customs, under Article 53 of the Anti-Money Laundering Law (Royal Decree No. 30/2016)."),
            ("How many grams of gold is OMR 6,000?", _omr6k_dated(faq=True)),
            ("Does Oman count gold jewellery or only gold bars?", "Both. Oman Customs said in October 2025 that gold follows the same declaration rule whether manufactured or in bars, and its traveller page covers all precious metals and gemstones convertible into cash."),
            ("What happens if I do not declare gold in Oman?", "Under Article 98 of the Anti-Money Laundering Law, failing to declare or declaring falsely is punishable by up to three years in prison, a fine of up to OMR 10,000, or both. Article 55 lets customs seize undeclared cash for up to 45 days."),
            ("What is the duty free allowance for travellers arriving in Oman?", "Personal effects and gifts worth no more than OMR 300 in total, in non-commercial quantities, under Article 19 as rewritten by Royal Oman Police Decision No. 110/2026, in force from 3 August 2026.")],
      tools=[("/gold-price/omr/", "Gold price in Oman"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home")],
      keyfigs=[("Declaration threshold", "OMR 6,000"), ("Gram limit", "None set"), ("Maximum fine", "OMR 10,000")],
      date="2026-12-23",
      sources=[("Oman Customs: Traveller services (declaration of currencies, precious metals and gemstones; traveller exemptions)", "https://www.customs.gov.om/en/traveller-services/"),
               ("Central Bank of Oman: Law on Combating Money Laundering and Terrorism Financing, Royal Decree No. 30/2016 (English translation), Articles 53 to 55 and 98", "https://cbo.gov.om:443/sites/assets/Documents/English/LawRegulations/AMLCFTLawEnglish8Sept16.pdf"),
               ("Qanoon.om: Royal Oman Police Decision No. 110/2026 amending the Executive Regulation of the GCC Common Customs Law, 28 July 2026 (Arabic)", "https://qanoon.om/p/2026/rop20260110/"),
               ("Oman Observer: Follow guidelines on cash, gold declarations: Oman Customs, 29 October 2025", "https://www.omanobserver.om/article/1178864/oman/rop/follow-guidelines-on-cash-gold-declarations-oman-customs"),
               ("Times of Oman: How much cash you can carry while entering or exiting Oman, 30 October 2025", "https://timesofoman.com/article/164468-do-you-know-how-much-cash-you-can-carry-while-entering-exiting-oman"),
               ("Oman Observer: Oman Customs outlines duty exemption rules for personal goods, gifts, 5 August 2026", "https://www.omanobserver.om/article/1194007/oman/rop/oman-customs-outlines-duty-exemption-rules-for-personal-goods-gifts")])
