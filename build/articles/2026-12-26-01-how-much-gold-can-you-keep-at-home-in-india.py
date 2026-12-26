_lim = [("Married woman", 500), ("Unmarried woman", 250), ("Man (each male member of the family)", 100)]
_lim_rows = [[who, f"{gm} g", f"{gm / TOLA:.2f}", f"{gm / 8:.1f}"] for who, gm in _lim]

_fam = [("Wife", 500), ("Husband", 100), ("Unmarried daughter", 250), ("Son", 100)]
_fam_rows = [[who, f"{gm} g", money(melt(gm, 22, "INR"), "INR", 0)] for who, gm in _fam]
_fam_total = sum(gm for _, gm in _fam)
_fam_rows.append(["Family total", f"{_fam_total} g", money(melt(_fam_total, 22, "INR"), "INR", 0)])

guide("how-much-gold-can-you-keep-at-home-in-india", "How Much Gold Can You Keep at Home in India? The 500 g Rule", "Gold limit at home India",
      "No law limits the gold you can keep at home in India if it comes from explained sources. What the 500 g, 250 g and 100 g search limits mean and what to keep.",
      "bill", 7, EX + f'''
<p><strong>There is no legal limit on how much gold you can keep at home in India, as long as you can show it was bought or received from explained sources, such as declared income or an inheritance. The figures of 500 g for a married woman, 250 g for an unmarried woman and 100 g for a man are not ownership limits: they are the amounts of gold jewellery that income tax officers do not seize during a search, even when the jewellery does not match the family's income records.</strong> The amounts come from CBDT Instruction No. 1916 of 11 May 1994, which the Finance Ministry restated on 1 December 2016.</p>
<p>The Income Tax Department's own search and seizure page still states the rule: jewellery up to 500 grams for each married woman, 250 grams for each unmarried woman and 100 grams for each male member of the family is not to be seized. This page explains what the limits cover, what they do not, and which papers protect gold above them. It is not tax advice; for your own case, ask a chartered accountant or tax adviser.</p>

<h2>The search limits per person</h2>
{tbl(["Person", "Jewellery not seized in a search", "In tola (11.6638 g)", "In pavan (8 g)"], _lim_rows, "Gold jewellery that income tax officers do not seize in a search, per person (CBDT Instruction No. 1916)")}
<p>The limits are per person, so a household adds them up. They apply to jewellery and ornaments; for grams in other local units, see our <a href="/guides/gold-weight-units-around-the-world/">gold weight units</a> guide and the <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>

<h2>What the instruction actually says</h2>
<p>The text of Instruction No. 1916, as reproduced in a 13 June 2025 order of the Income Tax Appellate Tribunal (Kailash Ahuja v. DCIT, Delhi bench), has four parts:</p>
<ul>
<li><strong>Why it was issued:</strong> the Board had noticed cases of small quantities of jewellery being seized in searches under section 132 of the Income-tax Act, 1961.</li>
<li><strong>The limits:</strong> for a person not assessed to wealth tax, gold jewellery and ornaments up to 500 g per married lady, 250 g per unmarried lady and 100 g per male member of the family need not be seized.</li>
<li><strong>Higher amounts:</strong> the authorised officer may exclude a larger quantity from seizure, having regard to the status of the family, the customs and practices of its community and the other circumstances of the case, and must report this to the officer who authorised the search.</li>
<li><strong>Inventory:</strong> a detailed inventory of the jewellery and ornaments found must still be prepared for use in the assessment.</li>
</ul>
<p>So jewellery within the limits is listed but not taken away. The inventory means the department still knows what was found.</p>

<h2>Is there a limit on owning gold in India?</h2>
<p>No. In its statement of 1 December 2016, reported by Business Standard, the Finance Ministry said there is no limit on holding gold jewellery or ornaments by anybody, provided it is acquired from explained sources of income, including inheritance, and that legitimate holding of jewellery up to any extent is fully protected. The CBDT added that jewellery bought from disclosed income, from exempt income such as agricultural income, from reasonable household savings, or legally inherited is not chargeable to tax.</p>
<p>The statement came when the Taxation Laws (Second Amendment) Bill, 2016 raised the tax rate on unexplained investments. The ministry said the bill added no new tax on jewellery: the higher rate applies only to assets that cannot be explained.</p>

<h2>Example: a family of four</h2>
<p>The table adds up the search limits for a family of four and shows the gold value of that much 22 karat jewellery at our <strong>example</strong> price of {money(g(22, "INR"), "INR")} a gram of 22K. It is an <strong>example</strong> only; check today's rate on the <a href="/gold-price/inr/">gold price in India</a> page or the <a href="/gold-price/22k/">22K gold price</a> page.</p>
{tbl(["Family member", "Jewellery not seized", "Example gold value, 22K"], _fam_rows, "Search limits for a family of four, with example 22K gold value in rupees")}
<p>A family holding more than {_fam_total} g is not breaking any rule. In a search, the jewellery above the limits is what the officer may seize if the family cannot explain where it came from. To work out the value of your own pieces, use the <a href="/tools/gold-value-calculator/">gold value calculator</a> with each weight and karat.</p>

<h2>Do the limits cover gold coins and bars?</h2>
<p>The instruction speaks of gold jewellery and ornaments, and the Income Tax Department's page names jewellery only. Neither mentions coins or bars, so do not assume the 500 g, 250 g and 100 g limits protect bullion. Keep the purchase invoice for every coin and bar, because that invoice is how you explain it.</p>

<h2>What happens to gold above the limits?</h2>
<p>If a search finds more jewellery than the limits, the officer can seize the excess that is not explained, and its value can be added to the family's income in the assessment. In the Kailash Ahuja case, the tribunal accepted 500 g as explained, held that the remaining jewellery was not explained, and limited the addition to a lump sum of Rs 1,00,000, stating that this should not be treated as a precedent. Each case turns on its own facts and papers.</p>

<h2>Proof to keep for your gold</h2>
{tbl(["How the gold came to you", "Papers that explain it"], [
    ["Bought from a jeweller", "GST invoice with the weight, purity and price; BIS hallmark and HUID on the piece"],
    ["Bought as coins or bars", "Purchase invoice from the bank, mint or dealer"],
    ["Inherited", "Will, succession certificate, family settlement deed or a list made at the time, with old bills if you have them"],
    ["Received as a gift, for example at a wedding", "A written record of the gift, the date and who gave it"],
    ["Bought from savings or agricultural income", "Bank records and income tax returns showing the money"],
], "Papers that help explain gold held at home in India")}
<p>A list of each piece with its weight and karat makes any inventory faster. You can keep one in <a href="/my-gold/">My Gold Vault</a>. To check that a hallmark on an Indian piece is genuine, see <a href="/guides/check-bis-hallmark-huid/">how to check a BIS hallmark and HUID</a>.</p>

<h2>Related limits that are different</h2>
<p>The home search limits have nothing to do with customs. How much gold you can bring into India duty free is set by customs rules, covered in <a href="/guides/bringing-gold-to-india-from-abroad/">bringing gold to India from abroad</a>. Tax when you sell is covered in <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">how to pay tax on selling gold in India</a>, inherited pieces in <a href="/guides/how-to-value-inherited-gold/">how to value inherited gold</a>, and keeping gold outside the house in <a href="/guides/how-to-store-gold-in-a-bank-locker/">how to store gold in a bank locker</a>.</p>
<p>Instruction No. 1916 was issued under the Income-tax Act, 1961, and the department's page describes searches under section 132 of that Act. The Income-tax Act, 2025 came into force on 1 April 2026, according to the Income Tax Department, so ask a tax adviser how the instruction is applied under the new Act. Rules and the way they are applied can change, so confirm the current position with a tax adviser before you rely on these figures.</p>''',
      faqs=[("How much gold can I keep at home in India?", "There is no legal limit if the gold comes from explained sources such as declared income, savings or an inheritance. In an income tax search, officers do not seize jewellery up to 500 g per married woman, 250 g per unmarried woman and 100 g per man, under CBDT Instruction No. 1916."),
            ("How much gold can a married woman keep in India?", "Any amount she can explain. In an income tax search, up to 500 g of her gold jewellery is not seized even if it does not match the income records, and the officer may leave a larger amount having regard to family status and community customs."),
            ("Do the 500 g and 100 g limits apply to gold coins and bars?", "The instruction and the Income Tax Department's page name gold jewellery and ornaments, not coins or bars. Keep the purchase invoice for every coin and bar so you can show where it came from."),
            ("Is inherited gold taxed in India?", "No tax arises when you inherit it. The Finance Ministry said in 2016 that legally inherited jewellery acquired from explained sources is not chargeable to tax. Keep the will, succession papers or a family settlement deed as proof.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/inr/", "Gold price in India"), ("/my-gold/", "My Gold Vault")],
      keyfigs=[("Married woman", "500 g"), ("Unmarried woman", "250 g"), ("Each man", "100 g")],
      sources=[("Income Tax Department, India: Search and seizure (items that may be seized)", "https://www.incometaxindia.gov.in/w/search-and-seizure"),
               ("Income Tax Appellate Tribunal, Delhi: Kailash Ahuja v. DCIT, ITA No. 8350/DEL/2018, order of 13 June 2025 (reproduces CBDT Instruction No. 1916 of 11 May 1994)", "https://itat.gov.in/public/files/upload/1750068263-42CSpK-1-TO.pdf"),
               ("Income Tax Department, India: Income-tax Act, 2025 comes into force from 1st April, 2026 (release of 1 April 2026)", "https://www.incometaxindia.gov.in/w/income-tax-act-2025-comes-into-force-from-1st-april-2026"),
               ("Business Standard (IANS), 1 December 2016: Government clarifies exemption limits for gold seizure (Finance Ministry statement)", "https://www.business-standard.com/article/news-ians/government-clarifies-exemption-limits-for-gold-seizure-116120100841_1.html"),
               ("Business Standard (PTI), 2 December 2016: No jewellery seizure up to 500 gm for married women (CBDT statement)", "https://www.business-standard.com/article/pti-stories/no-gold-jewellery-seizure-up-to-certain-limit-govt-116120101202_1.html")],
      date="2026-12-26")
