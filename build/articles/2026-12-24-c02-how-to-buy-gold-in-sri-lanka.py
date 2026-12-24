# A43, 24 Dec 2026 UTC (expansion-plan A43 queue item 15). Every figure below is dated and sourced in the text; all sources opened in this run.
_lk_rate = 318304          # 22K sovereign (8 g) board rate, Colombo shops, 19 Dec 2026 (see /guides/gold-rate-in-colombo-today/)
_lk_make = 0.10            # EXAMPLE making charge only: no official or published Sri Lankan figure; shops set their own
_lk_vat = 0.18             # VAT rate from 1 Jan 2024 (Gazette 2363/22; VAT (Amendment) bill L.D.-O. 74/2023, tax fraction 9/59)

_lk_m = round(_lk_rate * _lk_make)
_lk_sub = _lk_rate + _lk_m
_lk_v = round(_lk_sub * _lk_vat)
_lk_tot = _lk_sub + _lk_v
_lk_frac = round(_lk_tot * 9 / 59)
_lk_inc = 400000           # an illustrative VAT-inclusive quote, to show the 9/59 check
_lk_inc_v = round(_lk_inc * 9 / 59)

_lk_steps = [
    ("Check the day's sovereign rate", "Colombo jewellers quote 22 carat and 24 carat gold per sovereign (pawn) of 8 g, and the rate changes every morning. Ask which day's rate the shop is using."),
    ("Ask whether the shop is VAT registered", "Only a VAT registered jeweller charges 18% VAT. Registration is required above Rs 60 million of sales in 12 months or Rs 15 million in a quarter, so a small shop may not charge it."),
    ("Ask whether the price includes VAT", "A quote can be with or without VAT. If it includes VAT, the VAT inside it is 9/59 of the total."),
    ("Get weight, karat, making charge and VAT as separate lines", "A valid tax invoice shows the jeweller's VAT number and the VAT amount. The weight in grams and the karat let you check the gold value yourself."),
    ("Keep the invoice", "You need it to resell or exchange the piece, and the 2027 Budget proposes capital gains tax on jewellery and precious metals above a threshold from 1 April 2027, which would make the purchase price and date matter when you sell."),
]

