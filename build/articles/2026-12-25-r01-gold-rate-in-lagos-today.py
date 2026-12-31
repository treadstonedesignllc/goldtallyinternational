# Lagos gold rate page (A44, 25 Dec 2026 UTC, expansion-plan A44 queue item 19). Every figure below was read in this run (25 Dec 2026 UTC) from the sources listed at the end.

# MeltValue Nigeria page, "As of 24 December 2026 at 15:50 WAT": metal value per gram in naira at spot, before tax, margin or making charges.
_lg_w24, _lg_w22, _lg_w21, _lg_w18 = 163268, 149668, 142860, 122451
_lg_w_dec18 = 162035.85  # MeltValue daily history, 18 Dec 2026

# Naira per gram for 24 carat in Nigerian press reports: (date, figure, what the report says it is, report).
_lg_press = [("18 November 2026", 168500, "\"24-karat gold retail spot benchmark in Lagos\"", "Daily Times, citing Nairametrics market figures"),
             ("2 December 2026", 159100, "24 carat \"in the domestic market\", from \"market intelligence\"", "Nairametrics"),
             ("10 December 2026", 167809, "24 carat, the month's peak so far", "Nairametrics, 18 Dec"),
             ("16 December 2026", 160103, "24 carat, low before a rebound", "Nairametrics, 18 Dec"),
             ("18 December 2026", 164087, "24 carat \"around N164,087/g\"", "Nairametrics")]
_lg_press_rows = [[d, f"NGN {v:,.0f}", w, s] for d, v, w, s in _lg_press]
_lg_nm18 = 164087
_lg_gap18 = (_lg_nm18 / _lg_w_dec18 - 1) * 100

# Premium of 5% to 10% over spot charged by sellers in Lagos, Kano and Abuja markets (Nairametrics and Arise News, 14 Oct 2026; Daba Finance, Oct 2026).
_lg_p_lo, _lg_p_hi = 0.05, 0.10
_lg_rows = [[k, p, f"NGN {v:,.0f}", f"NGN {v * (1 + _lg_p_lo):,.0f} to NGN {v * (1 + _lg_p_hi):,.0f}"]
            for k, p, v in [("24 carat", "99.9%", _lg_w24), ("22 carat", "91.6%", _lg_w22), ("21 carat", "87.5%", _lg_w21), ("18 carat", "75.0%", _lg_w18)]]

# Example chain: a 10 g 21K chain at the 24 Dec 21K world value, with the 5% to 10% market premium (before any VAT or design charge).
_lg_chain_g = 10
_lg_chain = _lg_chain_g * _lg_w21

# Lagos gold markets named by Nairametrics (25 Oct 2025): (market, where, what traders there sell or do).
_lg_mkts = [("Allen Road and Alade Market", "Ikeja", "Allen Road is known as \"the Dollar Market\" for its currency trade; gold bar traders and jewellers work in nearby Alade Market. Some shops sell new gold, others buy old jewellery and resell it"),
            ("Aguda Shopping Complex", "Surulere, around Enitan Street, opposite the Mobil filling station", "Smaller jewellery and gold traders"),
            ("Egbeda Market", "Egbeda, on the Akowonjo Road and Idimu axis, Alimosho", "Known locally as a gold market, selling 18 carat and above"),
            ("Tejuosho Ultra Modern Shopping Complex", "Yaba, Ojuelegba to Yaba axis", "Built to replace the old Tejuosho Market after a major fire in 2007; jewellery stores in the complex and gold trade in the main market"),
            ("Popo Plaza", "Yaba, Lagos Mainland", "Jewellery and gold dealers selling chains, rings and bullion")]

