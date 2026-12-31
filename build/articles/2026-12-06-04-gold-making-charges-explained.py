_mw = 20
_mgv = _mw * g(22)
_q = [
    ("12% of gold value", _mgv * 0.12),
    ("$9 per gram", _mw * 9.0),
    ("Flat $200 per piece", 200.0),
    ("8% wastage + $4 per gram", _mgv * 0.08 + _mw * 4.0),
]
_mrows = [[n, money(v), f"{v / _mgv * 100:.1f}%", money(v / _mw)] for n, v in _q]


def _mc_dated():
    """Dated making charge example (A41, queue row 37) from the reference spot price; plain fallback without it."""
    from registry import ref_has, ref_karat_g, money_ref, REF
    if not ref_has("INR"):
        return ('For today\'s gold value, see the live <a href="/gold-price/22k/">22K gold price</a> per gram in your currency.')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    v = 10 * ref_karat_g(22)
    return (f'At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), the gold in 10 g of 22K is worth about '
            f'{money_ref(v, "INR", 0)} ({money_ref(v)}) before any shop margin, so a 12% making charge on it adds {money_ref(v * 0.12, "INR", 0)} '
            f'({money_ref(v * 0.12)}) before tax. Shop rates differ from this melt value; see the live <a href="/gold-price/22k/">22K gold price</a> '
            'and the <a href="/gold-price/inr/">gold rate in India today</a>.')


def _mc_faq_10g():
    from registry import ref_has, ref_karat_g, money_ref, REF
    base = ("Multiply the gold value of the 10 g by the making percentage, or multiply 10 by the charge per gram, then add tax. ")
    if not ref_has("INR"):
        return base + "At 12% making, the charge is 12% of what the 10 g of gold costs at the shop's rate that day."
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    v = 10 * ref_karat_g(22)
    return base + (f"Using the spot price of {when}, 10 g of 22K holds about {money_ref(v, 'INR', 0)} of gold, so 12% making is about "
                   f"{money_ref(v * 0.12, 'INR', 0)}, and India's 3% GST then applies to the whole bill. The shop's own 22K rate sets the real figure.")

_mp = 0.12
_mf = [
    ["Percentage of gold value", "Weight × rate × making %", f"20 g × {money(g(22))} × 12% = {money(_mgv * _mp)}"],
    ["Amount per gram", "Weight × charge per gram", f"20 g × {money(9.0)} = {money(_mw * 9.0)}"],
    ["Flat amount per piece", "The quoted amount", f"{money(200.0)}"],
    ["Wastage plus labour", "(Weight × wastage % × rate) + labour", f"(20 g × 8% × {money(g(22))}) + (20 g × {money(4.0)}) = {money(_mgv * 0.08 + _mw * 4.0)}"],
]

