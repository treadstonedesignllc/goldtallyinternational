# Nairobi gold rate page (A44, 24 Dec 2026 UTC, expansion-plan A44 queue item 18). Every figure below was read in this run (24 Dec 2026 UTC) from the sources listed at the end.

# Per gram rates in Kenyan shillings shown by rate sites on 24 Dec 2026 (Golden Kenya Gigiri row is 23 Dec): (site, time, 24K, 22K, 18K or None).
_nb_sites = [("MeltValue (Kenya page)", "24 Dec 2026, 8:58 pm EAT", 15173, 13909, 11380),
             ("GoldPriceZ (Kenya per gram)", "24 Dec 2026, 8:58 pm EAT", 15172.43, 13908.06, 11379.32),
             ("150Currency (Kenya)", "24 Dec 2026, 8:50 pm Nairobi time", 15164.98, 13891.12, 11373.74),
             ("Golden Kenya (Gigiri, Nairobi)", "23 Dec 2026 row", 15321.24, 14044.47, None),
             ("Policybazaar (Kenya)", "24 Dec 2026, no time given", 15337, 14059, 11503)]
_nb_w24, _nb_w22, _nb_w18 = 15173, 13909, 11380
_nb_rows = [[s, t, f"KES {a:,.0f}", f"KES {b:,.0f}", f"KES {c:,.0f}" if c else "not listed", f"{b / a * 100:.1f}%", f"{(a / _nb_w24 - 1) * 100:+.1f}%"] for s, t, a, b, c in _nb_sites]
_nb_hi = max(a for _, _, a, _, _ in _nb_sites)
_nb_spread = (_nb_hi / min(a for _, _, a, _, _ in _nb_sites) - 1) * 100
# A bar seller's "Gold prices in Nairobi" page (last modified 20 Nov 2026) quoted a recent range per gram.
_nb_old_lo, _nb_old_hi = 19041, 19609

# Example ring: a 4 g 18K band at the MeltValue 24 Dec 18K figure, 16% VAT on the gold value only (assumption for the example).
_nb_ring_g = 4
_nb_ring_gold = _nb_ring_g * _nb_w18
_nb_ring_vat = _nb_ring_gold * 0.16

# Fake gold cases in and around Nairobi reported in the press: (when, what happened, loss or haul, source).
_nb_cases = [("September 2021", "A Guinean national agreed to sell 44.45 kg at US$39.70 a gram, to be shipped through JKIA; the dealer sent river pebbles", "Not stated", "GI-TOC Risk Bulletin 24, 2022"),
             ("January 2021 to March 2022", "18 fake gold incidents in Kenya and Uganda", "About US$25 million lost", "GI-TOC Risk Bulletin 24, 2022"),
             ("December 2025", "A US commodities trader offered 150 kg (50 kg first) by dealers working from a Kilimani apartment that the DCI raided", "Sh37 million", "The Standard"),
             ("April 2026", "A Dubai-based Australian working for a UAE gold importer", "Sh78 million", "The Standard, 10 Apr 2026"),
             ("1 October 2026", "13 arrested, including three Administration Police officers, after escorting a US client from JKIA to a hideout on Mombasa Road", "65 fake gold bars and US$750,000 in fake notes seized", "Kenyans.co.ke, 1 Oct 2026")]

