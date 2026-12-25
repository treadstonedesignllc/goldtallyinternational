# Leaving Qatar with gold (A43, 24 Dec 2026, queue item 13b). General Authority of Customs pages and Resolution No. (2) of 2020
# opened on 24 Dec 2026 (the 23 Dec run could not open customs.gov.qa).
_qa_rows = []
for _k in (24, 22, 21, 18):
    _pg = g(_k, "QAR")
    _qa_rows.append([f"{_k}K", money(_pg, "QAR"), f"{50000 / _pg:,.0f} g"])

# Worked example at the example price: a family leaving Doha for Kerala.
_qa_wife_worn = 80 * g(22, "QAR")
_qa_wife_new = 45 * g(22, "QAR")
_qa_wife = _qa_wife_worn + _qa_wife_new
_qa_husband = 20000 + 20 * g(24, "QAR")


def _qar50k_dated(faq=False):
    """Dated grams of gold worth QAR 50,000 from the reference spot price (A43, 24 Dec); plain fallback without it."""
    from registry import REF, REF_FX, ref_has, ref_karat_g
    if not REF or not ref_has("QAR"):
        if faq:
            return ("It depends on the day's price. Divide QAR 50,000 by the riyal rate per gram for your karat, shown on the gold price in "
                    "Qatar page on this site, and add any cash you carry, because it counts towards the same total.")
        return ('<p>The grams that add up to QAR 50,000 depend on the day\'s price; the table below uses an example price, and the '
                '<a href="/gold-price/qar/">gold price in Qatar</a> page has today\'s rate.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    k24, k22, k21, k18 = (50000 / (ref_karat_g(k) * REF_FX["rates"]["QAR"]) for k in (24, 22, 21, 18))
    if faq:
        return (f"At the last reported world price ({when}), QAR 50,000 was the gold value of about {k22:,.0f} g of 22K, {k18:,.0f} g of 18K "
                f"or {k24:,.0f} g of 24K. Cash and precious stones you carry are added to the gold, so less gold fits under the line if you also carry cash.")
    return (f"<p><strong>At the last reported world price ({when}), QAR 50,000 was the gold value of about {k22:,.0f} g of 22K, "
            f"{k21:,.0f} g of 21K, {k18:,.0f} g of 18K or {k24:,.0f} g of 24K.</strong> Qatari shops charge no VAT, so a jewellery invoice is the gold "
            "value plus workmanship; the workmanship still counts, because customs looks at what the pieces are worth.</p>")


guide("leaving-qatar-with-gold", "Leaving Qatar With Gold: The QAR 50,000 Declaration Rule", "Leaving Qatar with gold",
      "Taking gold out of Qatar: no gram limit, but declare gold, precious stones and cash worth QAR 50,000 or more. The form, the fines, grams and an example.",
      "dubai", 7, f'''
<p><strong>Qatar sets no gram limit on gold a traveller takes out of the country. Anyone entering or leaving Qatar must declare cash, precious metals (gold, silver, platinum) and precious stones worth QAR 50,000 or more in total on the Customs Declaration Form. Not declaring, or declaring falsely, means the items are seized and the case goes to the Public Prosecution; the General Authority of Customs gives penalties of up to three years in prison and a fine of QAR 100,000 to QAR 500,000 or twice the value, whichever is more.</strong></p>
<p>The rule is set by Resolution No. (2) of 2020 of the Chairman of the General Authority of Customs, dated 27 September 2020 and in force from that day, under Customs Law No. (40) of 2002, Anti-Money Laundering and Terrorism Financing Law No. (20) of 2019 and Cabinet Resolution No. (41) of 2019. The resolution and the Authority's traveller pages were opened on 24 December 2026; the pages show no last updated date.</p>
{_qar50k_dated()}

<h2>The rules in one table</h2>
{tbl(["What you carry out", "Rule", "Source"], [
    ["Gold jewellery, bars and coins", "No gram limit; declare when your total reaches QAR 50,000. Gold is named as a precious metal", "GAC Resolution No. (2) of 2020, Art. 1 and 2"],
    ["Silver and platinum", "Precious metals, added to the same total", "Resolution No. (2) of 2020, Art. 1"],
    ["Diamonds, emeralds, rubies, sapphires, natural pearls", "Precious stones, added to the same total", "Resolution No. (2) of 2020, Art. 1; GAC traveller page"],
    ["Cash and negotiable instruments", "Added to the same total, Qatari riyals or foreign currency", "GAC traveller page"],
    ["Direction", "Entering and leaving Qatar, by air, sea or land", "Resolution No. (2) of 2020, Art. 2; GAC traveller page"],
    ["Where", "Customs Declaration Form at the customs declaration office of the port", "GAC traveller page"],
    ["Not declaring, false declaration", "Items seized, source and purpose questioned, person handed to the Ministry of Interior, case to the Public Prosecution, Financial Information Unit notified", "Resolution No. (2) of 2020, Art. 5"],
    ["Penalty", "Up to 3 years in prison; fine of QAR 100,000 to 500,000 or twice the value, whichever is more; confiscation", "GAC traveller page, citing Law No. (20) of 2019"],
    ["Suspected money laundering", "Items held for three working days while the case is referred, declared or not", "Resolution No. (2) of 2020, Art. 6"],
], "Qatar customs rules for gold carried out of the country by travellers")}

<h2>How much gold is QAR 50,000?</h2>
{EX}
{tbl(["Karat", "Example gold value per gram", "Grams worth QAR 50,000"], _qa_rows, "Grams of gold worth QAR 50,000 at an example price")}
<p>The riyal is fixed at 3.64 to the US dollar, so QAR 50,000 is about USD 13,700 and the gram figures move only with the world gold price. Most jewellery in the Doha gold souqs is 18K and 22K. The <a href="/gold-price/qar/">gold price in Qatar</a> page gives today's rate per gram, and the <a href="/tools/gold-value-calculator/">gold value calculator</a> values each piece from its weight and karat.</p>

<h2>What the resolution actually says</h2>
<p>Article 2 tells a person entering or exiting Qatar to make "a truthful declaration" when the value carried "is equal to or exceeds" QAR 50,000. So the figure itself is declarable: QAR 50,000 exactly is not under the line. Article 1 defines precious metals as "gold, silver, platinum, etc." and gemstones as diamond, emerald, ruby, sapphire, natural pearl and other precious stones. There is no exception for jewellery on the body, so a wedding set worn through Hamad International Airport is counted with the gold in the bag and the cash in the wallet.</p>
<p>The text speaks of "the person" entering or leaving, so each traveller counts what they carry. It does not say how officers treat gold owned by one family member and carried by another. Declare each piece with the person who carries it, and keep its invoice with it.</p>
<p>Article 8 makes customs keep declaration records for at least ten years, which is one reason to keep your own stamped copy as long.</p>

<h2>How to declare at Hamad International Airport</h2>
<ol>
<li><strong>Add it up at today's price.</strong> Gold by weight and karat at the day's riyal rate, stones at their value, and cash in every currency.</li>
<li><strong>Go to the customs declaration office before you pass outbound customs.</strong> The traveller page says the Customs Declaration Form is filled in at the customs declaration office at every air, sea and land port. No online form or app is named.</li>
<li><strong>Show the gold and the papers.</strong> Under the GCC unified guide for first points of entry, the officer records the declaration in the customs system and stamps the form with the customs seal.</li>
<li><strong>Keep your stamped copy.</strong> The guide says the passenger is given a copy. It shows the gold left Qatar declared, and helps if customs where you land asks where it came from.</li>
</ol>
<p>Bring the purchase invoices. Doha shops often issue invoices in the Ministry of Commerce and Industry format, listing weight, purity, gold rate and workmanship (see the <a href="/gold-price/qar/">Qatar price page</a>); if customs asks about the source and purpose of the gold, as Article 5 allows, that invoice is the answer. Since December 2026 the ministry requires every gold invoice to be dated and to list the item's type, weight, karat, price and making charge; <a href="/guides/how-to-buy-gold-in-qatar/">how to buy gold in Qatar</a> explains the rule and the QAR 50,000 cash limit in shops.</p>

<h2>Worked example: a family leaving Doha for Kochi</h2>
<p>A couple finish work in Doha and fly home to Kerala. The wife wears 80 g of 22K jewellery bought over the years and packs a new 45 g 22K set from the Gold Souq in Souq Al Najada, with its invoice. The husband carries QAR 20,000 in cash and a 20 g 24K bar.</p>
{tbl(["Traveller", "What they carry", "Value at the example price", "Declare in Qatar?"], [
    ["Wife", "80 g of worn 22K jewellery and a new 45 g 22K set", money(_qa_wife, "QAR", 0), "Not at this price; yes once 22K reaches QAR 400 a gram"],
    ["Husband", "QAR 20,000 cash and a 20 g 24K bar", money(_qa_husband, "QAR", 0), "No: below QAR 50,000"],
    ["Wife, holding his cash too", "The jewellery and QAR 20,000", money(_qa_wife + 20000, "QAR", 0), "Yes: QAR 50,000 or more"],
], "Worked example: how the Qatar QAR 50,000 declaration applies to a family leaving with gold")}
<p>The wife's 125 g is worth {money(_qa_wife, "QAR", 0)} at the example price, {100 * (50000 - _qa_wife) / 50000:.0f}% under the line, so a small rise in the 22K rate puts her over: 125 g reaches QAR 50,000 at QAR 400 a gram. If her husband hands her his cash at the gate, she passes the line at once. Check the day's 22K rate before leaving for the airport, and declare when in doubt: declaring costs nothing. Landing in Kochi, Indian duty is a separate question: see <a href="/guides/bringing-gold-to-india-from-abroad/">bringing gold to India</a>.</p>

<h2>Qatar against its neighbours</h2>
{tbl(["Country", "Declare from", "About in US dollars", "Our guide"], [
    ["Qatar", "QAR 50,000 (equal to or more)", "USD 13,700", "This page"],
    ["Saudi Arabia", "SAR 40,000 (worn jewellery stated to count)", "USD 10,700", '<a href="/guides/leaving-saudi-arabia-with-gold/">Leaving Saudi Arabia with gold</a>'],
    ["Oman", "OMR 6,000", "USD 15,600", '<a href="/guides/leaving-oman-with-gold/">Leaving Oman with gold</a>'],
    ["United Arab Emirates", "More than AED 60,000", "USD 16,300", '<a href="/guides/dubai-gold-customs-allowance/">Dubai gold customs allowance</a>'],
], "Gold and cash declaration thresholds for travellers in Qatar and neighbouring Gulf states, converted at the fixed dollar pegs")}
<p>Dollar figures use each currency's fixed peg and are rounded. Travellers driving out through Abu Samra into Saudi Arabia meet the Saudi rule on the other side, which is lower in value than Qatar's.</p>

<h2>Coming back into Qatar with gold</h2>
<p>The QAR 50,000 declaration applies on arrival too. Separately, Article 3(E) of the resolution sends declared precious metals or stones that exceed the personal exemption to the customs duties department, which charges duty on the excess. The Authority's traveller page limits duty-free gifts to QAR 3,000 each, of a personal nature and in non-commercial quantities, for a traveller who does not trade in the goods. A large gold purchase made abroad can therefore pay duty in Doha; customs duty on goods from outside the GCC is normally 5%, as the Qatar price page notes.</p>
<p>Gold brought in for sale is not passenger baggage. Since 15 February 2026, shipments of gold, silver and platinum bars and articles have been cleared through the Al Nadeeb system with hallmark checks under Law No. (4) of 1978 on hallmarking, according to the Authority's clearance guide.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Thinking the form is only for cash.</strong> Gold, silver, platinum and precious stones are in the definition.</li>
<li><strong>Thinking it is only for arrivals.</strong> Article 2 covers anyone exiting Qatar.</li>
<li><strong>Stopping just under the line.</strong> The test is "equal to or exceeds", and the value is today's.</li>
<li><strong>Moving gold or cash between family members at the airport.</strong> Each person declares what they carry.</li>
<li><strong>Leaving the invoices in a checked bag or at home.</strong> Customs may ask where the gold came from; keep the papers with the gold.</li>
<li><strong>Treating a stamped Qatari form as a duty allowance at home.</strong> It proves a legal exit, nothing more.</li>
</ul>
<p>Rules for other countries are in <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>. This page explains the published rules; it is not advice to buy or move gold. Confirm the current position with the General Authority of Customs before you travel.</p>''',
      faqs=[("How much gold can I take out of Qatar?", "There is no gram limit. Anyone leaving or entering Qatar must declare cash, precious metals and precious stones worth QAR 50,000 or more in total on the Customs Declaration Form, under General Authority of Customs Resolution No. (2) of 2020."),
            ("How many grams of gold is QAR 50,000?", _qar50k_dated(faq=True)),
            ("Do I have to declare the gold jewellery I am wearing when leaving Qatar?", "If your total reaches QAR 50,000, yes. The resolution defines precious metals as gold, silver and platinum with no exception for jewellery on the body, so worn gold is added to the gold in your bag and the cash you carry."),
            ("What happens if I do not declare gold at Doha airport?", "Under Article 5 of Resolution No. (2) of 2020, customs seizes the items, asks for their source and purpose, hands the person to the Ministry of Interior and refers the case to the Public Prosecution. The customs page gives up to three years in prison and a fine of QAR 100,000 to QAR 500,000 or twice the value, whichever is more."),
            ("Can I declare gold online before leaving Qatar?", "The General Authority of Customs names no online form or app for travellers. Its traveller page says the Customs Declaration Form is filled in at the customs declaration office at the airport, seaport or land border.")],
      tools=[("/gold-price/qar/", "Gold price in Qatar"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home")],
      keyfigs=[("Declaration threshold", "QAR 50,000"), ("Gram limit", "None set"), ("Maximum prison term", "3 years")],
      date="2026-12-24",
      sources=[("General Authority of Customs (Qatar): For Travelers, customs declaration of money transferred across borders", "https://www.customs.gov.qa/English/PassengersIndividualsPortal/Pages/TravelersExemption.aspx"),
               ("General Authority of Customs: Resolution of the Chairman No. (2) of 2020 on the customs declaration system for funds transferred across borders, 27 September 2020", "https://www.customs.gov.qa/English/Legislations/Documents/Executive%20Resolutions/49.pdf"),
               ("General Authority of Customs: Unified Guide for customs procedures at first points of entry, declaration of currencies, precious metals or precious stones", "https://www.customs.gov.qa/English/Procedures/UnifiedGuide/Pages/Declarations.aspx"),
               ("General Authority of Customs: For Travelers, materials authorised to enter exempted from customs duties", "https://www.customs.gov.qa/English/PassengersIndividualsPortal/Pages/TravelersDeclaration.aspx"),
               ("General Authority of Customs: Mechanism for restricting shipments of precious metals, from 15 February 2026", "https://www.customs.gov.qa/English/Procedures/Guide-to-Clearance-of-Imported-Goods/Pages/Precious_Metals.aspx")])
