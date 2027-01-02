_sa_steps = [
    ("Decide what you want to hold", "Choose between 21K or 22K jewellery, investment bars and coins of 99% purity or more, or a gold fund listed on the Saudi Exchange."),
    ("Check the VAT position", "Jewellery carries VAT at 15%. Investment metal of at least 99% purity that is tradable on the international bullion market can be zero rated under ZATCA's guideline."),
    ("Look up the day's rate", "Check the price per gram for the karat you want before you visit a shop, so you can compare quotes on the gold value."),
    ("Check the mark and the karat", "Gold offered for sale must carry the Kingdom's official mark or a registered mark showing its purity standard."),
    ("Get the making charge separately", "Ask for the gold weight, the rate per gram and the making charge as separate figures, then compare shops."),
    ("Ask for a full tax invoice", "VAT registered sellers must issue invoices through a compliant electronic system. Check that it shows weight, karat, price and VAT."),
    ("Keep the invoice", "You will need it for any purity complaint, for resale and to show what you paid."),
]


def _sa_dated():
    """Dated gold value per gram in riyals for the karats Saudi shops quote (A41, queue row 71), from the reference
    spot price and the dated exchange-rate snapshot; plain fallback without them. Gold value only, before making charge and VAT."""
    from registry import REF, REF_FX, ref_has, money_ref, ref_karat_g
    if not REF or not ref_has("SAR"):
        return '<p>For the current rate per gram by karat, see the <a href="/gold-price/sar/">gold price in Saudi Arabia</a> page.</p>'
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    fxd = REF_FX["updated"].strftime("%d %B %Y").lstrip("0")
    return (f'<p>At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}) and the exchange rate of {fxd}, '
            f'the gold value of a gram was {money_ref(ref_karat_g(21), "SAR")} for 21K, {money_ref(ref_karat_g(22), "SAR")} for 22K '
            f'and {money_ref(ref_karat_g(24), "SAR")} for 24K. Shop prices add a making charge and 15% VAT on jewellery. '
            'The <a href="/gold-price/sar/">gold price in Saudi Arabia</a> page shows the live rate.</p>')


def _sa_faq_price():
    from registry import REF, ref_has, money_ref, ref_karat_g
    base = "Saudi shops quote a rate per gram for each karat, set from the international gold price in riyals. 21K jewellery is priced at 87.5% of the 24K rate, before the making charge and 15% VAT."
    if not REF or not ref_has("SAR"):
        return base
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return base + f" At the spot price of {when}, a gram of 21K gold was worth {money_ref(ref_karat_g(21), 'SAR')} and a gram of 24K gold {money_ref(ref_karat_g(24), 'SAR')}."


