_ag = SILVER / OZT
_nisab_s = 595 * _ag
_nisab_g = 85 * g(24)
_grades = []
for _mark, _name in (("999", "Fine silver"), ("925", "Sterling silver"), ("900", "900 silver"), ("800", "800 silver")):
    _f = int(_mark) / 1000
    _grades.append([_mark, _name, f"{_f * 100:.1f}%", f"{100 * _f:.1f} g", f"{595 / _f:,.0f} g"])
_ster, _bar = 800, 200
_pure = _ster * 0.925 + _bar * 0.999
_val = _pure * _ag

guide("zakat-on-silver", "Zakat on silver: 595 g nisab, 2.5% and examples", "Zakat on silver",
      "Zakat on silver is 2.5% of the value of pure silver held for a lunar year once you own 595 g or more. See the nisab, sterling silver maths and an example.",
      "zakat", 8, EX + f'''
<p><strong>Zakat on silver is 2.5% of the value of the pure silver you own, due once you have held at least 595 grams of pure silver (the nisab) for a full lunar year.</strong> The Islamic Religious Council of Singapore (MUIS) states the rule in those terms: 2.5% of the value of the silver once the haul (one lunar year) and the nisab of 595 grams are reached. Only the pure silver content counts, so a sterling piece is measured by the silver inside it, not its total weight.</p>
<p>This guide uses an <strong>example</strong> silver price of {money(SILVER)} per troy ounce, which is {money(_ag, dp=3)} per gram of pure silver. Replace it with the price your local dealer quotes on your zakat date, or with the <a href="/silver-price/">silver price today</a> in your currency. Scholars differ on some points covered below, especially worn jewellery, so confirm your own case with a scholar you trust.</p>

<h2>What is the nisab for silver?</h2>
<p>The silver nisab comes from 200 dirhams of silver. Modern bodies convert that to grams slightly differently, which is why you will see more than one figure:</p>
{tbl(["Silver nisab", "Who uses it", "Example value"], [
    ["595 g of pure silver", "MUIS (Singapore); Islam Question and Answer; the figure Al Jazeera reported in February 2026", money(595 * _ag)],
    ["612.36 g of pure silver", "National Zakat Foundation (UK), which gives 595 g as another opinion", money(612.36 * _ag)],
    ["592.9 g of pure silver", "Shaykh Nuh Ha Mim Keller, quoted by SeekersGuidance", money(592.9 * _ag)],
], "Silver nisab figures and their example value")}
<p>The figures differ by under 20 grams, a few percent in money terms. Pick the figure your mosque, scholar or zakat body uses and keep to it each year. For both figures in 20 currencies at the last reported silver price, see the <a href="/tools/zakat-on-gold-calculator/#silver-nisab-today">silver nisab today</a> table. Gold has its own nisab of 85 grams of pure gold, explained with the karat maths in our guide to <a href="/guides/zakat-on-gold-explained/">zakat on gold</a>.</p>

<h2>Only the pure silver counts</h2>
<p>Islam Question and Answer (fatwa 193553) says zakat is due when the amount of pure gold or pure silver reaches the threshold, and that alloyed items are judged by the pure metal they contain. Silver jewellery, cutlery and coins are usually alloys, so multiply the weight by the fineness mark and divide by 1,000. A fineness mark of 925 means 925 parts of silver per 1,000.</p>
{tbl(["Fineness mark", "Common name", "Silver content", "Pure silver in 100 g", "Weight needed to reach 595 g pure"], _grades, "Pure silver content by fineness and weight needed to reach the nisab")}
<p>So you need about 643 grams of sterling silver, not 595, before the sterling alone reaches the nisab. Stones, enamel and non silver parts do not count. Weigh items on a scale that reads to at least one gram, and read the mark with the help of our <a href="/guides/gold-hallmarks-explained/">hallmarks guide</a>. For the melt value of sterling pieces by weight, see <a href="/guides/sterling-silver-value/">how much sterling silver is worth</a>.</p>

<h2>Worked example</h2>
<p>All prices are <strong>examples</strong>. A household owns {_ster} g of sterling silver (tableware and jewellery not covered by the worn jewellery exemption, if they follow it) and a {_bar} g fine silver bar marked 999. They have held this amount for a lunar year.</p>
{tbl(["Step", "Working", "Result"], [
    ["Pure silver in sterling", f"{_ster} g x 0.925", f"{_ster * 0.925:,.1f} g"],
    ["Pure silver in the bar", f"{_bar} g x 0.999", f"{_bar * 0.999:,.1f} g"],
    ["Total pure silver", "Add the two", f"{_pure:,.1f} g"],
    ["Above the nisab?", f"{_pure:,.1f} g against 595 g", "Yes"],
    ["Value of pure silver", f"{_pure:,.1f} g x {money(_ag, dp=3)}", money(_val)],
    ["Zakat due at 2.5%", f"{money(_val)} x 0.025", money(_val * 0.025)],
], "Example zakat calculation on silver")}
<p>Islam Question and Answer suggests finding the threshold by asking specialists for the price of a gram of pure silver; use that day's price on your zakat date. Our silver pages give the world price of a gram of pure silver in <a href="/silver-price/usd/">US dollars</a>, <a href="/silver-price/gbp/">pounds</a>, <a href="/silver-price/eur/">euros</a>, <a href="/silver-price/inr/">Indian rupees</a>, <a href="/silver-price/pkr/">Pakistani rupees</a> (also per tola; Pakistan's official bank deduction limit is a separate figure, see <a href="/guides/zakat-deduction-from-bank-accounts-in-pakistan/">zakat nisab in Pakistan</a>), <a href="/silver-price/aed/">UAE dirhams</a> and <a href="/silver-price/sgd/">Singapore dollars</a>; a dealer's buying price is usually lower. If you also hold gold, cash or savings, add them in using the <a href="/tools/zakat-on-gold-calculator/">zakat on gold calculator</a>, which has a silver nisab option and shows each step. The method for the whole year is set out in our <a href="/guides/how-to-pay-zakat-on-gold-step-by-step/">step by step guide to paying zakat</a>.</p>

<h2>Gold nisab or silver nisab for cash and mixed wealth?</h2>
<p>Because silver costs far less than gold, the silver nisab is a much smaller sum of money. At our example prices, 595 g of silver is worth {money(_nisab_s)} and 85 g of gold is worth {money(_nisab_g)}. That gap decides whether many households with modest savings pay zakat at all.</p>
<ul>
<li>The National Zakat Foundation says using silver is safer and more beneficial for the people who receive zakat, and that if you hold a mixture of assets, the silver nisab should be used.</li>
<li>Islamweb (fatwa 120628) says silver has its own nisab, and that the majority of scholars measured banknotes against the lower of the two nisabs.</li>
<li>SeekersGuidance, writing in the Shafi'i school, sets out both views: some teachers calculate on gold, while many contemporary jurists say to use whichever standard most benefits people on low incomes.</li>
</ul>
<p>If all you own is silver, the silver nisab applies either way. The choice only matters for cash and mixed holdings.</p>

<h2>Is zakat due on silver jewellery you wear?</h2>
<p>Scholars differ, in the same way as for gold jewellery:</p>
{tbl(["View", "Position on silver jewellery worn by women", "Source"], [
    ["Hanafi", "Zakat is due on gold and silver whatever their form, including worn jewellery", "Zakat Foundation of America; Mufti Online (Hanafi)"],
    ["Shafi'i, Maliki and Hanbali", "No zakat on permissible jewellery worn as ornament, even above the nisab; due if it is kept as a store of wealth", "Dar al-Ifta Jordan (Shafi'i)"],
    ["Men", "A plain silver ring is exempt; other silver is assessed as wealth", "Zakat Foundation of America"],
], "Views on zakat on worn silver jewellery")}
<p>Silver bars, bullion coins, and jewellery kept for investment or hoarded are zakatable in all these views. Ask a scholar from your own school about items in between, such as family pieces kept in a cupboard.</p>

<h2>When is zakat on silver paid?</h2>
<p>Zakat falls due on your own zakat date, one lunar year after your wealth first reached the nisab. Many people choose to pay in Ramadan, but the value should be taken on your zakat date. If your silver dropped below the nisab during the year, ask your scholar how your school treats the interruption. For comparing silver and gold as holdings, see <a href="/guides/how-to-buy-silver-vs-gold/">gold or silver investment</a>.</p>''',
      faqs=[("What is the nisab for zakat on silver?", "595 grams of pure silver is the figure used by MUIS and Islam Question and Answer. The National Zakat Foundation gives 612.36 grams, with 595 grams as another opinion."),
            ("How do I calculate zakat on sterling silver?", "Multiply the weight by 0.925 to find the pure silver. If your total pure silver is 595 grams or more and you have held it for a lunar year, pay 2.5% of its value."),
            ("Is zakat due on silver jewellery?", "The Hanafi school says yes. The Shafi'i, Maliki and Hanbali schools exempt permissible jewellery worn by women unless it is hoarded. Confirm with a scholar you trust."),
            ("Should I use the gold or silver nisab for cash?", "The National Zakat Foundation advises the silver nisab when you hold a mixture of assets, because it is more beneficial for zakat recipients. Some scholars use gold."),
            ("Do gemstones in silver jewellery count for zakat?", "Only the silver content is weighed for the silver nisab. Zakat Foundation of America says gems worn as jewellery by women are not zakatable.")],
      tools=[("/tools/zakat-on-gold-calculator/", "Zakat on Gold Calculator"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("Silver nisab", "595 g pure"), ("Rate", "2.5%"), ("Sterling needed", "about 643 g")],
      date="2026-12-11",
      sources=[("MUIS (Singapore): How is zakat on silver calculated", "https://ask.gov.sg/muis/questions/clks0tqgn0072l90flelzlnk1"),
               ("National Zakat Foundation: Nisab values", "https://www.nzf.org.uk/nisab"),
               ("Islam Question and Answer 193553: The nisab is based on pure gold and silver", "https://islamqa.info/en/answers/193553/the-minimum-threshold-for-gold-and-silver-is-based-on-pure-gold-and-silver"),
               ("Islamweb fatwa 120628: Silver has its own nisab", "https://www.islamweb.net/en/fatwa/120628/silver-has-its-own-nisaab"),
               ("SeekersGuidance: Gold or silver standard for the nisab", "https://seekersguidance.org/answers/shafii-fiqh/should-the-minimum-zakatable-amount-be-measured-by-the-gold-or-silver-standards/"),
               ("Dar al-Ifta Jordan (via IslamQA.org): Woman's jewellery and zakah", "https://islamqa.org/shafii/darul-iftaa-jordan/226236/"),
               ("Mufti Online (via IslamQA.org): Zakat on women's jewellery", "https://islamqa.org/hanafi/muftionline/96972/zakaat-on-womens-jewellery/"),
               ("Zakat Foundation of America: Is there zakat on jewelry?", "https://zakat.org/is-there-zakat-on-jewelry"),
               ("Al Jazeera, 26 February 2026: How higher gold prices are affecting zakat calculations", "https://aljazeera.com/features/2026/2/26/how-higher-gold-prices-are-affecting-zakat-calculations-this-ramadan")])
