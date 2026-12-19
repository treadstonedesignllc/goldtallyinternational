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
<p>One tola is 11.6638 grams. See <a href="/guides/tola-to-grams/">tola to grams</a> for the conversion table.</p>

<h2>Can you bring gold bars or coins to Pakistan?</h2>
<p>The Baggage Rules do not mention gold bars, coins or bullion. They are not personal jewellery, so the duty free allowance does not cover them, and Rule 14 says goods outside the allowances are charged the duty and taxes the federal government notifies. The rules do not state a rate for gold, and we could not find an official figure for a passenger's gold bar. Ask Pakistan Customs before you buy a bar abroad to carry home.</p>

<h2>Declaring gold on arrival and departure</h2>
<p>The 2006 rules originally required a declaration only for unaccompanied baggage. In 2019 the FBR amended them with a new Rule 7A, which requires passengers with accompanied baggage to file a customs declaration on arrival and on departure. An FBR notification of 10 October 2022 replaced the declaration form and added currency limits: passengers must declare foreign currency above US$10,000 when arriving and above US$5,000 when leaving. The current form asks whether you carry:</p>
<ul>
<li>prohibited or restricted goods;</li>
<li>gold and precious metals, jewellery, and precious or semi precious stones;</li>
<li>foreign currency, with the amount; and</li>
<li>anything else to declare.</li>
</ul>
<p>Passengers who answer yes are directed to customs officers at the Red Channel. Declaring jewellery you are taking abroad also helps on the way back, because Rule 12 lets goods taken out against an export certificate or passport endorsement be brought back duty free. Our guide on <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a> lists the receipts to carry and how the channels work at other airports.</p>

<h2>Taking gold out of Pakistan</h2>
<p>Rule 11 lets departing passengers take their personal baggage and other goods, unless the export is prohibited or restricted under the Customs Act, 1969, the Imports and Exports (Control) Act, 1950 or another law. The Baggage Rules set no weight limit for jewellery leaving with a passenger, but other laws can apply, so declare your jewellery on departure and ask customs if you carry a large amount.</p>

<h2>Recent changes</h2>
<p>In December 2024 the FBR circulated a draft, SRO 2028(I)/2024, that would have stopped passengers bringing in goods of commercial quantity worth more than US$1,200. The FBR said the limit did not cover items for personal use or gifts, and announced that the draft had been withdrawn. We found no official change to the jewellery allowance since then.</p>

<h2>Is it cheaper to bring gold from the Gulf?</h2>
<p>That depends on the price gap, making charges and any duty. The <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a> compares the total cost. For the UAE side, read <a href="/guides/dubai-gold-customs-allowance/">how much gold you can take from Dubai</a>. Flying from Riyadh or Jeddah, declare gold, jewellery and cash worth SAR 40,000 or more to Saudi customs before you board: see <a href="/guides/leaving-saudi-arabia-with-gold/">leaving Saudi Arabia with gold</a>. At home, <a href="/guides/how-to-buy-gold-in-pakistan/">how to buy gold in Pakistan</a> covers local pricing, and the <a href="/guides/gold-rate-in-karachi-today/">gold rate in Karachi</a> shows the market rate. This page explains the rules; it is not advice to buy, and rules can change, so check with Pakistan Customs before you travel.</p>''',
      faqs=[("How much gold jewellery can I bring to Pakistan?", "The Baggage Rules, 2006 allow personal jewellery in reasonable quantity duty free on the first visit of the year. They do not set a gram or tola limit; customs officers decide what is reasonable."),
            ("Is the gold limit for Pakistan 10 grams or 20 tola?", "No such figure appears in the published Baggage Rules. Limits quoted online, such as 10 grams or 15 to 20 tola, are not in the FBR text."),
            ("Can I bring a gold bar to Pakistan?", "Gold bars are not named in the Baggage Rules and are not personal jewellery, so the duty free allowance does not cover them. Goods outside the allowances pay the duty and taxes the government notifies. Ask Pakistan Customs before you travel."),
            ("Do I need to declare gold jewellery at a Pakistani airport?", "Yes. Since the 2019 amendment, arriving and departing passengers file a customs declaration that asks about gold and precious metals, jewellery and precious stones. Answering yes sends you to the Red Channel."),
            ("Can I take gold jewellery out of Pakistan?", "Rule 11 allows departing passengers to take their personal baggage unless another law prohibits or restricts the export. Declare the jewellery on departure so you can bring it back without question.")],
      tools=[("/tools/dubai-vs-home-gold-price/", "Dubai vs Home"), ("/gold-price/pkr/", "Gold price in Pakistan"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("Jewellery allowance", "Reasonable quantity"), ("Allowances apply", "First visit in a year"), ("Rules", "SRO 666(I)/2006")],
      date="2026-12-10", updated="2026-12-14",
      sources=[("FBR: Baggage Rules, 2006, SRO 666(I)/2006", "https://download1.fbr.gov.pk/SROs/2024129141213475172006sro666.pdf"),
               ("Islamabad International Airport: Customs rules", "https://islamabadairport.com.pk/Procedures/Pro-CustomRules.aspx"),
               ("FBR: press release on the draft baggage rules amendment, December 2024", "https://fbr.gov.pk/pr/press-release-baggage-rules/174181"),
               ("FBR: amendment to the Baggage Rules, declaration form and currency limits, 10 October 2022", "https://download1.fbr.gov.pk/SROs/2022101116105519224sro1864.pdf"),
               ("FBR: active SROs, Baggage Rules 2006 issued 28 June 2006", "https://fbr.gov.pk/ActiveSrosImport")],
      corrections=[("2026-12-10", "Updated the declaration items to the form introduced by the FBR on 10 October 2022 and added the foreign currency limits.")])
