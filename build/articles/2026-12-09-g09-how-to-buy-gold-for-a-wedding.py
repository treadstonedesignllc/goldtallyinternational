_wd_steps = [
    ("List the pieces you need", "Write down each item: necklace, earrings, bangles, rings, chain, coins for gifts. Note any family pieces that will be reused or remade."),
    ("Set a budget by weight", "Give each item a target weight in grams, tola or bhori, then add them up. Weight is what drives the price."),
    ("Choose the karat", "Decide between 22K, 21K, 18K and lower karats for each piece. Higher karat means more gold per gram and a softer metal."),
    ("Price it at today's rate plus charges", "Multiply the weight by today's rate for that karat, add the making charge and the tax that applies where you buy."),
    ("Plan the timing of payments", "If the wedding is months away, a savings plan shows what a monthly sum buys. Buying in stages means pieces are bought at different prices."),
    ("Check marks and bills at the counter", "Check the hallmark, weigh each piece, and get an itemised bill showing weight, karat, rate, making charge and tax."),
]

_r22 = g(22, "INR")
_r18 = g(18, "INR")
_mk = 0.12
def _bill(w, r):
    v = w * r
    m = v * _mk
    return v, m, (v + m) * 0.03, (v + m) * 1.03

_sets = [("Light set (30 g, 22K)", 30, _r22), ("Medium set (60 g, 22K)", 60, _r22), ("Large set (100 g, 22K)", 100, _r22), ("Medium set (60 g, 18K)", 60, _r18)]
_rows = [[_n] + [money(x, "INR", 0) for x in _bill(_w, _r)] for _n, _w, _r in _sets]