guide("gold-rate-in-nairobi-today", "Gold Rate in Nairobi Today: Per Gram in Kenyan Shillings", "Gold rate in Nairobi",
      "Gold rate in Nairobi today per gram in shillings: why the city has no board rate, the Eastleigh gold souk, CBD jewellers, 16% VAT and Nairobi fake gold scams.",
      "bill", 8, live("KES", "Nairobi") + featured("gold-rate-in-nairobi-today") + f'''
<p><strong>Nairobi has no association or market board that publishes a daily gold rate, so the "gold rate in Nairobi" on rate sites is the world price converted to shillings. On 24 December 2026 that came to about KES {_nb_w24:,} a gram for 24 carat, KES {_nb_w22:,} for 22 carat and KES {_nb_w18:,} for 18 carat, before 16% VAT, making charges and the shop's margin.</strong> The live card above follows the same world value. Nairobi jewellers price each piece themselves, so ask for the weight, karat and price per gram on every quote and compare it with these figures.</p>

<h2>What Nairobi rate sites showed on 24 December 2026</h2>
<p>Unlike Colombo, Jaipur or Karachi, where traders' bodies announce a rate, Kenya's gold trade has no body that sets one. Every Nairobi rate list we checked is a conversion of the world price:</p>
{tbl(["Site", "Time of reading", "24 carat per gram", "22 carat per gram", "18 carat per gram", "22K as a share of 24K", "24K vs MeltValue"], _nb_rows, "Gold rates per gram in Kenyan shillings shown for Nairobi and Kenya, December 2026")}
<p class="sm">Share and difference columns are our calculation from the figures each site showed.</p>
<p>Two things show these are conversions, not shop prices. Every list puts 22 carat at exactly 91.7% of 24 carat, the gold content of 916 gold, while the trade boards on our <a href="/guides/gold-rate-in-colombo-today/">Colombo</a> and <a href="/guides/gold-rate-in-jaipur-today/">Jaipur</a> pages drift above it. And the five lists sit within {_nb_spread:.1f}% of each other, the gap you would expect from different update times and exchange rates. Golden Kenya even publishes area pages such as Gigiri and Kayole, but says its figures are for information only, based on industry reports and news, with no shops named.</p>
<p>Check the date on any Nairobi price you are shown. A bar seller's "gold prices in Nairobi" page, last modified on 20 November 2026 and with a footer address in Kampala, Uganda, showed no live table and quoted a "recent range" of KES {_nb_old_lo:,} to KES {_nb_old_hi:,} a gram, {(_nb_old_lo / _nb_w24 - 1) * 100:.0f}% to {(_nb_old_hi / _nb_w24 - 1) * 100:.0f}% above the 24 December world value. A price from a past peak, or with no date, tells you nothing about today.</p>

<h2>Eastleigh's gold souk</h2>
<p>Nairobi's largest dedicated gold market is the <strong>Gold Souk on the ground floor of BBS Mall in Eastleigh</strong>, opened on Saturday 8 February 2025 by Mining Cabinet Secretary Hassan Joho (The Standard, 9 February 2025; Citizen Digital, 10 February 2025). The mall's chief executive, Munir Sheikh Ahmed, called it the first fully integrated gold souk in East and Central Africa and said buyers no longer needed to travel to Dubai for quality gold; he also said the aim was to set up gold processing in Nairobi instead of exporting raw gold to Dubai (Eastleigh Voice). Eastleigh North MCA Ahmedkhadar Dabar said it was the only gold market where wholesale and retail buyers could buy under one roof. At the opening, Joho told the traders to get proper licences for their trade, operate within the law and pay their taxes.</p>
<p>The souk sits in one of Kenya's busiest trading districts. Omar Ibrahim Hussein, secretary general of the Eastleigh Business District Association, put Eastleigh at more than 25,000 shops and over 70 malls, from First Avenue to 12th Street (The Star, 28 July 2026). If you compare a souk quote with a Dubai price, compare the same karat: <a href="/guides/21k-gold-explained/">21K gold explained</a> and <a href="/guides/what-is-916-gold/">what 916 gold means</a> set out the gold content of the two Gulf karats.</p>

<h2>CBD jewellers, malls and goldsmiths</h2>
<p>Outside Eastleigh, Nairobi's established jewellers cluster in the CBD (River Road, Kaunda Street, Standard Street and Kenyatta Avenue) and in malls and plazas in Westlands, Parklands (Diamond Plaza), Hurlingham (Yaya Centre), Lavington and along Thika Road and Ngong Road, according to a March 2026 list of Nairobi ring shops by the wedding site Harusi Hub. The same list gives asking prices: 9 carat rings from about KES 15,000 to KES 30,000, plain 14 carat bands from KES 25,000 to KES 80,000, and 18 carat rings from KES 60,000 to more than KES 200,000. Small workshop goldsmiths also work in the CBD; Business Daily profiled Peter Munyoki, who has made rings set with tanzanite, ruby and garnet in a small room on Kirinyaga Road.</p>
{EX}
<p>Why an 18 carat band starts near KES 60,000: a {_nb_ring_g} g 18 carat band holds KES {_nb_ring_gold:,.0f} of gold at the 24 December world value. If a VAT registered shop charged 16% VAT on that gold value alone, the price would be KES {_nb_ring_gold + _nb_ring_vat:,.0f} before any making charge or margin, and VAT is also due on those. No Nairobi trade body publishes a standard making charge, so compare shops on the price per gram of the finished piece; <a href="/guides/gold-making-charges-explained/">gold making charges explained</a> shows how to split a quote into gold, labour and margin.</p>

<h2>Taxes and licences in Nairobi</h2>
<ul><li><strong>VAT of 16%</strong> applies when the seller is VAT registered: Kenya's VAT Act names no exemption or zero rate for gold or jewellery sold in Kenya. The law and the current schedules are set out on our <a href="/gold-price/kes/">gold price in Kenya</a> page.</li>
<li><strong>A dealer needs a mineral dealer's licence or permit</strong> under the Mining Act 2016. Since April 2024 the Ministry of Mining accepts licence applications only through its online mining cadastre portal, not on paper (Kenyans.co.ke, 18 April 2024, quoting Principal Secretary Elijah Mwangi). Licences expire on 31 December of the year they are issued and renewal must start before 30 November (Kenya Times, 2 November 2025), so a licence shown to you in January should carry the current year.</li>
<li><strong>Bars and raw gold are not jewellery.</strong> A buyer of bars or nuggets is dealing in a mineral, which is where Nairobi's fraud cases happen (below).</li></ul>
<p>For the licence fees for jewellers and dealers, the KES 5 million VAT registration rule and the gold ETF on the Nairobi Securities Exchange, see <a href="/guides/how-to-buy-gold-in-kenya/">how to buy gold in Kenya</a>.</p>

<h2>Fake gold deals in Nairobi</h2>
<p>Nairobi is the regional centre of a fraud that targets foreign buyers with gold offered below the world price. Kenya Chamber of Mines chairman CP Mwangi said what people buy on the streets is brass, which once cooked looks like gold (GI-TOC, 2022), and that some fakes are gold plated so that unless you cut through, you will think it is gold (The Star, 15 May 2019). Cases reported in the press:</p>
{tbl(["When", "What happened", "Loss or haul", "Reported by"], _nb_cases, "Fake gold cases in and around Nairobi reported in the press")}
<p>The pattern repeats: an online introduction, a seller with licences and export papers, a meeting at a house or apartment in an upmarket area such as Kilimani, samples that may be real gold, and then payments to people presented as officials "to facilitate the deal" before the consignment is released. The GI-TOC bulletin describes fixers posing as revenue officers and INTERPOL agents, and forged export permits and laboratory reports. The Chamber of Mines' advice is to buy only from licensed dealers, pay nothing before the whole lot has been tested in a government laboratory, and go to the laboratory with the seller (The Star, 15 May 2019). Ghana is another common setting for these offers, and there foreigners may buy small-scale gold only through the Ghana Gold Board; see <a href="/guides/how-to-buy-gold-in-ghana/">how to buy gold in Ghana</a>. Our guide to <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a> lists the warning signs; for jewellery, see <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a>.</p>

<h2>Testing and hallmarks</h2>
<p>None of the Kenyan sources we checked names a hallmarking office or a compulsory hallmark for jewellery, and the advice from the trade is to buy gold that comes with a test certificate stating the karat and weight (The Star, 27 June 2024). In 2019 the Chamber of Mines said a government laboratory had acquired an X-ray spectrometer for testing gold, and asked for a gold refinery accredited by the LBMA (The Star, 15 May 2019). Read any stamp on a piece with <a href="/guides/gold-hallmarks-explained/">gold stamps and hallmarks explained</a>, and ask the shop to write the karat and weight on the receipt.</p>

<h2>What is changing in Kenya's gold trade</h2>
<p>President William Ruto signed the Central Bank of Kenya (Amendment) Act, 2026 on 6 July 2026, allowing the Central Bank to buy, sell, import, export and hold gold as part of its reserves (Kenyans.co.ke, 7 July 2026). Speaking in Kisumu on 14 September 2026 he said the Central Bank would get first priority in buying locally mined and processed gold, that exporting gold not processed and sold through approved government channels would be made illegal, and that three refineries were planned, in the Kakamega gold region and in Nairobi (Nairametrics and Business Daily, 15 September 2026). No date for the export ban has been published. For now, these plans do not change shop prices in Nairobi, which still follow the world price and the shilling.</p>
<p>Flying into JKIA with jewellery bought abroad? See <a href="/guides/bringing-gold-to-kenya/">how much gold you can bring to Kenya</a> for the allowance, the Red Channel and the duty on new pieces and bars.</p>''',
      faqs=[("What is the gold rate in Nairobi today?", f"Nairobi has no official or trade board rate, so rate sites convert the world price to shillings. On 24 December 2026 that was about KES {_nb_w24:,} a gram for 24 carat, KES {_nb_w22:,} for 22 carat and KES {_nb_w18:,} for 18 carat, before 16% VAT, making charges and margin. The live card on this page shows the current figure."),
            ("Where is the gold market in Nairobi?", "The largest is the Gold Souk on the ground floor of BBS Mall in Eastleigh, opened in February 2025. Established jewellers also trade in the CBD, on River Road, Kaunda Street, Standard Street and Kenyatta Avenue, and in malls in Westlands, Parklands and Hurlingham."),
            ("Is it safe to buy gold bars in Nairobi from a private seller?", "Kenyan police and the Kenya Chamber of Mines have warned for years about fake gold deals that target foreign buyers in Nairobi. Buy only from a licensed dealer, pay nothing before the whole lot is tested at a government laboratory, and treat any price below the world price as a warning sign."),
            ("Is there VAT on gold jewellery in Nairobi?", "Yes, when the seller is VAT registered. Kenya's general VAT rate is 16% and the VAT Act lists no exemption for gold or jewellery, so VAT applies to the gold value and the making charge.")],
      tools=[("/gold-price/kes/", "Gold price in Kenya"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("24K world value, 24 Dec 2026", f"KES {_nb_w24:,}/g"), ("VAT on jewellery", "16%"), ("Eastleigh Gold Souk opened", "8 Feb 2025")],
      date="2026-12-24",
      sources=[("MeltValue: Gold price in Kenya (24 December 2026, 8:58 pm EAT)", "https://meltvalue.com/ke/gold-price"),
               ("GoldPriceZ: Gold price per gram in Kenya (24 December 2026, 8:58 pm Nairobi time)", "https://goldpricez.com/ke/gram"),
               ("150Currency: Gold price in Kenya (24 December 2026, 8:50 pm Nairobi time)", "https://www.150currency.com/gold-price/kenya/"),
               ("Golden Kenya: Gold price in Gigiri, Nairobi (24 November to 23 December 2026)", "https://www.goldenkenya.com/price-lists/jewellery/gold/nairobi/gigiri/"),
               ("Policybazaar: Gold rate in Kenya (24 December 2026)", "https://www.policybazaar.com/gold-rate/kenya/"),
               ("Buy Gold Bars Africa: Gold prices in Nairobi (modified 20 November 2026)", "https://www.buygoldbarsafrica.com/gold-prices-in-nairobi/"),
               ("The Standard: Joho to gold dealers: obtain proper licenses for your trade (9 February 2025)", "https://thestandard.ke/business/amp/nairobi/article/2001511382/joho-to-gold-dealers-obtain-proper-licenses-for-your-trade"),
               ("Citizen Digital: BBS Mall unveils largest Gold Souk in East and Central Africa (10 February 2025)", "https://citizen.digital/news/bbs-mall-unveils-largest-gold-souk-in-east-and-central-africa-n354989"),
               ("Eastleigh Voice: Eastleigh's BBS Mall unveils Africa's largest gold souk in grand ceremony", "https://eastleighvoice.co.ke/headlines/113274/eastleigh-s-bbs-mall-unveils-africa-s-largest-gold-souk-in-grand-ceremony?amp=1"),
               ("The Star: Inside Eastleigh business hub that never sleeps (28 July 2026)", "https://the-star.co.ke/news/big-read/2026-07-28-25000-shops-70-malls-inside-eastleighs-billion-shilling-economy"),
               ("Harusi Hub: Best places to buy wedding rings in Nairobi, 2026 guide (16 March 2026)", "https://blog.harusihub.com/post/best-wedding-rings-nairobi/"),
               ("Business Daily: How the goldsmith family of Kirinyaga Road struck it rich", "https://www.businessdailyafrica.com/bd/corporate/enterprise/how-the-goldsmith-family-of-kirinyaga-road-struck-it-rich--2088476"),
               ("Kenyans.co.ke: Mining Ministry phases out manual license registration (18 April 2024)", "https://www.kenyans.co.ke/news/99826-mining-ministry-phases-out-manual-license-registrations"),
               ("Kenya Times: Step-by-step guide to register as a mineral dealer in Kenya (2 November 2025)", "https://thekenyatimes.com/climate/environment-climate/step-by-step-guide-to-register-as-a-mineral-dealer-in-kenya/"),
               ("Global Initiative Against Transnational Organized Crime: Fake-gold scams in East Africa, Risk Bulletin 24 (March to April 2022)", "https://riskbulletins.globalinitiative.net/esa-obs-024/02-fake-gold-scams-in-east-africa.html"),
               ("The Standard: Inside Kilimani's Sh37m gold scam", "https://www.standardmedia.co.ke/business/national/article/2001539589/inside-kilimanis-sh37m-gold-scam"),
               ("The Standard: Dubai-based Australian loses Sh78 million in Nairobi fake gold scam (10 April 2026)", "https://standardmedia.co.ke/business/national/article/2001544987/dubai-based-australian-loses-sh78-million-in-nairobi-fake-gold-scam"),
               ("Kenyans.co.ke: DCI arrests 13 suspects in international fake gold and dollar syndicate (1 October 2026)", "https://www.kenyans.co.ke/news/127521-dci-arrests-13-suspects-international-fake-gold-and-dollar-syndicate"),
               ("The Star: Why gold scammers thrive in Kenya (15 May 2019, Kenya Chamber of Mines)", "https://www.the-star.co.ke/counties/western/2019-05-16-why-gold-scammers-thrive-in-kenya"),
               ("The Star: Ensuring perfect purchase of gold jewelry is genuine (27 June 2024)", "https://www.the-star.co.ke/news/2024-06-28-ensuring-perfect-purchase-of-gold-jewelry-is-genuine"),
               ("Kenyans.co.ke: CBK gets new powers to buy gold (7 July 2026)", "https://www.kenyans.co.ke/news/125002-cbk-gets-new-powers-buy-gold-kenya-moves-strengthen-shilling-reserves"),
               ("Business Daily: CBK to get priority in Kenya gold trade plan, says Ruto (15 September 2026)", "https://www.businessdailyafrica.com/bd/markets/currencies/cbk-to-get-priority-in-kenya-gold-trade-plan-says-ruto-11141592"),
               ("Nairametrics: Kenya to ban unprocessed gold exports, plans three new refineries (15 September 2026)", "https://nairametrics.com/2026/09/15/kenya-to-ban-unprocessed-gold-exports-plans-three-new-refineries/")])
