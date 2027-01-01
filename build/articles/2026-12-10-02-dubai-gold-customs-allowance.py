_ae_rows = []
for _k in (24, 22, 21, 18):
    _pg = g(_k, "AED")
    _ae_rows.append([f"{_k}K", money(_pg, "AED"), f"{60000 / _pg:,.0f} g"])

def _aed60k_dated(faq=False):
    """Dated grams of gold worth AED 60,000 (A33, 14 Dec, page-one band task) from the reference spot price; plain fallback without it."""
    from registry import REF, ref_has, ref_karat_g, money_ref
    if not ref_has("AED"):
        return ("The grams that add up to AED 60,000 depend on the day's price; the table below shows them at an example price, and the "
                '<a href="/gold-price/aed/">gold rate in the UAE</a> page has today\'s rate.') if not faq else (
                "It depends on the day's price. Divide AED 60,000 by the dirham rate per gram for your karat, shown on the live gold rate in the UAE page on this site.")
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    k24, k22, k21, k18 = (60000 / (ref_karat_g(k) * _aed_rate()) for k in (24, 22, 21, 18))
    p24 = money_ref(ref_karat_g(24), "AED", 2)
    if faq:
        return (f"At the last reported world price ({when}), 24K gold was worth about {p24} per gram, so AED 60,000 equals the gold in about "
                f"{k24:,.0f} g of 24K, {k22:,.0f} g of 22K or {k18:,.0f} g of 18K. The threshold counts the value of everything you carry together, "
                "including cash, and a shop receipt with making charges and VAT shows a higher value than the gold alone, so the weight you can carry "
                "without declaring is usually lower.")
    return (f"<p><strong>At the last reported world price ({when}), AED 60,000 is the gold value of about {k24:,.0f} g of 24K, {k22:,.0f} g of 22K, "
            f"{k21:,.0f} g of 21K or {k18:,.0f} g of 18K.</strong> Cash and other valuables you carry count towards the same total, and a shop "
            "receipt includes making charges and VAT, so the weight you can carry without declaring is usually lower.</p>")


def _aed_rate():
    from registry import REF_FX
    return REF_FX["rates"]["AED"]


def _desc():
    """Search snippet (A33, 18 Dec, task 202612172333): the airport limit searchers type, with dated grams for AED 60,000 at each daily build."""
    from registry import REF, ref_has, ref_karat_g
    if not ref_has("AED"):
        return ("The UAE has no gold weight limit at the airport. Declare gold, cash and valuables over AED 60,000, then your home country's "
                "allowance applies. Grams by karat inside.")
    when = REF["updated"].strftime("%d %b").lstrip("0")
    k24, k22 = (60000 / (ref_karat_g(k) * _aed_rate()) for k in (24, 22))
    return (f"{when}: no UAE gold weight limit. Declare gold, cash and valuables over AED 60,000, about {k24:,.0f} g of 24K "
            f"or {k22:,.0f} g of 22K. Your home country sets the rest.")