guide("how-to-buy-gold-in-saudi-arabia", "Buying Gold in Saudi Arabia: 15% VAT, 21K Jewellery, Marks", "Buying gold in Saudi Arabia",
      "Buying gold in Saudi Arabia: 15% VAT on jewellery, zero rated 99% bars and coins under ZATCA rules, how 21K is priced, official marks and the invoice.",
      "karat", 9, live("SAR", "Saudi Arabia") + f'''
<p><strong>In Saudi Arabia, gold jewellery, most of it 21K, is sold by weight at the day's rate plus a making charge, and VAT at 15% is added. Investment bars and coins of at least 99% purity that are tradable on the international bullion market can be zero rated under ZATCA's rules.</strong> Buy pieces that carry an official purity mark, get the making charge as a separate figure, and keep the electronic tax invoice.</p>
''' + EX + f'''{_sa_dated()}

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _sa_steps)}</ol>

<h2>21K is the usual jewellery karat</h2>
<p>Most jewellery in Saudi shops is 21K, which is 87.5% pure gold. 22K and 18K are also sold, and bars and coins are usually 24K. Shops quote a separate rate per gram for each karat, so a 21K price and a 24K price are not directly comparable. Our <a href="/guides/21k-gold-explained/">21K gold guide</a> explains the alloy, and the <a href="/gold-price/21k/">21K gold price</a> page shows the current rate per gram. 21K is also the most traded karat in Egypt; see <a href="/guides/how-to-buy-gold-in-egypt/">how to buy gold in Egypt</a>.</p>
{tbl(["Karat", "Pure gold", "Gold per 10 g item", "Value of 1 g at our example price"], [
    ["24K", "99.9%", "about 10 g", money(g(24, "SAR"), "SAR")],
    ["22K", "91.6%", "9.16 g", money(g(22, "SAR"), "SAR")],
    ["21K", "87.5%", "8.75 g", money(g(21, "SAR"), "SAR")],
    ["18K", "75%", "7.5 g", money(g(18, "SAR"), "SAR")],
], "Gold content and example value per gram by karat in Saudi riyals")}
<p>The purity figures are the standard values listed on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page. To convert between karats, use the <a href="/tools/karat-purity-converter/">Karat and Purity Converter</a>.</p>

<h2>VAT on gold in Saudi Arabia</h2>
<p>ZATCA's <a href="https://zatca.gov.sa/en/HelpCenter/guidelines/Documents/Guideline-For-the-Investment-Metals-Sector-under-VAT-Provisions.pdf" rel="noopener">Guideline for the Investment Metals Sector under VAT Provisions</a> (Issue 2, May 2026) sets out the rules. In summary:</p>
<ul>
<li><strong>Investment metal.</strong> Gold, silver and platinum count as investment metal when supplied for investment, at a purity of not less than 99%, and in a form tradable on the international bullion market. Ingots, plates, wafers and minted coins for investment qualify.</li>
<li><strong>First supply.</strong> The first supply of qualifying metal by the producer or processor is zero rated.</li>
<li><strong>Later supplies.</strong> A later sale in the supply chain is zero rated only if the metal meets the investment metal definition, or if it is exported. Otherwise VAT is charged at the standard rate of 15%.</li>
<li><strong>Jewellery.</strong> Jewellery and other precious articles are generally not investment metal, even when gold is the main component, and their sale in the Kingdom carries VAT at 15%.</li>
</ul>
{tbl(["What you buy", "VAT in Saudi Arabia"], [
    ["Gold jewellery, 21K, 22K or 18K, including the making charge", "15% on the full price"],
    ["Bars, ingots, wafers or coins of 99% purity or more, tradable on the international bullion market, bought for investment", "0% (zero rated)"],
    ["Gold exported from the Kingdom by the seller", "0% (zero rated)"],
    ["A later sale of gold that does not meet the investment metal definition", "15%"],
], "Which gold purchases carry VAT in Saudi Arabia, from ZATCA's investment metals guideline")}
<p>ZATCA notes that the Arabic version of the guideline prevails over the English one. Check the current guideline on the ZATCA website, or ask a tax adviser, before relying on the zero rate for a particular bar or coin.</p>

<h2>Marks, purity and who regulates gold shops</h2>
<p>The Law of Precious Metals and Gemstones says gold products may not be sold or displayed unless they carry the Kingdom's official mark, and products must be marked according to their purity standard. According to the Ministry of Commerce, items for sale must carry the Kingdom's mark or a registered trademark, and a foreign fineness stamp is accepted when it shows an actual fineness that matches a Saudi legal standard.</p>
<p><a href="https://mc.gov.sa/en/mediacenter/News/Pages/16-10-25-02.aspx" rel="noopener">Amendments made by Cabinet Resolution No. 269</a> took effect on 11 October 2025. They moved licensing and supervision of manufacturing to the Ministry of Industry and Mineral Resources, left oversight of trade and shops with the Ministry of Commerce, and removed the tolerance of up to four karats that the legal standard had allowed. Advertisements must state the type, weight, fineness and price of each item.</p>
<p>When an inspector doubts an item's karat, the Ministry of Commerce says it takes a sample and tests it by fire assay under the standard SASO ISO 11426. Gulf News <a href="https://gulfnews.com/world/gulf/saudi/saudi-arabia-cracks-down-on-counterfeit-gold-up-to-2-year-jail-and-sr400000-fine-1.96781246" rel="noopener">reported in July 2023</a>, citing Ministry of Commerce sources, that selling counterfeit gold could lead to up to two years in prison, a fine of up to SAR 400,000, or both. That report predates the October 2025 amendments, so check the current penalties with the Ministry of Commerce. Our guide to <a href="/guides/gold-hallmarks-explained/">gold hallmarks</a> explains how fineness numbers work.</p>

<h2>How a jewellery price is built</h2>
<p>A jeweller multiplies the weight by the day's rate for that karat, adds a making charge for the design and work, then adds VAT. Making charges vary by shop and by piece, so ask for them separately. The example below uses a making charge of SAR 30 per gram only to show the method.</p>
{tbl(["Line", "Example 10 g 21K bracelet"], [
    ["Gold value: 10 g at the 21K rate", money(melt(10, 21, "SAR"), "SAR")],
    ["Making charge: 10 g at SAR 30 per gram", money(300, "SAR")],
    ["Subtotal", money(melt(10, 21, "SAR") + 300, "SAR")],
    ["VAT at 15%", money((melt(10, 21, "SAR") + 300) * 0.15, "SAR")],
    ["Total", money((melt(10, 21, "SAR") + 300) * 1.15, "SAR")],
], "Worked example of a 21K jewellery price in Saudi Arabia at our example price")}
<p>All figures are at our example price. The <a href="/tools/jewellery-price-calculator/">Jewellery Price Calculator</a> runs the same sum with today's rate, and our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> shows how to compare them as a percentage of the gold value.</p>

<h2>Where to buy gold in Saudi Arabia</h2>
<p><strong>Most gold in Saudi Arabia is bought in the city gold souqs, where many jewellers trade side by side, and in mall showrooms run by national and international chains. Every shop prices gold from the same national board rate per gram, so what differs between shops is the making charge and how far the board is rounded, not the gold rate.</strong> Souq shops will usually negotiate on the making charge, while mall prices are more often fixed, according to a House of Saud shopping guide (18 April 2026).</p>
{tbl(["City", "Gold market", "Where it is", "What to know"], [
    ["Riyadh", "Deerah (Dirah) Gold Souq", "Al Dirah district, beside Al Masmak Fortress", "The oldest and best known gold market in the capital (House of Saud); usual hours 9 am to 12 noon and 4 pm to 11 pm, closed at prayer times"],
    ["Riyadh", "Batha gold market", "Abi Ayoub Al-Ansari Street, Al Dirah district", "Next to Deerah; the Saudi Gazette counted more than 100 gold shops there in 2010"],
    ["Riyadh", "Taiba Markets (Aswaq Taiba)", "King Fahd Road and Olaya Street, north Riyadh", "One of the city's oldest shopping centres, with a large gold and jewellery section"],
    ["Jeddah", "Souq Qabel (Qabel Street)", "Al Balad, the historic district", "Opens with gold, diamond and jewellery shops; crossed by Souq Al Khasikiya (Al Madina, Sayidaty)"],
    ["Jeddah", "Mahmoud Saeed gold market", "Jeddah", "Home to one of the traders Arab News quoted in June 2026; the traders it quoted differed by about 3% on the 21K rate on the same day"],
    ["Both cities", "Mall showrooms", "Major malls", "Chains such as L'azurde, Al Romaizan, Damas, Malabar and Joyalukkas; usually higher making charges than the souqs (Life in Saudi Arabia)"],
], "Main places to buy gold jewellery in Riyadh and Jeddah")}
<p>Making charges are where shops differ most. Monitoring Money, a rate site, puts basic making charges at SAR 5 to 10 per gram with souq dealers and SAR 15 to 30 in modern showrooms; these ranges are that site's, not an official figure, so ask each shop for its own. Jeddah International Market had close to 100 gold and jewellery shops before a fire in October 2024 (Okaz), so check that a shop there has reopened before you go. City details, shop board rates and sample bills are on our <a href="/guides/gold-rate-in-riyadh-today/">gold rate in Riyadh</a> and <a href="/guides/gold-rate-in-jeddah-today/">gold rate in Jeddah</a> pages.</p>
<ul>
<li><strong>Bars and coins.</strong> Jewellers and bullion traders sell 24K bars and coins. A 1 oz bar contains 31.1035 g of pure gold, worth {money(OZT * g(24, "SAR"), "SAR")} at our example price, so a quote of {money(OZT * g(24, "SAR") * 1.03, "SAR")} is a premium of 3%. See <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a> and the <a href="/guides/gold-premium-over-spot/">premium over spot</a> guide.</li>
<li><strong>Gold funds.</strong> At least one exchange traded fund backed by physical gold bars trades on the Saudi Exchange (Tadawul), bought through a licensed broker. Read <a href="/guides/gold-etfs-explained/">gold ETFs explained</a> for how these funds work and what they cost.</li>
</ul>
<p>Whichever route you use, check that the seller holds a commercial registration for precious metals, which Ministry of Commerce inspectors verify in shop inspections. For checks on websites, see <a href="/guides/how-to-buy-gold-online-safely/">how to buy gold online safely</a>.</p>

<h2>The invoice you should get</h2>
<p>ZATCA's e-invoicing rules have applied since 4 December 2021: resident taxpayers must generate and store tax invoices through a compliant electronic system, and a second integration phase has been rolled out in waves since 1 January 2023. Check that your invoice names the seller and its VAT number and lists each item with its weight, karat, price, making charge and VAT. When you later sell gold to a shop, the October 2025 amendments require the shop to issue a special invoice showing your name, ID number and nationality, so take your ID with you. If you later fly out with your jewellery, gold, jewellery and cash worth SAR 40,000 or more together must be declared to customs, worn pieces included; see <a href="/guides/leaving-saudi-arabia-with-gold/">leaving Saudi Arabia with gold</a>. Saudi Gazette reported in October 2026 a Ministry of Commerce memo, issued under the Anti-Money Laundering Law, telling gold traders to verify customer identity for cash purchases or sales of SAR 50,000 or more, in one transaction or in related ones, using a national ID, a residency permit or a passport.</p>
<p>The <a href="/gold-price/sar/">gold price in Saudi riyals</a> page gives today's rate per gram and per ounce, also in Arabic as <a href="/ar/gold-price/sar/" hreflang="ar" lang="ar">سعر Gold اليوم في السعودية</a>, and the <a href="/guides/how-to-buy-gold-in-dubai/">Dubai buying guide</a> covers the market across the border. Neighbouring markets pay differently: in Kuwait a gold shop may not take cash at all and there is no VAT (<a href="/guides/how-to-buy-gold-in-kuwait/">how to buy gold in Kuwait</a>), while Oman charges 5% VAT on jewellery and requires card, cheque or transfer from OMR 5,000 (<a href="/guides/how-to-buy-gold-in-oman/">how to buy gold in Oman</a>). Qatar also has no VAT, bans cash only for payments above QAR 50,000, and since a ministry notice of 3 December 2026 requires the making charge on every item's tag (<a href="/guides/how-to-buy-gold-in-qatar/">how to buy gold in Qatar</a>). For personal investment decisions, speak to a licensed adviser.</p>''',
      faqs=[("Is there VAT on gold in Saudi Arabia?", "Yes. Gold jewellery carries VAT at 15%. Under ZATCA's investment metals guideline, gold of at least 99% purity that is tradable on the international bullion market and supplied for investment can be zero rated."),
            ("What karat is gold jewellery in Saudi Arabia?", "Most jewellery sold in Saudi Arabia is 21K, which is 87.5% pure gold. 22K and 18K jewellery is also sold, and investment bars and coins are usually 24K."),
            ("Do gold items in Saudi Arabia need a hallmark?", "Yes. The Law of Precious Metals and Gemstones says gold products may not be sold or displayed without the Kingdom's official mark or an accepted registered mark showing their purity standard."),
            ("What is the gold rate per gram in Saudi Arabia?", _sa_faq_price()),
            ("Can foreigners buy gold in Saudi Arabia?", "Yes. The rules on this page apply to every buyer: 15% VAT on jewellery, the official purity mark and the electronic tax invoice. For cash purchases or sales of SAR 50,000 or more, gold traders must check identity with a national ID, a residency permit or a passport, as Saudi Gazette reported in October 2026. Gold, jewellery and cash worth SAR 40,000 or more together must be declared to customs when you leave."),
            ("Where can I buy gold in Saudi Arabia?", "In the city gold souqs and in mall jewellery showrooms. In Riyadh the best known markets are the Deerah Gold Souq and the Batha gold market in Al Dirah district, and Taiba Markets in the north; in Jeddah, Souq Qabel in Al Balad and the Mahmoud Saeed gold market. Every shop uses the same national board rate per gram, so compare the making charge, which souq shops usually negotiate and mall showrooms usually do not."),
            ("Do I need ID to sell gold in Saudi Arabia?", "Yes. Since amendments that took effect on 11 October 2025, a shop buying gold from an individual must issue a special invoice that records the seller's name, ID number and nationality.")],
      tools=[("/gold-price/sar/", "Gold price in Saudi riyals"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("VAT on jewellery", "15%"), ("Investment metal purity", "99% or more"), ("Common jewellery karat", "21K, 87.5% gold")],
      sources=[("ZATCA, Guideline for the Investment Metals Sector under VAT Provisions, Issue 2, May 2026", "https://zatca.gov.sa/en/HelpCenter/guidelines/Documents/Guideline-For-the-Investment-Metals-Sector-under-VAT-Provisions.pdf"),
               ("Ministry of Commerce, amendments to the Precious Metals and Gemstones Law effective 11 October 2025", "https://mc.gov.sa/en/mediacenter/News/Pages/16-10-25-02.aspx"),
               ("Gulf News, counterfeit gold penalties of up to 2 years and SR400,000, 4 July 2023", "https://gulfnews.com/world/gulf/saudi/saudi-arabia-cracks-down-on-counterfeit-gold-up-to-2-year-jail-and-sr400000-fine-1.96781246"),
               ("House of Saud: Buying Gold in Saudi Arabia: Souqs, Prices and Tips (18 April 2026; Deerah and Batha, souq and mall making charges)", "https://houseofsaud.com/saudi-gold-shopping/"),
               ("Life in Saudi Arabia: 8 shops and markets to buy gold in Riyadh (2015, updated 10 March 2024)", "https://lifeinsaudiarabia.net/where-to-buy-gold-in-riyad/"),
               ("Saudi Gazette via Zawya: Gold loses luster in Riyadh market (16 January 2010; Batha, over 100 shops)", "https://www.zawya.com/en/business/gold-loses-luster-in-riyadh-market-auwakgrt"),
               ("Al Madina: شارع قابل بجدة .. وجهة عشاق الأناقة (5 June 2021)", "https://www.al-madina.com/ampArticle/734603"),
               ("Sayidaty: أهم أسواق ومطاعم منطقة جدة التاريخية (21 July 2024)", "https://www.sayidaty.net/node/1789756"),
               ("Arab News: Demand holds steady despite rising gold prices (Jeddah, 1 June 2026)", "https://www.arabnews.pk/node/2645658"),
               ("Monitoring Money: Jeddah gold rate today (read 23 December 2026, undated; making charge ranges)", "https://www.monitoring-money.com/gold-rate-today/saudi-arabia/jeddah"),
               ("Okaz: خبير ذهب يتوقع خسائر كبيرة لمحلات الذهب في حريق سوق جدة (2 October 2024)", "https://www.okaz.com.sa/news/local/2171014"),
               ("Saudi Gazette, identity checks for gold deals of SR50,000 or more, 6 October 2026", "https://saudigazette.com.sa/article/665175/saudi-arabia/commerce-ministry-to-gold-traders-verify-buyer-identity-for-transactions-exceeding-sr50000")],
      howto=_sa_steps, date="2026-12-08", updated="2026-12-30", cat="howto")
