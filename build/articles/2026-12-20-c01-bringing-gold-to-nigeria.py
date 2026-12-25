_ng_ring = 5 * g(18, "USD")
_ng_set = 30 * g(22, "USD")
_ng_brace = 10 * g(18, "USD")
_ng_bar = 100 * g(24, "USD")


def _ng_usd_dated(faq=False):
    """Dated grams of gold worth USD 300 and USD 10,000 from the reference spot price (A43, 20 Dec); plain fallback without it."""
    from registry import REF, ref_has, ref_karat_g
    if not REF or not ref_has("USD"):
        if faq:
            return ("It depends on the day's price. Divide USD 300 by the dollar price per gram for your karat, shown on the gold price in Nigeria page "
                    "on this site, and value new jewellery at the price on its invoice, making charges included.")
        return ('<p>The grams that fit inside USD 300 depend on the day\'s price; the <a href="/gold-price/ngn/">gold price in Nigeria</a> '
                'page has today\'s rate in naira and the dollar figure is on each karat page.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    a18, a22, a24 = (300 / ref_karat_g(k) for k in (18, 22, 24))
    c24 = 10000 / ref_karat_g(24)
    if faq:
        return (f"At the last reported world price ({when}), USD 300 bought the gold in about {a18:,.1f} g of 18K, {a22:,.1f} g of 22K or {a24:,.1f} g of 24K. "
                "New jewellery is valued at what you paid, making charges included, so the weight that fits is smaller still.")
    return (f"<p><strong>At the last reported world price ({when}), USD 300 was the gold value of about {a18:,.1f} g of 18K, {a22:,.1f} g of 22K "
            f"or {a24:,.1f} g of 24K, and USD 10,000 the gold value of about {c24:,.0f} g of 24K.</strong> "
            "New jewellery is valued at its invoice price, making charges included, so in practice almost any new gold piece is above USD 300.</p>")


guide("bringing-gold-to-nigeria", "Bringing Gold to Nigeria: Allowance, Declaring, USD 10,000", "Bringing gold to Nigeria",
      "Bringing gold into Nigeria: personal jewellery needs no declaration under the Customs Act 2023, new gold above USD 300 pays duty, USD 10,000 must be declared.",
      "dubai", 8, f'''
<p><strong>Nigeria sets no gram limit on gold a traveller brings in. Under the Nigeria Customs Service Act, 2023, personal jewellery is a personal effect that an arriving traveller may bring without a declaration, within any limits set in customs regulations. New gold you bring as goods (a gift, a new set, a bar) is covered only by the duty-free amount for passengers' goods, which the Nigeria Customs Service Board fixed at USD 300 from 8 September 2025, usable four times a year; above that, customs charges duty and taxes on a simplified declaration. Cash or negotiable instruments above USD 10,000 must be declared, and Customs officers at Lagos airport have said the same threshold applies to precious metals.</strong></p>
<p>This page is built from the Nigeria Customs Service Act, 2023 (Act No. 35, Part XXI, sections 162 to 167), the Customs Service Board's de minimis decision as published by the Federal Ministry of Information, section 3 of the Money Laundering (Prevention and Prohibition) Act, 2022 and the Nigerian Minerals and Mining Act, 2007, all opened on 20 December 2026. The 2023 Act repealed the Customs and Excise Management Act, so older guides that quote the 1958 Act are out of date.</p>
{_ng_usd_dated()}

<h2>The rules in one table</h2>
{tbl(["What you bring in", "Rule", "Source"], [
    ["Personal jewellery you travel with", "A personal effect; arriving travellers may bring it without a declaration, except where it exceeds limits set in customs regulations", "Customs Service Act 2023, s.165(6) and (7)"],
    ["Jewellery a Nigerian resident took abroad and brings back", "Re-imported free of duties; customs may ask for proof that you owned and used it in Nigeria", "s.165(1) and (2)"],
    ["New gold jewellery, gifts and other goods", "Duty and tax free up to USD 300 of passenger merchandise, four times a year; the Act lets this exemption be used once every six months", "NCS Board decision, 2 Sept 2025; s.166(1)"],
    ["Goods above the duty-free amount", "Entered on a simplified declaration and charged duty and taxes on the tariff value", "s.166(2)"],
    ["Gold bars and coins", "Goods, not personal effects: inside USD 300 only if worth less, otherwise dutiable; declare them", "s.165(6), s.166"],
    ["Cash and negotiable instruments over USD 10,000", "Declare to the Nigeria Customs Service on arrival or departure", "Money Laundering Act 2022, s.3(3)"],
], "Nigerian customs rules for gold brought in by travellers")}

<h2>Personal jewellery: no declaration needed</h2>
<p>Section 165(6) of the Customs Service Act lists what counts as a traveller's personal effects: clothing, toiletries and other personal articles, and the items it then lists start with personal jewellery, followed by cameras, laptops, phones, sports equipment and similar articles. Section 165(7) says arriving travellers are entitled to these personal effects without a declaration or security, unless they exceed the value or quantity limits set in customs regulations. The Act itself sets no value or gram limit for jewellery, and the Customs Service's travellers page names no figure either.</p>
<p>The Act also defines personal effects as what a traveller reasonably needs for personal use on the journey, excluding goods brought for commercial purposes. A wedding set, a chain and the rings you wear fit that description. Ten identical new bangles in their boxes do not.</p>
<p><strong>Nigerian residents travelling out</strong> are covered by section 165(1): returning residents may re-import free of duties the personal effects they took with them that were in free circulation in Nigeria. Under section 165(2) customs may ask for documents proving you owned and used them in Nigeria, and section 165(3) lets a departing resident ask customs to identify articles before leaving. If you travel with valuable jewellery, keep its original receipt or ask the customs desk to record it on the way out.</p>

<h2>New gold: the USD 300 allowance</h2>
<p>Section 166(1) lets a traveller import goods free of duties and taxes up to an amount "to be specified in the regulations", and adds that this exemption "may only be utilised once in every six months". Above that amount, section 166(2) says the goods are entered on a simplified declaration based on the tariff value, and the same limits apply to residents and non-residents.</p>
<p>The figure now in use comes from the Nigeria Customs Service Board. At its 63rd regular meeting on 2 September 2025, the Board approved USD 300 as Nigeria's de minimis threshold, with effect from 8 September 2025. According to the Federal Ministry of Information's release, the exemption applies to low-value imports, e-commerce consignments and passenger baggage; passenger merchandise in baggage up to the same value is exempt; it is limited to four importations a year; and it does not cover prohibited or restricted items. The Act's once-in-six-months wording and the Board's four-a-year limit are not the same, so if you travel often, ask the officer which applies to you.</p>
<p>USD 300 buys very little gold, so in practice any new piece of real weight is dutiable. Customs works out the duty and taxes on your declaration. The Common External Tariff rate for jewellery under Nigeria's 2026 tariff variation order could not be opened on the Customs Service website on 20 December 2026, so this page does not quote one; the officer's assessment notice shows the rate applied.</p>

<h2>Declaring before you land</h2>
<p>Under section 164(1) of the Act, customs uses the dual channel system "whenever possible": the green channel for travellers with nothing to declare and the red channel for everyone else (section 162), and oral declarations of personal effects may be accepted. Gold above the allowance, bars and anything for sale go to the red channel.</p>
<p>Two newer tools let you declare in advance. On 18 May 2026 the Customs Service unveiled the Simplified Customs Advanced Declaration System (SCADS) at the international wing of Nnamdi Azikiwe International Airport, Abuja, for inbound international passengers to declare goods before arrival, with duties generated from the declared items, quantities and values (PRNigeria, 19 May 2026; Channels TV, 20 May 2026). At the Seme land border with Benin, the Seme Area Command began a Simplified Declaration for Passenger Baggage Import, done on a phone or at kiosks, in October 2026 (Voice of Nigeria, 3 October 2026). Neither report names a web address, so use the forms the officers point you to.</p>

<h2>The USD 10,000 rule and gold</h2>
<p>Section 3(3) of the Money Laundering (Prevention and Prohibition) Act, 2022 says the transportation of cash or negotiable instruments above USD 10,000, or its equivalent, into or out of Nigeria must be declared to the Nigeria Customs Service. Under section 3(5), anyone who fails to declare or declares falsely is liable to forfeit the undeclared funds or instrument, to imprisonment of at least two years, or both.</p>
<p>The Act's wording names cash and negotiable instruments, not gold. But at a sensitisation session at Murtala Muhammed International Airport, Lagos, reported on 9 July 2025, the area controller said passengers must report foreign currencies, precious metals or negotiable instruments above the USD 10,000 threshold, at departure or arrival. <strong>The safe course is to declare gold worth more than USD 10,000, as well as cash, on the way in and on the way out.</strong></p>

<h2>Worked example: a Lagos family returning from Dubai</h2>
{EX}
<p>A couple who live in Lagos land at Murtala Muhammed International Airport after a family visit to Dubai. The wife wears a 5 g 18K ring and the 30 g 22K wedding set she took with her from Lagos. In their bag is a new 10 g 18K bracelet bought in Dubai, with its invoice, and a 100 g 24K bar bought as savings.</p>
{tbl(["Item", "Example gold value", "How Nigerian customs treats it"], [
    ["5 g 18K ring, worn", money(_ng_ring, "USD", 0), "Personal jewellery: a personal effect, no declaration needed"],
    ["30 g 22K wedding set taken from Lagos", money(_ng_set, "USD", 0), "Returning resident's personal effect: re-imported free; keep the receipt in case proof is asked for"],
    ["New 10 g 18K bracelet", money(_ng_brace, "USD", 0) + " before making charges", "Goods: above USD 300, so declared in the red channel and charged duty and taxes"],
    ["100 g 24K bar", money(_ng_bar, "USD", 0), "Goods: declared and dutiable; above USD 10,000 at this price, so also declared under the cash and precious metals rule"],
], "Worked example: gold brought into Nigeria by a returning resident")}
<p>At the example price, the bracelet's gold alone is worth more than the USD 300 allowance, so it is dutiable. The bar is dutiable as goods and, being worth more than USD 10,000, is the kind of item the Lagos airport command has told passengers to declare. Work out each piece's gold value before you fly with the <a href="/tools/gold-value-calculator/">gold value calculator</a>, and for what the same karats cost in Lagos markets, see the <a href="/guides/gold-rate-in-lagos-today/">gold rate in Lagos</a>.</p>

<h2>Taking gold out of Nigeria</h2>
<p>Your own jewellery can leave with you as personal effects. If it is valuable and you will bring it back, ask customs to identify it before you leave (section 165(3)) so it is not treated as new on return, and declare anything worth more than USD 10,000.</p>
<p>Gold mined in Nigeria is a different matter. Under the Nigerian Minerals and Mining Act, 2007 all mineral resources belong to the Federal Government, section 94 says no person may purchase any mineral without a licence to purchase minerals, and section 131(d) makes it an offence to remove, possess or dispose of any mineral contrary to the Act. Section 143 requires a mineral to be declared for export on the customs entry from the State where it was extracted; a first offence carries a fine of up to N500,000 or up to two years in prison, and a later one up to N1 million or five years. Customs may refuse the entry. Raw or unrefined gold bought from miners or middlemen cannot lawfully leave with a traveller. If you fly to Dubai, the UAE side asks travellers to declare gold and cash over AED 60,000: see <a href="/guides/dubai-gold-customs-allowance/">the UAE gold customs rule</a>.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Quoting the old Customs and Excise Management Act.</strong> It was repealed by the Nigeria Customs Service Act, 2023; personal jewellery and passenger allowances are now in sections 165 and 166.</li>
<li><strong>Treating a bar or new set as personal jewellery.</strong> Personal effects are what you use on the journey; new gold in boxes, bars and coins are goods.</li>
<li><strong>Assuming USD 300 covers a gold gift.</strong> A few grams of 18K is enough to pass it.</li>
<li><strong>Reading "cash" as the only thing to declare.</strong> The Lagos airport command has told passengers that precious metals above USD 10,000 must be declared too.</li>
<li><strong>Leaving receipts at home.</strong> Customs may ask a returning resident to prove a piece was owned in Nigeria before the trip, and values new gold from its invoice.</li>
<li><strong>Buying raw gold to take abroad.</strong> Buying minerals without a licence and exporting them without the customs declaration are offences under the Mining Act.</li>
</ul>
<p>For the naira price of gold and how the Central Bank buys local gold, see the <a href="/gold-price/ngn/">gold price in Nigeria</a>. For buying in Nigeria, the SEC warnings on gold schemes and the N5 million cash limit, see <a href="/guides/how-to-buy-gold-in-nigeria/">how to buy gold in Nigeria</a>, and for the general method, <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>. This page explains the published rules; it is not advice to buy or move gold. Allowances and tariff rates change, so confirm the current position with the Nigeria Customs Service before you travel.</p>''',
      faqs=[("How much gold can I bring into Nigeria?", "There is no gram limit. Personal jewellery is a personal effect that arriving travellers may bring without a declaration under section 165 of the Nigeria Customs Service Act, 2023, unless it exceeds limits set in customs regulations. New gold brought as goods is duty free only up to USD 300 of passenger merchandise, four times a year; above that, customs charges duty and taxes."),
            ("Do I need to declare gold jewellery at a Nigerian airport?", "Not jewellery you wear and use as personal effects. Declare new jewellery, gifts, bars and coins worth more than USD 300 in the red channel, and declare gold worth more than USD 10,000: the Lagos airport customs command has told passengers that precious metals above that threshold must be reported."),
            ("How many grams of gold is USD 300?", _ng_usd_dated(faq=True)),
            ("Can a Nigerian returning from abroad bring back jewellery duty free?", "Yes, if you took it with you. Section 165(1) lets returning residents re-import their personal effects free of duties, and customs may ask for proof that you owned and used them in Nigeria, so keep receipts or ask customs to identify valuable pieces before you leave."),
            ("Can I take gold out of Nigeria?", "Your own jewellery, yes; declare it if it is worth more than USD 10,000. Gold mined in Nigeria is a mineral under the Minerals and Mining Act, 2007: buying it needs a licence, and its export must be declared on a customs entry, with fines and prison terms for breaches.")],
      tools=[("/gold-price/ngn/", "Gold price in Nigeria"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home")],
      keyfigs=[("Gram limit", "None set"), ("Duty-free goods", "USD 300, 4 a year"), ("Declare above", "USD 10,000")],
      date="2026-12-20",
      sources=[("Nigeria Customs Service Act, 2023 (Act No. 35), Part XXI, sections 162 to 167 (FAOLEX copy of the Official Gazette, 9 June 2023)", "https://faolex.fao.org/docs/pdf/nig224135.pdf"),
               ("Federal Ministry of Information: Nigeria Customs Service Board approves de minimis threshold (7 September 2025)", "https://fmino.gov.ng/nigeria-customs-service-board-approves-de-minimis-threshold-to-enhance-trade-facilitation-issues-stern-warning-to-officers-against-unethical-behaviour/"),
               ("Nigeria Customs Service: Travellers", "https://cms.customs.gov.ng/travellers/"),
               ("Money Laundering (Prevention and Prohibition) Act, 2022, section 3 (text hosted by LawPadi)", "https://lawpadi.com/money-laundering-prevention-and-prohibition-act-2022/"),
               ("Nigerian Minerals and Mining Act, 2007, sections 94, 131, 143 (PLAC Laws of Nigeria)", "https://placng.org/lawsofnigeria/print.php?sn=418"),
               ("PRNigeria: Customs unveils digital declaration system (SCADS), 19 May 2026", "https://prnigeria.com/2026/05/19/customs-unveils-digital/"),
               ("Channels TV: Customs launches smart declaration platform, 20 May 2026", "https://www.channelstv.com/2026/05/20/customs-launches-smart-declaration-platform-to-end-airport-delays/"),
               ("Voice of Nigeria: Nigeria Customs deploys simplified baggage declaration system, 3 October 2026", "https://von.gov.ng/nigeria-customs-deploys-simplified-baggage-declaration-system/"),
               ("Gazette Nigeria (NAN): Customs sensitises airport stakeholders to currency declaration, 9 July 2025", "https://gazettengr.com/customs-sensitises-airport-stakeholders-to-currency-declaration/")])
