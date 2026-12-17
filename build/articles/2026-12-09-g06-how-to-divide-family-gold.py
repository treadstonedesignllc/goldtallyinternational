_dfg_steps = [
    ("Confirm who inherits and in what shares", "Start from the will, or from the inheritance law that applies where there is no will, such as intestacy rules or religious law. Get legal advice if anyone is unsure."),
    ("Make one shared list", "List every piece with a number, photograph, weight, karat and any stones, and share the list with all heirs before anything is moved or sold."),
    ("Convert everything to pure gold", "Multiply each weight by its purity: 22K by 91.67%, 21K by 87.5%, 18K by 75%. Pure gold weight lets you compare a bangle with a bar fairly."),
    ("Agree a valuation date and price", "Use one price, from one named source, on one date, for every piece. Get professional valuations for antique, designer or gem set items."),
    ("Choose a method of division", "Divide in kind by pure gold weight, divide by value, sell and share the money, or let one heir buy out the others."),
    ("Write it down and sign", "Record who receives each piece, its weight and value, and have every heir sign. Keep copies with the estate papers."),
]

_tot = 200.0
_val = _tot * g()
_isl = [("Wife", 1 / 8), ("Son", 7 / 8 * 2 / 3), ("Daughter", 7 / 8 * 1 / 3)]

