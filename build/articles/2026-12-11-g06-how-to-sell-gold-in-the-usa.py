_uss_steps = [
    ("Sort your gold by type", "Separate bullion coins and bars from jewellery and scrap. Dealers price bullion from the spot price, and jewellery from its karat and weight."),
    ("Read the karat mark", "Look for a karat mark such as 10K, 14K, 18K or 22K, plus a maker's trademark. Marks such as GF or GP mean gold filled or plated."),
    ("Weigh and work out the gold value", "Weigh each piece in grams and multiply by its purity and today's price per gram of pure gold."),
    ("Ask several buyers for a quote", "Ask for the price per gram for each karat, or the price against spot for bullion, and the total after any fees."),
    ("Bring photo ID and expect paperwork", "Many states require secondhand and precious metal dealers to record your ID, take a thumbprint and report the purchase to police."),
    ("Get a receipt and keep your records", "A receipt with weights, karats and the price paid supports your tax return if the sale makes a gain."),
]

_rows = [[f"{k}K", f"{p * 100:.1f}%", money(g(k)), money(g(k) * 10)] for k, p in [(10, 0.417), (14, 0.585), (18, 0.75), (22, 0.9167)]]

guide("how-to-sell-gold-in-the-usa", "Where to Sell Gold in the USA: Buyers, ID and State Rules", "Sell gold in the USA",
      "Where to sell gold in the USA: compare dealers, jewellers, pawnshops and refiners against melt value, and know your state's ID and hold rules.",
      "sell", 8, EX + f'''
<p><strong>You can sell gold in the USA to coin and bullion dealers, jewellers, pawnshops, refiners or mail in buyers. Before you go, work out its gold value: weight in grams × purity × today's price per gram of pure gold. Then ask several of these buyers for quotes and compare each offer as a share of that value.</strong> Expect to show photo ID. States such as Florida, California and Texas require dealers to record who sold the gold, report the purchase to law enforcement, and hold the items for a set number of days before melting or reselling them.</p>
<p>This guide covers the selling process. Tax is covered in <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">tax on selling gold in the US</a>, and dealer reporting in <a href="/guides/how-to-know-when-gold-dealers-report-to-the-irs/">do gold dealers report to the IRS</a>.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _uss_steps)}</ol>

<h2>What your gold is worth by karat</h2>
<p>The table shows the gold value per gram and per 10 g at our <strong>example</strong> price. Buyers pay less than this, so use it as the yardstick for each offer.</p>
{tbl(["Karat", "Gold content", "Gold value per gram (example)", "Gold value of 10 g (example)"], _rows, "Gold value by karat in US dollars at an example price")}
<p>Low karat jewellery still has real gold value: our guide to <a href="/guides/10k-gold-worth/">what 10K gold is worth</a> explains its value per gram. Run your own pieces through the <a href="/tools/gold-value-calculator/">gold value calculator</a>, which uses the current <a href="/gold-price/usd/">gold price in US dollars</a>. Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> explains how buyers build their offers.</p>

<h2>Check the karat mark</h2>
<p>US law sets how accurate a karat mark must be. The National Gold and Silver Stamping Act allows a part tested without solder to be no more than 3 thousandths below the marked fineness, and the whole article tested with its solder no more than 7 thousandths below, or 3 for watchcases and flatware. The Federal Trade Commission's consumer advice says to look for a karat mark together with a maker's trademark, and explains that gold filled and gold electroplate items have only a layer of gold over another metal. The FTC also notes that the word gold used by itself means 24 karat gold. If a piece has no mark, a buyer will test it, and our guide to <a href="/guides/how-to-tell-if-gold-is-real/">telling if gold is real</a> explains the common tests.</p>

<h2>Where people sell gold in the US</h2>
{tbl(["Buyer", "Typical basis of the offer", "What to ask"], [
    ["Coin and bullion dealers", "A price against spot for coins and bars", "The buy price against spot, and any minimum or fee"],
    ["Jewellers", "A price per gram by karat for scrap, or a resale price for some pieces", "Whether the offer is for scrap or for resale"],
    ["Pawnshops", "A price per gram by karat, or a loan against the item", "Whether it is a sale or a loan, and the terms"],
    ["Refiners", "A share of the assayed gold content, often for larger lots", "Minimum lot size, assay fees and timing"],
    ["Mail in buyers", "An offer after your parcel is weighed and tested", "Insurance, fees and how to get your gold back"],
], "Ways to sell gold in the USA and what to ask")}
<p>The US Mint does not sell American Eagle bullion coins directly to the public. It distributes them through authorized purchasers, which it says creates a two way market, and it points owners to local and national dealers. For coins and bars specifically, see <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a> and <a href="/guides/how-to-sell-gold-bars/">how to sell a gold bar</a>. An old FTC alert on gold investing advises asking for a coin's melt value and comparing prices, which applies just as much when you sell.</p>

<h2>ID, records and hold periods by state</h2>
<p>Most of the rules that affect you as a seller come from state law on secondhand dealers, pawnbrokers and precious metal dealers. They vary widely. The table shows three large states as examples.</p>
{tbl(["State", "What the dealer records", "Report to police", "Hold before melting or resale"], [
    ["Florida (ch. 538)", "Government photo ID, right thumbprint, signed statement of ownership, photos of the goods", "Within 24 hours", "30 days for precious metals and jewellery"],
    ["California (Bus. and Prof. Code 21600 and following)", "Thumbprint and a physical description of the seller", "Through the state CAPSS system, by the next business day", "7 days from the report"],
    ["Texas (Occupations Code ch. 1956)", "Name, address, driver's license or ID number, description and a signed certification", "Copy to the police chief or sheriff within 48 hours", "Until the 11th day after the report; police can extend up to 60 days"],
], "Seller ID and hold rules for gold buyers in Florida, California and Texas")}
<p>These laws have limits worth knowing. Florida's secondhand dealer law excludes assayed, properly marked bullion and coins, and Florida dealers may not buy from anyone under 18. The Texas crafted precious metal law excludes coins, bars and commemorative medallions, and its dealers register with the Office of Consumer Credit Commissioner. Hold periods apply to the dealer and the items, not to your payment. Check your own state's rules before you sell.</p>

<h2>Getting paid and keeping records</h2>
<p>Ask how you will be paid before you hand over the gold, and get a receipt that lists each piece with its weight, karat and price. The receipt matters for tax: the IRS treats gold as a collectible, and you report a gain on Form 8949 and Schedule D whether or not the buyer files a Form 1099-B. If someone pressures you to sell on the spot, or offers a price without weighing or testing, read <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a> first. Gold you brought home from a trip abroad can be sold like any other: under 19 CFR 148.38, a piece brought in under the returning resident exemption for personal use does not become dutiable because you later sell it, but gold bought abroad in order to sell was never covered by the exemption. The rules at the border are in <a href="/guides/bringing-gold-to-the-usa/">bringing gold into the USA</a>. <a href="/my-gold/">My Gold Vault</a> keeps a list of your pieces with weights and karats.</p>''',
      faqs=[("Where is the best place to sell gold in the USA?", "There is no single best buyer. Coin and bullion dealers price coins and bars against spot; jewellers, pawnshops and refiners usually pay a price per gram by karat for jewellery and scrap. Get several written quotes and compare each as a share of the gold value worked out from weight, karat and today's price."),
            ("Do I need ID to sell gold in the US?", "In many states, yes. Florida dealers record a government photo ID and a thumbprint, California dealers record a thumbprint and description, and Texas dealers record your driver's license or ID number."),
            ("How long do gold buyers have to hold items?", "It depends on the state. Florida sets 30 days for precious metals and jewellery, California 7 days from the report, and Texas until the 11th day after the report, extendable by police up to 60 days."),
            ("Does the US Mint buy back gold coins?", "The US Mint sells American Eagle bullion coins only through authorized purchasers, not directly to the public, and points owners to local and national dealers to sell."),
            ("How much is 14K gold worth per gram?", "14K gold is 58.5% pure, so its gold value per gram is 0.585 times the price of a gram of pure gold. Buyers usually pay less than this value.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/usd/", "Gold price in US dollars"), ("/gold-price/14k/", "14K gold price")],
      keyfigs=[("14K purity", "58.5%"), ("Florida hold", "30 days"), ("Texas hold", "Until day 11")],
      howto=_uss_steps, date="2026-12-11", updated="2026-12-14", cat="howto",
      sources=[("Florida Statutes: Chapter 538, secondhand dealers", "https://www.flsenate.gov/Laws/Statutes/2025/Chapter538/All"),
               ("California Business and Professions Code section 21636.1", "https://california.public.law/codes/business_and_professions_code_section_21636.1"),
               ("California Department of Justice: Secondhand dealer and pawnbroker FAQs", "https://www.oag.ca.gov/sites/all/files/agweb/pdfs/secondhand/faqs-shdpb.pdf"),
               ("Texas Occupations Code section 1956.062, reports of purchases", "https://texas.public.law/statutes/tex._occ._code_section_1956.062"),
               ("Texas Occupations Code section 1956.064, holding period", "https://texas.public.law/statutes/tex._occ._code_section_1956.064"),
               ("Texas Office of Consumer Credit Commissioner: crafted precious metal dealers", "https://occc.texas.gov/?p=96"),
               ("15 U.S.C. 295, National Gold and Silver Stamping Act tolerances", "https://www.law.cornell.edu/uscode/text/15/295"),
               ("Federal Trade Commission: Buying platinum, gold and silver jewelry", "https://consumer.ftc.gov/node/298625"),
               ("Federal Trade Commission: press release on the meaning of gold in jewelry marketing (2008)", "https://ftc.gov/node/42431"),
               ("Federal Trade Commission: Investing in gold? What's the rush? (2011)", "https://www.govinfo.gov/content/pkg/GOVPUB-FT-PURL-gpo17827/pdf/GOVPUB-FT-PURL-gpo17827.pdf"),
               ("U.S. Mint: Bullion coins", "https://www.usmint.gov/coin-programs/bullion-coins/")])
