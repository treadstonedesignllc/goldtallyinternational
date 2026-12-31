_sa_rows = []
for _k in (24, 22, 21, 18):
    _pg = g(_k, "SAR")
    _sa_rows.append([f"{_k}K", money(_pg, "SAR"), f"{40000 / _pg:,.0f} g"])

_sa_wife_worn = 90 * g(21, "SAR")
_sa_wife_new = 30 * g(21, "SAR")
_sa_husband = 6 * g(21, "SAR") + 8000


def _sar40k_dated(faq=False):
    """Dated grams of gold worth SAR 40,000 from the reference spot price (A43, 19 Dec); plain fallback without it."""
    from registry import REF, REF_FX, ref_has, ref_karat_g
    if not REF or not ref_has("SAR"):
        if faq:
            return ("It depends on the day's price. Divide SAR 40,000 by the riyal rate per gram for your karat, shown on the gold price in "
                    "Saudi Arabia page on this site, and remember that cash you carry counts towards the same total.")
        return ('<p>The grams that add up to SAR 40,000 depend on the day\'s price; the table below shows them at an example price, and the '
                '<a href="/gold-price/sar/">gold price in Saudi Arabia</a> page has today\'s rate.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    k24, k22, k21, k18 = (40000 / (ref_karat_g(k) * REF_FX["rates"]["SAR"]) for k in (24, 22, 21, 18))
    if faq:
        return (f"At the last reported world price ({when}), SAR 40,000 was the gold value of about {k21:,.0f} g of 21K, {k22:,.0f} g of 22K "
                f"or {k24:,.0f} g of 24K. Cash, gold bars and gemstones you carry count towards the same total, and an invoice that includes "
                "making charges and VAT shows a higher value than the gold alone, so the weight you can carry without declaring is usually lower.")
    return (f"<p><strong>At the last reported world price ({when}), SAR 40,000 was the gold value of about {k21:,.0f} g of 21K, "
            f"{k22:,.0f} g of 22K, {k24:,.0f} g of 24K or {k18:,.0f} g of 18K.</strong> Cash you carry counts towards "
            "the same total, and an invoice that includes making charges and VAT shows a higher value than the gold alone.</p>")


guide("leaving-saudi-arabia-with-gold", "Leaving Saudi Arabia With Gold: SAR 40,000 Declaration Rule", "Leaving Saudi Arabia with gold",
      "Taking gold out of Saudi Arabia: no gram limit, but declare gold, jewellery and cash worth SAR 40,000 or more, worn pieces included. Fines, forms, grams.",
      "dubai", 7, f'''
<p><strong>Saudi Arabia sets no gram limit on gold a traveller takes out of the country, but every traveller leaving or entering the Kingdom must declare gold, jewellery, precious metals, gemstones and cash worth SAR 40,000 or more in total. Jewellery you are wearing counts. Not declaring brings a fine of 25% of the value seized on a first violation and 50% on a repeat, and more if money laundering is suspected.</strong></p>
<p>The threshold was SAR 60,000 until June 2026, when the updated implementing regulation of the Anti-Money Laundering Law lowered it to SAR 40,000, as Okaz and other Saudi papers reported on 26 June 2026. The Zakat, Tax and Customs Authority (ZATCA) declaration page, last updated on 26 August 2026 and opened on 19 December 2026, now gives SAR 40,000. Many travel pages and older official listings still quote SAR 60,000.</p>
{_sar40k_dated()}

<h2>The rules in one table</h2>
{tbl(["What you carry out", "Rule", "Source"], [
    ["Gold jewellery, new, used or worn", "No gram limit; declare if it brings your total to SAR 40,000 or more", "ZATCA declaration page; ZATCA news, 16 April 2023 (new, used or worn)"],
    ["Gold bars and coins (bullion)", "Same SAR 40,000 declaration; bars are named in the list", "ZATCA e-service 217"],
    ["Cash and bearer instruments", "Added to the same total as your gold", "ZATCA declaration page"],
    ["Proof of ownership", "Official papers showing the gold is yours, such as the purchase invoice, when you declare", "ZATCA e-service 217; Okaz, 26 June 2026"],
    ["Items prohibited for export and subsidised items", "Must be declared on departure whatever their value", "ZATCA e-service 217"],
    ["Not declaring or declaring falsely", "Fine of 25% of the seized value (first violation), 50% (repeat), if no link to crime is suspected", "ZATCA declaration page"],
    ["Suspected money laundering", "Full amount seized, case sent to the Public Prosecution; up to 10 years in prison, a fine of up to SAR 5 million, or both", "ZATCA declaration page; AML Law Article 23"],
], "Saudi customs rules for gold carried out of the Kingdom by travellers")}

<h2>How much gold is SAR 40,000?</h2>
{EX}
{tbl(["Karat", "Example gold value per gram", "Grams worth SAR 40,000"], _sa_rows, "Grams of gold worth SAR 40,000 at an example price")}
<p>These figures are the gold value only, at the example price above. The <a href="/gold-price/sar/">gold price in Saudi Arabia</a> page gives today's rate per gram, and the <a href="/tools/gold-value-calculator/">gold value calculator</a> works out the value of each piece from its weight and karat. Most Saudi jewellery is 21K, 87.5% gold; see <a href="/guides/21k-gold-explained/">21K gold explained</a>.</p>

<h2>Does jewellery you wear count?</h2>
<p>Yes. When ZATCA announced the declaration rule in April 2023, it listed gold bullion, precious metals, gemstones and jewellery "whether new, used or worn". Its current declaration page lists gold, precious metals, stones and fine jewellery without any exception for pieces on the body. A wedding set and bangles worn through the airport are therefore added to the gold in your bag and the cash in your wallet.</p>
<p>The page phrases the duty as falling on each traveller, so each person counts what they carry. It does not say how officers treat gold that belongs to one family member but is carried by another, so declare each piece with the person carrying it, with its invoice.</p>

<h2>How to declare when you leave</h2>
<ol>
<li><strong>Fill in the declaration before you reach the airport.</strong> Use the ZATCA app or the "Submit Customs Declaration for Travelers" e-service on the ZATCA website. The service is free, and it gives you a reference number.</li>
<li><strong>List each item with its value.</strong> Group the gold by karat and weight, and give the invoice value for new pieces.</li>
<li><strong>Bring the papers.</strong> ZATCA's e-service says that when gold bars, precious metals or jewellery are declared, official papers proving ownership must be submitted. A purchase invoice is the usual proof; for old family jewellery, carry whatever record you have, such as the old invoices or a valuation.</li>
<li><strong>Visit the customs declaration office.</strong> ZATCA says departing passengers find it after the check-in counters and before the departure hall. Show the reference number and the gold to the officer.</li>
<li><strong>Keep your copy.</strong> It shows the gold left the Kingdom legally, and helps if your destination's customs asks where it came from.</li>
</ol>
<p>A declaration is not a ban or a fee: the e-service is free, and the declaration lets customs check that the gold and cash are yours and legitimate.</p>

<h2>Worked example: a family leaving Riyadh on final exit</h2>
<p>A couple finish a contract in Riyadh and fly home. The wife wears 90 g of 21K jewellery bought over the years and carries a new 30 g 21K necklace for her sister, with its invoice. The husband wears a 6 g 21K ring and carries SAR 8,000 in cash.</p>
{tbl(["Traveller", "What they carry", "Value at the example price", "Declare?"], [
    ["Wife", "90 g of worn 21K jewellery and a new 30 g 21K necklace", money(_sa_wife_worn + _sa_wife_new, "SAR", 0), "Yes: SAR 40,000 or more"],
    ["Husband", "6 g 21K ring and SAR 8,000 cash", money(_sa_husband, "SAR", 0), "No: below SAR 40,000"],
    ["Wife, not declaring", "The same jewellery", "First violation fine of 25%: " + money((_sa_wife_worn + _sa_wife_new) * 0.25, "SAR", 0), "Seized and fined, if no crime is suspected"],
], "Worked example: how the Saudi SAR 40,000 declaration applies to a family leaving with gold")}
<p>The worn jewellery alone is worth {money(_sa_wife_worn, "SAR", 0)} at the example price, so the new necklace is what takes the wife over the line. At any 21K rate above about {money(40000 / 90, "SAR", 0)} a gram, the worn pieces alone reach SAR 40,000. Check the day's 21K rate before you fly rather than relying on the price you paid years ago; our page on the <a href="/guides/gold-rate-in-riyadh-today/">gold rate in Riyadh</a> explains how the city's jewellers set their board rates, and the <a href="/guides/gold-rate-in-jeddah-today/">gold rate in Jeddah</a> compares a souq bill with a showroom bill.</p>

<h2>Where you land: one line per country</h2>
<p>Saudi customs only checks that you declare. What you pay depends on the country you fly to:</p>
<ul>
<li><strong>India:</strong> 40 g of jewellery duty free for a woman and 20 g for anyone else, after more than a year abroad; bars and coins always pay duty. See <a href="/guides/bringing-gold-to-india-from-abroad/">how much gold you can bring to India</a>, also <a href="/hi/guides/bringing-gold-to-india-from-abroad/" hreflang="hi">in Hindi</a>.</li>
<li><strong>Pakistan:</strong> personal jewellery in reasonable quantity, with no gram or tola limit in the Baggage Rules. See <a href="/guides/bringing-gold-to-pakistan/">bringing gold to Pakistan</a>.</li>
<li><strong>Bangladesh:</strong> 100 g of jewellery duty free once a year, plus one bar of up to 117 g with duty. See <a href="/guides/bringing-gold-to-bangladesh/">bringing gold to Bangladesh</a>.</li>
<li><strong>Philippines:</strong> only PHP 10,000 of new goods enters tax free, and every piece needs a true fineness stamp such as 875. See <a href="/guides/bringing-gold-to-the-philippines/">bringing gold to the Philippines</a>, and the <a href="/guides/gold-rate-in-manila-today/">gold rate in Manila</a> for what the same karat costs at home.</li>
<li><strong>Nepal:</strong> 25 g duty free for a man and 50 g for a woman, up to 100 g more with duty. See <a href="/guides/bringing-gold-to-nepal/">bringing gold to Nepal</a>.</li>
<li><strong>Sri Lanka:</strong> worn personal jewellery is not taxed, other jewellery is declared and taxed, and gold biscuits are refused. See <a href="/guides/bringing-gold-to-sri-lanka/">bringing gold to Sri Lanka</a>.</li>
<li><strong>Kenya:</strong> jewellery you already own and wear pays no duty; new jewellery above the passenger allowance pays 25% import duty and 16% VAT, and gold bars are declared. See <a href="/guides/bringing-gold-to-kenya/">bringing gold to Kenya</a>, and <a href="/guides/gold-rate-in-nairobi-today/">gold rate in Nairobi today</a> for how shops there price gold.</li>
<li><strong>Indonesia:</strong> gold bought here shares each passenger's USD 500 duty-free allowance, and above it pays 10% import duty plus VAT; umrah travellers get no larger allowance. See <a href="/guides/bringing-gold-to-indonesia/">bringing gold to Indonesia</a>, and <a href="/guides/how-to-buy-gold-in-indonesia/">buying gold in Indonesia</a> to compare with prices and tax at home.</li>
<li><strong>United Arab Emirates:</strong> declare gold and cash over AED 60,000 on arrival or departure. See <a href="/guides/dubai-gold-customs-allowance/">the UAE gold customs rule</a>.</li>
<li><strong>Qatar, by road or air:</strong> declare gold, precious stones and cash worth QAR 50,000 or more on arrival. See <a href="/guides/leaving-qatar-with-gold/">the Qatar declaration rule</a>.</li>
</ul>

<h2>Coming back into Saudi Arabia</h2>
<p>The same SAR 40,000 declaration applies when you arrive. ZATCA's arrival list also covers goods in commercial quantities and new personal purchases or gifts worth more than SAR 3,000, which are declared and pay duty. If you take valuable jewellery on a holiday and bring it back, keep the departure declaration and the invoices together so you can show the pieces left with you. For the rules on buying in the Kingdom, including 15% VAT on jewellery and the official purity marks, see <a href="/guides/how-to-buy-gold-in-saudi-arabia/">how to buy gold in Saudi Arabia</a>.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Using the old SAR 60,000 figure.</strong> It was lowered to SAR 40,000 in June 2026. Many websites, and some older government listings, have not caught up.</li>
<li><strong>Leaving out worn jewellery.</strong> ZATCA counts jewellery whether new, used or worn.</li>
<li><strong>Counting the gold only.</strong> Cash, bars, coins and gemstones you carry are added to the same total.</li>
<li><strong>Valuing old jewellery at its old price.</strong> The value is today's, not what you paid ten years ago.</li>
<li><strong>Throwing away invoices.</strong> ZATCA asks for papers proving ownership when you declare, and your destination's customs may ask for them too.</li>
<li><strong>Treating the Saudi rule as a duty free allowance at home.</strong> Declaring in Riyadh does not reduce the duty you owe in Karachi, Dhaka or Kochi.</li>
</ul>
<p>ZATCA's declaration page gives a first violation fine of 25%; a ZATCA reply quoted by Ajel on 9 September 2026 gave a range of 10% to 25%, and Okaz reported that customs can hold undeclared cash and valuables for up to 72 hours. For declaring in other countries, see <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>. This page explains the published rules; it is not advice to buy or move gold. Confirm the current position with ZATCA before you travel.</p>''',
      faqs=[("How much gold can I take out of Saudi Arabia?", "There is no gram limit. Every traveller must declare gold, jewellery, precious metals, gemstones and cash worth SAR 40,000 or more in total, on departure and on arrival, and show papers proving ownership."),
            ("Is the Saudi declaration limit SAR 60,000 or SAR 40,000?", "SAR 40,000. The limit was SAR 60,000 until June 2026, when the updated implementing regulation of the Anti-Money Laundering Law lowered it. ZATCA's declaration page now gives SAR 40,000."),
            ("Do I have to declare the jewellery I am wearing when leaving Saudi Arabia?", "Yes, if your total reaches SAR 40,000. ZATCA lists jewellery whether new, used or worn, and adds it to any cash and other gold you carry."),
            ("How many grams of gold is SAR 40,000?", _sar40k_dated(faq=True)),
            ("What is the fine for not declaring gold in Saudi Arabia?", "ZATCA's declaration page gives a fine of 25% of the seized value for a first violation and 50% for a repeat, where no link to crime is suspected. If money laundering is suspected, the full amount is seized and the case goes to the Public Prosecution.")],
      tools=[("/gold-price/sar/", "Gold price in Saudi Arabia"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home")],
      keyfigs=[("Declaration threshold", "SAR 40,000"), ("Gram limit", "None set"), ("First violation fine", "25%")],
      date="2026-12-19",
      sources=[("ZATCA: Declaration (travellers' declaration of currency, gold, precious metals and jewellery), last updated 26 August 2026", "https://zatca.gov.sa/en/RulesRegulations/Taxes/Pages/customs-individual/Travel-pages/declare.aspx"),
               ("ZATCA: Submit Customs Declaration for Travelers (e-service 217), last updated 11 August 2026", "https://www.zatca.gov.sa/en/eServices/Pages/eservices-217.aspx"),
               ("ZATCA: Travelers must declare cash and metals, 16 April 2023", "https://zatca.gov.sa/en/MediaCenter/News/Pages/news-1032.aspx"),
               ("Okaz: travellers must declare gold and jewellery worth more than SAR 40,000, 26 June 2026 (Arabic)", "https://www.okaz.com.sa/local/saudi-arabia/2254397"),
               ("Ajel: ZATCA explains financial declaration rules for travellers, 9 September 2026 (Arabic)", "https://ajel.sa/thehour/toyn7zg81")])