guide("how-to-divide-family-gold", "How to Divide Inherited Family Gold Fairly Among Heirs", "Dividing family gold",
      "Divide inherited gold jewellery fairly: confirm each share, convert every piece to pure gold grams, agree one price and date. Equal and Islamic examples.",
      "karat", 9, EX + f'''
<p><strong>To divide family gold fairly, first confirm each heir's share under the will or the inheritance law that applies, then list every piece, convert each one to its pure gold weight, agree one price and date for valuing it, and record who receives what.</strong> Working in pure gold grams, not item counts, is what makes a split fair, because a 22K bangle and an 18K bangle of the same weight hold different amounts of gold. Pieces with stones, antiques or sentimental value are best agreed by value, with professional valuations.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _dfg_steps)}</ol>

<h2>Why pure gold weight is the fair measure</h2>
<p>Gold jewellery is an alloy. Only the gold content has a market price, and it depends on the karat. Convert each piece before comparing:</p>
{tbl(["Piece", "Weight", "Karat", "Purity", "Pure gold"], [
    ["Bangle A", "20 g", "22K", "91.67%", f"{20 * 0.9167:.2f} g"],
    ["Bangle B", "20 g", "18K", "75%", "15.00 g"],
    ["Chain", "12 g", "21K", "87.5%", f"{12 * 0.875:.2f} g"],
    ["Ring", "5 g", "14K", "58.5%", f"{5 * 0.585:.2f} g"],
], "Pure gold content of pieces with different karats")}
<p>The two bangles weigh the same but differ by {20 * 0.9167 - 15:.2f} g of pure gold, worth {money((20 * 0.9167 - 15) * g())} at our example price. Read the karat from the hallmark (916 is 22K, 875 is 21K, 750 is 18K, 585 is 14K) using our <a href="/guides/gold-hallmarks-explained/">hallmarks guide</a>, and have unmarked pieces tested. The <a href="/tools/karat-purity-converter/">karat and purity converter</a> handles any purity.</p>

<h2>Four ways to divide</h2>
{tbl(["Method", "How it works", "Points to agree"], [
    ["In kind by pure gold weight", "Each heir receives pieces whose pure gold adds up to their share", "Small balances settled in money"],
    ["By value", "Each piece is valued, and heirs receive pieces worth their share", "Who values, which value (melt or resale)"],
    ["Sell and share", "The gold is sold and the money divided", "Who sells, how many offers, costs"],
    ["Buy out", "One heir keeps a piece and pays the others their share of its value", "The price and the date it is fixed"],
], "Ways to divide inherited gold")}
<p>A family can mix these: sentimental pieces by agreement, plain gold by weight, and coins or bars sold or shared. Selling turns gold into money at a buyer's price, which is usually below melt value, so get several offers. Our guide on <a href="/guides/how-to-sell-gold-safely/">selling gold safely</a> explains how to compare them.</p>

<h2>Worked example: equal shares</h2>
<p>An estate holds {_tot:.0f} g of pure gold, worth {money(_val)} at our example price. For your own pieces, take today's figure from the <a href="/gold-price/">live gold price per gram</a> page on the agreed date, or enter each weight and karat in the <a href="/tools/gold-value-calculator/">gold value calculator</a>. If the agreed date has already passed, such as the date of death, <a href="/tools/gold-price-on-a-date/">gold price on a date</a> gives the closing spot price for any trading day from 14 October 2026. Three heirs share equally, so each is entitled to {_tot / 3:.2f} g of pure gold, worth {money(_val / 3)}. If one heir chooses pieces holding 70 g of pure gold, they pay the others the value of the extra {70 - _tot / 3:.2f} g, or {money((70 - _tot / 3) * g())}, split between the heirs who received less.</p>

<h2>Worked example: Islamic shares</h2>
<p>Islamic inheritance follows fixed shares in the Quran (Surah An-Nisa, 4:11 and 4:12), paid after debts and bequests. A wife receives one eighth when her husband leaves children, and a son receives twice the share of a daughter. For an estate of {_tot:.0f} g of pure gold left to a wife, one son and one daughter, a common calculation gives:</p>
{tbl(["Heir", "Share", "Pure gold", "Example value"], [
    [_h, f"{_s * 100:.2f}%", f"{_tot * _s:.2f} g", money(_val * _s)] for _h, _s in _isl
], "Example: Islamic shares of 200 g of pure gold for a wife, one son and one daughter")}
<p>Real cases often include parents, several wives or other relatives, which changes every share. Ask a qualified scholar or an Islamic inheritance specialist to confirm the shares, and note that the law of the country where the estate is settled may also apply.</p>

<h2>What the law says in some countries</h2>
<ul>
<li><strong>England and Wales.</strong> Where there is no will and there are children, the spouse or civil partner receives all personal possessions and the first £322,000 for deaths from 26 July 2023, and the rest is split half to the spouse and half to the children. HMRC guidance says personal chattels exclude assets held only as an investment, so bullion bought as an investment may be treated differently from jewellery. See the GOV.UK <a href="https://www.gov.uk/inherits-someone-dies-without-will/y/england-and-wales/yes/after-jul-2023/yes" rel="noopener" target="_blank">inheritance checker</a> and <a href="https://www.gov.uk/hmrc-internal-manuals/trusts-settlements-and-estates-manual/tsem7826" rel="noopener" target="_blank">HMRC TSEM7826</a>.</li>
<li><strong>India.</strong> Under the Hindu Succession Act 1956, the widow, sons, daughters and mother of a Hindu man who dies without a will each take one share as Class I heirs. Since the 2005 amendment, daughters have the same coparcenary rights as sons, and the Supreme Court confirmed in 2020 that this applies to daughters born before 2005. Gold that is a woman's own property, such as stridhan, belongs to her. If an heir later sells their share, our guide on <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">tax on selling gold in India</a> explains how the gain is worked out.</li>
<li><strong>United States.</strong> State law decides who inherits without a will. A court appointed personal representative collects the property, pays debts and distributes the rest. <a href="https://courts.alaska.gov/shc/probate/distribution.htm" rel="noopener" target="_blank">Alaska's court guidance</a>, for example, lets heirs change their shares if everyone affected agrees in writing, and each recipient signs a receipt.</li>
</ul>

<h2>Keep a written record</h2>
<p>For each piece, record its number, description, weight, karat, pure gold, value, the price source and date, and who received it, then have every heir sign. The record helps later with tax, insurance and any dispute. <a href="/my-gold/">My Gold Vault</a> can hold each piece with its weight and karat. Our guide on <a href="/guides/how-to-value-inherited-gold/">valuing inherited gold</a> covers valuations and tax values, and <a href="/guides/how-to-store-gold-safely/">how to store gold safely</a> covers keeping it secure until the split is done. Once the gold is divided, each heir who pays zakat counts only their own share: <a href="/guides/how-to-pay-zakat-on-gold-step-by-step/">how to pay zakat on gold step by step</a> sets out the method.</p>
<p>This guide is general information, not legal or religious advice. Inheritance rules depend on the country, the will and the family, so take advice from a lawyer and, where relevant, a scholar you trust.</p>''',
      faqs=[("How do you divide gold jewellery between heirs fairly?", "Convert every piece to its pure gold weight, value all pieces at the same price and date, and give each heir pieces that match their share, settling small differences in money."),
            ("Should family gold be divided by weight or by value?", "Plain gold divides well by pure gold weight. Antique, designer and gem set pieces are better divided by value, using a professional valuation."),
            ("What share of gold does a daughter get in Islamic inheritance?", "Under Quran 4:11, a son receives twice the share of a daughter. The exact fraction depends on which other heirs survive, so confirm it with a qualified scholar."),
            ("Do daughters have equal rights to family gold in India?", "Under the Hindu Succession Act as amended in 2005, daughters have the same coparcenary rights as sons, and as Class I heirs they take an equal share where there is no will."),
            ("Should we sell inherited gold and split the money?", "That is a family decision. Selling avoids arguments over pieces, but buyers usually pay below melt value, so compare several offers first.")],
      tools=[("/my-gold/", "My Gold Vault"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity")],
      keyfigs=[("22K purity", "91.67%"), ("21K purity", "87.5%"), ("18K purity", "75%")],
      howto=_dfg_steps,
      sources=[("GOV.UK: Check who can apply for probate and inherit if someone dies without a will (England and Wales, death on or after 26 July 2023, spouse and children)", "https://www.gov.uk/inherits-someone-dies-without-will/y/england-and-wales/yes/after-jul-2023/yes"),
               ("HMRC: TSEM7826, intestacy in England and Wales, surviving spouse or civil partner", "https://www.gov.uk/hmrc-internal-manuals/trusts-settlements-and-estates-manual/tsem7826"),
               ("Alaska Court System: Distribution of Estate Assets", "https://courts.alaska.gov/shc/probate/distribution.htm")],
      date="2026-12-09", updated="2026-12-14", cat="howto")
