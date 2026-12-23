_in_steps = [
    ("Read the full scheme terms", "Ask for the written terms before you pay anything. Check the number of instalments, the minimum amount, the benefit at the end and what happens if you miss a payment or stop."),
    ("Find out which structure it is", "Ask whether your money stays as a rupee balance used at the end, or is converted into grams of gold at each day's rate when you pay."),
    ("Check the length of the plan", "Trade federation guidance in India advises jewellers to keep plans to a maximum of 365 days. Ask how the scheme is closed and when you must choose your jewellery."),
    ("Ask what happens if you stop paying", "Terms differ. The trade federation's guidance says no cash should be returned in any event, so ask whether you can still buy jewellery with what you have paid."),
    ("Work out the real benefit", "Compare the discount or bonus with the making charge and the gold rate you will be charged at the end, using a full bill, not the headline offer."),
    ("Keep every receipt", "Keep the enrolment form, the passbook or card, and a receipt for every instalment until the jewellery is billed and delivered."),
]

_mon = 10000
_n = 11
_paid = _mon * _n
_disc = _mon
_rate = g(22, "INR")
_grams = _paid / _rate

guide("how-to-buy-gold-in-instalments", "Buy gold in instalments: jewellery gold schemes explained", "Jewellery gold schemes",
      "Buying gold in instalments through a jewellery scheme: the two monthly plan structures, the 365 day rule in India, the deposit law and stopping early.",
      "bill", 8, EX + f'''
<p><strong>A jewellery gold scheme lets you pay a jeweller a fixed amount each month, for a set number of months within a year, and then use the total to buy jewellery, often with a benefit such as a discount on making charges.</strong> In India, trade federation guidance advises jewellers to keep these plans to a maximum of 365 days, and the Banning of Unregulated Deposit Schemes Act, 2019 bans schemes that take deposits without a regulator. The terms of each scheme decide what you get and what happens if you stop paying, so read them before you join.</p>
<p>Borrowing to buy gold is a different matter. In India, the Reserve Bank of India's 2025 directions on lending against gold bar banks, co-operative banks and NBFCs from lending for the purchase of gold in any form, so the jeweller's own scheme, where you pay before you collect the jewellery, is the usual way to spread the cost. In the United States, a dealer that finances part of a metal purchase must deliver the whole quantity to the buyer within 28 days, or the deal is treated like a futures contract.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _in_steps)}</ol>

<h2>How the two common structures work</h2>
<p>Most jeweller schemes follow one of two general patterns. Details such as the number of months, the minimum instalment and the size of the benefit differ from jeweller to jeweller.</p>
<ul>
<li><strong>Fixed amount with a benefit at the end.</strong> You pay the same amount in rupees every month. At the end, the total is used to buy jewellery at the gold rate on the day you buy, and the jeweller adds a benefit, commonly a discount on making charges or a sum equal to part of an instalment.</li>
<li><strong>Grams accumulated at each day's rate.</strong> Each payment is converted into grams of gold at the rate on the day you pay. At the end, you buy jewellery against the grams you have built up, so later price changes do not change the weight you hold. Making charges and tax are usually added when you buy.</li>
</ul>
<p>The first structure fixes the rupees you put in. The second fixes the grams each payment buys. Neither guarantees a lower final price, because the result depends on the gold rate, the making charge and the scheme's own terms.</p>

<h2>A worked example</h2>
<p>The table compares the two structures for someone paying {money(_mon, "INR", 0)} a month for {_n} months. It uses our <strong>example</strong> 22K rate of {money(_rate, "INR")} per gram, held constant so the method is easy to follow. In a real scheme the rate changes every day. The benefit of one instalment in the first structure is an <strong>example</strong> only; ask the jeweller what its scheme offers.</p>
{tbl(["Item", "Fixed amount with benefit", "Grams at each day's rate"], [
    ["Monthly payment", money(_mon, "INR", 0), money(_mon, "INR", 0)],
    ["Months", str(_n), str(_n)],
    ["Total you pay", money(_paid, "INR", 0), money(_paid, "INR", 0)],
    ["Example benefit", f"{money(_disc, 'INR', 0)} off making charges", "None in this example"],
    ["What you hold at the end", f"{money(_paid, 'INR', 0)} to spend at the rate on the day", f"{_grams:.2f} g of 22K gold"],
    ["Gold value at the example rate", money(_paid, "INR", 0), money(_grams * _rate, "INR", 0)],
    ["Added when you buy", "Making charge less the benefit, plus tax", "Making charge, plus tax"],
], "Example: two jewellery scheme structures compared at an example 22K rate")}
<p>In this example the benefit equals about {_disc / _paid * 100:.1f}% of what you paid. The trade federation's guidance says the discount should not exceed 12% a year for plans within 11 months or 365 days. To see the full bill, enter the weight, karat and making charge in the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>. Our guide to <a href="/guides/gold-making-charges-explained/">gold making charges</a> explains how charges are quoted, and the <a href="/gold-price/inr/">gold price in India</a> page shows today's rate per gram.</p>

<h2>Key rules in India</h2>
{tbl(["Rule", "Source", "What it says"], [
    ["Deposits under unregulated schemes banned", "Banning of Unregulated Deposit Schemes Act, 2019, section 3", "No one may promote, advertise or accept deposits under an unregulated deposit scheme"],
    ["Advances for goods are not deposits", "Same Act, section 2(4)", "An advance or part payment for the supply of goods, refundable if the goods are not supplied, is excluded, but becomes a deposit 15 days after it falls due for refund"],
    ["Penalty for soliciting deposits", "Same Act, section 21(1)", "1 to 5 years in prison and a fine of Rs 2 lakh to Rs 10 lakh"],
    ["Penalty for accepting deposits", "Same Act, section 21(2)", "2 to 7 years in prison and a fine of Rs 3 lakh to Rs 10 lakh"],
    ["Penalty for fraudulent default", "Same Act, section 21(3)", "3 to 10 years in prison and a fine of at least Rs 5 lakh, up to twice the money collected"],
    ["Plan length", "All India Gems and Jewellery Trade Federation guidance, 2014", "A maximum of 365 days, with the sale recorded within 364 days of the start"],
    ["Discount cap", "Same guidance", "Not more than 12% a year for plans within 11 months or 365 days"],
    ["Total collections", "Same guidance", "At or below 25% of the jeweller's net worth"],
], "Rules and guidance that apply to jewellery gold schemes in India")}
<p>The Act is dated 31 July 2019 and treated as in force from 21 February 2019. The federation's guidance was published in October 2014 and is not binding legal advice. It reflects the federation's view that money in a properly run scheme is not a deposit under the Companies (Acceptance of Deposits) Rules 2014, and it notes that those rules apply to private and public limited companies, not to partnerships or sole proprietors. Laws can change, so confirm the current position before you rely on it.</p>

<h2>Can I take a loan or pay by instalments to the seller instead?</h2>
<p>Paying for gold over time can mean three different things: paying the jeweller first and collecting later (a scheme), borrowing from a lender to pay the full price now, or a seller financing part of the price. The rules differ for each, and the table sets out what the regulators named in it say.</p>
{tbl(["Way of paying over time", "Where", "What the rule says", "Source"], [
    ["Jeweller scheme: monthly payments first, jewellery at the end", "India", "Run as advance payment for jewellery within 365 days; deposit schemes without a regulator are banned", "AIGJTF guidance 2014; BUDS Act 2019"],
    ["Loan from a lender to buy gold", "India", "No advance or loan for the purchase of gold in any form, including primary gold, ornaments, jewellery, coins, gold ETF units and gold mutual fund units", "RBI Lending Against Gold and Silver Collateral Directions, 2025, paragraph 12"],
    ["Working capital for jewellers and manufacturers", "India", "Scheduled commercial banks and larger urban co-operative banks may give need-based working capital to businesses that use gold as a raw material, but not for gold held for investment or speculation", "Same directions, proviso to paragraph 12"],
    ["Dealer finances part of a metal purchase", "United States", "The entire quantity bought, including the financed part, must be actually delivered and title transferred within 28 days of the trade", "CFTC interpretation, 78 FR 52426, 23 August 2013"],
    ["Financed metal kept by the seller as a book entry", "United States", "A book entry by the seller is not actual delivery, so the deal is treated as if it were a futures contract", "Same interpretation"],
    ["Instalments for gold under Islamic rules", "Worldwide", "Scholars differ on instalment purchases of gold jewellery", "See our halal guide"],
], "Rules on paying for gold over time, by country")}
<p>The Reserve Bank of India's directions are dated 6 June 2025 (RBI/2025-26/47) and apply to commercial banks, small finance banks, regional rural banks, urban and rural co-operative banks and non-banking financial companies. The same rule appeared in the Reserve Bank's 2013 circulars to co-operative banks on bank finance for the purchase of gold. A loan against gold you already own, a gold loan, is a separate product covered by the same directions.</p>
<p>The US rule comes from the Commodity Exchange Act as read by the Commodity Futures Trading Commission. Its 2013 interpretation says the 28 days run from the date the deal is entered into, and that a purchase rolled over, offset against another trade or settled in cash is not actual delivery. If a dealer offers to finance a purchase and keep the metal for you, ask where it is stored, whether specific bars are held in your name, and when title passes to you. Our guide on <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a> lists other warning signs.</p>
<p>For what Islamic fatwa bodies say about instalment purchases, including the opposing rulings from Egypt and Malaysia, see <a href="/guides/is-gold-investment-halal/">is gold investment halal</a>.</p>

<h2>How a scheme should be documented</h2>
<p>The federation advises that scheme papers describe the plan as a method of sale, not an investment, and do not use the word interest. It also says money should not be returned to customers in cash in any event, and that after 364 days any balance should be billed as gold or silver and held for safekeeping. A scheme that promises interest or a cash return is structured differently from this guidance, and you should ask the jeweller to explain under which rules it operates.</p>
<p>The Reserve Bank of India's training material on the 2019 Act lists the regulators of deposit schemes, including SEBI, the RBI, IRDAI, state governments for chit funds and co-operatives, and the Ministry of Corporate Affairs for company deposits. If a scheme says it is regulated, ask which of these bodies covers it.</p>

<h2>What happens if you stop paying?</h2>
<p>It depends entirely on the scheme's terms. Terms on missed payments, the end benefit and closing the plan early differ between schemes. Because the federation's guidance says no cash should be returned, you may not be able to get your money back in rupees. Ask this question in writing before you join, and keep the answer with your receipts.</p>

<h2>Risks to weigh</h2>
<ul>
<li><strong>The jeweller's finances.</strong> Your money sits with one business for up to a year. If that business fails, you may have only a claim against it.</li>
<li><strong>The final bill.</strong> A discount on making charges can be smaller than it looks if the making charge or gold rate at the end is higher than elsewhere. Compare a full quote.</li>
<li><strong>Limited choice.</strong> You usually have to buy from the same jeweller, from its range, by a set date.</li>
<li><strong>Purity.</strong> Check the hallmark and HUID on every piece you collect. See <a href="/guides/check-bis-hallmark-huid/">how to check a BIS hallmark and HUID</a>.</li>
</ul>

<h2>Other ways to put money into gold monthly</h2>
<p>A jeweller scheme suits someone who already plans to buy jewellery from that shop. Other routes, such as regular purchases of coins, gold funds or regulated savings plans, work differently and carry their own costs. Our guide on <a href="/guides/how-to-start-a-gold-savings-plan/">how to start a gold savings plan</a> compares them, and the <a href="/tools/gold-savings-planner/">gold savings planner</a> works out the monthly amount needed to reach a target weight. If you are saving for a family event, see <a href="/guides/how-to-buy-gold-for-a-wedding/">how to buy gold for a wedding</a>.</p>

<h2>Outside India</h2>
<p>If a jeweller outside India offers a monthly plan, the rules that apply depend on your country. Before you join one, check which authority supervises deposits or consumer credit where you live, and read the terms on refunds and missed payments. When you sell jewellery later, the price is based on its gold content, which you can estimate with the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>''',
      faqs=[("Is a jewellery gold scheme legal in India?", "Trade federation guidance sets out how jewellers can run schemes as advance payment for jewellery. The Banning of Unregulated Deposit Schemes Act, 2019 bans schemes that accept deposits without a regulator, and it excludes advances for the supply of goods that are refundable if the goods are not supplied."),
            ("How long can a jewellery gold scheme run?", "The All India Gems and Jewellery Trade Federation advises a maximum of 365 days, with the sale recorded within 364 days of the start."),
            ("Can I get my money back in cash from a gold scheme?", "Usually not. The federation's guidance says no cash should be returned in any event. Read the scheme terms and ask before joining."),
            ("Can I take a bank loan to buy gold in India?", "No. The Reserve Bank of India's Lending Against Gold and Silver Collateral Directions, 2025 bar banks, co-operative banks and NBFCs from giving any loan for the purchase of gold in any form, including jewellery, coins, gold ETF units and gold mutual fund units. Working capital for jewellers and manufacturers is the exception."),
            ("Is the gold rate fixed when I pay each instalment?", "Only in schemes that convert each payment into grams at that day's rate. In fixed amount schemes, the gold rate on the day you buy the jewellery applies.")],
      tools=[("/tools/gold-savings-planner/", "Gold Savings Planner"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/gold-price/inr/", "Gold price in India")],
      keyfigs=[("Sale recorded within", "364 days"), ("Plan length (trade guidance)", "365 days"), ("Discount cap (trade guidance)", "12% a year")],
      howto=_in_steps, date="2026-12-10", updated="2026-12-24", cat="howto",
      sources=[("Legislative Department: The Banning of Unregulated Deposit Schemes Act, 2019 (Act 21 of 2019)", "https://lddashboard.legislative.gov.in/sites/default/files/A2019-21.pdf"),
               ("All India Gems and Jewellery Trade Federation: Guidelines on gold savings scheme (Gems and Jewellery Times, October 2014)", "https://www.gjc.org.in/pdf/guidelines_on_golod_savings_scheme.pdf"),
               ("Reserve Bank of India: training material on the Banning of Unregulated Deposit Schemes Act, 2019 (Puducherry Police)", "https://police.py.gov.in/BUDS%20Act%202019%20-%20RBI%20Training%20Material%20-%2022.07.22/Data/RBI%20Training%20-%20The%20Banning%20of%20Unregulated%20Deposit%20Schemes%20Act%202019%20-%20Puducherry%20Police.pdf"),
               ("Reserve Bank of India: Lending Against Gold and Silver Collateral Directions, 2025 (RBI/2025-26/47, 6 June 2025)", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12859"),
               ("Reserve Bank of India: Bank finance for purchase of gold, circular to state and central co-operative banks (7 February 2013)", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=7853"),
               ("Commodity Futures Trading Commission: Retail commodity transactions under the Commodity Exchange Act, interpretation (78 FR 52426, 23 August 2013)", "https://www.cftc.gov/LawRegulation/FederalRegister/FinalRules/2013-20617.html")])
