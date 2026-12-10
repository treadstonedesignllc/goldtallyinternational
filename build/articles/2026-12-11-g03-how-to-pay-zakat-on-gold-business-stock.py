_zb_steps = [
    ("Fix your zakat date", "Use the same date each lunar year, the anniversary of when your business wealth first reached the nisab."),
    ("Count the stock on that date", "A full stock take on the zakat date is the most precise method. Record the weight and karat of every piece held for sale."),
    ("Value the stock at its selling price", "AAOIFI values trade goods at their market selling price on the zakat date, not at cost. The National Zakat Foundation says jewellers value gold, silver and jewellery at retail price."),
    ("Add cash and money owed to you", "Add cash in the till and the bank, and receivables you expect to collect."),
    ("Leave out fixed assets", "Display cases, safes, tools, fittings and the shop itself are not zakatable."),
    ("Subtract debts due within the year", "Deduct liabilities payable in the coming twelve months, including the next twelve months of instalments on longer loans."),
    ("Check the nisab and pay 2.5%", "If the net figure is at least the value of 85 g of pure gold, pay 2.5% of it on a lunar year, or about 2.577% if you use a solar year."),
]

_g24 = g(24)
_g21 = g(21)
_stock21 = 1500 * _g21 * 1.15
_bars = 200 * _g24 * 1.02
_cash, _recv, _debt, _fixed = 20000.0, 8000.0, 30000.0, 25000.0
_net = _stock21 + _bars + _cash + _recv - _debt
_nisab = 85 * _g24