guide("gold-making-charges-explained", "How to Calculate Gold Making Charges: Formula, GST, Wastage", "Making charges",
      "How to calculate making charges on gold: the formula for percentage, per gram, flat and wastage quotes, a dated 22K example, and how GST or VAT is added.",
      "bill", 8, EX + f'''
<p><strong>The making charge is what a jeweller charges for turning gold into a piece of jewellery.</strong> It covers design, labour, finishing and the jeweller's margin, and it is added on top of the value of the gold. To calculate it, multiply the gold value (weight × the day's rate for the karat) by the making percentage, or multiply the weight by the charge per gram. To compare shops, convert every quote into one figure: a percentage of the gold value, or an amount per gram.</p>
<p>{_mc_dated()}</p>
<p><strong>Price of a piece = (weight × gold rate) + making charge + stones + tax.</strong></p>

<h2>What you pay for in a piece of jewellery</h2>
<p>A jewellery bill has up to four parts:</p>
<ol>
<li><strong>Gold value:</strong> weight in grams multiplied by the day's rate for the karat.</li>
<li><strong>Making charge:</strong> the cost of making the piece.</li>
<li><strong>Stones:</strong> priced separately, if the piece has any.</li>
<li><strong>Tax:</strong> VAT or GST, depending on the country.</li>
</ol>
<p>The gold value is close to the same in every shop on a given day. The making charge is where prices differ most. Our guide on <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> walks through a full bill.</p>

<h2>How do jewellers quote making charges?</h2>
<ul>
<li><strong>Percentage of gold value.</strong> Common in India and Bangladesh. The charge rises and falls with the gold price. In Nepal the making charge is called jyala and no one fixes it: in December 2024 a government director general said some jewellers were charging up to 15%, as our <a href="/guides/gold-rate-in-kathmandu-today/">gold rate in Kathmandu</a> page reports with an example bill. The bill then adds a 0.5% skill promotion fee, as our guide on <a href="/guides/how-to-buy-gold-in-nepal/">how to buy gold in Nepal</a> shows. In India the range is wide even within one city: Policybazaar puts making charges in Coimbatore, a major jewellery making district, at 5% to 35% depending on the design, and our <a href="/guides/gold-rate-in-coimbatore-today/">gold rate in Coimbatore</a> page works through a 22K bill at the local association rate.</li>
<li><strong>Amount per gram.</strong> Common in the Gulf for plain gold. Easy to compare across weights. Since December 2026 Qatar's Ministry of Commerce and Industry requires the making charge to be shown on each item's tag, as our guide on <a href="/guides/how-to-buy-gold-in-qatar/">how to buy gold in Qatar</a> explains. In Kuwait, where market estimates run from 650 fils a gram for a simple ring to KD 16.5 or more for brand pieces, inspectors cited 17 shops in December 2026 for hiding the charge; see <a href="/guides/how-to-buy-gold-in-kuwait/">how to buy gold in Kuwait</a>. In Saudi Arabia the gap between a souq and a mall can be wide: one rate site puts basic making charges in Jeddah at SAR 5 to 10 a gram with souq dealers and SAR 15 to 30 in modern showrooms, and our <a href="/guides/gold-rate-in-jeddah-today/">gold rate in Jeddah</a> page works through a 10 g 21K bill both ways.</li>
<li><strong>Flat amount per piece.</strong> Used for designer, branded or gem set pieces.</li>
<li><strong>Wastage plus labour.</strong> Some South Asian jewellers add a "wastage" percentage, said to cover gold lost while making the piece, plus a labour charge. Wastage is charged at the gold rate, so it works like extra gold weight on the bill.</li>
</ul>

<h2>How to calculate making charges on gold</h2>
<p>Each way of quoting has its own formula. The examples use a 20 g 22K piece at the example 22K rate of {money(g(22))} per gram.</p>
{tbl(["Quoted as", "Formula", "Example"], _mf, "Making charge formulas with a 20 g 22K example")}
<p>Wastage is charged at the gold rate, so 8% wastage on 20 g is the same as paying for 1.6 g of extra gold. Read it as extra weight, then add the labour charge on top.</p>

<h2>How to compare two making charge quotes</h2>
<p>Take a 20 g 22K necklace. At the example price its gold value is {money(_mgv)}. Here is how four common quotes compare once converted:</p>
{tbl(["Quote", "Making charge", "As % of gold value", "Per gram"], _mrows, "Comparing making charge quotes on a 20 g 22K piece")}
<p>The quote that sounds smallest is not always the cheapest. Converting each one takes a minute, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> does it for you: enter the weight, karat and the making charge in any of these forms.</p>

<h2>What makes the charge higher or lower</h2>
<ul>
<li><strong>Design:</strong> machine made chains cost less to make than handmade, filigree or detailed pieces. Bridal sets are often the most detailed work a family buys; <a href="/guides/how-to-buy-gold-for-a-wedding/">how to buy gold for a wedding</a> shows how to price a full set.</li>
<li><strong>Weight:</strong> per gram charges often fall for heavier plain pieces such as bangles and coins.</li>
<li><strong>Brand:</strong> branded and designer pieces usually carry higher charges than local shops.</li>
<li><strong>Karat:</strong> 18K and 14K pieces are often more detailed and may carry a higher charge per gram of gold.</li>
<li><strong>Coins and bars:</strong> these carry a small premium rather than a making charge, which is why they cost much less over the gold value than jewellery. In many countries they are also taxed less than jewellery (see the tax tables below).</li>
</ul>

<h2>Is tax charged on making charges?</h2>
<p>In most countries, yes: the tax is worked out on the whole price of the piece, making charge included. The rules differ by country and change with budgets, so check the invoice and confirm the current rate locally.</p>
{tbl(["Country", "Tax on gold jewellery", "Does it cover the making charge?"], [
    ["India", "GST 3% on a retail sale of jewellery", "Yes. GST is 3% of the total transaction value, whether the making charge is shown separately or not (CBIC FAQ). A registered job worker who only makes a piece from gold you supply charges 5% GST on the job charges."],
    ["United Arab Emirates", "VAT 5% on jewellery (UAE VAT sectors guide)", "Yes. VAT is charged on the price of the piece, making charge included. Visitors can claim a refund of part of it when they leave; see the Dubai buying guide below."],
    ["Bangladesh", "Fixed VAT of Tk 2,500 per bhori (vori) on gold, from June 2026", "No separate VAT line on gold: since 18 June 2026 BAJUS prices include VAT and jewellers may not collect it separately. Making charges vary by design and are added to the price."]],
    "How tax is applied to gold jewellery and making charges")}
<p>India's GST Council kept the 3% rate for gold and jewellery at its September 2025 meeting, Business Standard reported. Bangladesh's flat VAT replaced the earlier 5% VAT on gold, diamonds and silver in the revised Finance Bill of June 2026, The Daily Star reported. For the UAE rules and the tourist refund, see <a href="/guides/how-to-buy-gold-in-dubai/">how to buy gold in Dubai</a>; for Bangladesh, <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a>. Many other countries apply their standard VAT or sales tax to jewellery, while investment gold bars and coins are often taxed differently or exempt. In Sri Lanka, a VAT registered jeweller charges 18% on the gold value and the making charge together, but only jewellers with more than Rs 60 million of sales in 12 months must register, so two shops with the same gold rate can give very different totals; <a href="/guides/how-to-buy-gold-in-sri-lanka/">how to buy gold in Sri Lanka</a> shows how to check the VAT on a bill. Pettah jewellers in Colombo told the Daily Mirror (6 June 2026) that taxes made up about Rs 82,000 of the price of an 8 g sovereign and asked for VAT on the labour charge only; the <a href="/guides/gold-rate-in-colombo-today/">gold rate in Colombo today</a> sets that against the daily Sea Street board rate.</p>

<h2>Why jewellery is taxed more than coins and bars</h2>
<p>Tax rules usually treat high purity bars and coins as investment gold, which is exempt from VAT or taxed at zero, and treat jewellery as an ordinary product taxed at the standard rate. A piece of jewellery does not meet the investment gold tests, so the tax falls on the whole price, making charge included. Two examples:</p>
{tbl(["Country", "Investment gold", "Test for investment gold", "Jewellery"], [
    ["United Arab Emirates", "0% VAT (zero rated)", "Investment grade precious metals of 99% purity that trade in global markets (UAE Ministry of Finance; the federal VAT sectors guide says over 99%)", "5% VAT"],
    ["United Kingdom", "Exempt from VAT", "Bars or wafers of at least 995 fine in a weight the bullion markets accept; coins of at least 900 fine, minted after 1800, that are or have been legal tender in their country of origin and are normally sold for no more than 180% of their gold value (HMRC VAT Notice 701/21)", "Not investment gold, so not exempt"]],
    "VAT on investment gold compared with jewellery")}
<p>So a 22K chain bought in Dubai carries 5% VAT on its gold value and its making charge, while a 24K bar of 99.99% purity carries none. Rules change, so confirm the current treatment with the tax authority before a large purchase. Our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page lists the standard purities.</p>

<h2>Do you get making charges back when you sell gold?</h2>
<p>When you sell or exchange jewellery, you are paid for the gold, not for the making charge. A buyer values the piece on its gold content and deducts a margin. This is why jewellery with a high making charge loses more value at resale than coins or bars, and why it is worth keeping the making charge low on pieces you think of as savings. <a href="/guides/how-to-buy-gold-jewellery-as-an-investment/">Is gold jewellery a good investment?</a> works through what a piece returns after these costs. Read <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a> before you sell.</p>

<h2>Questions to ask before you buy</h2>
<ul>
<li>What is today's rate per gram for this karat, and is it the rate on the bill?</li>
<li>Is the making charge a percentage, per gram or a flat amount? Can you show it on the invoice?</li>
<li>Is there a wastage charge, and how is it calculated?</li>
<li>Does the weight include stones or beads?</li>
<li>What will you deduct if I exchange or sell this piece back to you?</li>
</ul>''',
      faqs=[("How do I calculate making charges on gold?", "For a percentage quote, multiply the gold value (weight × the day's rate for the karat) by the percentage. For a per gram quote, multiply the weight by the charge per gram. Add wastage, if any, as extra weight at the gold rate, then add tax."),
            ("How much is the making charge on 10 grams of 22K gold?", _mc_faq_10g()),
            ("What is a normal making charge for gold jewellery?", "It depends on the design, weight and shop. Plain machine made pieces carry low charges and handmade or branded pieces carry higher ones. Compare quotes as a percentage of the gold value."),
            ("Is the making charge refunded when I sell gold?", "No. Buyers pay for the gold content only, so the making charge is not recovered when you sell."),
            ("Is GST on making charges 5% in India?", "For a retail sale of jewellery, GST is 3% of the whole transaction value, including the making charge. The 5% rate applies to job work, where a registered job worker makes a piece from gold you supply and charges GST on the job charges only.")],
      tools=[("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/22k/", "22K gold price today")],
      keyfigs=[("UAE VAT", "5% of full price"), ("India GST", "3% of full price"), ("Making charge", "Not paid back on sale")],
      date="2026-12-06", updated="2026-12-25",
      sources=[("Daily Mirror (Sri Lanka): Pettah jewellers urge VAT overhaul (6 June 2026)", "https://www.dailymirror.lk/opinion/Pettah-jewellers-urge-VAT-overhaul-warn-industry-is-on-the-brink-of-collapse/172-342143"),
               ("Monitoring Money: Jeddah gold rate today (read 23 December 2026; making charge ranges for souq dealers and showrooms)", "https://www.monitoring-money.com/gold-rate-today/saudi-arabia/jeddah"),
               ("Central Board of Excise and Customs: GST sectoral FAQ, Gems and Jewellery (Q7, 3% on total value; Q8, 5% on job charges)", "https://gstcouncil.gov.in/sites/default/files/2024-02/sectoral-fq-gems-jewellery.pdf"),
               ("Business Standard (PTI), 4 September 2025: GST rate for jewellery unchanged at 3%", "https://www.business-standard.com/industry/news/gst-rate-for-jewellery-unchanged-at-3-pc-but-industry-sees-indirect-gains-125090401225_1.html"),
               ("The Daily Star, 30 June 2026: Govt fixes flat VAT on gold, diamonds, silver", "https://www.thedailystar.net/business/news/govt-fixes-flat-vat-gold-diamonds-silver-4212521"),
               ("UNB, 18 June 2026: Gold ornament prices fall as BAJUS adopts new VAT-inclusive pricing system", "https://unb.com.bd/category/Business/gold-ornament-prices-fall-as-bajus-adopts-new-vat-inclusive-pricing-system/188524"),
               ("UAE Ministry of Finance: Value Added Tax (5% standard rate; zero rated investment precious metals of 99% purity)", "https://mof.gov.ae/vat"),
               ("UAE Government portal: VAT sectors guide (jewellery 5%, investment gold over 99% pure 0%)", "https://u.ae/-/media/Information-and-services/Finance-and-Investment/VAt-guidelines/VAT-sectors-En.pdf"),
               ("HMRC: Gold, acquisitions, imports, investments and VAT (VAT Notice 701/21), section 2", "https://www.gov.uk/guidance/gold-acquisitions-imports-investments-and-vat-notice-70121")])
