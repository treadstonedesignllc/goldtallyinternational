_uks_steps = [
    ("Find the hallmark or fineness mark", "Look for 375, 585, 750, 916, 990 or 999. The number is the gold content in parts per thousand."),
    ("Weigh each piece in grams", "Weigh it yourself before anyone else does, on a scale that reads to 0.1 g or better, and write the weight down."),
    ("Work out the gold value", "Multiply the weight by the fineness and by today's price per gram of pure gold. This melt value is the reference for every offer."),
    ("Get several quotes", "Ask jewellers, bullion dealers and buyers for a price per gram for your carat, and the total after any fees."),
    ("Compare each offer with the gold value", "Express each offer as a percentage of the melt value so you compare like with like."),
    ("Agree how you will be paid", "Check the payment method and any identity checks before you hand the gold over, and get a written receipt with weights and carats."),
    ("Keep your records for tax", "Keep the receipt with your purchase records in case capital gains tax applies to the sale."),
]

_gbp = g(24, "GBP")
_fin = [("375 (9 carat)", 0.375), ("585 (14 carat)", 0.585), ("750 (18 carat)", 0.750), ("916 (22 carat)", 0.916), ("990", 0.990), ("999 (24 carat)", 0.999)]
_rows = [[a, f"{f * 100:.1f}%", money(_gbp * f, "GBP"), money(_gbp * f * 10, "GBP")] for a, f in _fin]