guide("how-to-pay-zakat-on-gold-business-stock", "Zakat on jewellery shop stock: how to work it out", "Zakat on business gold stock",
      "Zakat on jewellery shop stock: value gold stock at selling price, what to add and deduct, the 85 g nisab, the 2.5% rate and a worked example for a jeweller.",
      "zakat", 8, EX + f'''
<p><strong>Zakat on a jewellery shop's stock is 2.5% of the stock's value at selling price on your zakat date, plus cash and money owed to you, minus debts due within the year, once the total reaches the nisab of 85 g of pure gold and a lunar year has passed.</strong> AAOIFI's Shari'ah Standard No. 35 on zakah and the Zakat, Tax and Customs Authority of Saudi Arabia both value trade goods at current market price, not at cost. Fixed assets such as display cases and safes are not zakatable.</p>
<p>Gold that a jeweller holds for sale is trade goods ('urud al-tijarah), so it follows the rules for business stock rather than the rules for personal jewellery. This guide sets out the method published by AAOIFI, ZATCA and the UK's National Zakat Foundation. Schools and scholars differ on details, so confirm your figures with a scholar you trust.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _zb_steps)}</ol>

<h2>What counts and what does not</h2>
{tbl(["Item", "Zakatable?", "Basis"], [
    ["Jewellery, bars and coins held for sale", "Yes, at selling price on the zakat date", "AAOIFI Standard 35; ZATCA; NZF"],
    ["Old or slow moving stock", "Yes, at what it would sell for in its current state", "NZF business guide"],
    ["Cash in hand and in the bank", "Yes", "ZATCA; NZF"],
    ["Money customers owe you", "Yes, if you expect to receive it", "NZF; ZATCA (doubtful debts once received)"],
    ["Display cases, safes, tools, fittings, premises", "No, operational fixed assets", "AAOIFI Standard 35; NZF; Islamic Relief"],
    ["Debts payable within the year", "Deducted", "AAOIFI Standard 35; NZF"],
    ["Debts taken to buy fixed assets", "Not deducted", "AAOIFI Standard 35"],
], "What counts for zakat on a gold business")}

<h2>Selling price or cost?</h2>
<p>The main difference between business zakat and a balance sheet is the value used. AAOIFI's standard says trade goods are valued at the selling market price where they are held, and rejects the lower of cost or market. Cost is accepted only when other methods are extremely difficult. The standard adds that the price follows how you sell: retail if you sell retail, wholesale if you sell wholesale, and whichever is predominant if you do both.</p>
<p>ZATCA's guide to zakat for individuals also values trade goods at the current market price on the due date. The National Zakat Foundation's 2025 business guide says jewellers value gold, silver and all jewellery at retail price, and that if you start from your balance sheet you add your gross margin, because the balance sheet shows cost.</p>
<p>We found no published guidance that values a jeweller's stock by its bare gold weight alone. In practice, a shop's selling price includes the gold value and the making charge, so the stock value is usually higher than its melt value. Our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> explains how those are set.</p>

<h2>The nisab and the rate</h2>
{tbl(["Figure", "Value", "Source"], [
    ["Nisab in gold", "85 g of pure gold", "AAOIFI Standard 35; ZATCA"],
    ["Nisab in silver", "595 g of pure silver", "AAOIFI Standard 35; ZATCA"],
    ["Nisab used for trade goods", "The lower of the two", "ZATCA"],
    ["Rate on a lunar year (about 354 days)", "2.5%", "AAOIFI Standard 35; ZATCA"],
    ["Rate on a solar year of 365 days", "About 2.577% (ZATCA's worked example gives 2.5777%)", "AAOIFI Standard 35; ZATCA guideline 1445H"],
    [f"Example value of the gold nisab", money(_nisab), "85 g at our example price"],
], "Zakat nisab and rates for business stock")}
<p>The solar rate exists because a business that closes its books on a Gregorian year holds its wealth for about 11 days longer than a lunar year. ZATCA's general guideline works it out as 2.5% divided by the days in the Hijri year, multiplied by the days in the payer's financial year. For the pure gold content of each karat, see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>.</p>

<h2>Worked example: a small jewellery shop</h2>
<p>All figures are <strong>examples</strong>. The shop holds 1,500 g of 21K jewellery for sale, with an example selling price of 15% above its gold value, and 200 g of 24K bars for sale at an example 2% above gold value.</p>
{tbl(["Line", "Amount"], [
    ["21K jewellery stock at selling price", money(_stock21)],
    ["24K bars for sale at selling price", money(_bars)],
    ["Cash in till and bank", money(_cash)],
    ["Receivables expected to be paid", money(_recv)],
    ["Less: supplier and other debts due within 12 months", "minus " + money(_debt)],
    ["Display cases and safe (example value)", money(_fixed) + ", left out"],
    ["Net zakatable wealth", money(_net)],
    ["Zakat at 2.5% (lunar year)", money(_net * 0.025)],
    ["Zakat at 2.577% (solar year)", money(_net * 0.02577)],
], "Example zakat calculation for a jewellery shop")}
<p>The net figure is far above the example nisab of {money(_nisab)}, so zakat is due. Run the gold part of your own stock through the <a href="/tools/zakat-on-gold-calculator/">zakat on gold calculator</a>, which uses today's price, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> to rebuild a selling price from weight, karat and making charge.</p>

<h2>Counting stock in practice</h2>
<p>The National Zakat Foundation ranks three ways of finding the stock figure: a stock take on the zakat date is the most precise, up to date stock records come next, and your last balance sheet plus your gross margin is the last resort. A jeweller's stock list by weight and karat makes this easier, because the gold part can be revalued at the day's price. Our guide to <a href="/guides/how-to-pay-zakat-on-gold-step-by-step/">paying zakat on gold step by step</a> covers personal gold, which follows different rules, and <a href="/guides/zakat-on-gold-explained/">zakat on gold explained</a> covers where schools differ on jewellery that is worn.</p>

<h2>When to pay</h2>
<p>Many businesses pay in Ramadan. The UAE Astronomy Centre projects that Ramadan 2027 begins on about 8 February 2027, subject to the moon being sighted. Your zakat date stays your own anniversary, wherever it falls, so if you pay in Ramadan, value your stock on your zakat date, not on the day you pay.</p>''',
      faqs=[("Is zakat due on jewellery shop stock?", "Yes. Gold and jewellery held for sale are trade goods. AAOIFI, ZATCA and the National Zakat Foundation all treat stock in trade as zakatable at 2.5% once the nisab is reached and a year has passed."),
            ("Do I value gold stock at cost or at selling price?", "At selling price on your zakat date. AAOIFI Shari'ah Standard No. 35 uses the market selling price and accepts cost only when other methods are extremely difficult. The National Zakat Foundation says jewellers use retail price."),
            ("Can I deduct business debts from zakat?", "Debts payable within the coming year can be deducted, including the next twelve months of instalments on longer loans. AAOIFI says debts taken to buy non zakatable fixed assets are not deducted."),
            ("Is zakat due on display cases and safes?", "No. Operational fixed assets such as display cases, safes, tools and premises are not zakatable."),
            ("What zakat rate applies if my financial year is a Gregorian year?", "AAOIFI gives about 2.577% for a solar year, against 2.5% for a lunar year. ZATCA's worked example for a 365 day year gives 2.5777%.")],
      tools=[("/tools/zakat-on-gold-calculator/", "Zakat on Gold Calculator"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/gold-price/21k/", "21K gold price")],
      keyfigs=[("Rate", "2.5% (lunar year)"), ("Nisab", "85 g pure gold"), ("Stock valued at", "Selling price")],
      howto=_zb_steps, date="2026-12-11", cat="howto",
      sources=[("IslamicMarkets: AAOIFI Shari'ah Standard No. 35, Zakah (text summary)", "https://islamicmarkets.com/publications/zakah-scope-of-standard"),
               ("ZATCA: Zakat jurisprudence for individuals", "https://www.zatca.gov.sa/en/HelpCenter/guidelines/Documents/ZakatJurisIndivisuals.pdf"),
               ("ZATCA: Zakat general guideline, zakat collection, 1445H", "https://zatca.gov.sa/en/HelpCenter/guidelines/Documents/Zakat-General-Guideline-Zakat-Collection-1445AH.pdf"),
               ("National Zakat Foundation: 2025 Business Zakat Guide", "https://nzf.org.uk/wp-content/uploads/2025/02/2025_NZF_Business-Zakat-Guide.pdf"),
               ("National Zakat Foundation: Business assets", "https://nzf.org.uk/knowledge/business-assets/"),
               ("National Zakat Foundation: How to add up the value of stock", "https://nzf.org.uk/knowledge/how-does-one-practically-add-up-the-value-of-all-stock-in-business/"),
               ("Islamic Relief Worldwide: Zakat on businesses", "https://islamic-relief.org/?p=25853"),
               ("The National: Ramadan 2027 dates projected by the UAE Astronomy Centre", "https://www.thenationalnews.com/news/uae/2026/10/06/ramadan-2027-uae-dates-eid-al-fitr-holiday/")])