guide("gold-rate-in-lagos-today", "Gold Rate in Lagos Today: Per Gram in Naira, 24K to 18K", "Gold rate in Lagos",
      "Gold rate in Lagos today per gram in naira: how Lagos sellers price gold, the 5% to 10% premium, Allen, Aguda, Egbeda and Yaba markets and the Lagos refinery.",
      "bill", 8, live("NGN", "Lagos") + featured("gold-rate-in-lagos-today") + f'''
<p><strong>Lagos has no traders' association that announces a daily gold rate: sellers start from the world price converted to naira and add their own premium. On 24 December 2026 the world value was about NGN {_lg_w24:,} a gram for 24 carat, NGN {_lg_w22:,} for 22 carat, NGN {_lg_w21:,} for 21 carat and NGN {_lg_w18:,} for 18 carat. Nigerian market reports put the premium charged by sellers in Lagos, Kano and Abuja at 5% to 10% above that.</strong> The live card above follows the world value in naira. Ask every Lagos seller for the karat, the weight in grams and the price per gram, and compare it with these figures.</p>

<h2>What a gram costs in Lagos, 24 December 2026</h2>
{tbl(["Karat", "Gold content", "World value per gram", "With a 5% to 10% market premium"], _lg_rows, "Gold per gram in naira for Lagos buyers, 24 December 2026, 15:50 WAT")}
<p class="sm">World value from MeltValue (24 December 2026, 15:50 WAT), the metal value at spot before tax, margin or making charges. Premium columns are our calculation using the 5% to 10% range reported by Nairametrics and Arise News on 14 October 2026.</p>
<p>The naira moves Lagos prices as much as the world price does. The local price is the world price per ounce multiplied by the dollar rate, as Daba Finance put it in October 2026, so a weaker naira raises the shop price even on a day the world price stands still. That is why a quote from last week, or one with no date, is no guide to today.</p>

<h2>The "Lagos gold price" in the news</h2>
<p>Nigerian business papers publish a daily naira figure for 24 carat gold, and these are often read as the Lagos rate. Recent figures:</p>
{tbl(["Date", "24 carat per gram", "What the report calls it", "Reported by"], _lg_press_rows, "Naira gold prices per gram reported in the Nigerian press, November and December 2026")}
<p>These figures track the world value closely. On 18 December Nairametrics quoted NGN {_lg_nm18:,}, only {_lg_gap18:.1f}% above MeltValue's world value for the same day (NGN {_lg_w_dec18:,.0f}), so they are not a survey of shop prices. Shop prices sit above them: the same reports say sellers in the main markets add 5% to 10%, and Nairametrics noted on 2 December 2026 that retail prices also carry premiums for labour intensive designs and for purity certification or assay costs.</p>

<h2>Where people buy gold in Lagos</h2>
<p>A Nairametrics guide to Lagos gold markets (25 October 2025) named five clusters of traders:</p>
{tbl(["Market", "Where", "What you find there"], _lg_mkts, "Lagos gold markets named by Nairametrics, October 2025")}
<p>Market traders negotiate, so compare several before you agree a price per gram. One Lagos retailer, Azarai, lists Balogun Market on Lagos Island among the city's gold trading places and describes buyers known as "Aboki" testers working in markets across Lagos and Abuja, who test and buy used gold and resell it at a margin (Azarai, April 2026). When you sell, the buyer's offer will be below the world value of the gold content, so work that value out first; <a href="/guides/how-to-buy-gold-in-nigeria/">how to buy and sell gold in Nigeria</a> covers the kinds of seller and buyer across the country.</p>

<h2>Dubai gold, Saudi gold and Italian gold in Lagos</h2>
<p>In Lagos shops and markets, gold is often sold by where it was made rather than by karat. Azarai, a Lagos jewellery retailer, explains the names this way (April 2026): "Dubai gold" and "Saudi gold" are mostly 21 or 22 carat, and "Italian gold" is usually 18 carat, stamped 750. None of these names is a purity standard: a "Dubai" chain can be 18, 21 or 22 carat. Since the karat sets the gold value, ask which karat a piece is and pay per gram for that karat. At the 24 December world value, a gram of 21 carat holds NGN {_lg_w21:,} of gold and a gram of 18 carat NGN {_lg_w18:,}, a difference of NGN {_lg_w21 - _lg_w18:,} a gram. <a href="/guides/21k-gold-explained/">21K gold explained</a> sets out the purity of the Gulf karat.</p>
{EX}
<p>A {_lg_chain_g} g 21 carat "Dubai" chain holds NGN {_lg_chain:,.0f} of gold at the 24 December world value. With the 5% to 10% market premium, a Lagos price of NGN {_lg_chain * (1 + _lg_p_lo):,.0f} to NGN {_lg_chain * (1 + _lg_p_hi):,.0f} covers the gold, and any design charge comes on top. If the same chain is offered as 18 carat, its gold is worth NGN {_lg_chain_g * _lg_w18:,.0f}, so the claimed karat matters more than the name of the city it came from.</p>

<h2>How Lagos traders test gold</h2>
<p>Nigeria has no national hallmarking office that we could find, and the stamp on a piece is the maker's claim. Traders interviewed by Nairametrics (October 2025) gave their own checks: an Aguda trader, Abdule Suliman, said a genuine piece usually carries a stamp such as "22K" or "18K" on the hook or clasp and that a piece without one is likely not real gold; a Tejuosho trader advised first time buyers to come with someone who knows gold, and said genuine gold feels heavy for its size, does not stick to a magnet, and does not leave a black or grey streak when rubbed on a rough surface. A Lagos jewellery designer, Uzoamaka Ezeugwa, warned that even hallmark stamps can be faked (News Central TV, 27 March 2025). A magnet or streak test can show a fake, but only an acid, electronic or X-ray test shows the karat; ask for one before you pay for a heavy piece, and see <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a>.</p>

<h2>Lagos gold refinery and bars on the Lagos exchange</h2>
<ul><li><strong>A refinery in Lagos.</strong> The Ministry of Solid Minerals Development announced on 13 January 2026 that a high purity gold refinery was operating in Lagos (Nairametrics, 14 January 2026). After the Northern Elders Forum said the federal government had sited it in Lagos unfairly, the ministry said on 18 January 2026 that the refinery is an initiative of Kian Smith, a fully privately owned mining company led by Nere Emiko, and that the government does not tell private companies where to locate (Premium Times, 19 January 2026; ThisDay, 20 January 2026).</li>
<li><strong>Gold bars on the Lagos Commodities and Futures Exchange.</strong> In January 2026 Kian Smith listed NGN 21 billion (USD 23 million) of gold bars on the LCFE with approval from the Securities and Exchange Commission: a first tranche of 100 kg in 1 kg bars that its managing director said are LBMA certified, insured and stored in vaults, tradable in fractions as small as 100 g (IntelliNews, 15 January 2026). This is a market for investors through brokers, not a shop price; <a href="/guides/how-to-understand-gold-futures/">how gold futures work</a> explains margin, expiry and the other exchange contracts priced off gold, and <a href="/guides/how-to-understand-gold-mining-stocks/">gold mining stocks vs gold</a> explains how shares in mining companies differ from owning the metal.</li></ul>
<p>Neither changes what a Lagos jeweller charges for a chain, which still follows the world price, the naira and the seller's premium. Rules differ across West Africa: in Ghana, gold from small-scale mines may be bought and sold only through the Ghana Gold Board or a dealer it licenses, as <a href="/guides/how-to-buy-gold-in-ghana/">how to buy gold in Ghana</a> explains.</p>

<h2>Large deals, cash and online sellers</h2>
<p>Gold is also sold through social media in Lagos and across Nigeria. A columnist writing in ThisDay (7 December 2026) used a reported NGN 1.5 billion sale by an Instagram gold seller to point to the rules that already apply: under section 2 of the Money Laundering (Prevention and Prohibition) Act, 2022, cash payments above NGN 5 million for an individual or NGN 10 million for a company are restricted, so large purchases go through banks. He also noted that the 15% royalty on gold concentrate is a mining charge and not a tax on every retail jewellery sale. VAT at 7.5% under the Nigeria Tax Act 2025 is covered on our <a href="/gold-price/ngn/">gold price in Nigeria</a> page. Before you pay a seller you have only met online, read <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a>.</p>
<p>Landing at Murtala Muhammed International Airport with gold bought abroad? <a href="/guides/bringing-gold-to-nigeria/">How much gold you can bring to Nigeria</a> covers the USD 300 passenger allowance and the USD 10,000 declaration the Lagos airport command has asked for.</p>''',
      faqs=[("What is the gold rate in Lagos today?", f"No Lagos body announces a daily rate. Sellers start from the world price in naira, which on 24 December 2026 was about NGN {_lg_w24:,} a gram for 24 carat, NGN {_lg_w22:,} for 22 carat, NGN {_lg_w21:,} for 21 carat and NGN {_lg_w18:,} for 18 carat, and market reports say they add 5% to 10%. The live card on this page shows the current figure."),
            ("Where is the gold market in Lagos?", "Gold traders cluster on Allen Road and in Alade Market in Ikeja, at the Aguda Shopping Complex in Surulere, in Egbeda Market, and at the Tejuosho complex and Popo Plaza in Yaba. A Lagos retailer also names Balogun Market on Lagos Island."),
            ("What is Dubai gold in Nigeria?", "It is gold jewellery made in Dubai, usually 21 or 22 carat, not a separate kind of gold. Italian gold is usually 18 carat and Saudi gold mostly 21 or 22 carat. Ask for the karat and pay per gram for that karat."),
            ("Is there a gold refinery in Lagos?", "Yes. The Ministry of Solid Minerals Development announced in January 2026 that a high purity gold refinery was operating in Lagos, and later said it belongs to Kian Smith, a privately owned company, not to the government.")],
      tools=[("/gold-price/ngn/", "Gold price in Nigeria"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("24K world value, 24 Dec 2026", f"NGN {_lg_w24:,}/g"), ("Market premium over spot", "5% to 10%"), ("Lagos refinery announced", "13 Jan 2026")],
      date="2026-12-25",
      sources=[("MeltValue: Gold price in Nigeria (24 December 2026, 15:50 WAT)", "https://meltvalue.com/ng/gold-price"),
               ("Nairametrics: Nigerian gold strikes past N164,000/g (18 December 2026)", "https://nairametrics.com/2026/12/18/nigerian-gold-strikes-past-n164000-g-amid-profit-taking-from-strong-dollar/"),
               ("Nairametrics: Nigerian gold falls to N159,100 per gram (2 December 2026)", "https://nairametrics.com/2026/12/02/nigerian-gold-falls-to-n159100-per-gram-amid-global-market-volatility/"),
               ("Daily Times: Gold prices fall below N170,000 per gram in Nigeria (18 November 2026)", "https://dailytimesng.com/gold-prices-fall-below-%E2%82%A6170000-per-gram-in-nigeria/"),
               ("Nairametrics: Nigeria gold holds steady at N178K/g despite strong naira (14 October 2026)", "https://nairametrics.com/2026/10/14/nigeria-gold-holds-steady-at-n178k-g-despite-strong-naira/"),
               ("Arise News: Nigeria's gold prices hold at N178,000 per gram (14 October 2026)", "https://www.arise.tv/nigerias-gold-prices-hold-at-n178000-per-gram-despite-currency-movements/"),
               ("Daba Finance via AllAfrica: Gold prices in Nigeria fall amid strong naira (October 2026)", "https://allafrica.com/stories/202610090032.html"),
               ("Nairametrics: Where to buy gold in Lagos, 5 markets every buyer should know (25 October 2025)", "https://nairametrics.com/2025/10/25/where-to-buy-gold-in-lagos-5-markets-every-buyer-should-know/2/"),
               ("Azarai: Dubai gold vs Italian gold vs Saudi gold in Nigeria (April 2026, retailer's guide)", "https://www.azarai.com/blogs/learn/dubai-gold-vs-italian-gold-vs-saudi-gold-nigeria"),
               ("News Central TV: Beware of fake gold, Uzoamaka Ezeugwa (27 March 2025)", "https://newscentraltv.com/beware-of-fake-gold-uzoamaka-ezeugwa-shares-tips-on-investing-wisely-in-jewellery/"),
               ("Nairametrics: Gold refinery starts in Lagos (14 January 2026)", "https://nairametrics.com/2026/01/14/gold-refinery-starts-in-lagos-as-600m-lithium-plant-nears-launch"),
               ("Premium Times: FG denies establishing gold refinery in Lagos (19 January 2026)", "https://www.premiumtimesng.com/news/top-news/850490-fg-denies-establishing-gold-refinery-in-lagos.html"),
               ("ThisDay: MSMD refutes Northern Elders Forum's claim on gold refinery location (20 January 2026)", "https://www.thisdaylive.com/2026/01/20/msmd-refutes-northern-elders-forums-claim-on-gold-refinery-location/"),
               ("IntelliNews: Kian Smith lists $23mn of LBMA-certified gold bars on the Lagos Commodities and Futures Exchange (15 January 2026)", "https://www.intellinews.com/kian-smith-lists-23mn-worth-of-lbma-certified-gold-bars-on-lagos-commodities-and-futures-exchange-420375/"),
               ("ThisDay: N1.5bn gold deal: who is watching Nigeria's online gold trade? (7 December 2026)", "https://thisdaylive.com/2026/12/07/n1-5bn-gold-deal-who-is-watching-nigerias-online-gold-trade")])
