_pk_t = g(22, "PKR") * TOLA
_pk_rows = []
for _n in (1, 5, 10, 20):
    _pk_rows.append([f"{_n} tola ({_n * TOLA:,.1f} g)", money(_n * _pk_t, "PKR", 0)])

guide("bringing-gold-to-pakistan", "How Much Gold Can I Bring to Pakistan? Airport Rules 2026", "Gold allowance Pakistan",
      "Pakistan airport gold allowance: duty free personal jewellery in reasonable quantity, why there is no gram or tola limit, gold bars, and how to declare.",
      "dubai", 7, EX + live("PKR", "Pakistan") + f'''
<p><strong>There is no fixed gram or tola limit. Pakistan's Baggage Rules, 2006 allow a returning Pakistani to bring "personal jewellery in reasonable quantity" duty free on the first visit of the year, and leave "reasonable" to the customs officer. They do not name gold bars at all, so bars fall outside the duty free allowances.</strong> Since 2019, arriving and departing passengers must answer a customs declaration question on gold jewellery.</p>
<p>Many websites quote a fixed limit, such as 10 grams or 15 to 20 tola. Those figures do not appear in the text of the Baggage Rules published by the Federal Board of Revenue (FBR). This page sets out what the rules say, what they leave to customs officers, and how to declare. Check the current position with Pakistan Customs before you travel.</p>

<h2>What the Baggage Rules say about gold</h2>
<p>The rules were issued as SRO 666(I)/2006, dated 28 June 2006, under section 219 of the Customs Act, 1969, and took effect on 1 July 2006. The parts that matter for gold are these:</p>
{tbl(["Rule", "What it allows", "Who it applies to"], [
    ["Rule 3A", "Personal adornments in use, among other personal items, duty free", "Any visit after a stay abroad of more than seven days"],
    ["Rule 3B(iv)", "Personal jewellery in reasonable quantity, duty free", "Pakistani passengers, first visit in a year"],
    ["Rule 6(ii)", "Personal adornments in use, duty free", "Foreign nationals and tourists"],
    ["Rule 14", "Goods outside the duty free allowances pay duty and taxes notified by the government", "Every passenger"],
    ["Rule 15", "No allowances for goods in commercial quantity, or after a stay abroad of under seven days except personal articles", "Every passenger"],
    ["Rule 18", "All duty free allowances apply only on the first visit in a year", "Every passenger"],
], "Rules in Pakistan's Baggage Rules, 2006 that apply to gold")}
<p class="sm">Source: FBR, Baggage Rules, 2006 (SRO 666(I)/2006). The Islamabad International Airport customs page lists the same "personal jewelry (reasonable quantity)" allowance.</p>

<h2>Is there a gram or tola limit?</h2>
<p>Not in the published rules. "Reasonable quantity" is not defined, which means the customs officer at the airport decides whether the jewellery you carry is personal. Jewellery worn and carried for your own use on a family visit is the case the rule is written for. Jewellery in quantities that look like stock for sale is treated as commercial, and Rule 15 excludes commercial quantities from every allowance.</p>
<p>To judge the value you are carrying, the table shows 22K jewellery by tola at our <strong>example</strong> price of {money(_pk_t, "PKR", 0)} per tola, gold value only. Today's figures are on the <a href="/gold-price/pkr/">gold price in Pakistan</a> page.</p>
{tbl(["22K jewellery", "Example gold value"], _pk_rows, "Example value of 22K gold jewellery by tola in Pakistan")}
<p>One tola is 11.6638 grams. See <a href="/guides/tola-to-grams/">tola to grams</a> for the conversion table. If you plan to sell or remake the jewellery at home, the rate differs little between Punjab cities: PakBiz notes that Faisalabad shop owners adjust the day's rate only slightly for transport and supply costs, and that wedding season and Eid push demand up in the sarafa bazaar. The <a href="/guides/gold-rate-in-faisalabad-today/">gold rate in Faisalabad</a> page compares the national association rate with the bazaar board shops quote.</p>

<h2>How much gold can you carry on an international flight to Pakistan?</h2>
<p><strong>The amount is set by customs law at both ends of the trip, not by a single international limit. Pakistan lets you bring personal jewellery in reasonable quantity duty free on your first visit of the year, and the country you fly from decides only when you must declare your gold before you board.</strong> On the Gulf routes most flights to Pakistan take, none of the departure countries sets a weight limit; each sets a value above which you declare.</p>
{tbl(["Leg of the trip", "What the rule says", "More detail"], [
    ["Leaving the UAE (Dubai, Abu Dhabi, Sharjah)", "No weight limit; declare cash, precious metals and valuable stones worth more than AED 60,000 in total", '<a href="/guides/dubai-gold-customs-allowance/">Gold from Dubai</a>'],
    ["Leaving Saudi Arabia", "Declare gold, jewellery and cash worth SAR 40,000 or more to ZATCA before you board", '<a href="/guides/leaving-saudi-arabia-with-gold/">Leaving Saudi Arabia with gold</a>'],
    ["Leaving Oman", "Declare gold, gemstones and cash worth OMR 6,000 or more in total", '<a href="/guides/leaving-oman-with-gold/">Leaving Oman with gold</a>'],
    ["Leaving Qatar", "Declare precious metals, precious stones and cash worth QAR 50,000 or more in total", '<a href="/guides/leaving-qatar-with-gold/">Leaving Qatar with gold</a>'],
    ["Arriving in Pakistan", "Personal jewellery in reasonable quantity duty free, first visit of the year; bars and coins pay duty and taxes; declare gold and jewellery on the customs form", "Sections above and below"],
    ["Leaving Pakistan", "Gold bars, coins and bullion cannot be exported; jewellery leaves in the cases the State Bank lists and is declared to customs", '<a href="#how-much-gold-can-you-take-out-of-pakistan">Taking gold out</a>'],
], "Gold rules on a flight to or from Pakistan, by leg of the trip")}
<p>So a passenger flying Dubai to Lahore with family jewellery worth less than AED 60,000 has nothing to declare in the UAE, and on landing ticks the gold and jewellery box on Pakistan's declaration form. Carry the purchase invoices for new pieces; our guide on <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a> lists what to bring.</p>

<h2>Can you bring gold bars or coins to Pakistan?</h2>
<p>The Baggage Rules do not mention gold bars, coins or bullion. They are not personal jewellery, so the duty free allowance does not cover them, and Rule 14 says goods outside the allowances are charged the duty and taxes the federal government notifies. The rules do not state a rate for gold, and we could not find an official figure for a passenger's gold bar. Ask Pakistan Customs before you buy a bar abroad to carry home.</p>
<p>On the foreign exchange side, bringing gold into Pakistan needs State Bank of Pakistan permission, but State Bank notification F.E.1/94-SB of 20 March 1994 gives general permission to import pure gold as accompanied baggage, subject to the Import Policy Order. That permission removes the need to apply to the State Bank; it does not remove customs duty and taxes.</p>

<h2>Declaring gold on arrival and departure</h2>
<p>The 2006 rules originally required a declaration only for unaccompanied baggage. In 2019 the FBR amended them with a new Rule 7A, which requires passengers with accompanied baggage to file a customs declaration on arrival and on departure. An FBR notification of 10 October 2022 replaced the declaration form and added currency limits: passengers must declare foreign currency above US$10,000 when arriving and above US$5,000 when leaving. The current form asks whether you carry:</p>
<ul>
<li>prohibited or restricted goods;</li>
<li>gold and precious metals, jewellery, and precious or semi precious stones;</li>
<li>foreign currency, with the amount; and</li>
<li>anything else to declare.</li>
</ul>
<p>Passengers who answer yes are directed to customs officers at the Red Channel. Declaring jewellery you are taking abroad also helps on the way back, because Rule 12 lets goods taken out against an export certificate or passport endorsement be brought back duty free. The <a href="/guides/how-to-declare-gold-at-customs/">declaring gold</a> guide explains how the channels work at other airports.</p>

<h2 id="how-much-gold-can-you-take-out-of-pakistan">How much gold can you take out of Pakistan?</h2>
<p><strong>Gold bars, coins and bullion cannot be taken out: the State Bank of Pakistan's Foreign Exchange Manual says the State Bank "does not allow the export of gold". Gold jewellery can leave with a passenger in the cases below, and every passenger carrying jewellery declares it to customs before departure.</strong> Rule 11 of the Baggage Rules lets departing passengers take their personal baggage unless another law restricts it, and the Foreign Exchange Regulation Act, 1947 is one of those laws. The Manual (chapter 18) sets out these cases:</p>
{tbl(["Case", "What the State Bank's Foreign Exchange Manual says", "Basis"], [
    ["Gold bars, coins, bullion", "Export not allowed", "Chapter 18, para 17"],
    ["Jewellery declared to customs on arrival, taken home by a person not domiciled in Pakistan", "May be taken out without limit", "Para 14(i); F.E.3/85-SB, 15 Aug 1985"],
    ["Gold, jewellery and stones bought in Pakistan by foreign nationals and overseas Pakistanis with encashed foreign exchange", "Up to US$10,000 in value in all", "Para 14(i)"],
    ["Other jewellery, not made wholly or mainly of gold", "Rs 1,000 a person to Afghanistan, Bangladesh or Iran; Rs 2,000 elsewhere; nil to India", "Para 13; F.E.3/85-SB"],
    ["Jewellery above these limits", "Apply to the State Bank on Form J, with an undertaking to bring it back and show proof; the State Bank then issues a licence to customs", "Para 14(ii)"],
    ["Declaration on departure", "Jewellery and precious stones declared to customs on Form CD", "Para 18; F.E.4/91-SB, 26 Feb 1991"],
], "Taking gold and jewellery out of Pakistan under the State Bank's Foreign Exchange Manual")}
<p>The rupee limits date from 1985 and the Manual chapter carries no date, so ask Pakistan Customs at the airport, or your bank, how they are applied today before you travel with valuable jewellery. Keep the stamped copy of any declaration: it is what lets you bring the same pieces back duty free under Rule 12.</p>

<h2>Recent changes</h2>
<p>In December 2024 the FBR circulated a draft, SRO 2028(I)/2024, that would have stopped passengers bringing in goods of commercial quantity worth more than US$1,200. The FBR said the limit did not cover items for personal use or gifts, and announced that the draft had been withdrawn. We found no official change to the jewellery allowance since then.</p>

<h2>Is it cheaper to bring gold from the Gulf?</h2>
<p>That depends on the price gap, making charges and any duty. The <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a> compares the total cost. The declaration rules for leaving the UAE, Saudi Arabia, Oman and Qatar are in the flight table above. At home, <a href="/guides/how-to-buy-gold-in-pakistan/">how to buy gold in Pakistan</a> covers local pricing, and the <a href="/guides/gold-rate-in-karachi-today/">gold rate in Karachi</a> shows the market rate, also given per tola in Urdu on our <a href="/ur/gold-price/pkr/" hreflang="ur">Urdu gold rate page</a>. This page explains the rules; it is not advice to buy, and rules can change, so check with Pakistan Customs before you travel.</p>''',
      faqs=[("How much gold jewellery can I bring to Pakistan?", "The Baggage Rules, 2006 allow personal jewellery in reasonable quantity duty free on the first visit of the year. They do not set a gram or tola limit; customs officers decide what is reasonable."),
            ("Is the gold limit for Pakistan 10 grams or 20 tola?", "No such figure appears in the published Baggage Rules. Limits quoted online, such as 10 grams or 15 to 20 tola, are not in the FBR text."),
            ("How much gold can I carry on an international flight to Pakistan?", "There is no single international limit. Pakistan allows personal jewellery in reasonable quantity duty free on the first visit of the year, and the country you leave sets a declaration value: more than AED 60,000 leaving the UAE, SAR 40,000 or more leaving Saudi Arabia, OMR 6,000 leaving Oman and QAR 50,000 leaving Qatar, counting gold, jewellery and cash together."),
            ("Can I bring a gold bar to Pakistan?", "Gold bars are not named in the Baggage Rules and are not personal jewellery, so the duty free allowance does not cover them. Goods outside the allowances pay the duty and taxes the government notifies. Ask Pakistan Customs before you travel."),
            ("Do I need to declare gold jewellery at a Pakistani airport?", "Yes. Since the 2019 amendment, arriving and departing passengers file a customs declaration that asks about gold and precious metals, jewellery and precious stones. Answering yes sends you to the Red Channel."),
            ("How much gold can I take out of Pakistan?", "Gold bars and coins cannot be exported: the State Bank of Pakistan does not allow it. Jewellery a visitor declared on arrival can be taken home without limit, and the State Bank's manual lets foreign nationals and overseas Pakistanis take out up to US$10,000 of gold and jewellery bought with encashed foreign exchange. Declare jewellery to customs before you leave.")],
      tools=[("/tools/dubai-vs-home-gold-price/", "Dubai vs Home"), ("/gold-price/pkr/", "Gold price in Pakistan"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("Jewellery allowance", "Reasonable quantity"), ("Allowances apply", "First visit in a year"), ("Rules", "SRO 666(I)/2006")],
      date="2026-12-10", updated="2026-12-26",
      sources=[("PakBiz: Gold rate in Faisalabad today (1 January 2027; rate practice in Faisalabad)", "https://pakbiz.com/gold-rate/faisalabad/"),
               ("FBR: Baggage Rules, 2006, SRO 666(I)/2006", "https://download1.fbr.gov.pk/SROs/2024129141213475172006sro666.pdf"),
               ("Islamabad International Airport: Customs rules", "https://islamabadairport.com.pk/Procedures/Pro-CustomRules.aspx"),
               ("FBR: press release on the draft baggage rules amendment, December 2024", "https://fbr.gov.pk/pr/press-release-baggage-rules/174181"),
               ("FBR: amendment to the Baggage Rules, declaration form and currency limits, 10 October 2022", "https://download1.fbr.gov.pk/SROs/2022101116105519224sro1864.pdf"),
               ("FBR: active SROs, Baggage Rules 2006 issued 28 June 2006", "https://fbr.gov.pk/ActiveSrosImport"),
               ("State Bank of Pakistan: Foreign Exchange Manual, chapter 18, import and export of jewellery, gold and silver", "https://www.sbp.org.pk/assets/document/Chapter-18-foreign-exchange-manual.pdf"),
               ("State Bank of Pakistan: Foreign Exchange Manual, appendix III, notifications under the Foreign Exchange Regulation Act, 1947", "https://archive.sbp.org.pk/fe_manual/appendix%20files/appendix%203/appendix3.htm")],
      corrections=[("2026-12-10", "Updated the declaration items to the form introduced by the FBR on 10 October 2022 and added the foreign currency limits.")])
