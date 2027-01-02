_zk_steps = [
    ("Fix your zakat date", "Your zakat year starts on the day your wealth first reached the nisab. If you do not know it, make a careful estimate, then use the same date every lunar year."),
    ("List the gold you own", "On that date, list every piece of gold that belongs to you, with its weight and karat. Leave out gold you only look after for someone else, and gold plated items."),
    ("Decide which jewellery counts", "Gold kept as savings or investment counts in all schools. Whether jewellery you wear counts depends on your school, so follow your scholar's ruling."),
    ("Convert to pure gold", "Multiply each weight by its purity: 22K by 91.67%, 21K by 87.5%, 18K by 75%. Count the gold only, not stones."),
    ("Value it on your zakat date", "Multiply the pure gold weight by the price per gram on that date. Some bodies accept the price you could sell for."),
    ("Add your other zakatable wealth and compare with the nisab", "Add cash, savings and other zakatable assets, subtract debts due now, and compare the total with the nisab you follow."),
    ("Pay 2.5% and record it", "If the total is at or above the nisab, pay 2.5% of it to eligible recipients, and write down the date, amount and how you worked it out."),
]

_pz = g()
_cases = [
    ("Investment bar and coins only", 60.0, 24, 0),
    ("Bar, coins and cash savings", 60.0, 24, 4000),
    ("Zakatable 22K jewellery and cash", 120.0, 22, 2500),
]
_rows = []
for _n, _w, _k, _cash in _cases:
    _pure = _w * {24: 1.0, 22: 0.9167}[_k]
    _tot = _pure * _pz + _cash
    _rows.append([_n, f"{_w:g} g of {_k}K ({_pure:.2f} g pure)", money(_cash, dp=0), money(_tot), money(_tot * 0.025)])

