# A43, 30 Dec 2026 UTC (expansion-plan A43 queue item 21). Sources opened in this run: Revenue Department notices rd.go.th/2683
# (gold not made into ornaments, 96.5%, VAT exemption under Royal Decree 311 s.3 bis, 11 Aug 2000, amended 14 Nov 2025), /10170,
# /3285 (VAT Notice No. 108), /3286 (No. 107), /2675 (cash register receipts for gold ornaments, form Por Por 01.4), /3311 (explanation
# of 17 Aug 2001: no gems), English VAT refund pages /english/56332 and /english/56327, vrtmap Conditions and Reasons; LBMA Spotlight on
# Thailand ch. 2; PRD 24 Dec 2025; Nation 25 Feb 2026, 27 Jan 2026, 22 Jul 2026, 30 Oct 2026, 11 Nov 2026, 24 Nov 2025, 27 Jul 2026,
# 22 Jan 2024; The Star 2 Mar 2026; PwC Tax News Flash 5/2026. Not opened: goldtraders.or.th, Thairath price pages, LBMA ch. 3, so no
# association price is quoted and the worked example uses the site's reference price with labelled assumptions.
_th_baht_g = 15.244          # one baht weight of a bar, grams
_th_vat = 0.07               # 7% including local tax, 1 Oct 2026 to 30 Sep 2027 (Cabinet, 27 Jul 2026)
_th_make = 1_000             # example making charge per baht weight, THB (assumption: each shop sets its own)
_th_buyback = 0.97           # example: association ornament buyback price at 97% of the gold value (assumption)
_th_bar_prem = 0.005         # example: shop sells a bar at 0.5% over the gold value (assumption)