guide("how-to-buy-gold-in-sri-lanka", "How to Buy Gold in Sri Lanka: 18% VAT, Bills and New CGT", "How to buy gold in Sri Lanka",
      "How to buy gold in Sri Lanka: which jewellers charge 18% VAT, the 9/59 check on a bill, the Rs 60m VAT line, the 2027 capital gains plan and NGJA fees.",
      "bill", 8, live("LKR", "Sri Lanka") + f'''
<p><strong>In Sri Lanka you buy gold mainly as 22 carat jewellery, priced per sovereign (pawn) of 8 g at the day's shop rate, plus a making charge and, at a VAT registered jeweller, VAT of 18% that also applies to the value of the gold.</strong> Only jewellers with more than Rs 60 million of sales in 12 months (or Rs 15 million in a quarter) must register for VAT, so two shops quoting the same gold rate can give very different totals. Ask for a tax invoice with the VAT shown, and keep it: the 2027 Budget proposes to bring jewellery and precious metals above a set value into capital gains tax from 1 April 2027.</p>
<p>On 19 December 2026 Colombo shop boards showed Rs {_lk_rate:,} for a 22 carat sovereign, before making charges (see the <a href="/guides/gold-rate-in-colombo-today/">gold rate in Colombo</a> for the daily board and the Sea Street market). The live figures for today are on the <a href="/gold-price/lkr/">gold price in Sri Lanka</a> page. This guide covers what goes on the bill, who charges VAT, and the tax rules that follow the piece after you buy it.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _lk_steps)}</ol>

<h2>Who charges VAT on gold, and how much</h2>
<p>VAT in Sri Lanka has been 18% for taxable periods from 1 January 2024. The amending bill that set the rate gives its tax fraction as 9/59, the share of a VAT-inclusive price that is VAT. Gold is not on the Inland Revenue Department's list of goods that stayed VAT exempt from that date (notice PN/VAT/2023-01, 18 December 2023), and on 22 December 2026 the Daily Mirror reported that the 18% rate applies to gold sales and locally made jewellery.</p>
<p>VAT is charged only by registered businesses. The Value Added Tax (Amendment) Act, No. 14 of 2026, certified on 30 June 2026, keeps the registration threshold at:</p>
{tbl(["Test", "Threshold", "Source"], [
    ["Sales in any quarter (taxable period)", "More than Rs 15 million", "IRD notice SEC/PN/VAT/2026-03, 3 July 2026"],
    ["Sales in the 12 months then ending", "More than Rs 60 million", "IRD notice SEC/PN/VAT/2026-03, 3 July 2026"],
    ["Proposed cut to Rs 9 million a quarter and Rs 36 million a year from 1 July 2026", "Dropped before the Act passed", "VAT (Amendment) Bill, April 2026; IRD notice, 3 July 2026"],
], "VAT registration threshold in Sri Lanka, 2026")}
<p>The government gave up the lower threshold on 23 June 2026, when Deputy Minister Nishantha Jayaweera opened the debate on the bill in Parliament, citing the effect of Cyclone Ditwah and the Middle East war on small businesses (Daily FT, 24 June 2026). For a buyer this means a large showroom will add VAT while a small workshop below the line will not, and neither is doing anything wrong. The Inland Revenue Department's notice also says that failing to issue a valid tax invoice is an offence with a fine of up to Rs 1,000,000 for offences from 1 October 2025, and that VAT registered persons will have to use secured point of sale machines for all transactions and invoices within three months of a date still to be set.</p>
<p>The trade is contesting how the tax works. Jewellery manufacturers told the Daily Mirror (22 December 2026) that charging VAT on the full value of the gold is unworkable, and asked for "a payable tax formula" and a legal bank window to buy gold for daily production. They said they are not asking for an exemption. No change had been announced when this guide was written.</p>

<h2>Worked example: one 22 carat sovereign</h2>
<p>These are <strong>example</strong> figures: the 19 December 2026 board rate, a making charge of 10% chosen only to show the arithmetic (shops set their own, and we found no published figure), and VAT added as a separate line by a VAT registered jeweller.</p>
{tbl(["Line on the bill", "Amount"], [
    ["Gold: 1 sovereign (8 g) of 22 carat at the board rate", f"Rs {_lk_rate:,}"],
    ["Making charge, 10% (example)", f"Rs {_lk_m:,}"],
    ["Value before VAT", f"Rs {_lk_sub:,}"],
    ["VAT at 18%", f"Rs {_lk_v:,}"],
    ["Total", f"Rs {_lk_tot:,}"],
], "Worked example: bill for one 22 carat gold sovereign in Sri Lanka, December 2026 rate")}
<p>Check: {_lk_tot:,} x 9/59 = Rs {_lk_frac:,}, the VAT line. Use the same fraction on any VAT-inclusive quote: if a shop quotes Rs {_lk_inc:,} including VAT, the VAT inside it is Rs {_lk_inc_v:,} and the price before VAT is Rs {_lk_inc - _lk_inc_v:,}. At a shop that is not VAT registered, the same piece would cost the value before VAT, Rs {_lk_sub:,}. Before comparing two shops, ask each whether its board rate already includes tax: Pettah traders told the Daily Mirror in June 2026 that taxes made up about Rs 82,000 of the price of a sovereign. Our guide to <a href="/guides/gold-making-charges-explained/">gold making charges</a> shows how to compare quotes line by line.</p>

<h2>Selling later: the capital gains tax proposal</h2>
<p>The Inland Revenue (Amendment) Act, No. 11 of 2026, raised the capital gains tax rate for individuals and partnerships from 10% to 15% from 3 June 2026 (Daily FT, 24 September 2026). The tax falls on gains from investment assets, with an exemption for an individual's gain of up to Rs 50,000 on one asset and total gains of up to Rs 600,000 in a year of assessment, according to the same column.</p>
<p>Jewellery is not named in that list today. The 2027 Budget, presented on 12 November 2026, proposes to widen the definition of a capital asset in section 195 of the Inland Revenue Act, No. 24 of 2017, to include "gems, jewellery, precious metals and other valuable movable assets exceeding a prescribed monetary threshold", with effect from 1 April 2027 (KPMG Budget Highlights 2027). The threshold has not been published. At a post-budget webinar, Senior Deputy Commissioner Nihal Wijewardena of the Inland Revenue Department said the amendment would let the Commissioner General issue a specific guideline on how such assets are valued (EconomyNext, 16 November 2026). This is a proposal until an amending Act is passed. Its practical lesson for a buyer today is simple: keep the tax invoice with the date, weight, karat and price.</p>

<h2>Registered jewellers and hallmarks</h2>
<p>The National Gem and Jewellery Authority licenses the trade under the National Gem and Jewellery Authority Act, No. 50 of 1993. Its fee regulations (Extraordinary Gazette No. 2324/33, 22 March 2023) list a licence fee of Rs 1,000 for jewellery manufacturers and a one-day service for registration of jewellery at Rs 1,500 plus the licence fee. Section 17 of the Act requires every jewellery business to register its premises with the authority, so ask to see the registration if you are buying from someone new. Hallmarking is voluntary: the Sri Lankan Assay Office in Colombo marks gold at 999, 916, 875, 750, 585, 417, 375 and 333 parts per thousand (Hallmarking Convention profile, updated 2025), so ask for the 916 mark on 22 carat jewellery and read <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> before buying from a stranger.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Comparing a VAT-inclusive quote with one that is not.</strong> 18% on a sovereign is tens of thousands of rupees. Ask every shop the same question: does this price include VAT?</li>
<li><strong>Accepting a bill without the VAT number.</strong> If VAT is charged, the bill should be a tax invoice from a registered jeweller. A shop that adds "tax" but gives no VAT number has not issued a valid tax invoice.</li>
<li><strong>Throwing away the invoice.</strong> If the 2027 capital gains proposal becomes law, the purchase price and date are what you would use to work out a gain.</li>
<li><strong>Reading the board rate as the price.</strong> The sovereign rate is the gold only. Making charges, and VAT at a registered shop, come on top.</li>
<li><strong>Buying 24 carat jewellery abroad to bring home.</strong> An Extraordinary Gazette of January 2023 (No. 2312/77, according to State Minister Ranjith Siyambalapitiya) restricts importing gold above 22 carats as jewellery, and the Daily FT (6 January 2023) reported that a special permit is needed. See <a href="/guides/bringing-gold-to-sri-lanka/">how much gold you can bring to Sri Lanka</a> for the customs rules.</li>
</ul>
<p>This guide explains how buying gold works in Sri Lanka. It is not tax, legal or investment advice and does not recommend any shop or product. VAT, capital gains tax and duty rules change with each budget, so confirm them with the Inland Revenue Department before a large purchase or sale.</p>''',
      faqs=[("Is there VAT on gold in Sri Lanka?", "Yes, at 18% since 1 January 2024, charged by VAT registered jewellers on gold sales and locally made jewellery. Only businesses with sales above Rs 60 million in 12 months or Rs 15 million in a quarter must register, so smaller shops do not add VAT."),
            ("How do I find the VAT in a gold price in Sri Lanka?", "Multiply the VAT-inclusive price by 9/59, the tax fraction for the 18% rate. On a Rs 400,000 quote that is about Rs 61,017 of VAT."),
            ("Will I pay capital gains tax when I sell gold jewellery in Sri Lanka?", "Not under the law as it stood in December 2026. The 2027 Budget proposes to include jewellery and precious metals above a threshold that has not been published as capital assets from 1 April 2027; the individual rate is 15%."),
            ("Can I bring 24 carat jewellery into Sri Lanka?", "Not freely. A January 2023 Extraordinary Gazette restricts importing gold above 22 carats as jewellery, and a special permit is needed, according to the Daily FT (6 January 2023).")],
      tools=[("/gold-price/lkr/", "Gold price in Sri Lanka"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("Unit", "Sovereign (8 g)"), ("VAT", "18%, tax fraction 9/59"), ("VAT registration from", "Rs 60m a year")],
      howto=_lk_steps, date="2026-12-24", cat="howto",
      sources=[("Inland Revenue Department, Sri Lanka: Notice to taxpayers SEC/PN/VAT/2026-03 on the Value Added Tax (Amendment) Act, No. 14 of 2026, 3 July 2026 (copy at taxadvisor.lk)", "https://www.taxadvisor.lk/data/uploads/notice_to_taxpayers_13_07_2026_.pdf"),
               ("KPMG Sri Lanka: Value Added Tax (Amendment) Act No. 14 of 2026, tax flash, July 2026", "https://assets.kpmg.com/content/dam/kpmgsites/lk/pdf/kpmg-tax-news/2026/july/Value_Added_Tax_Amendment_Act_No_14_of_2026.pdf"),
               ("Parliament of Sri Lanka: Value Added Tax (Amendment) Bill, published in the Gazette 29 April 2026 (proposed Rs 9 million and Rs 36 million thresholds)", "https://documents.gov.lk/view/bill/2026/5/38-2026_E.pdf"),
               ("Daily FT: Govt. retreats on VAT threshold cut, 24 June 2026", "https://www.ft.lk/top-story/Govt-retreats-on-VAT-threshold-cut/26-793693"),
               ("Parliament of Sri Lanka: Value Added Tax (Amendment) Bill, L.D.-O. 74/2023 (18% from 1 January 2024, tax fraction 9/59)", "https://documents.gov.lk/view/bills/2023/12/427-2023_E.pdf"),
               ("Inland Revenue Department, Sri Lanka: notice PN/VAT/2023-01 on goods and services exempt from VAT from 1 January 2024, 18 December 2023 (KPMG copy)", "https://assets.kpmg.com/content/dam/kpmg/lk/pdf/kpmg-tax-news/december-2023/PN-VAT-2023-01-18122023-E-Exempt-List-DIR-Website.pdf"),
               ("Daily Mirror: 2027 Budget: All that glitters is taxed, 22 December 2026", "https://www.dailymirror.lk/breaking-news/2027-Budget-All-that-glitters-is-taxed/108-357886"),
               ("Daily Mirror: Pettah jewellers urge VAT overhaul, 6 June 2026", "https://www.dailymirror.lk/opinion/Pettah-jewellers-urge-VAT-overhaul-warn-industry-is-on-the-brink-of-collapse/172-342143"),
               ("KPMG Sri Lanka: Budget Highlights 2027 (capital asset definition, section 195, with effect from 1 April 2027)", "https://assets.kpmg.com/content/dam/kpmgsites/lk/pdf/2026/KPMG_Budget_Highlights_2027.pdf"),
               ("EconomyNext: Sri Lanka taxman to issue valuation rules for crypto and gems under expanded capital gains tax, 16 November 2026", "https://economynext.com/sri-lanka-taxman-to-issue-valuation-rules-for-crypto-and-gems-under-expanded-capital-gains-tax-290213/"),
               ("Daily FT: Capital Gains Tax takes sharp turn: what Sri Lanka's new 2026 rates mean for investors, 24 September 2026", "https://www.ft.lk/columns/Capital-Gains-Tax-takes-sharp-turn-What-Sri-Lanka-s-new-2026-rates-mean-for-investors/4-797664"),
               ("Extraordinary Gazette No. 2324/33, 22 March 2023: Gem and Jewellery (Licence Fee) Regulations, Schedule", "https://www.documents.gov.lk/view/extra-gazettes/2023/3/2324-33_E.pdf"),
               ("Hallmarking Convention: Sri Lanka country profile (Sri Lankan Assay Office, updated 9 May 2025)", "https://www.hallmarkingconvention.org/en/country-profile/sri-lanka"),
               ("Daily FT: Govt. gazettes limit to import gold above 22 carats as jewellery, 6 January 2023", "https://www.ft.lk/front-page/Govt-gazettes-limit-to-import-gold-above-22-carats-as-jewellery/44-743842"),
               ("News 1st: Sri Lanka takes steps to prevent gold smuggling (Gazette No. 2312/77), 5 January 2023", "https://english.newsfirst.lk/2023/1/5/sri-lanka-takes-steps-to-prevent-gold-smuggling")])