guide("how-to-sell-gold-in-the-uk", "How to Sell Gold in the UK: Where to Sell, Cash, ID, Tax", "Sell gold in the UK",
      "Where to sell gold in the UK for a fair price: read the hallmark, work out the melt value, compare buyers, and know the cash, ID and tax rules.",
      "sell", 8, EX + f'''
<p><strong>To sell gold in the UK, identify the hallmark, weigh each piece in grams, and work out its gold value from today's price before you ask for offers. Then compare quotes from several buyers as a percentage of that value.</strong> In a Trading Standards test, a postal buyer offered £5.31 for a bracelet that local shops offered £40 to £60 for, so the gap between buyers can be large.</p>
<p>This guide covers the selling process. For tax on the sale, see <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">capital gains tax on gold in the UK</a>. If you are buying instead, see <a href="/guides/how-to-buy-gold-in-the-uk/">how to buy gold in the UK</a>.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _uks_steps)}</ol>

<h2>Read the hallmark first</h2>
<p>The UK Assay Offices recognise six standards of fineness for gold: 999, 990, 916.6, 750, 585 and 375. The mark shows the gold content in parts per thousand, so 375 means 37.5% gold. The table shows the gold value per gram and per 10 g for each standard at our <strong>example</strong> price.</p>
{tbl(["Fineness mark", "Gold content", "Gold value per gram (example)", "Gold value of 10 g (example)"], _rows, "Gold value per gram by UK hallmark fineness at an example price")}
<p>The hallmarking rules cover pre owned items as well as new ones. Gold items under 1 g do not need a hallmark, and items made before 1950 that are at least 375 fine and have not been improperly altered can be sold without one, but the seller must be able to prove this. Every dealer selling precious metal items must display the Dealers' Notice explaining approved hallmarks, which is a quick way to check the marks yourself. Our guide to <a href="/guides/gold-hallmarks-explained/">gold hallmarks</a> shows the full set of marks, and the <a href="/tools/karat-purity-converter/">karat and purity converter</a> handles any fineness.</p>

<h2>Work out what your gold is worth</h2>
<p>The gold value, or melt value, is weight in grams × fineness × the price per gram of pure gold. A 10 g 9 carat chain at our example price holds 3.75 g of gold, worth {money(_gbp * 3.75, "GBP")}. Use the <a href="/tools/gold-value-calculator/">gold value calculator</a> with your own weights at today's price, and check the live <a href="/gold-price/gbp/">gold price in pounds</a>.</p>
<p>Buyers pay less than the melt value, because they have to refine or resell the gold and cover their costs. The useful number is the share of melt value each offer represents. Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> explains how offers are built and what to ask.</p>

<h2>Where people sell gold in the UK</h2>
{tbl(["Buyer", "How offers are usually made", "What to check"], [
    ["Jewellers and pawnbrokers", "In person, a price per gram by carat after testing", "The price per gram for your carat, and whether it is for scrap or resale"],
    ["Bullion dealers", "A buy back price linked to the spot price, for bars and coins", "The quoted price against spot and any minimum quantity"],
    ["Postal buyers", "You post the gold and receive an offer after it is weighed and tested", "Fees, postage cost, insurance and how to get your gold back if you refuse"],
    ["Auction houses and second hand dealers", "A sale price for the piece as jewellery, less commission", "Commission and the time to sale"],
], "Ways to sell gold in the UK and what to check")}
<p>East Midlands Trading Standards, in its leaflet on buying and selling gold, advises getting several quotes or checking the gold price first, weighing your gold yourself before selling, photographing items before posting them, and checking for fees. It notes that some buyers do not state a price per gram, and that second hand outlets or auctions may pay more for some pieces. Broken or unwanted jewellery sold for its metal is priced on gold content alone, as <a href="/guides/scrap-gold-explained/">scrap gold explained</a> sets out. For coins and bars, see <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a> and <a href="/guides/how-to-sell-gold-bars/">how to sell a gold bar</a>.</p>

<h2>Can you be paid in cash?</h2>
<p>The cash ban for scrap metal does not cover gold. Section 21 of the Scrap Metal Dealers Act 2013 says gold, silver and any alloy with 2% or more by weight of gold or silver are not scrap metal, so the Act's rules do not apply to selling gold jewellery.</p>
<p>Money laundering rules do apply to large cash deals. Under regulation 14 of the Money Laundering Regulations 2017, as amended from 30 June 2026, a business that makes or receives cash payments of £10,000 or more in one transaction, or in linked transactions, is a high value dealer and must register with HMRC before doing so. HMRC's handbook confirms that this £10,000 figure replaced the earlier 10,000 euros. Payments by card or bank transfer do not count towards this threshold.</p>

<h2>What ID will the buyer ask for?</h2>
<p>HMRC guidance requires a high value dealer to carry out customer due diligence, including verifying identity, on any transaction of £10,000 or more and whenever money laundering is suspected, whatever the amount. The guidance does not list specific documents, so ask the buyer in advance what it needs. If a buyer asks you to split a sale to stay under a limit, that is a warning sign: linked payments count together under the rules.</p>

<h2>Get a proper receipt</h2>
<p>A receipt should list each item, its weight, its carat, the price per gram and the total paid. It is your proof of the sale if a postal buyer's weight differs from yours, and it is part of the records HMRC asks you to keep if capital gains tax applies. HMRC treats sovereigns minted in 1837 or later and Britannia gold coins as sterling currency, so gains on them are exempt. Gains on bars, foreign coins and some jewellery can be taxable. The tax guide linked above sets out the rules, and <a href="/my-gold/">My Gold Vault</a> keeps a list of your pieces with weights and carats. If you are being pressured to sell quickly, read <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a> first.</p>''',
      faqs=[("Where can I sell gold in the UK?", "Jewellers, pawnbrokers, bullion dealers, postal buyers and auction houses all buy gold. Offers vary widely, so get several quotes and compare each as a share of the gold value worked out from weight, carat and today's price."),
            ("Are postal gold buyers safe to use?", "Offers from postal buyers vary widely. In a Trading Standards test, a postal buyer offered £5.31 for a bracelet that local shops offered £40 to £60 for. Weigh and photograph your items before posting, and check the fees, insurance and how you get your gold back if you refuse the offer."),
            ("How much is 9 carat gold worth per gram?", "9 carat gold is 37.5% pure, so its gold value per gram is 0.375 times the price of a gram of pure gold. Buyers usually pay less than this gold value."),
            ("Can I sell gold for cash in the UK?", "Yes. The Scrap Metal Dealers Act cash ban does not cover gold. A business making or receiving cash payments of £10,000 or more must be registered with HMRC as a high value dealer and must check your identity."),
            ("Do I need ID to sell gold in the UK?", "Dealers must verify identity on transactions of £10,000 or more and whenever money laundering is suspected. Ask the buyer in advance which documents it accepts."),
            ("Do I pay tax when I sell gold in the UK?", "Gains on sovereigns minted in 1837 or later and Britannia gold coins are exempt as sterling currency. Gains on bars, foreign coins and some jewellery can be subject to capital gains tax.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/gbp/", "Gold price in pounds"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("9 carat", "37.5% gold"), ("Hallmark needed above", "1 g of gold"), ("Cash dealer threshold", "£10,000")],
      howto=_uks_steps, date="2026-12-11", updated="2026-12-14", cat="howto",
      sources=[("legislation.gov.uk: Scrap Metal Dealers Act 2013, section 21", "https://www.legislation.gov.uk/ukpga/2013/10/section/21"),
               ("legislation.gov.uk: Money Laundering Regulations 2017, regulation 14", "https://www.legislation.gov.uk/uksi/2017/692/regulation/14"),
               ("HMRC Economic Crime Supervision Handbook: ECSH51650", "https://www.gov.uk/hmrc-internal-manuals/economic-crime-supervision-handbook/ecsh51650"),
               ("HMRC Economic Crime Supervision Handbook: ECSH51525", "https://www.gov.uk/hmrc-internal-manuals/economic-crime-supervision-handbook/ecsh51525"),
               ("HMRC: Anti-money laundering guidance for supervised businesses, AMLG2600", "https://www.gov.uk/hmrc-internal-manuals/anti-money-laundering-guidance-for-supervised-businesses/amlg2600"),
               ("UK Assay Offices: Hallmarking guidance notes", "https://assets.publishing.service.gov.uk/media/63a333b9d3bf7f37654767e0/hallmarking-guidance-notes.pdf"),
               ("GOV.UK: Hallmarking, how businesses can comply with the law", "https://www.gov.uk/guidance/hallmarking-how-businesses-can-comply-with-the-law"),
               ("East Midlands Trading Standards: Buying and selling gold", "https://www.nottinghamshire.gov.uk/media/109063/buyingandsellinggold.pdf"),
               ("HMRC Capital Gains Manual: CG78305", "https://www.gov.uk/hmrc-internal-manuals/capital-gains-manual/cg78305")])