guide("dubai-gold-customs-allowance", "UAE airport gold limit: how much gold can I take from Dubai?", "Gold from Dubai customs",
      _desc(),
      "dubai", 7, EX + f'''
<p><strong>The UAE does not set a weight limit on gold that travellers take out of the country. What it does require is a declaration: anyone leaving or entering the UAE with cash, precious metals or valuable stones worth more than AED 60,000 in total must declare them to the Federal Authority for Identity, Citizenship, Customs and Port Security (ICP).</strong> The real limit on how much gold you can take from Dubai is set by the customs rules of the country you are flying to.</p>
{_aed60k_dated()}
<p>This page covers the UAE side of the journey and summarises the main destination rules, with links to our detailed guides. Confirm the current rules with both customs authorities before you travel.</p>

<h2>The UAE rule: declare above AED 60,000</h2>
<p>The UAE government portal says passengers travelling out of or entering the UAE with more than AED 60,000 in cash, or an equivalent amount in other currencies, financial instruments, precious metals or valuable stones, must declare it to ICP. The Dubai Customs passenger guide sets out the same threshold for passengers aged 18 and over, and lists precious metals and stones among the items to declare.</p>
<ul>
<li><strong>It is a declaration, not a ban.</strong> ICP says the disclosure system does not impose any taxes or fees.</li>
<li><strong>Children are counted with their adult.</strong> For passengers under 18, the amount they carry is added to the limit of their parent, guardian or the adult travelling with them.</li>
<li><strong>Each adult has their own threshold.</strong> ICP says each family member over 18 may carry up to AED 60,000 without declaring.</li>
</ul>
<p>The official wording names precious metals and valuable stones. It does not say whether jewellery you are wearing counts towards the total. If your gold is worth more than AED 60,000, declaring it costs nothing and removes the doubt.</p>

<h2>How much gold is AED 60,000?</h2>
<p>The table shows how many grams of each karat add up to AED 60,000 at our <strong>example</strong> gold price, before making charges. A jewellery shop's price includes making charges and VAT, so a piece's receipt value will be higher than its gold value. Check today's rate on the <a href="/gold-price/aed/">gold rate in the UAE</a> page.</p>
{tbl(["Karat", "Example gold value per gram", "Grams worth AED 60,000"], _ae_rows, "Grams of gold worth AED 60,000 at an example price")}

<h2>How to declare gold when leaving the UAE</h2>
<ol>
<li><strong>Declare online.</strong> The UAE portal says you can declare through the official customs declaration website or the Afseh app, available on Google Play and the App Store. ICP says travellers can declare before and during their travel.</li>
<li><strong>Keep your invoices.</strong> A tax invoice from the shop shows the karat, weight and price, which supports your declaration on both sides of the journey.</li>
<li><strong>Claim any VAT refund.</strong> Visitors who bought at shops in the Tourist Refund Scheme validate their purchases when they leave. Our guide on <a href="/guides/how-to-buy-gold-in-dubai/">how to buy gold in Dubai</a> covers the refund and its processing fee.</li>
</ol>
<p>ICP says it imposes a customs fine on violators under the unified customs law, and that travellers and seized items can be referred to law enforcement depending on the case and how often it has happened.</p>

<h2>Personal use, not trade</h2>
<p>The Dubai Customs passenger guide says baggage and gifts must be of a personal nature and not in commercial quantities, and that the passenger must not be someone who frequently visits the same customs centre or trades in the items carried. Goods in commercial quantities are treated as imports and go through full customs procedures. The guide does not give a number of grams that separates personal from commercial quantities.</p>

<h2>Can I bring gold bars or bullion from Dubai?</h2>
<p><strong>Yes, the UAE lets you leave with gold bars and coins: it sets no weight limit, and bars count towards the same AED 60,000 declaration as jewellery and cash. Whether you can bring them into your home country, and at what duty, depends on that country's rules, and several treat bars far more strictly than jewellery.</strong> Carry the tax invoice, which shows the weight, purity and price of each bar.</p>
{tbl(["Destination", "Gold bars and coins from Dubai"], [
    ["India", "No duty free allowance for bars or coins. An eligible passenger (abroad at least six months) can bring up to 1 kg at 10% basic customs duty, plus a 5% cess where charged, paid in foreign currency."],
    ["Bangladesh", "One bar of up to 117 g once a year, with duty of Tk 5,000 per 11.664 g."],
    ["Pakistan", "Bars are not named in the Baggage Rules, so they fall outside the duty free allowance; declare them on arrival."],
    ["Nepal", "Raw gold up to 100 g with duty; gold above the limits is confiscated."],
    ["Sri Lanka", "Ingots and gold biscuits are not allowed as passenger baggage."],
    ["Vietnam", "Passport holders may not carry gold bars or raw gold in or out; a foreigner who arrives with them must leave them in a customs warehouse or send them abroad."],
    ["Türkiye", "Importing unprocessed gold, bars included, is reserved for the Central Bank and licensed precious metal intermediaries; ask the arrival customs office before carrying a bar."],
], "Rules for gold bars and coins carried from the UAE, by destination")}
<p>A few bars for yourself are baggage; the Dubai Customs passenger guide treats goods in commercial quantities, or carried by someone who trades in them, as imports that go through full customs procedures. The same rules in the table above apply to bars bought anywhere, not only in Dubai.</p>

<h2>Bringing gold into the UAE</h2>
<p>The same AED 60,000 declaration applies when you arrive. The UAE portal lists personal jewellery among the items that may enter without duty, and allows gifts, perfumes and personal luggage up to a combined value of AED 3,000, in limited, non commercial quantities.</p>

<h2>What your home country allows</h2>
<p>Your destination decides how much gold you can bring in duty free and what you pay above that. The main rules for the largest routes from the UAE, as published by each country's customs authority:</p>
{tbl(["Destination", "Duty free jewellery", "Bars and coins", "Detailed guide"], [
    ["India", "40 g for women, 20 g for others, after more than one year abroad", "Up to 1 kg for eligible passengers after six months abroad, 10% basic customs duty plus a 5% cess where charged (up to 15%)", '<a href="/guides/bringing-gold-to-india-from-abroad/">Gold allowance India</a>'],
    ["Bangladesh", "100 g of gold ornaments, once a year, no more than 12 pieces of one type", "One bar of up to 117 g a year, duty Tk 5,000 per 11.664 g", '<a href="/guides/bringing-gold-to-bangladesh/">Gold allowance Bangladesh</a>'],
    ["Pakistan", "Personal jewellery in reasonable quantity, on the first visit in a year", "Not named in the Baggage Rules; goods outside the allowances pay duty", '<a href="/guides/bringing-gold-to-pakistan/">Gold allowance Pakistan</a>'],
    ["Nepal", "25 g for men, 50 g for women; 100 g more with duty", "Raw gold up to 100 g with duty; gold above the limits is confiscated", '<a href="/guides/bringing-gold-to-nepal/">Gold allowance Nepal</a>'],
    ["Sri Lanka", "No gram limit: worn bona fide personal jewellery is not taxed; other jewellery is declared and pays duty", "Ingots and gold biscuits not allowed as passenger baggage", '<a href="/guides/bringing-gold-to-sri-lanka/">Gold allowance Sri Lanka</a>'],
    ["United States", "No gram limit: US residents get $800 duty free a person (a family travelling together may pool it), then 3% on the next $1,000; jewellery above that pays its tariff rate, 5.5% for most gold jewellery", "Declared to CBP as goods; gold bars are not on the FinCEN 105 cash report", '<a href="/guides/bringing-gold-to-the-usa/">Gold allowance USA</a>'],
    ["Vietnam", "No gram limit, but declare all jewellery carried, worn and packed, when it reaches 300 g (8 lượng) or more; new jewellery bought abroad shares the VND 10 million duty free allowance per entry", "Not allowed for passport holders, entering or leaving", '<a href="/guides/bringing-gold-to-vietnam/">Gold allowance Vietnam</a>'],
    ["Türkiye", "No gram limit: personal jewellery worth up to USD 15,000 comes in and goes out freely; new gold bought in Dubai shares the EUR 430 allowance, then a 60% flat tax on the part above it up to EUR 1,500", "Unprocessed gold is imported only by the Central Bank and licensed intermediaries", '<a href="/guides/bringing-gold-to-turkey/">Gold allowance Türkiye</a>'],
], "Gold allowances for travellers arriving from the UAE")}
<p class="sm">Sources: India, Baggage Rules, 2026 and Notification 15/2026-Customs; Bangladesh, Baggage Rules for Non Tourist Passengers, 2025 as published by Hazrat Shahjalal International Airport; Pakistan, Baggage Rules, 2006 (SRO 666(I)/2006); Nepal, Department of Customs answers to passengers' questions (opened 17 December 2026); Sri Lanka, Sri Lanka Customs Passenger Services Directorate (opened 18 December 2026); United States, 19 CFR Part 148, Subpart D and 148.101 to 148.103 (eCFR, opened 22 December 2026); Vietnam, State Bank of Vietnam Circular 11/2014/TT-NHNN, Art. 2, and Decree 134/2016/ND-CP, Art. 6 (opened 21 December 2026); Türkiye, Decree No. 32, Art. 7(2)(b) and 7(5), and the Ministry of Trade passenger questions and answers of 22 August 2024 (opened 22 December 2026).</p>

<h2>Is it worth carrying gold home from Dubai?</h2>
<p>A lower price in Dubai can disappear once you add duty at home, card fees and making charges. The <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a> compares the full cost for your country, and <a href="/guides/is-gold-cheaper-in-dubai/">is gold cheaper in Dubai</a> walks through each cost. Making charges are explained in <a href="/guides/gold-making-charges-explained/">gold making charges explained</a>. This page explains the rules; it does not recommend buying, and rules change, so check both customs authorities before you fly. For the declaring process in every country we cover, see <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>.</p>''',
      faqs=[("Is there a limit on how much gold I can take out of Dubai?", "The UAE sets no weight limit for travellers. You must declare cash, precious metals and valuable stones worth more than AED 60,000 in total when leaving or entering the UAE. Your destination country sets its own allowance."),
            ("Do I need to declare gold jewellery at Dubai airport?", "The UAE rule covers precious metals and valuable stones worth more than AED 60,000. The official text does not say whether jewellery you wear counts, so declaring gold above that value through the Afseh app or the customs website removes the doubt. ICP charges no fee for declaring."),
            ("How do I declare gold in the UAE?", "Through the official customs declaration website or the Afseh app, before or during your journey, according to the UAE government portal and ICP."),
            ("Does my child have a separate AED 60,000 limit?", "No. For passengers under 18, the amount they carry is added to the limit of their parent, guardian or accompanying adult."),
            ("How many grams of gold can I carry from Dubai without declaring?", _aed60k_dated(faq=True)),
            ("How much gold can I take from Dubai to India?", "India allows 40 g of jewellery duty free for women and 20 g for other passengers who have lived abroad for more than one year. A short holiday or business trip to Dubai does not meet that condition, so the 40 g and 20 g limits do not apply to it; declare gold above your free allowance at the Red Channel. Eligible passengers who have been abroad at least six months can bring up to 1 kg of gold on payment of 10% basic customs duty, plus a 5% cess where charged."),
            ("Can I bring gold bars from Dubai?", "Yes. The UAE sets no weight limit and only asks you to declare gold, cash and valuables worth more than AED 60,000 in total. Your destination decides the rest: India gives bars no duty free allowance but lets an eligible passenger bring up to 1 kg with duty, Bangladesh allows one bar of up to 117 g a year with duty, and Sri Lanka does not allow ingots as passenger baggage."),
            ("How much gold can I take from Dubai to Pakistan?", "Pakistan's Baggage Rules, 2006 allow personal jewellery in reasonable quantity duty free on the first visit of the year and set no gram or tola limit; the customs officer decides what is reasonable. Gold bars are not named in the rules, so they fall outside the duty free allowance. Declare gold on the customs declaration when you arrive."),
            ("How much gold can I take from Dubai to Bangladesh?", "Bangladesh allows 100 g of gold jewellery duty free once a year, with no more than 12 pieces of one type, and one gold bar of up to 117 g once a year on payment of duty of Tk 5,000 per 11.664 g.")],
      tools=[("/tools/dubai-vs-home-gold-price/", "Dubai vs Home"), ("/gold-price/aed/", "Gold rate in the UAE"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator")],
      keyfigs=[("Declaration threshold", "AED 60,000"), ("UAE weight limit", "None set"), ("Gift allowance on entry", "AED 3,000")],
      date="2026-12-10", updated="2026-12-24",
      sources=[("UAE Government portal: Customs clearance for visitors", "https://u.ae/en/information-and-services/visiting-and-exploring-the-uae/Tourist-services-and-information/Customs-clearance"),
               ("UAE Government portal: Customs rules to follow when travelling", "https://u.ae/en/information-and-services/passports-and-traveling/customs-regulations/rules-to-follow-"),
               ("ICP: travellers instructed to disclose cash amounts", "https://icp.gov.ae/en/media-center/identity-citizenship-customs-and-ports-security-instructs-travellers-to-disclose-cash-amounts"),
               ("Dubai Customs: Passenger Customs Guide, version 6, 2025", "https://www.dubaicustoms.gov.ae/en/OpenData/Publications/PassengerCustomsGuide.pdf")])