guide("how-to-buy-gold-for-a-wedding", "How to buy gold for a wedding: budget, karat and bills", "Buying wedding gold",
      "How to buy wedding gold: plan by weight, choose the karat, price each piece with making charges and tax, and check hallmarks, bills and payment rules.",
      "bill", 9, EX + f'''
<p><strong>To buy gold for a wedding, list the pieces you need, set a target weight for each, choose the karat, and price the total at today's rate plus making charges and tax.</strong> Weight is the main driver of cost, so a budget set in grams, tola or bhori is easier to control than one set in money. At the counter, check the hallmark, weigh each piece and get an itemised bill.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _wd_steps)}</ol>

<h2>How much gold goes into bridal jewellery?</h2>
<p>Weights vary widely by family, region and budget. In its study of the Indian market, the World Gold Council reports that bridal jewellery makes up at least half of India's gold jewellery demand by weight, about 50% to 55%. It describes bridal pieces as weighing between 30 g and 250 g, with small sets of 30 g to 60 g, large sets of more than 60 g, and bangles of 25 g or more counted as bridal. Source: <a href="https://www.gold.org/goldhub/research/jewellery-demand-and-trade-india-gold-market-series" rel="noopener" target="_blank">World Gold Council, January 2023</a>. These figures describe the market, not an amount anyone should buy.</p>

<h2>Pricing a wedding set: worked examples</h2>
<p>The table prices sets in Indian rupees at our example rate of {money(_r22, "INR")} per gram for 22K and {money(_r18, "INR")} for 18K, with an <strong>example making charge of 12%</strong> and GST at 3%. Making charges in real shops vary by design and jeweller.</p>
{tbl(["Set", "Gold value", "Making charge (12%)", "GST (3%)", "Total"], _rows, "Example wedding jewellery bills in Indian rupees")}
<p>India's GST Council says GST on jewellery is 3% of the total value, whether or not the making charge is shown separately. The same method works in any country: gold value plus making charge plus the local tax. The <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> does it for your currency and charges, and <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> explains each part of the bill.</p>

<h2>Choosing the karat</h2>
{tbl(["Karat", "Gold content", "Typical use in wedding jewellery"], [
    ["22K", "91.67%", "Traditional sets in South Asia and the Gulf"],
    ["21K", "87.5%", "Common in the Gulf, Egypt and Bangladesh"],
    ["18K", "75%", "Stone set and lighter modern designs"],
    ["14K", "58.5%", "Everyday pieces and rings"],
], "Gold content by karat")}
<p>A higher karat holds more gold per gram, so it costs more and usually keeps more of its value when exchanged. A lower karat is harder and holds stones more securely. Our guide to <a href="/guides/22k-vs-24k-gold/">22K vs 24K gold</a> compares the two most common choices, and <a href="/guides/how-to-buy-gold-jewellery-as-an-investment/">gold jewellery as an investment</a> explains why making charges are rarely recovered on resale.</p>

<h2>Rules to check where you buy</h2>
<ul>
<li><strong>India.</strong> Since 1 July 2021 a BIS hallmark has three marks: the BIS logo, the purity grade and a six digit HUID. Since 1 April 2023, hallmarked gold jewellery may not be sold without a HUID in districts covered by mandatory hallmarking (<a href="https://pib.gov.in/PressReleasePage.aspx?PRID=1904262" rel="noopener" target="_blank">Ministry of Consumer Affairs, March 2023</a>). You can check a HUID with Verify HUID in the BIS CARE app. Under Rule 114B, buyers must give their PAN for a purchase above Rs 2,00,000, in any payment mode, and Section 269ST bars a seller from receiving Rs 2,00,000 or more in cash from one person in a day or for one event. See <a href="/guides/check-bis-hallmark-huid/">how to check a BIS hallmark and HUID</a>.</li>
<li><strong>Bangladesh.</strong> Since June 2026, BAJUS prices include a fixed VAT of Tk 2,500 per bhori (11.664 g) of gold, and jewellers may not add VAT separately. Making charges vary by design. See <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a>.</li>
<li><strong>United Arab Emirates.</strong> According to the UAE government's VAT guide, jewellery carries 5% VAT, while investment gold of 99% purity or more is zero rated. See <a href="/guides/how-to-buy-gold-in-dubai/">how to buy gold in Dubai</a>.</li>
</ul>
<p>Tax rates and limits change, so confirm the current rule with the tax authority or the jeweller before you pay.</p>

<h2>Spreading the cost</h2>
<p>Some families buy over months or years before a wedding. The <a href="/tools/gold-savings-planner/">gold savings planner</a> shows the monthly sum needed to reach a target weight by a date at today's price. Jewellers in some countries run <a href="/guides/how-to-buy-gold-in-instalments/">monthly instalment schemes</a>; read the terms on making charges, the rate used at the end and what happens if you stop paying. Our guide to <a href="/guides/how-to-start-a-gold-savings-plan/">gold savings plans</a> lists the questions to ask. A <a href="/guides/how-to-set-a-gold-price-alert/">price alert</a> tells you when the rate reaches a level that fits your budget.</p>

<h2>At the counter</h2>
<ul>
<li>Ask for the day's rate for the karat you are buying and check it against the published local rate.</li>
<li>Watch each piece being weighed and note the weight on the bill.</li>
<li>Ask for the making charge as a percentage or per gram, and whether stones are weighed and charged separately.</li>
<li>Ask for the buyback and exchange terms in writing.</li>
<li>Keep the bill: you will need it for exchange, insurance and, in some countries, tax.</li>
</ul>
<p>Prices change daily and nothing here is advice on when to buy. Once the gold is home, <a href="/guides/how-to-insure-gold/">how to insure gold</a> explains cover for jewellery.</p>''',
      faqs=[("How much gold is in a bridal set?", "It varies widely. The World Gold Council describes Indian bridal pieces as weighing 30 g to 250 g, with small sets of 30 g to 60 g and large sets above 60 g."),
            ("Which karat is best for wedding jewellery?", "It depends on the design and budget. 22K holds more gold and is traditional in South Asia and the Gulf; 18K is harder and better for stone set pieces."),
            ("What is the GST on gold jewellery in India?", "According to the GST Council, 3% of the total value of the jewellery, including the making charge whether it is shown separately or not."),
            ("Do I need a PAN card to buy wedding gold in India?", "Yes for a purchase above Rs 2,00,000, in any payment mode, under Rule 114B of the Income Tax Rules."),
            ("How can I plan the cost of wedding gold in advance?", "Set a target weight for each piece, price it at today's rate plus making charges and tax, and use a savings planner to see the monthly amount needed.")],
      tools=[("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-savings-planner/", "Gold Savings Planner"), ("/gold-price/inr/", "Gold price in Indian rupees")],
      keyfigs=[("India GST on jewellery", "3%"), ("Bangladesh VAT", "Tk 2,500 per bhori"), ("UAE VAT on jewellery", "5%")],
      howto=_wd_steps, date="2026-12-09", updated="2026-12-15", cat="howto",
      sources=[('World Gold Council: jewellery demand and trade, India gold market series (January 2023)', 'https://www.gold.org/goldhub/research/jewellery-demand-and-trade-india-gold-market-series'),
               ('Press Information Bureau, Ministry of Consumer Affairs: hallmarking and HUID (March 2023)', 'https://pib.gov.in/PressReleasePage.aspx?PRID=1904262')])
