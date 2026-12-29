_ke_ring = 6 * g(18, "USD")
_ke_chain = 15 * g(22, "USD")
_ke_brace = 12 * g(18, "USD")
_ke_bar = 20 * g(24, "USD")
_ke_bar_duty = _ke_bar * 0.25
_ke_bar_vat = (_ke_bar + _ke_bar_duty) * 0.16


def _ke_usd_dated(faq=False):
    """Dated grams of gold worth USD 500 and USD 2,000 from the reference spot price (A43, 19 Dec); plain fallback without it."""
    from registry import REF, ref_has, ref_karat_g
    if not REF or not ref_has("USD"):
        if faq:
            return ("It depends on the day's price. Divide the allowance in US dollars by the dollar price per gram for your karat, "
                    "shown on the gold price in Kenya page on this site, and value new jewellery at the price on its invoice.")
        return ('<p>The grams that fit inside each allowance depend on the day\'s price; the <a href="/gold-price/kes/">gold price in Kenya</a> '
                'page has today\'s rate.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    a18, a22, a24 = (500 / ref_karat_g(k) for k in (18, 22, 24))
    b18, b22, b24 = (2000 / ref_karat_g(k) for k in (18, 22, 24))
    if faq:
        return (f"At the last reported world price ({when}), USD 500 bought the gold in about {a18:,.1f} g of 18K or {a24:,.1f} g of 24K, "
                f"and USD 2,000 the gold in about {b18:,.1f} g of 18K or {b24:,.1f} g of 24K. A shop price with making charges is higher, "
                "so the weight of new jewellery that fits inside either allowance is smaller still.")
    return (f"<p><strong>At the last reported world price ({when}), USD 500 was the gold value of about {a18:,.1f} g of 18K, "
            f"{a22:,.1f} g of 22K or {a24:,.1f} g of 24K. USD 2,000 was about {b18:,.1f} g of 18K, {b22:,.1f} g of 22K or {b24:,.1f} g of 24K.</strong> "
            "Customs values new jewellery at what you paid, making charges included, so a gold chain can pass the allowance at a lower weight than these.</p>")


guide("bringing-gold-to-kenya", "Bringing Gold to Kenya: Duty, Allowance and Declaring", "Bringing gold to Kenya",
      "How much gold you can bring into Kenya: worn jewellery is exempt, new pieces use the passenger allowance, then 25% duty and 16% VAT; bars are declared.",
      "dubai", 7, f'''
<p><strong>Kenya's published passenger rules set no gram limit on gold a traveller brings in. Jewellery you already own and wear is a used personal effect and pays no duty. New jewellery counts towards the passenger allowance for goods for personal use, which the Kenya Revenue Authority (KRA) still gives as USD 500; above it, gold jewellery pays 25% import duty under the East African Community Common External Tariff, plus 16% VAT. Gold bars are unworked precious metal, a restricted import that you declare, and they pay 25% duty.</strong></p>
<p>The figures on this page come from KRA's air passenger questions and answers, the Common External Tariff 2022 published by KRA, the East African Community Gazette of 30 June 2024 and Kenya's Mining (Dealings in Minerals) Regulations, 2017, all opened on 19 December 2026. Kenya follows the East African Community Customs Management Act, 2004 (EACCMA), so the passenger exemptions sit in its Fifth Schedule, shared with the other member states.</p>
{_ke_usd_dated()}

<h2>The rules in one table</h2>
{tbl(["What you bring in", "Rule", "Source"], [
    ["Jewellery you already own and use", "Exempt as used personal effects", "KRA air passenger FAQs; EACCMA Fifth Schedule"],
    ["New gold jewellery and gifts", "Inside the passenger allowance for personal or household goods (USD 500 in KRA's FAQs); only for passengers aged 18 or over", "KRA air passenger FAQs"],
    ["New gold jewellery above the allowance", "Import duty 25% (HS 7113.19), then VAT 16%, plus the import fees KRA applies", "EAC Common External Tariff 2022; KRA"],
    ["Gold bars, granules and other unwrought gold", "Restricted goods; import duty 25% (HS 7108.12); declare on arrival", "CET 2022; KRA air passenger FAQs"],
    ["Gold coins", "Duty 0% under HS 7118.90; the 25% line for coins, 7118.10, excludes gold coin. Declare them with your other gold", "CET 2022"],
    ["Gold for sale or for a business", "No allowance; declare in the Red Channel", "KRA air passenger FAQs"],
    ["Cash and monetary instruments", "Declare USD 10,000 or more, or its equivalent, on arrival and before departure", "KRA air passenger FAQs"],
], "Kenyan customs rules for gold brought in by travellers")}

<h2>Which allowance applies: USD 500 or USD 2,000?</h2>
<p>Three official texts give different figures, and travellers see all of them quoted:</p>
<ul>
<li><strong>KRA's air passenger FAQs</strong> (opened 19 December 2026) say passengers have a concession of USD 500, only for goods for personal or household use, and only for passengers aged 18 or over.</li>
<li><strong>EAC Legal Notice No. EAC/167/2024</strong>, in the East African Community Gazette of 30 June 2024, amended paragraph 5(9) of Part B of the EACCMA Fifth Schedule (general exemptions) to replace the words "five hundred" with "two thousand". The notice does not state an effective date.</li>
<li><strong>Kenya's Finance Act, 2026</strong>, signed on 23 June 2026, raised the VAT-free amount on goods imported by a returning traveller from USD 300 to USD 2,000 from 1 July 2026, through the VAT Act's First Schedule, according to EY's summary of the Act dated 8 July 2026. That change is to VAT, not to customs duty.</li>
</ul>
<p>The safe reading for gold is to plan on USD 500, the figure KRA's own passenger guidance gives, and to ask the officer in the Red Channel which figure they apply. For most gold it makes little difference: a new 18K chain of a few tens of grams is worth more than USD 2,000 on its own.</p>

<h2>Worked example: a Nairobi family returning from Dubai</h2>
{EX}
<p>A woman flies home to Jomo Kenyatta International Airport after two years in Dubai. She wears a 6 g 18K wedding ring and a 15 g 22K chain she has owned for years. In her bag she has a new 12 g 18K bracelet with its invoice, and a 20 g 24K bar she bought as savings.</p>
{tbl(["Item", "Example gold value", "How Kenyan customs treats it"], [
    ["6 g 18K wedding ring, worn", money(_ke_ring, "USD", 0), "Used personal effect: exempt"],
    ["15 g 22K chain, owned for years", money(_ke_chain, "USD", 0), "Used personal effect: exempt"],
    ["New 12 g 18K bracelet", money(_ke_brace, "USD", 0) + " before making charges", "Counts towards the passenger allowance; above it, 25% duty and 16% VAT"],
    ["20 g 24K bar", money(_ke_bar, "USD", 0), f"Declared; duty 25% ({money(_ke_bar_duty, 'USD', 0)}), then VAT 16% on value plus duty ({money(_ke_bar_vat, 'USD', 0)}), before import fees"],
], "Worked example: gold brought into Kenya by a returning resident")}
<p>At the example price, the bracelet's gold alone is worth more than USD 500, so under KRA's figure it is dutiable; under a USD 2,000 allowance it would pass. The bar pays about {money(_ke_bar_duty + _ke_bar_vat, "USD", 0)} in duty and VAT before KRA's import fees, about {(_ke_bar_duty + _ke_bar_vat) / _ke_bar * 100:.0f}% of its value, because the 16% VAT is charged on the value with the duty added. Customs works these out in shillings. Check the gold value of each piece before you fly with the <a href="/tools/gold-value-calculator/">gold value calculator</a>, and for what the same pieces cost in shops at home, see the <a href="/guides/gold-rate-in-nairobi-today/">gold rate in Nairobi</a>.</p>

<h2>Bringing gold bars or raw gold</h2>
<p>KRA lists unwrought precious metals among restricted goods. The Mining (Dealings in Minerals) Regulations, 2017 (Legal Notice 88 of 2017) apply to the import of any mineral, and regulation 24 requires a person who imports a mineral to make a declaration at the point of entry on Form ID, giving the type, quantity, grade, value, country of origin and purpose. The Ministry of Mining's licensing FAQ says no permit is needed to import minerals, but KRA may ask for a letter of no objection from the Ministry, which is issued on application. If you carry a bar, carry the refinery or dealer invoice and assay certificate with it. Gold coins sit on a different tariff line: the 0% rate for gold coin in the table above covers bullion coins such as the <a href="/guides/how-to-buy-krugerrands/">Krugerrand</a>, which you declare with your other gold.</p>

<h2>How to clear customs with gold</h2>
<ol>
<li><strong>Pick the channel.</strong> KRA's Green Channel is for passengers whose goods are within the free allowance. Anyone with goods above it, restricted goods or goods for sale uses the Red Channel.</li>
<li><strong>Fill in Form F88</strong>, the passenger declaration, and hand it to the officer in the Red Channel.</li>
<li><strong>Show the invoices.</strong> Duty is assessed on the customs value, so the purchase invoice for new pieces and bars sets the starting point.</li>
<li><strong>Pay and keep the receipt.</strong> It is your proof that the gold entered Kenya legally, which matters if you later sell it to a licensed dealer.</li>
</ol>
<p>KRA warns that misdeclaring, or walking through the Green Channel with dutiable or restricted goods, can lead to seizure and penal action, and giving false information is an offence under section 203 of EACCMA. For the general method, see <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>.</p>

<h2>Taking gold out of Kenya</h2>
<p>If you travel with valuable jewellery and plan to bring it back, KRA asks you to declare it before you leave, and you can ask customs for a re-export certificate for high-value articles, jewellery included, so the pieces are not taxed as new when you return. KRA's FAQs name gold among the goods checked on departure.</p>
<p>Gold as a mineral is a different matter. Under regulation 18 of the 2017 regulations no person may export a mineral without a permit from the Cabinet Secretary for mining, and only holders of a mining licence, mining permit or mineral dealer's licence may apply (regulation 19). Each permit covers one consignment and lasts 30 days (regulation 22). Regulation 12 lets anyone sell personal jewellery and gold coins to a dealer. If you buy gold in Dubai before flying home, the UAE side asks travellers to declare gold and cash over AED 60,000: see <a href="/guides/dubai-gold-customs-allowance/">the UAE gold customs rule</a>.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Counting worn jewellery against the allowance.</strong> Used personal effects are exempt; only new goods use the allowance.</li>
<li><strong>Assuming the USD 2,000 figure.</strong> KRA's passenger guidance still gives USD 500; ask before you rely on more.</li>
<li><strong>Treating a bar like jewellery.</strong> Bars are restricted unwrought metal, pay 25% duty and need a declaration.</li>
<li><strong>Leaving the invoice in checked luggage.</strong> Customs values new gold from it at the desk.</li>
<li><strong>Using the Green Channel to save time.</strong> Dutiable gold found there can be seized.</li>
<li><strong>Forgetting the re-export certificate.</strong> Without it, jewellery you took abroad can look like a new purchase on return.</li>
</ul>
<p>For the shilling price of gold and Kenya's rules for licensed dealers and VAT on sales, see the <a href="/gold-price/kes/">gold price in Kenya</a>; if you would rather buy at home, <a href="/guides/how-to-buy-gold-in-kenya/">how to buy gold in Kenya</a> compares local jewellers with the gold ETF on the Nairobi Securities Exchange. This page explains the published rules; it is not advice to buy or move gold. Tariff rates and allowances change each East African Community budget year, so confirm the current position with KRA before you travel.</p>''',
      faqs=[("How much gold can I bring into Kenya duty free?", "Jewellery you already own and wear is exempt as used personal effects, with no gram limit. New jewellery counts towards the passenger allowance for personal goods, which KRA's passenger guidance gives as USD 500 for travellers aged 18 or over. Above it, gold jewellery pays 25% import duty and 16% VAT."),
            ("What is the customs duty on gold jewellery in Kenya?", "25% under heading 7113.19 of the East African Community Common External Tariff 2022, then VAT at 16% on the value plus duty, plus KRA's import fees. Gold bars under 7108.12 also pay 25%."),
            ("Is the Kenya passenger allowance USD 500 or USD 2,000?", "KRA's air passenger FAQs give USD 500. An EAC legal notice of 30 June 2024 changed 'five hundred' to 'two thousand' in paragraph 5(9) of Part B of the Fifth Schedule, and Kenya's Finance Act 2026 raised the VAT-free amount for returning travellers from USD 300 to USD 2,000 from 1 July 2026. Ask the officer which figure applies."),
            ("How many grams of gold is USD 500?", _ke_usd_dated(faq=True)),
            ("Can I take gold out of Kenya?", "You can travel with your own jewellery; declare valuable pieces before you leave and ask for a re-export certificate so they are not taxed on return. Exporting gold as a mineral needs a permit from the Cabinet Secretary for mining, available only to licence holders.")],
      tools=[("/gold-price/kes/", "Gold price in Kenya"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home")],
      keyfigs=[("Gram limit", "None set"), ("Duty on jewellery", "25% + 16% VAT"), ("Cash to declare", "USD 10,000")],
      date="2026-12-19",
      sources=[("Kenya Revenue Authority: Air passengers frequently asked questions", "https://www.kra.go.ke/images/Customs/Passenger-Terminals-FAQs.pdf"),
               ("Kenya Revenue Authority: Everything about customs (FAQs)", "https://www.kra.go.ke/helping-tax-payers/faqs/customs-and-border-control"),
               ("Kenya Revenue Authority: EAC Common External Tariff, 2022 version (Chapter 71)", "https://www.kra.go.ke/images/publications/CET-2022-version-June-2023.pdf"),
               ("East African Community Gazette Vol. AT 1 No. 18, 30 June 2024: Legal Notice No. EAC/167/2024, Fifth Schedule amendment", "https://kra.go.ke/images/publications/EAC-Gazette-Vol.-AT-1-No.-18----of---30th-June-2024-050724.pdf"),
               ("Kenya Law: Mining (Dealings in Minerals) Regulations, 2017, Legal Notice 88 of 2017", "https://kenyalaw.org/kl/fileadmin/pdfdownloads/LegalNotices/2017/LN88_2017.pdf"),
               ("Ministry of Mining, Blue Economy and Maritime Affairs: licensing FAQs", "https://mibema.go.ke/faqs"),
               ("EY Global Tax News: Kenya enacts Finance Act, 2026 (8 July 2026)", "https://globaltaxnews.ey.com/news/2026-1445-kenya-enacts-finance-act-2026")])
