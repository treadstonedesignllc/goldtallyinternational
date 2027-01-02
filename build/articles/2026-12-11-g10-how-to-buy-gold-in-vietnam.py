_vn_steps = [
    ("Decide between bars, plain rings and jewellery", "Tael bars, plain 24 karat rings and jewellery are priced differently and carry different premiums over the world price."),
    ("Compare the buy and sell prices", "Shops quote a buying price and a selling price per tael or chi. The gap between them is what you lose if you sell straight back."),
    ("Compare the local price with the world price", "Convert the world price to dong per tael. The difference shows the premium you are paying in Vietnam."),
    ("Buy from a licensed seller", "Gold bars are sold by licensed gold trading companies and credit institutions. Ask for an invoice."),
    ("Pay by bank transfer for larger amounts", "Under Decree 232/2025/ND-CP, gold payments of VND 20 million or more a day must go from your own account to the seller's account."),
    ("Keep your invoice and ID record", "Gold bar traders must store buyers' identity information, and the invoice proves what you bought."),
]

_t = 37.5
_c = 3.75
_g24 = g(24)

guide("how-to-buy-gold-in-vietnam", "How to buy gold in Vietnam: SJC bars, rings, chi and luong", "Buy gold in Vietnam",
      "How to buy gold in Vietnam: tael (luong) and chi weights, SJC bars and plain rings, the 2025 rules under Decree 232, bank transfer limits, premiums and tax.",
      "karat", 8, EX + f'''
<p><strong>In Vietnam, gold is sold by the tael (luong or cay, 37.5 g) and the chi (3.75 g), mainly as SJC and other licensed gold bars, plain 24 karat rings, and jewellery. Since 10 October 2025, Decree 232/2025/ND-CP has required gold payments of VND 20 million or more a day to be made by bank transfer from the buyer's own account.</strong> Domestic bar prices have often been well above the world price, so compare the local price per tael with the world price and with the shop's buying price before you pay.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _vn_steps)}</ol>

<h2>Vietnamese gold weights</h2>
<p>One tael (luong, also called cay) is 37.5 g, and one chi is a tenth of a tael, 3.75 g. Prices are quoted per tael for bars and often per chi for rings and jewellery. The table converts these weights and shows their gold value at our <strong>example</strong> world price in US dollars, which is not the Vietnamese shop price.</p>
{tbl(["Unit", "Grams", "Troy ounces", "Gold value of pure gold (example, USD)"], [
    ["1 chi", f"{_c} g", f"{_c / OZT:.4f} oz", money(_g24 * _c)],
    ["5 chi (half tael)", f"{_c * 5} g", f"{_c * 5 / OZT:.4f} oz", money(_g24 * _c * 5)],
    ["1 tael (luong, cay)", f"{_t} g", f"{_t / OZT:.4f} oz", money(_g24 * _t)],
    ["10 taels", f"{_t * 10:.0f} g", f"{_t * 10 / OZT:.3f} oz", money(_g24 * _t * 10)],
], "Vietnamese gold units in grams and troy ounces with example values")}
<p>Convert other weights with the <a href="/tools/gold-unit-converter/">gold unit converter</a>, and see <a href="/guides/gold-weight-units-around-the-world/">gold weight units around the world</a> for how the tael differs across Asia. Hong Kong's gold tael is slightly lighter, 37.429 g, or 71 mg less than a Vietnamese tael; see <a href="/guides/how-to-buy-gold-in-hong-kong/">how to buy gold in Hong Kong</a>. The world price in dollars is on the <a href="/gold-price/usd/">gold price in US dollars</a> page.</p>

<h2>Gold purity marks in Vietnam</h2>
<p><strong>Vietnamese shops mark gold by its gold content in parts per thousand or by karat: 9999 is 99.99% gold, 999 is 99.9%, 750 is 18 karat, 585 is 14 karat and 416 is 10 karat.</strong> Under Circular 22/2013/TT-BKHCN of the Ministry of Science and Technology, in force since 1 June 2014, gold jewellery must state its gold content accurately, and a piece classed by karat must reach the minimum content of that karat or be placed in the next lower grade.</p>
{tbl(["Mark on the piece or invoice", "Gold content", "Karat", "Where you see it"], [
    ["9999", "99.99%", "24K", "SJC and other tael bars, plain rings"],
    ["999", "99.9%", "24K", "Plain rings and 24 karat jewellery"],
    ["750", "75.0%", "18K", "Jewellery"],
    ["610", "61.0%", "About 14.6K", "Jewellery; a local grade, not 18 karat"],
    ["585", "58.5%", "14K", "Jewellery"],
    ["416", "41.6%", "10K", "Jewellery"],
], "Gold purity marks used in Vietnam with gold content and karat")}
<p>The grade changes the price you pay and the price a shop pays back, so check that the invoice states the same grade as the mark, and price a piece by its pure gold weight: weight in chi times 3.75 g times the gold content. 610 gold is 61% gold, about 14.6 karat, so it is not 18 karat gold, which is marked 750. Our guide to <a href="/guides/gold-karats-explained/">gold karats</a> gives every grade, and the <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page lists the standard fineness numbers.</p>

<h2>The rules since October 2025</h2>
<p>From 2012, Decree 24/2012/ND-CP made SJC, a state owned company, the only maker of gold bars for investment. Decree 232/2025/ND-CP, signed on 26 August 2025 and in force from 10 October 2025, ended the state monopoly on gold bar production and on importing raw gold for it. The State Bank of Vietnam now licenses gold bar production. A company needs a gold bar trading licence and charter capital of at least VND 1,000 billion, and a commercial bank needs at least VND 50,000 billion.</p>
{tbl(["Rule", "What it says", "Source"], [
    ["Payment method", "Gold payments of VND 20 million or more a day by one customer must go from the customer's payment account to the trader's account", "Decree 232/2025/ND-CP, Article 4, clause 10"],
    ["Buyer records", "Gold bar traders store transaction data, including buyers' identity information, and connect it to the State Bank", "Decree 232/2025/ND-CP, Article 12"],
    ["Who may produce bars", "Licensed companies with capital of VND 1,000 billion or more, and banks with VND 50,000 billion or more", "Decree 232/2025/ND-CP, Article 11a"],
    ["VAT", "Gold, silver and gems use the direct method: VAT on the selling price minus the purchase price", "Decree 181/2025/ND-CP, Article 22"],
    ["Personal income tax", "0.1% on each transfer of gold bars from 1 July 2026, with thresholds for small savers set by decree", "Law No. 109/2025 on Personal Income Tax, as reported by VietNamNet"],
], "Rules for buying gold in Vietnam under Decrees 232/2025 and 181/2025")}
<p>When the new rules took effect, VnExpress reported that eight banks and three companies, PNJ, DOJI and SJC, met the requirements. On the first day, SJC limited each buyer to 0.3 tael and sold only to customers who had registered online. Check the current threshold for the 0.1% personal income tax with the tax authority, because the decree setting it may have changed since it was reported.</p>

<h2>The premium over the world price</h2>
<p>Vietnamese gold bars have often cost much more than the world price converted to dong. The figures below were reported on the dates shown and are not current prices.</p>
{tbl(["Date", "What was reported", "Source"], [
    ["About 10 October 2025", "SJC bars at VND 140.8 million (buying) and VND 142.8 million (selling) per tael, a spread of VND 2 million, and more than VND 16 million per tael above the world price", "Viet Nam News"],
    ["March 2026", "Premium of nearly VND 30 million per tael", "VietNamNet"],
    ["22 May 2026", "Premium of about VND 16 million per tael", "VietNamNet"],
    ["5 December 2026", "SJC bars at VND 138 million per tael, plain rings at VND 137.7 million", "VnExpress"],
], "Reported prices and premiums for gold in Vietnam")}
<p>The premium can change quickly, so work it out on the day. Multiply the world price per troy ounce by 1.2057 to get the price per tael (37.5 g ÷ 31.1035 g), convert to dong at the day's exchange rate, and compare. The buy and sell spread matters too: if you sell straight back to the shop, you receive its buying price. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> explains the idea in more detail. Bars bought here cannot simply be packed for a flight: passport holders may not carry gold bars in or out of Vietnam, and jewellery of 300 g or more must be declared; see <a href="/guides/bringing-gold-to-vietnam/">bringing gold to Vietnam</a>.</p>

<h2>Can foreigners buy gold in Vietnam?</h2>
<p><strong>Yes. Visitors and foreign residents buy gold in Vietnam from the same licensed shops and banks as Vietnamese buyers, but two rules shape what they can do: a purchase of VND 20 million or more in a day must be paid from the buyer's own payment account, and passport holders may not take gold bars out of the country.</strong> The payment and record rules of Decree 232/2025/ND-CP apply to every customer; the provisions we read set no separate condition for foreign buyers.</p>
{tbl(["Question", "What the rules say", "Source"], [
    ["Can a foreigner buy?", "Yes, from licensed gold traders and credit institutions; no nationality condition in the provisions we read", "Decree 232/2025/ND-CP"],
    ["Cash or transfer?", "Payments of VND 20 million or more a day must go from the customer's payment account to the trader's account at a bank; ask the shop whether it accepts your card or account", "Decree 232/2025/ND-CP, Article 4, clause 10"],
    ["Records", "Licensed gold bar sellers keep buyers' identity information and transaction values and connect them to the State Bank, so expect to show your passport", "Decree 232/2025/ND-CP, Article 12"],
    ["Taking bars home", "Vietnamese and foreign passport holders may not carry gold bars or raw gold out of or into Vietnam; a foreigner who arrives with them must leave them in a customs warehouse or take them back out", "SBV Circular 11/2014/TT-NHNN, Article 2.1"],
    ["Taking jewellery home", "Jewellery and fine art gold of 300 g or more in total must be declared to customs; keep the invoice from the licensed seller as proof of origin", "Circular 11/2014/TT-NHNN, Article 2.2; Vietnam Customs guidance 15029/CHQ-GSQL (April 2026)"],
], "Buying gold in Vietnam as a foreigner: the rules")}
<p>For a visitor, this means bars and investment pieces are only practical if you keep them in Vietnam; plain rings and jewellery can travel, within the 300 g declaration rule and the allowance of the country you fly to. Vietnam Customs reminded its border units in April 2026 that travellers declaring 300 g or more must show documents proving the gold's legal origin, such as purchase invoices from licensed jewellery traders. Check the rules where you land with our guide on <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>.</p>

<h2>Bars, plain rings or jewellery?</h2>
<p>Plain 24 karat rings, sold by the chi by companies such as DOJI, PNJ and Bao Tin Minh Chau, are a common alternative to bars. The Vietnam Gold Traders Association has said these rings are often bought as an investment and carry low margins for the seller. In its report on Vietnam, the LBMA put premiums for these rings at about $100 to $150 per tael over the world price, against $250 to $650 for tael bars. Jewellery adds a making charge, which you do not get back when you sell. Our guides to <a href="/guides/how-to-buy-physical-gold/">buying physical gold</a> and <a href="/guides/gold-making-charges-explained/">making charges</a> explain the trade offs, and <a href="/my-gold/">My Gold Vault</a> keeps a record of what you hold by weight.</p>''',
      faqs=[("How many grams is one tael of gold in Vietnam?", "One tael (luong or cay) is 37.5 g, and one chi is 3.75 g, a tenth of a tael."),
            ("Can I pay cash for gold in Vietnam?", "Under Decree 232/2025/ND-CP, gold payments of VND 20 million or more a day by one customer must be made by transfer from the customer's own payment account to the trader's account."),
            ("Can foreigners buy gold in Vietnam?", "Yes. Foreigners buy from licensed gold shops and banks on the same rules as Vietnamese buyers: payments of VND 20 million or more a day must come from the buyer's own payment account, and gold bar sellers record the buyer's identity. Passport holders may not take gold bars out of Vietnam, and jewellery of 300 g or more must be declared at customs under SBV Circular 11/2014/TT-NHNN."),
            ("What does 9999 gold mean in Vietnam?", "9999 means 99.99% gold, the purity of SJC tael bars and most plain 24 karat rings. 999 means 99.9%. Jewellery is usually marked 750 (18 karat), 585 (14 karat), 416 (10 karat) or 610, a local grade of 61% gold. Circular 22/2013/TT-BKHCN requires the gold content of jewellery to be stated accurately."),
            ("Who can sell gold bars in Vietnam?", "Licensed gold trading companies and credit institutions. Since 10 October 2025, the State Bank of Vietnam can license companies and banks that meet capital and other conditions to produce gold bars, ending SJC's monopoly."),
            ("Why is gold more expensive in Vietnam than the world price?", "Domestic bar prices have often carried a premium over the world price converted to dong. Reports put it at nearly VND 30 million per tael in March 2026 and about VND 16 million in May 2026."),
            ("Is there tax on buying gold in Vietnam?", "VAT on gold uses the direct method, on the selling price minus the purchase price, under Decree 181/2025/ND-CP. A 0.1% personal income tax on each transfer of gold bars applies from 1 July 2026, with thresholds set by decree.")],
      tools=[("/tools/gold-unit-converter/", "Gold Unit Converter"), ("/gold-price/usd/", "Gold price in US dollars"), ("/my-gold/", "My Gold Vault")],
      keyfigs=[("1 tael (luong)", "37.5 g"), ("1 chi", "3.75 g"), ("Bank transfer from", "VND 20 million a day")],
      howto=_vn_steps, date="2026-12-11", updated="2027-01-01", cat="howto",
      sources=[("LuatVietnam: State Bank of Vietnam Circular 11/2014/TT-NHNN on the carrying of gold by individuals on exit or entry", "https://english.luatvietnam.vn/circular-no-11-2014-tt-nhnn-dated-march-28-2014-of-the-state-bank-of-vietnam-regulating-on-the-carrying-of-gold-by-individuals-on-exit-or-entry-85746-doc1.html"),
               ("Index.vn (from CafeF): Customs guidance 15029/CHQ-GSQL on declaring 300 g of gold, 10 April 2026", "https://index.vn/en/news/customs-warns-that-carrying-300g-of-gold-on-entry-requires-declaration-and-proof-of-origin-if-exceeding-the-duty-free-limit"),
               ("LuatVietnam: Decree 232/2025/ND-CP amending Decree 24/2012/ND-CP on gold trading", "https://english.luatvietnam.vn/decree-no-232-2025-nd-cp-dated-august-26-2025-of-the-government-amending-and-supplementing-a-number-of-articles-of-the-governments-decree-no-24-20-409841-doc1.html"),
               ("Government of Viet Nam news portal: Viet Nam ends state monopoly on gold bar production", "https://en.baochinhphu.vn/viet-nam-ends-state-monopoly-on-gold-bar-production-111250827103547476.htm"),
               ("LawNet: Circular 22/2013/TT-BKHCN, quality requirements for gold jewellery from 1 June 2014", "https://lawnet.vn/thong-tin-phap-luat/en/chinh-sach-moi/announcement-of-quality-requirements-for-gold-jewelry-in-vietnam-from-june-1-2014-145777.html"),
               ("SeABank: Types of gold on the Vietnamese market (9999, 999, 750, 585, 416)", "https://www.seabank.com.vn/en/tin-tuc/tu-van-dich-vu/tu-van--meo/cac-loai-vang-tren-thi-truong-nhung-dac-diem-va-cach-phan-biet-ban-can-biet"),
               ("PNJ: Gold fineness and hallmarks by karat", "https://export.pnj.com.vn/?p=6713"),
               ("Jemmia: What is 610 gold (61% gold content)", "https://jemmia.vn/blogs/gold/what-is-610-gold-updated-610-gold-price-today"),
               ("LuatVietnam: Decree 181/2025/ND-CP detailing the Law on Value Added Tax", "https://english.luatvietnam.vn/thue/decree-181-2025-nd-cp-detailing-the-law-on-value-added-tax-404357-d1.html"),
               ("LBMA: Spotlight on Vietnam, chapter 3, jewellery demand and physical investment", "https://www.lbma.org.uk/publications/spotlight-on-vietnam/chapter-3-jewellery-demand-physical-investment"),
               ("VnExpress International: Bank transfers mandatory for gold transactions (October 2025)", "https://e.vnexpress.net/news/business/markets/bank-transfers-mandatory-for-gold-transactions-exceeding-760-4949831.html"),
               ("VnExpress International: First day after the bullion monopoly ends (October 2025)", "https://e.vnexpress.net/news/business/markets/vietnamese-rush-to-buy-gold-but-face-empty-shelves-on-first-day-as-state-lifts-bullion-monopoly-4950092.html"),
               ("Viet Nam News: Gold market enters a new era of openness and oversight", "https://vietnamnews.vn/economy/1727137/gold-market-enters-a-new-era-of-openness-and-oversight.html"),
               ("VietNamNet: Domestic gold premium halves (May 2026)", "https://vietnamnet.vn/en/domestic-gold-premium-halves-fomo-cooling-triggers-market-correction-2517167.html"),
               ("VietNamNet: Ministry of Finance clarifies new gold bar tax (February 2026)", "https://vietnamnet.vn/en/ministry-of-finance-clarifies-new-gold-bar-tax-amid-market-concerns-2490002.html"),
               ("VnExpress International: Gold prices increase (5 December 2026)", "https://e.vnexpress.net/news/business/markets/gold-prices-increase-5152654.html"),
               ("VnExpress International: Why pure gold ring prices surge in Vietnam (February 2024)", "https://e.vnexpress.net/news/business/economy/why-pure-gold-ring-prices-surge-in-vietnam-4716263.html"),
               ("vietnam.vn (VTC News): How many taels in 1 kg of gold", "https://www.vietnam.vn/en/1-kg-vang-bang-bao-nhieu-cay")])