def _th_example():
    """Worked example in baht from the site's reference price (dated); a method note without it."""
    from registry import REF, ref_has, money_ref
    if not REF or not ref_has("THB"):
        return ('<p>The baht figures depend on the day\'s price; the <a href="/gold-price/thb/">gold price in Thailand</a> page has today\'s '
                'value per baht weight. For a plain ornament, VAT is 7% of the selling price including the making charge, minus the association\'s '
                'buyback price for ornaments that day. For a bar, no VAT is added.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    fx_oz = REF["oz"]
    g965 = fx_oz / 31.1034768 * 0.965
    r = lambda v: money_ref(v, "THB", 0)
    gold = g965 * _th_baht_g                      # gold value of one baht weight of 96.5% gold, in USD
    fx = __import__("registry").REF_FX["rates"]["THB"]
    make = _th_make / fx                          # THB 1,000 in USD
    bar = gold * (1 + _th_bar_prem)
    price = gold + make                           # plain necklace before VAT
    buyback = gold * _th_buyback
    vat_plain = (price - buyback) * _th_vat
    vat_full = price * _th_vat
    rows = [
        ["1 baht bar (96.5%)", r(bar), "None: gold of 96.5% or more not made into ornaments is exempt", r(bar)],
        ["1 baht plain necklace made in Thailand", r(price) + " (gold " + r(gold) + " + making THB 1,000)",
         r(vat_plain) + " = 7% of (" + r(price) + " minus buyback " + r(buyback) + ")", r(price + vat_plain)],
        ["The same necklace set with a gemstone", r(price), r(vat_full) + " = 7% of the whole price", r(price + vat_full)],
    ]
    return (f'<p>At the last reported world price ({when}), the gold in one baht weight (15.244 g) of 96.5% gold was worth {r(gold)}. '
            'Assume, as an example only, that the association\'s buyback price for ornaments that day is 97% of that gold value, that the shop '
            'charges THB 1,000 making on a necklace, and that it sells a bar at 0.5% over the gold value.</p>'
            + tbl(["Purchase", "Price before VAT", "VAT", "You pay"], rows,
                  f"Worked example: VAT on a bar, a plain necklace and a gem-set necklace in Thailand, at the reference price of {when}")
            + f'<p>The plain necklace carries VAT of {r(vat_plain)}, about {vat_plain / (price + vat_plain) * 100:.1f}% of what you pay, because the tax falls only on '
              f'the gap between the selling price and the buyback price. Set a stone in it and the same piece carries {r(vat_full)}. '
              f'Sell the plain necklace back that day at the buyback price and you get {r(buyback)}, '
              f'{r(price + vat_plain - buyback)} less than you paid; for the bar, the gap is only the shop\'s spread.</p>')


_th_steps = [
    ("Choose bar or ornament", "Bars and ornaments are both usually 96.5% gold priced per baht weight, but a bar carries no VAT and a small spread, while an ornament carries a making charge and VAT on the margin."),
    ("Check the association price of the moment", "Shops use the Gold Traders Association announcement, which can change several times a day; the shop must keep the association's ornament price table on display."),
    ("Ask for the making charge separately", "The making charge is added to the association selling price and is part of the base on which VAT is worked out."),
    ("Ask for a tax invoice", "For a plain ornament it must show the selling price, the association buyback price, the difference and the VAT on that difference."),
    ("Check for stones", "A piece with any gemstone is not a gold ornament for this rule: VAT is charged on its whole price."),
    ("Pay through a bank for large amounts", "Online platforms already cap baht trades at THB 50 million per person per platform, and the Bank of Thailand has consulted on cash limits for shop sales."),
]

guide("how-to-buy-gold-in-thailand", "How to Buy Gold in Thailand: Baht Weight, VAT and Receipts", "How to buy gold in Thailand",
      "How to buy gold in Thailand: VAT-free 96.5% bars, VAT only on the ornament margin, what the receipt must show, the 2026 online cap and tourist refunds.",
      "bill", 8, live("THB", "Thailand") + f'''
<p><strong>In Thailand you buy gold as 96.5% bars or ornaments, priced per baht weight (15.244 g for a bar) at the price the Gold Traders Association announces. A bar of at least 96.5% gold that is not made into an ornament carries no VAT. A plain gold ornament carries 7% VAT only on the difference between its selling price, making charge included, and the association's buyback price for ornaments that day; a piece set with any gemstone pays VAT on its whole price.</strong> Since 1 March 2026, baht trades on online gold platforms are capped at THB 50 million per person per platform; buying at a gold shop is not covered by that cap.</p>
<p>Today's value per baht weight is on the <a href="/gold-price/thb/">gold price in Thailand</a> page, and <a href="/guides/gold-weight-units-around-the-world/">gold weight units</a> explains the baht and salung. This guide sets out the Revenue Department's own rules for gold bars and ornaments, what a shop's receipt must show, the Bank of Thailand's 2026 rules and proposals, and the VAT refund for visitors. It was checked on 30 December 2026 against the Revenue Department notices and the dated reports listed below. The association's price pages could not be opened for this update, so no association price is quoted here.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _th_steps)}</ol>

<h2>Bars and ornaments: how the tax differs</h2>
{tbl(["", "Gold bar (96.5% or more)", "Plain gold ornament (thong rup pham)", "Gold set with gemstones, or imported jewellery"], [
    ["VAT", "Exempt", "7% of (selling price including making, minus the association buyback price)", "7% of the full price"],
    ["Legal basis", "Royal Decree No. 311 (1997) s.3 bis, as amended by No. 367 (2000); Revenue Department notice of 11 Aug 2000", "VAT Notices No. 107 and 108, in force 1 Sep 2000", "General VAT rule; Revenue Department explanation of 17 Aug 2001; LBMA"],
    ["Who may use it", "VAT-registered sellers who notified the Director-General and are members of a gold or gem trade association", "VAT-registered shops that filed form Por Por 01.4 and issue receipts from an approved cash register", "Any seller"],
    ["Typical extra cost to you", "The shop's spread between buying and selling", "Making charge plus VAT on the margin", "Making charge plus VAT on everything"],
], "Value added tax on gold bought in Thailand, as of 30 December 2026")}

<h3>Gold bars</h3>
<p>The Revenue Department's notice of 11 August 2000, in force on 1 September 2000, sets the conditions for the VAT exemption on importing or selling gold "not yet made into ornaments" under section 3 bis of Royal Decree No. 311. Clause 2 says the gold must have a gold content "not less than 96.5 percent". Clause 3 asks an importer for customs papers and a seller for proof of membership of an association connected with the gold or gem trade, and clause 4 requires the seller to keep a gold trade report. A notice of 14 November 2025, in force from 1 October 2025, allows the seller's notification to be filed electronically. So a standard 96.5% bar, and a 99.99% kilobar, carry no VAT when you buy them from a registered dealer. The LBMA's Spotlight on Thailand adds that Thailand charges no import or export duty on gold bullion, and that the Bank of Thailand licenses the companies that import gold.</p>

<h3>Plain gold ornaments</h3>
<p>VAT Notice No. 108 (and No. 107 for full tax invoices), both signed on 11 August 2000 and in force on 1 September 2000, let a registered shop leave out of the VAT base the value of a gold ornament up to the buyback price for ornaments that the Gold Traders Association announces on the day of sale. The VAT is then charged on the rest: the making charge (kham net) and the shop's margin over the buyback price. The Revenue Department's explanation of 17 August 2001 defines a gold ornament as gold finished into an item worn on the body, apparel, a souvenir or a display piece, and says it "must have no gems" set in it. Pink gold alloy (nak) counts when a buyback price can be worked out for it.</p>
<p>The VAT rate is 7% including local tax. The Cabinet extended it on 27 July 2026 for sales from 1 October 2026 to 30 September 2027 (Nation Thailand; PwC Thailand). The LBMA notes that imported gold jewellery pays 7% VAT on its full value.</p>

<h2>What the shop's receipt must show</h2>
<p>A shop that uses the ornament rule must file form Por Por 01.4 with the Director-General and issue receipts from a cash register approved under section 105 of the Revenue Code (Revenue Department notice of 11 August 2000). The tax invoice, under Notices No. 107 and 108, must show:</p>
<ol>
<li>the selling price of the ornament including the making charge, before VAT;</li>
<li>the buyback price announced by the Gold Traders Association;</li>
<li>the difference between the two;</li>
<li>the VAT on that difference;</li>
<li>the receipt number from the cash register; and</li>
<li>the cash register's code.</li>
</ol>
<p>The same notice requires the shop to keep a price table for ornaments in line with the association's announcement and to put up a sign asking customers to request a tax invoice every time. If a bill for a plain necklace shows VAT on the whole price, or no buyback figure at all, ask the shop to explain it. A bill that shows the buyback price also tells you what the shop would pay you for the piece that day, before any deduction it makes. For how making charges are quoted around the world, see <a href="/guides/gold-making-charges-explained/">gold making charges explained</a>.</p>

<h2>The 2026 rules on online gold and large trades</h2>
<p>The Bank of Thailand tightened gold trading in 2026 to curb pressure on the baht. These are the measures and their status at 30 December 2026:</p>
{tbl(["Measure", "Figure", "Status", "Source"], [
    ["Cap on baht trades on online gold platforms", "THB 50 million per person, per platform, for buying and for selling", "In force since 1 March 2026; holdings above THB 50 million on 30 January 2026 may still be sold; US dollar trades, gold shops and futures exempt", "Nation Thailand, 25 Feb 2026; The Star, 2 Mar 2026"],
    ["Online platform conduct", "Full payment by electronic transfer, no nominee accounts, no net settlement, no short selling, buyer receives the gold", "In force since 1 March 2026", "Nation Thailand, 25 Feb 2026"],
    ["Reporting by large gold importers and exporters to the Bank of Thailand", "Average domestic trading of THB 10,000 million a year or more over five years", "In force since 27 January 2026 (Currency Exchange Rules No. 36, Royal Gazette 26 Jan 2026); documents kept 3 years", "Nation Thailand, 27 Jan 2026"],
    ["Cash limits on gold shop sales", "Consultation range THB 1 million to 10 million per customer, per day, per shop or branch", "Proposal (consultation, July 2026)", "Nation Thailand, 22 Jul 2026"],
    ["Controls on cash gold trades", "Above THB 10 million", "Planned; the Governor said on 29 Oct 2026 it was expected in November 2026; not confirmed in force for this update", "Nation Thailand, 30 Oct 2026"],
    ["Gold transaction data to the Revenue Department", "Traders with revenue of THB 10 billion or more in tax year 2025", "Under consideration, no date", "Nation Thailand, 11 Nov 2026"],
], "Bank of Thailand and Revenue Department gold measures, as of 30 December 2026")}
<p>For an ordinary buyer at a gold shop, none of the measures in force changes how you buy today. The online cap applies to app and platform trades settled in baht, and the Government Public Relations Department reported on 24 December 2025 that the Finance Ministry had also asked the Revenue Department to review a Specific Business Tax on online bullion sales; no such tax had been announced by 30 December 2026. If the cash limits are adopted, a large purchase above the final figure will have to be paid by bank transfer or another traceable method.</p>

<h2>Visitors: the VAT refund on gold</h2>
<p>Visitors can claim back VAT on goods taken out of Thailand within 60 days of purchase (the purchase date counts as day one), bought from a VAT Refund for Tourists shop for at least THB 2,000 per shop per day, with a form P.P.10 (Revenue Department). Gold ornaments count as luxury goods: you show them to Customs before check-in and again to Revenue officers at the refund office after passport control, carried in your hand baggage. The Revenue Department's English page puts the luxury threshold at THB 10,000 or more per item, while Nation Thailand reported on 22 January 2024 that it had been raised to THB 40,000 per item and THB 100,000 for carry-on certification; ask the refund office which figure applies on the day. Refunds up to THB 30,000 can be paid in cash.</p>
<p>Two points matter for gold. A bar carries no VAT, so there is nothing to refund. On a plain ornament, the VAT is only 7% of the margin over the buyback price, so the refund is small compared with the price; in the example below it is under 1% of the price of a one baht necklace, before the refund fee. Gold you take home may also be dutiable in your own country: see <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>.</p>

<h2>Worked example: a bar, a necklace and a gem-set necklace</h2>
{_th_example()}
<p class="sm">Example only, at the dated reference price, not an association price. The 97% buyback, the THB 1,000 making charge and the 0.5% bar premium are assumptions; the association announces the real buyback price several times a day, and each shop sets its own making charge.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Comparing a Thai baht price with a per gram price for pure gold.</strong> The baht price already reflects 96.5% gold; divide by 15.244 g and by 0.965 before comparing with a 24K gram price.</li>
<li><strong>Paying VAT on a bar.</strong> Gold of 96.5% or more not made into an ornament is exempt; a bill that adds VAT to a bar needs explaining.</li>
<li><strong>Not asking for a tax invoice on an ornament.</strong> The invoice is how you see the buyback price, the margin and the VAT, and the shop must offer one.</li>
<li><strong>Treating a gem-set ring like a plain ornament.</strong> Any stone takes the piece outside the margin rule, so VAT falls on the full price.</li>
<li><strong>Buying an ornament as a short-term holding.</strong> Selling back the same day costs the making charge, the VAT and the gap to the buyback price; a bar costs only the spread. See <a href="/guides/how-to-sell-gold-bars/">how to sell gold bars</a>.</li>
<li><strong>Splitting a large online trade across accounts.</strong> Nominee accounts are banned on online platforms, and the cap is per person.</li>
<li><strong>Expecting a large VAT refund at the airport.</strong> On gold ornaments the refundable VAT is only the tax on the margin.</li>
</ul>
<p>This guide explains how buying gold works in Thailand. It is not legal, tax or investment advice and does not recommend any seller, platform or product. Confirm current rules with the Revenue Department and the Bank of Thailand, and speak to a licensed adviser before investing.</p>''',
      faqs=[("Is there VAT on gold in Thailand?", "Not on gold of at least 96.5% that is not made into ornaments, such as standard bars (Royal Decree No. 311, s.3 bis). On a plain gold ornament, 7% VAT is charged only on the selling price including the making charge minus the Gold Traders Association buyback price that day (VAT Notices No. 107 and 108). Gold set with gemstones pays 7% on its full price."),
            ("What must a Thai gold shop's receipt show?", "The selling price including the making charge before VAT, the association's buyback price, the difference, the VAT on the difference, the cash register receipt number and the register's code."),
            ("Is there a limit on buying gold in Thailand?", "Not at a gold shop as of 30 December 2026. Baht trades on online gold platforms are capped at THB 50 million per person per platform since 1 March 2026, and the Bank of Thailand has consulted on daily cash limits of THB 1 million to 10 million per customer at gold shops."),
            ("Can tourists get a VAT refund on gold in Thailand?", "On gold ornaments, yes, if bought from a VAT Refund for Tourists shop and taken out within 60 days, shown to Customs and Revenue officers at the airport. Gold bars carry no VAT, so there is no refund, and on plain ornaments the VAT is only on the margin.")],
      tools=[("/gold-price/thb/", "Gold price in Thailand"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-unit-converter/", "Gold Unit Converter")],
      keyfigs=[("VAT on 96.5% bars", "Exempt"), ("VAT on plain ornaments", "7% of the margin"), ("Online cap", "THB 50 million")],
      howto=_th_steps, date="2026-12-30", cat="howto",
      sources=[("Revenue Department: notice on importing or selling gold not yet made into ornaments, VAT exemption (96.5%), 11 August 2000, as amended 14 November 2025", "https://www.rd.go.th/2683.html"),
               ("Revenue Department: amendment to the gold import and sale notice, 10 October 2002", "https://www.rd.go.th/10170.html"),
               ("Revenue Department: VAT Notice No. 108 (gold ornament tax invoice and base), 11 August 2000", "https://www.rd.go.th/3285.html"),
               ("Revenue Department: VAT Notice No. 107 (full tax invoice for gold ornaments), 11 August 2000", "https://www.rd.go.th/3286.html"),
               ("Revenue Department: notice on cash register receipts for sales of gold ornaments (form Por Por 01.4), 11 August 2000", "https://www.rd.go.th/2675.html"),
               ("Revenue Department: explanation of Notice No. 117 on gold ornaments, 17 August 2001", "https://www.rd.go.th/3311.html"),
               ("Revenue Department: VAT Refund for Tourists, goods that are eligible", "https://rd.go.th/english/56332.html"),
               ("Revenue Department: VAT Refund for Tourists, procedures", "https://rd.go.th/english/56327.html"),
               ("Revenue Department: VAT Refund for Tourists, conditions", "https://vrtmap.rd.go.th/gps/en/Conditions.aspx"),
               ("LBMA: Spotlight on Thailand, chapter 2, introduction and regulations", "https://www.lbma.org.uk/publications/spotlight-on-thailand/chapter-2-introduction-and-regulations"),
               ("Government Public Relations Department: Finance Ministry and BoT to tighten rules on online gold trading, 24 December 2025", "https://thailand.prd.go.th/en/content/category/detail/id/2541/iid/458538"),
               ("Nation Thailand: BoT tightens rules on big gold traders, mandates reporting, 27 January 2026", "https://www.nationthailand.com/news/policy/40061762"),
               ("Nation Thailand: BOT announces new regulations on online gold trading, effective March 2026, 25 February 2026", "https://www.nationthailand.com/business/trading-investment/40062960"),
               ("The Star: Central bank tightens gold trading rules, 2 March 2026", "https://www.thestar.com.my/business/business-news/2026/03/02/central-bank-tightens-gold-trading-rules"),
               ("Nation Thailand: BoT weighs cash limits for over-the-counter gold trades, 22 July 2026", "https://www.nationthailand.com/news/40068923"),
               ("Nation Thailand: Bank of Thailand plans 5 measures covering gold and BNPL, 30 October 2026", "https://www.nationthailand.com/business/economy/40072917"),
               ("Nation Thailand: Thailand weighs gold trade reporting to curb money laundering, 11 November 2026", "https://www.nationthailand.com/business/trade/40073376"),
               ("Nation Thailand: Cabinet approves one-year extension of 7% VAT until September 2027, 27 July 2026", "https://www.nationthailand.com/news/policy/40069105"),
               ("PwC Thailand: Tax News Flash 5/2026, extension of reduced 7% VAT rate", "https://www.pwc.com/th/en/pwc-tax-news-flash/2026/eng/tax-news-flash-05_2026.pdf"),
               ("Nation Thailand: New value-added tax refund limit and criteria for tourists announced, 22 January 2024", "https://www.nationthailand.com/thailand/general/40034901")])