guide("how-to-pay-zakat-on-gold-step-by-step", "How to pay zakat on gold: a step by step method", "Paying zakat on gold",
      "How to pay zakat on gold step by step: fix your zakat date, list and weigh your gold, convert to pure gold, check the nisab, pay 2.5% and keep a record.",
      "zakat", 8, EX + f'''
<p class="callout">Gold Tally International explains the common method. Scholars and zakat bodies differ on jewellery that is worn, on which nisab to use and on some other points. Please confirm the ruling that applies to you with a scholar you trust.</p>
<p><strong>To pay zakat on gold, fix your zakat date, list the gold you own on that date, convert it to pure gold, value it at the price on that day, add your other zakatable wealth and, if the total is at or above the nisab, pay 2.5% of it.</strong> You can pay in money or in gold. The rate applies to the whole zakatable amount, not only the part above the nisab. This page sets out the method in order, with worked examples; our guide <a href="/guides/zakat-on-gold-explained/">zakat on gold explained</a> covers the rulings behind each step.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _zk_steps)}</ol>

<h2>Step 1: your zakat date</h2>
<p>The National Zakat Foundation (NZF) in the UK says your zakat year begins on the day your wealth first reaches or passes the nisab, and that an estimate is acceptable if you are not sure of the day. Zakat is then due on that anniversary each lunar year, as long as your wealth is still at or above the nisab. The Zakat Foundation of America describes the lunar year as 12 full lunar months, or 354 days. Both say you do not have to pay in Ramadan. If you pay in Ramadan before your anniversary, NZF advises checking the amount on the anniversary and paying any shortfall.</p>
<p>NZF also notes that under the AAOIFI Shariah Standards a solar year may be used, in which case the rate becomes 2.577% to allow for the longer year. NZF itself advises the lunar calendar.</p>

<h2>Steps 2 to 4: what to count</h2>
<ul>
<li><strong>Gold you own.</strong> According to NZF, zakat is due only on wealth you own. Gold you keep safe for a relative is zakatable for its owner, not for you.</li>
<li><strong>Stones.</strong> NZF says most scholars hold that no zakat is due on precious stones such as diamonds. Where jewellery is zakatable, count the gold weight only.</li>
<li><strong>Gold plated items.</strong> NZF states that gold plated jewellery is not gold jewellery.</li>
<li><strong>Jewellery you wear.</strong> The Hanafi school counts it. The majority view in the other schools is that jewellery worn for permissible personal use is exempt within customary limits. MUIS in Singapore, for example, treats worn jewellery as exempt unless it reaches a customary amount ('urf) of 860 g or is kept as an investment, in which case zakat is worked out on the total weight (fatwa last updated 21 February 2025).</li>
<li><strong>Gold held for sale.</strong> Gold a jeweller or trader keeps as stock is zakatable trade goods, valued differently from personal gold. Our guide to <a href="/guides/how-to-pay-zakat-on-gold-business-stock/">zakat on jewellery shop stock</a> covers that case.</li>
<li><strong>Savings in a bank in Pakistan.</strong> Banks in Pakistan deduct zakat at source on the first day of Ramadan from savings and PLS accounts holding the official nisab or more. That test looks at one account, not at all your wealth, so your own calculation still counts your gold and cash together. <a href="/guides/zakat-deduction-from-bank-accounts-in-pakistan/">Zakat deduction from bank accounts in Pakistan</a> gives the yearly figures.</li>
</ul>
<p>Weigh each piece in grams and convert it to pure gold with the <a href="/tools/karat-purity-converter/">karat and purity converter</a>. The hallmark tells you the karat: see <a href="/guides/gold-hallmarks-explained/">gold hallmarks explained</a>.</p>

<h2>Step 5: which price to use</h2>
<p>Use the price on your zakat date. NZF says gold may be valued at its resale value, such as a jeweller's scrap valuation, or at the live price per gram for new gold, which is generally higher. Pick one approach and use it every year. The <a href="/gold-price/24k/">24K gold price today</a> page shows the current price per gram in your currency.</p>

<h2>Step 6: the nisab</h2>
<p>Zakat bodies round the classical measures slightly differently:</p>
{tbl(["Body", "Gold nisab", "Silver nisab"], [
    ["National Zakat Foundation (UK)", "87.48 g", "612.36 g"],
    ["Islamic Relief", "87.48 g", "612.36 g"],
    ["Zakat Foundation of America", "85 g", "Not stated on the page used"],
    ["MUIS (Singapore), investment gold", "86 g", "Not stated on the page used"],
    ["Gold Tally International calculator", "85 g", "595 g"],
], "Nisab figures used by zakat bodies")}
<p>Sources: <a href="https://www.nzf.org.uk/nisab" rel="noopener" target="_blank">NZF nisab</a>, <a href="https://islamic-relief.org/nisab/" rel="noopener" target="_blank">Islamic Relief</a>, <a href="https://zakat.org/is-there-zakat-on-jewelry" rel="noopener" target="_blank">Zakat Foundation of America</a> and the <a href="https://www.muis.gov.sg/officeofthemufti/Fatwa/Zakat-On-Gold-Jewellery" rel="noopener" target="_blank">MUIS fatwa</a>. NZF's nisab page advises using the silver nisab unless gold is your only asset. On 2 January 2027 it gave the gold nisab as £7,142.57, at £81.65 per gram, and the silver nisab as £589.71, at £0.96 per gram; these values change every day. Ask your scholar which nisab to follow.</p>

<h2>Step 7: worked examples</h2>
<p>These use our example price of {money(_pz)} per gram of pure gold, the 85 g gold nisab of {money(85 * _pz)}, and the 595 g silver nisab of {money(595 * SILVER / OZT)} at our example silver price of {money(SILVER)} per ounce. For the silver nisab on your own zakat date, use the <a href="/silver-price/">silver price today</a> per gram of pure silver.</p>
{tbl(["Case", "Gold counted", "Cash", "Total zakatable", "Zakat at 2.5%"], _rows, "Worked examples of zakat on gold at example prices")}
<p>In the first case, 60 g of pure gold held alone is below the 85 g gold nisab, so a person who applies the gold nisab to gold on its own would owe nothing on it. When gold is combined with cash, many scholars use the silver nisab for the combined total, and every case above passes it. The figures in the last column apply only if the total is zakatable for you. The <a href="/tools/zakat-on-gold-calculator/">zakat on gold calculator</a> runs this for your own figures and shows each step. Schools differ on worn jewellery, the nisab and combining gold with other wealth, so confirm your own case with a trusted scholar.</p>

<h2>Paying and recording</h2>
<p>Zakat goes to the eight categories named in the Quran (9:60), which NZF lists as the poor, the needy, zakat administrators, those whose hearts are to be reconciled, those in bondage, those in debt, in the cause of God, and the stranded traveller. You can give directly to eligible people or through a zakat organisation that distributes to these groups.</p>
<p>Muslim Aid says many scholars allow monthly instalments if each payment is intended as zakat, with the total checked on your zakat date. NZF says zakat should not be delayed once due, and that someone who truly cannot pay at once should pay in instalments as soon as possible. Keep a note each year of the date, the gold weights, the price and its source, the nisab used and what you paid. <a href="/my-gold/">My Gold Vault</a> keeps a list of your pieces and shows a zakat figure for them.</p>''',
      faqs=[("When is zakat on gold due?", "On your zakat anniversary each lunar year: the date your wealth first reached the nisab. You do not have to pay in Ramadan."),
            ("Do I pay zakat on the stones in my jewellery?", "According to the National Zakat Foundation, most scholars say no zakat is due on precious stones such as diamonds. Where the jewellery is zakatable, only the gold is counted."),
            ("Is the gold nisab 85 grams or 87.48 grams?", "Both are used. The National Zakat Foundation and Islamic Relief use 87.48 g, while the Zakat Foundation of America uses 85 g. Follow your scholar or the body you pay through."),
            ("Can I pay zakat on gold in instalments?", "Muslim Aid says many scholars allow instalments if each payment is intended as zakat. The total should be checked on your zakat date and any balance paid."),
            ("Do I pay zakat on gold I am keeping for my daughter?", "Zakat is due on wealth you own. If the gold already belongs to your daughter, it is her wealth, not yours. Ask your scholar about gifts that have not yet been handed over.")],
      tools=[("/tools/zakat-on-gold-calculator/", "Zakat on Gold calculator"), ("/tools/karat-purity-converter/", "Karat and Purity"), ("/gold-price/24k/", "24K gold price today")],
      keyfigs=[("Rate (lunar year)", "2.5%"), ("Rate (solar year, AAOIFI)", "2.577%"), ("Lunar year", "354 days")],
      howto=_zk_steps, date="2026-12-09", updated="2027-01-02", cat="howto",
      sources=[('National Zakat Foundation (UK): nisab', 'https://www.nzf.org.uk/nisab'),
               ('Islamic Relief: nisab', 'https://islamic-relief.org/nisab/'),
               ('Zakat Foundation of America: is there zakat on jewelry?', 'https://zakat.org/is-there-zakat-on-jewelry'),
               ('MUIS (Islamic Religious Council of Singapore), Office of the Mufti: fatwa on zakat on gold jewellery', 'https://www.muis.gov.sg/officeofthemufti/Fatwa/Zakat-On-Gold-Jewellery'),
               ('MUIS on Ask.gov: zakat on gold jewellery for use (uruf 860 g, nisab 86 g)', 'https://ask.gov.sg/muis/questions/clks0tqgp0085l90fedvjjcyx?from=topics')])
