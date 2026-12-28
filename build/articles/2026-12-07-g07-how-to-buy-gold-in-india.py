_in_steps = [
    ("Check the day's rate", "Look up the 22K and 24K rate per gram or per 10 g in your city before you go, and ask the jeweller which rate it is using."),
    ("Choose the form of gold", "Decide between jewellery, coins and bars, or a regulated paper route such as a gold ETF. Each has different costs."),
    ("Insist on a BIS hallmark with HUID", "Jewellery must carry the BIS logo, the purity grade and a six character HUID. Verify the HUID in the BIS CARE app."),
    ("Get the making charge in writing", "Ask for it as an amount for the piece, then compare it as a percentage of the gold value across shops."),
    ("Check the bill line by line", "The bill should show each item, its net gold weight, karat and fineness, the hallmarking charge, the making charge and GST."),
    ("Pay by a traceable method", "Use card, UPI or bank transfer for large amounts. Indian law bars a seller from receiving Rs 2 lakh or more in cash from one person for one transaction."),
    ("Keep the bill and the HUID record", "You will need the bill for any purity complaint, for resale or exchange, and for tax records."),
]

guide("how-to-buy-gold-in-india", "How to buy gold in India: hallmark, GST and bill checks", "Buying gold in India",
      "How to buy gold in India: BIS hallmark and HUID checks, GST, the 2026 import duty rise, making charges, payment rules and what your bill must show.",
      "mark", 9, live("INR", "India") + f'''
<p><strong>To buy gold jewellery in India, check the day's rate, buy only pieces with a BIS hallmark that includes a six character HUID, compare making charges in writing, and make sure the bill shows weight, karat, making charge and 3% GST.</strong> Coins and bars are sold by jewellers, banks and refiners, and gold ETFs regulated by SEBI give exposure to the gold price without storage. The steps below cover each check.</p>

<h2>Where can I buy gold in India?</h2>
{tbl(["Where", "What you can buy", "What to check"], [
    ["Jewellers registered with BIS", "Hallmarked jewellery; many also sell coins and bars", "BIS logo, purity grade and HUID on every piece; making charge in writing"],
    ["Refiners, bullion dealers and some banks", "Coins and bars, usually 995 or 999 fineness", "Price per gram against the 24K rate, refiner's mark, sealed packing, buy back terms"],
    ["Stock exchanges, through a broker", "Gold ETFs regulated by SEBI", "Expense ratio, demat and trading account charges"],
    ["Apps and platforms", "Digital gold", "Who holds and audits the gold and which regulator, if any, oversees the product"],
], "Where to buy gold in India and what to check")}
<p>Whichever you choose, the price follows the same national rate, so the differences are in making charges, premiums, fees and how easily you can sell back.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _in_steps)}</ol>

<h2>BIS hallmarking and HUID</h2>
<p>Hallmarking of gold jewellery has been mandatory in notified districts since 23 June 2021. According to the Ministry of Consumer Affairs, from 1 April 2023 hallmarked jewellery cannot be sold without a six digit alphanumeric HUID (Hallmark Unique Identification). A current hallmark has three marks: the BIS logo, the purity grade, and the HUID. Older pieces with the earlier four mark hallmark remain valid for consumers to keep.</p>
{tbl(["BIS grade", "Karat", "Pure gold"], [["24K995", "24K", "99.5%"], ["23K958", "23K", "95.8%"], ["22K916", "22K", "91.6%"], ["20K833", "20K", "83.3%"], ["18K750", "18K", "75%"], ["14K585", "14K", "58.5%"]], "BIS gold purity grades")}
<p>You can check any HUID with the "verify HUID" feature in the BIS CARE app, which shows the jeweller's registration, the purity, the type of article and the hallmarking centre. If a hallmarked piece is later found to be below the marked purity, the BIS Rules entitle the buyer to twice the value of the shortfall plus testing charges. Our guide to <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> walks through the app.</p>

<h2>GST on gold</h2>
<p>GST on gold and gold jewellery is 3%. The Central Board of Indirect Taxes and Customs explains that for jewellery, the 3% applies to the full transaction value, whether or not the making charge is shown separately. So on a piece with gold worth Rs 1,00,000 and a making charge of Rs 10,000, GST is Rs 3,300.</p>
<p><strong>Can you buy gold without GST in India?</strong> Not physical gold from a registered seller: jewellery, coins and bars are goods and carry 3% GST on the bill. Gold ETF units and sovereign gold bonds are different, because the CGST Act, 2017 defines goods as movable property "other than money and securities" (section 2(52)), so no GST is charged on the units or bonds themselves. Services around them are not exempt: the Act's definition of services covers arranging transactions in securities, so brokerage carries GST. Digital gold sold by apps is physical gold held for you, so check the GST line on its invoice.</p>

<h2>Import duty: the 2026 change</h2>
<p>India's gold price includes import duty, which is why it differs from the international spot price converted to rupees. From 13 May 2026 the government raised the duty on gold from 6% to 15%: basic customs duty from 5% to 10%, and the agriculture infrastructure and development cess (AIDC) from 1% to 5%. Khaleej Times and Business Today reported the rise, citing a notification of the Central Board of Indirect Taxes and Customs. The earlier 6% rate had applied since a cut from 15% that took effect on 24 July 2024.</p>
{tbl(["", "Basic customs duty", "AIDC", "Duty total", "With 3% IGST"], [["24 July 2024 to 12 May 2026", "5%", "1%", "6%", "about 9.2%"], ["From 13 May 2026", "10%", "5%", "15%", "about 18.4%"]], "India gold import duty, 2024 to 2026")}
<p>Duty is charged on a tariff value, not on the invoice price. The Central Board of Indirect Taxes and Customs revises it about twice a month in US dollars, and from 16 December 2026 Notification No. 107/2026-Customs (N.T.) of 15 December 2026 set it at US$1,185 per 10 grams for gold bars (other than tola bars) bearing the refiner's serial number and metric weight, and for gold coins of at least 99.5% gold and gold findings, other than coins and findings brought in by post, courier or baggage (<a href="https://worldtradescanner.com/107-Cus(NT)-15.12.2026.htm" rel="noopener" target="_blank">text of the notification</a>). So with the 15% duty, the duty on a 10 gram bar imported at that value is about US$178 before IGST. The tariff value moves with the world price and is revised again within weeks.</p>
<p>Duty rates change with budgets and notifications. Confirm the current rate with the Central Board of Indirect Taxes and Customs before relying on it. Our <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home price tool</a> shows how duty affects the gap between markets.</p>

<h2>Bringing gold jewellery from abroad</h2>
<p>Under the Customs Baggage Rules, 2026, eligible passengers who have lived abroad for more than a year may bring gold jewellery duty free up to 40 g for women and 20 g for other passengers. The 2026 rules removed the earlier value caps, so only the weight limit now applies. Read the official rules before travel and declare anything above the allowance. Our guide to <a href="/guides/bringing-gold-to-india-from-abroad/">how much gold you can bring to India</a> sets out the allowances, the duty on bars and coins, and how to declare at the airport. Buying in Dubai first? <a href="/guides/dubai-gold-customs-allowance/">How much gold you can take from Dubai</a> covers the UAE side.</p>

<h2>Making charges and how to compare them</h2>
<p>Jewellers quote making charges per gram, as a percentage of gold value or per piece. Convert each to a total for the piece and then to a percentage of the gold value to compare shops. Ask whether there is a wastage charge as well. Our guides to <a href="/guides/gold-making-charges-explained/">making charges</a> and <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> show worked bills, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> builds a full price.</p>

<h2>Coins, bars and paper gold</h2>
<ul>
<li><strong>Coins and bars.</strong> Sold by jewellers, some banks and refiners, usually in 24K 995 or 999 fineness. Compare the price per gram with the 24K rate.</li>
<li><strong>Gold ETFs.</strong> Exchange traded funds regulated by SEBI that hold physical gold. You need a demat and trading account. See <a href="/guides/gold-etfs-explained/">gold ETFs explained</a>.</li>
<li><strong>Digital gold.</strong> Sold by apps and platforms. Check who holds the gold, who audits it and which regulator, if any, oversees the product before you use one.</li>
</ul>

<h2>Paying for gold</h2>
<p>Under section 269ST of the Income-tax Act, 1961, a person cannot receive Rs 2 lakh or more in cash from one person in a day, for one transaction or for one event, and the Income Tax Department lists the penalty as 100% of the amount received (section 271DA). Expect jewellers to ask for a non cash payment for large purchases, and keep the payment record with the bill. Bills and payment records are also how a family shows where its gold came from, which matters for jewellery above the search limits in our guide on <a href="/guides/how-much-gold-can-you-keep-at-home-in-india/">how much gold you can keep at home in India</a>. The Income-tax Act, 2025 renumbers many sections of the 1961 Act, so check the current provision with the Income Tax Department.</p>
<p>For live rates, see the <a href="/gold-price/inr/">gold price in India</a> page; the IBJA rate per gram and per 10 g, with 3% GST and the HUID hallmark, is also on our <a href="/hi/gold-price/inr/" hreflang="hi">Hindi gold rate page for India</a>, and this guide is also <a href="/hi/guides/how-to-buy-gold-in-india/" hreflang="hi">in Hindi</a>. For how the benchmark is set in Mumbai, see the <a href="/guides/gold-rate-in-mumbai-today/">gold rate in Mumbai</a>. Our city pages for <a href="/guides/gold-rate-in-delhi-today/">Delhi</a>, <a href="/guides/gold-rate-in-chennai-today/">Chennai</a>, <a href="/guides/gold-rate-in-kerala-today/">Kerala</a>, <a href="/guides/gold-rate-in-hyderabad-today/">Hyderabad</a>, <a href="/guides/gold-rate-in-bangalore-today/">Bangalore</a>, <a href="/guides/gold-rate-in-ahmedabad-today/">Ahmedabad</a>, <a href="/guides/gold-rate-in-pune-today/">Pune</a>, <a href="/guides/gold-rate-in-jaipur-today/">Jaipur</a>, <a href="/guides/gold-rate-in-lucknow-today/">Lucknow</a>, <a href="/guides/gold-rate-in-coimbatore-today/">Coimbatore</a> and <a href="/guides/gold-rate-in-kolkata-today/">Kolkata</a> show the recent local figures and where they come from.</p>
<p>If you hold sovereign gold bonds, our guide to <a href="/guides/how-to-redeem-sovereign-gold-bonds/">SGB redemption</a> explains maturity, early redemption windows and the RBI price. When you later sell gold, <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">tax on selling gold in India</a> explains the 24 month rule and the 12.5% long term rate.</p>''',
      faqs=[("Where can I buy gold in India?", "Hallmarked jewellery from BIS registered jewellers; coins and bars from jewellers, refiners, bullion dealers and some banks; gold ETFs through a broker on the stock exchanges; and digital gold from apps. Check the HUID on jewellery and the price per gram against the day's 24K rate for coins and bars."),
            ("Is hallmarking compulsory for gold jewellery in India?", "Yes, in notified districts. Since 1 April 2023, hallmarked gold jewellery must carry a six character HUID along with the BIS logo and purity grade."),
            ("How do I check if a hallmark is genuine?", "Enter the HUID in the verify HUID feature of the BIS CARE app. It shows the jeweller, purity, type of article and hallmarking centre."),
            ("Can I buy gold without GST in India?", "Not physical gold from a registered seller: jewellery, coins and bars carry 3% GST. Gold ETF units and sovereign gold bonds are securities, which the CGST Act, 2017 excludes from goods (section 2(52)), so no GST is charged on the units or bonds themselves, though brokerage and other services carry GST."),
            ("Is GST charged on making charges for gold jewellery?", "Yes. GST of 3% applies to the full transaction value of the jewellery, including the making charge."),
            ("What is the import duty on gold in India?", "From 13 May 2026, duty on gold rose from 6% to 15% (10% basic customs duty and 5% AIDC). With 3% IGST the effective rate is about 18.4%. Confirm the current rate before relying on it."),
            ("How much gold jewellery can I bring into India?", "Under the Customs Baggage Rules, 2026, eligible passengers who have lived abroad for over a year may bring 40 g (women) or 20 g (other passengers) duty free. Check the official rules before travel.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home")],
      keyfigs=[("GST on gold", "3%"), ("Import duty from 13 May 2026", "15%"), ("HUID", "6 characters")],
      howto=_in_steps, date="2026-12-07", updated="2026-12-22", cat="howto",
      sources=[("Karnataka Commercial Taxes Department: Updated schedule of CGST rates on goods as on 31 March 2021, under Notification 1/2017-Central Tax (Rate) (Schedule V, 1.5% central GST: headings 7108 and 7113)", "https://gst.kar.nic.in/Documents/General/GSTratescheduleforgoodsason31032021.pdf"),
               ("Khaleej Times: India hikes gold import duty to 15% (13 May 2026)", "https://www.khaleejtimes.com/business/markets/indian-gold-silver-futures-jump-import-tariffs-raised"),
               ("Business Today: India hikes gold, silver import duty to 15% (13 May 2026)", "https://www.businesstoday.in/latest/economy/story/india-hikes-gold-silver-import-duty-to-15-to-curb-imports-but-industry-warns-grey-marketers-may-531170-2026-05-13"),
               ("A2Z Taxcorp: Budget 2026-27 keeps customs duty unchanged for gold (5% BCD plus 1% AIDC, 2 February 2026)", "https://a2ztaxcorp.net/budget-2026-27-keeps-customs-duty-unchanged-for-gold-and-silver-bullions/"),
               ("Notification No. 107/2026-Customs (N.T.), 15 December 2026: tariff value of gold US$1,185 per 10 grams from 16 December 2026 (text as published by World Trade Scanner)", "https://worldtradescanner.com/107-Cus(NT)-15.12.2026.htm"),
               ("CBIC tax information portal: Central Goods and Services Tax Act, 2017, section 2 (definitions of goods 2(52), securities 2(101) and services 2(102))", "https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/acts/2017_CGST_act/active/chapter1/section2_v1.00.html"),
               ("Income Tax Department: Mode of receipts and payments (section 269ST, penalty under section 271DA)", "https://www.incometaxindia.gov.in/w/mode-of-receipts-and-payments")])
