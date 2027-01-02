_eg_steps = [
    ("Check today's price for your karat", "Shops quote a price per gram for 24, 21 and 18 karat. Most local prices are quoted for 21 karat."),
    ("Ask for the making charge per gram", "The masna'eya is added to the gold value and varies by shop and by piece. Ask for it as a figure per gram before you choose."),
    ("Check the stamp", "Gold must be tested and stamped by the state assay authority before sale. Look for the stamp and, on newer pieces, the laser mark."),
    ("Weigh the piece in front of you", "Watch it weighed on the shop's scale and note the weight in grams."),
    ("Ask for a detailed invoice", "The invoice should show karat, weight, price per gram, making charge and VAT, and the shop's details."),
    ("Keep the invoice for resale", "Buyers look at the karat, weight and stamp, and the invoice proves what you paid."),
]

_g21 = g(21, "EGP")
_w, _mk = 10, 250
_gold = _w * _g21
_make = _w * _mk
_vat = _make * 0.14

guide("how-to-buy-gold-in-egypt", "How to buy gold in Egypt: karats, stamps and making charges", "Buy gold in Egypt",
      "How to buy gold in Egypt: 21 karat prices, the masna'eya making charge, 14% VAT on workmanship only, the state stamp, the gold pound and what to ask for.",
      "bill", 8, EX + f'''
<p><strong>In Egypt, gold jewellery is priced as the day's price per gram for its karat, usually 21 karat, plus a making charge per gram called the masna'eya, plus 14% VAT on the making charge only, not on the gold.</strong> Every piece must be tested and stamped by the state assay authority before it can be sold, so check the stamp and ask for an invoice showing weight, karat and each charge.</p>
{live("EGP", "Egypt")}

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _eg_steps)}</ol>

<h2>Which karats are sold in Egypt?</h2>
<p>Egyptian shops sell 24, 21 and 18 karat gold. Twenty one karat, which is 87.5% gold, is the most traded grade, and most local prices are quoted for it. Eighteen karat is 75% gold. Our guide to <a href="/guides/21k-gold-explained/">21K gold</a> explains why it is the standard in Egypt and the Gulf, and the live <a href="/gold-price/egp/">gold price in Egyptian pounds</a> shows today's rate for each karat, and the same rates are on our <a href="/ar/gold-price/egp/" hreflang="ar">Arabic page for Egypt</a>.</p>
<p>Local prices follow the international gold price and the exchange rate. Ahram Online has reported that any move in international prices directly affects the domestic market, and that after the pound was floated in November 2016, the price of 21 karat rose from LE245 to LE630 per gram.</p>

<h2>How a gold bill is worked out</h2>
<p>A jewellery bill has three parts. The table uses our <strong>example</strong> gold price and an <strong>example</strong> making charge of EGP {_mk} per gram for a 10 g, 21 karat bracelet.</p>
{tbl(["Part of the bill", "How it is worked out", "Example amount"], [
    ["Gold value", f"10 g × {money(_g21, 'EGP')} per gram of 21 karat", money(_gold, "EGP")],
    ["Making charge (masna'eya)", f"10 g × EGP {_mk} per gram", money(_make, "EGP")],
    ["VAT", "14% of the making charge only", money(_vat, "EGP")],
    ["Total", "Gold value + making charge + VAT", money(_gold + _make + _vat, "EGP")],
], "Example bill for a 10 g 21 karat bracelet in Egypt")}
<p>Ask for the making charge before you choose a piece, because it varies widely. In February 2026, Al Manassa reported that jewellers had cut making charges by 20% to 30% as buyers turned to bullion, with a shop owner in Cairo's Al-Sagha market quoting EGP 190 to 250 per gram for 21 karat and EGP 250 to 300 for 18 karat; the head of the Gold and Jewellery Division of the Federation of Egyptian Chambers of Commerce put bullion at about 70% of gold demand. Sada Elbalad's English service reported in December 2026 that some large gold companies had raised their charges in June 2026 by EGP 30 per gram for 21 karat and EGP 50 for 18 karat. Earlier, in March 2025, Ahram Online reported about LE650 per gram for imported Italian pieces and about LE80 per gram for used gold. Rebuild any quote yourself with the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and see <a href="/guides/gold-making-charges-explained/">making charges explained</a> for how shops set them.</p>

<h2>VAT on gold in Egypt</h2>
<p>An Egyptian Tax Authority circular reported in June 2026 confirms that the 14% VAT is calculated only on the total making charges, not on the total price of the jewellery. The same circular raised the average making charges used for tax purposes by 10% from 1 July 2026 to the end of June 2027.</p>
{tbl(["Karat", "Average making charge for VAT purposes, July 2026 to June 2027", "Note"], [
    ["21 karat", "LE64.41 per gram, before VAT", "A tax accounting average, not a shop price"],
    ["18 karat", "About LE96.64 per gram, before VAT", "A tax accounting average, not a shop price"],
], "Egyptian Tax Authority average making charges for VAT")}
<p>Egypt Independent notes that these averages do not necessarily match what retailers charge. The VAT on your bill is worked out on the making charge the shop actually applies.</p>

<h2>Check the stamp</h2>
<p>Egypt's assay and weights authority, part of the Ministry of Supply and Internal Trade, tests gold and stamps it before it can be sold. The stamp shows the purity and confirms the piece has passed through the regulated system. In January 2022 the ministry announced a laser stamp carrying a QR code with the karat, weight and producer, to run alongside the traditional stamp and then replace it, and pieces stamped earlier remain valid. In October 2025 the authority's X-ray gold testing laboratory was accredited, which allows purity checks without damaging a piece.</p>
<p>Egyptian Streets reported in May 2026 that stamps can now be copied, so a stamp alone is not proof. Buy from licensed shops, ask for a detailed invoice, and have a piece tested if you are unsure. Our guide to <a href="/guides/how-to-tell-if-gold-is-real/">telling if gold is real</a> covers the tests.</p>

<h2>The gold pound and bars</h2>
<p>The Egyptian gold pound (geneih dahab) is a coin of 8 g of 21 karat gold, and its price follows its gold content: Ahram Online reported a 21 karat gold pound at LE34,320 when 21 karat was LE4,290 per gram, exactly eight times the gram price. Egypt Independent's price lists also cover gold bars of 2.5, 5, 10, 20, 50 and 100 g and 1 oz. For investment funds, Egypt's first gold fund, supervised by the Financial Regulatory Authority, launched in 2023 with certificates from EGP 10 available at post offices. For the risks of different routes, read <a href="/guides/how-to-buy-physical-gold/">how to buy physical gold</a> and <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a>.</p>

<h2>Bringing gold into Egypt</h2>
<p>Egypt let travellers bring in gold free of customs duty from May 2023, and that exemption ended on 10 May 2024, with personal jewellery carried by passengers remaining exempt. These rules have changed more than once, so check with the Egyptian Customs Authority before you travel. Our guide to <a href="/guides/how-to-declare-gold-at-customs/">declaring gold at customs</a> explains the process.</p>''',
      faqs=[("What karat gold is most common in Egypt?", "21 karat, which is 87.5% gold. Most local prices are quoted for 21 karat, and shops also sell 24 and 18 karat."),
            ("Is VAT charged on gold in Egypt?", "VAT at 14% is charged on the making charge (masna'eya) only, not on the value of the gold, according to an Egyptian Tax Authority circular reported in June 2026."),
            ("How much does a gold pound weigh in Egypt?", "The Egyptian gold pound weighs 8 g of 21 karat gold, and its price follows the price of 8 g of 21 karat."),
            ("How do I know Egyptian gold is genuine?", "Gold must be tested and stamped by the state assay authority before sale. Check for the stamp, ask for a detailed invoice, and have a piece tested if you are unsure, because stamps can be copied."),
            ("What is the masna'eya on gold in Egypt?", "It is the making charge, added per gram on top of the gold value. It varies by shop and design; Al Manassa reported EGP 190 to 250 per gram for 21 karat and EGP 250 to 300 for 18 karat in February 2026.")],
      tools=[("/gold-price/egp/", "Gold price in Egyptian pounds"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("Main karat", "21K (87.5%)"), ("VAT", "14% of making charge"), ("Gold pound", "8 g of 21K")],
      howto=_eg_steps, date="2026-12-11", updated="2026-12-25", cat="howto",
      sources=[("Al Manassa: Gold bullion rush forces Egypt's jewelers to cut making charges (5 February 2026)", "https://manassa.news/en/news/30162"),
               ("Sada Elbalad (SEE News): Arab gold markets face making-charge row amid falling prices (2 December 2026)", "https://see.news/arab-gold-markets-face-making-charge-row-amid-falling-prices"),
               ("Egypt Independent: Egyptian Tax Authority increases average making charges for gold and silver by 10% (June 2026)", "https://www.egyptindependent.com/egyptian-tax-authority-increases-average-making-charges-for-gold-and-silver-by-10-starting-july/"),
               ("Ahram Online: gold prices, making charges and the gold pound (March 2025)", "https://english.ahram.org.eg/News/543619.aspx"),
               ("Ahram Weekly: New security for gold (January 2022)", "https://english.ahram.org.eg/NewsContentP/50/456564/AlAhram-Weekly/New-security-for-gold.aspx"),
               ("Daily News Egypt: Supply ministry to upgrade gold stamping systems (August 2026)", "https://www.dailynewsegypt.com/2026/08/10/egypts-supply-ministry-to-upgrade-gold-stamping-systems-with-modern-technology-to-tighten-market-regulation/"),
               ("Zawya: Egypt accredits first X-ray gold testing lab in Africa and the Middle East", "https://www.zawya.com/en/economy/north-africa/egypt-accredits-1st-x-ray-gold-testing-lab-in-africa-middle-east-scls1g1z"),
               ("Egyptian Streets: Egypt's gold boom makes fakes harder to spot (May 2026)", "https://egyptianstreets.com/2026/05/04/egypts-gold-boom-makes-fakes-harder-to-spot/"),
               ("Egypt Independent: customs duty returns on travellers' gold (May 2024)", "https://www.egyptindependent.com/?p=2773848"),
               ("Egypt Independent: gold and bullion prices (August 2024)", "https://egyptindependent.com/global-gold-prices-retreat-on-friday"),
               ("Scene Now: Egypt's first gold investment fund (May 2023)", "https://scenenow.com/buzz/egypt-s-first-gold-investment-fund-has-certificates-starting-at-egp-10")])
