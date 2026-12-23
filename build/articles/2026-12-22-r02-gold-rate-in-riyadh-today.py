# Riyadh gold rate page (A44, 22 Dec 2026, expansion-plan A44 queue item 14). Every figure below was read on 22 Dec 2026 from the sources listed at the end.

# Shop board rates per gram before 15% VAT, Joyalukkas Saudi Arabia board as published by MeltValue's Riyadh page ("As of Dec 22, 2026, 8:00 PM GMT+3"), with MeltValue's spot 24K value at the same time.
_ry_board = {"24K": 451.00, "22K": 412.00, "21K": 393.00, "18K": 337.00}
_ry_spot24 = 432.74
_ry_frac = {"24K": 24, "22K": 22, "21K": 21, "18K": 18}
_ry_rows = [[k, f"SAR {v:,.2f}", f"SAR {_ry_spot24 * _ry_frac[k] / 24:,.2f}", f"{(v / (_ry_spot24 * _ry_frac[k] / 24) - 1) * 100:+.1f}%", f"{v / _ry_board['24K'] * 100:.1f}%"]
            for k, v in _ry_board.items()]

# Daily "gold price in Saudi Arabia" lists in the press, per gram, no source named: Banker (7 Dec 2026, 09:21 +02) and About Msr (16 Dec 2026, 09:40 UTC).
_ry_press = [("7 Dec 2026", "Banker", 457.56, 400.37, 343.17), ("16 Dec 2026", "About Msr", 444.17, 388.65, 333.13)]
_ry_press_rows = [[d, s, f"SAR {a:,.2f}", f"SAR {b:,.2f}", f"{b / a * 100:.1f}%", f"{c / a * 100:.1f}%"] for d, s, a, b, c in _ry_press]

# Example bill: 15 g of 21K at the 22 Dec board rate, with a making charge of SAR 20 per gram (inside the SAR 5 to 30 range in House of Saud's April 2026 guide).
_ry_g, _ry_make = 15, 20.0
_ry_gold = _ry_g * _ry_board["21K"]
_ry_mk = _ry_g * _ry_make
_ry_vat = (_ry_gold + _ry_mk) * 0.15
_ry_bill = [["Gold: 15 g × SAR 393.00 (21K board, 22 Dec 2026)", f"SAR {_ry_gold:,.2f}"],
            ["Making charge: 15 g × SAR 20 (example)", f"SAR {_ry_mk:,.2f}"],
            ["VAT at 15% on gold and making charge", f"SAR {_ry_vat:,.2f}"],
            ["Total", f"SAR {_ry_gold + _ry_mk + _ry_vat:,.2f}"]]

guide("gold-rate-in-riyadh-today", "Gold Rate in Riyadh Today: 21K Board Rate and Souqs", "Gold rate in Riyadh",
      "Gold rate in Riyadh today: the 21K, 22K and 24K shop board rates per gram, how far they sit above spot, the Deerah, Batha and Taiba souqs, and a sample bill.",
      "dubai", 8, live("SAR", "Riyadh") + featured("gold-rate-in-riyadh-today") + f'''
<p><strong>Riyadh has no official city gold rate: no association or government body publishes one, and each jeweller sets the rate on its own board from the world price. On 22 December 2026 at 8 pm Riyadh time, the Joyalukkas Saudi Arabia board showed SAR {_ry_board['21K']:,.2f} per gram for 21K, the usual Saudi jewellery karat, SAR {_ry_board['22K']:,.2f} for 22K and SAR {_ry_board['24K']:,.2f} for 24K, before the making charge and 15% VAT.</strong> The live card above follows the world price in riyals; a shop board in Riyadh sits a few per cent above it.</p>

<h2>Riyadh shop board rates against the spot value</h2>
<p>Because the riyal is fixed at 3.75 to the US dollar, a Riyadh board moves with the dollar gold price and nothing else in the exchange rate. The gap between a board and the spot value of the gold is the shop's margin before any making charge. The table sets the 22 December 2026 board, as MeltValue recorded it for its Riyadh page, beside the spot value of the same karat at the same time.</p>
{tbl(["Karat", "Board rate per gram", "Spot value per gram", "Board above spot", "Share of the 24K board rate"], _ry_rows, "Riyadh jeweller board rates, 22 December 2026, 8 pm Riyadh time, before VAT")}
<p class="sm">Board rates: Joyalukkas Saudi Arabia, via MeltValue. Spot values, the percentages and the shares are our calculation from MeltValue's 24K spot figure of SAR {_ry_spot24:,.2f}. Boards change during the day: the same page showed SAR 391.00 for 21K earlier that morning.</p>
<p>The last column is the useful check. On this board 21K costs {_ry_board['21K'] / _ry_board['24K'] * 100:.1f}% of the 24K rate, slightly less than the 87.5% of pure gold that 21K contains, so the shop's margin is smaller on 21K than on 24K. Another shop may round differently, and MeltValue notes that souq shops in Riyadh and Jeddah set their own boards, which can differ slightly; our <a href="/guides/gold-rate-in-jeddah-today/">gold rate in Jeddah</a> page shows how far apart shops there were. Read the board in the shop you are in, then compare it with the live card.</p>

<h2>Why the daily price lists in the press look different</h2>
<p>Saudi news sites publish a "gold price in Saudi Arabia today" list every morning. These lists name no shop or exchange as their source, and their karat rows are exact fractions of the 24K row, which is how a figure worked out from the world price behaves, not how a jeweller's board behaves:</p>
{tbl(["Date", "Published by", "24K per gram", "21K per gram", "21K as share of 24K", "18K as share of 24K"], _ry_press_rows, "Daily Saudi gold price lists in the press, December 2026")}
<p class="sm">Shares are our calculation from the published figures.</p>
<p>A list like this is a fair guide to the gold value, but a Riyadh shop will not sell at it. The 22 December board above was about 4% higher than the spot value. Use the press list or the live card to see the world price, and the shop board to see what you will pay before workmanship and tax.</p>

<h2>Riyadh's gold markets</h2>
<p><strong>Deerah (Dirah) Gold Souq</strong>, in Al Dirah district beside Al Masmak Fortress in the old centre, is described in a House of Saud shopping guide (18 April 2026) as the oldest and best known gold market in the capital, in buildings dating from the 1960s. The same guide gives its usual hours as 9 am to 12 noon and 4 pm to 11 pm, with shops closed at prayer times. Next to it, the <strong>Batha gold market</strong> lies on Abi Ayoub Al-Ansari Street in the same district, open 8 am to 11 pm according to that guide. The Saudi Gazette counted more than 100 gold shops in the Batha market in January 2010, and a 2015 guide (updated March 2024) by Life in Saudi Arabia describes three neighbouring gold souqs there with hundreds of shops between them.</p>
<p><strong>Taiba Markets (Aswaq Taiba)</strong>, on the King Fahd Road and Olaya Street commercial strip in north Riyadh, is one of the city's oldest shopping centres and has a large gold and jewellery section. Al Eqtisadiah reported on 4 October 2025 that building began in 1988, that the centre covers about 112,000 m² with about 32,500 m² to let, and that it draws 2,000 to 3,000 visitors a day, rising to about 7,000 in Ramadan and the Eid holidays. Its owners' association said annual rents ran from SAR 400,000 to SAR 1 million, highest for gold and jewellery shops, and that a shop in the gold area had recently sold for SAR 17.5 million. On 16 November 2026 a shop at the front of the market on Olaya Street sold at auction for SAR 22.3 million, about SAR 141,000 per m², the newspaper reported. Visit Saudi lists the market's hours as 9 am to midnight.</p>
<p>Chains such as L'azurde, Al Romaizan, Damas, Malabar and Joyalukkas also trade from Riyadh's malls. Life in Saudi Arabia notes that mall shops tend to charge more than the souqs because their rents are higher, and House of Saud says souq shops will usually negotiate on the making charge while mall prices are more often fixed.</p>

<h2>Two gold centres planned for 2028</h2>
<p>Riyadh is due to open its first two shopping centres built only for gold and jewellery in 2028, Al Eqtisadiah reported on 22 November 2026: <strong>Taiba Jewelry</strong> in north Riyadh, developed by Al Muhaidib Investment, with 212 shops, 180 of them already leased; and <strong>Sawwar</strong> in east Riyadh, developed by Al Awali Real Estate, with 85 showrooms offered for sale at about SAR 1.66 million each, plus offices for gold traders. Together they cover about 39,000 m² of land and 100,000 m² of floor space, with an investment of about SAR 1 billion. The same report cites World Gold Council data of 14.2 tonnes of Saudi jewellery demand in the first quarter of 2026, up from 12.7 tonnes a year earlier.</p>

<h2>How a Riyadh jewellery bill is worked out</h2>
<p>A bill has three lines: the gold, at the board rate for the karat times the weight; the making charge, which House of Saud puts at typically SAR 5 to 30 per gram; and VAT at 15% on both. Example only, for a 15 g 21K bracelet at the 22 December 2026 board rate:</p>
{tbl(["Line", "Amount"], _ry_bill, "Example 21K bill in Riyadh (illustration, not a shop quote)")}
<p>Ask for the three lines separately, and compare the making charge between two or three shops in the same souq. The <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> runs the same sum with your figures, and <a href="/guides/gold-making-charges-explained/">gold making charges explained</a> shows how to compare a charge per gram with one quoted as a percentage. Investment bars and coins of 99% purity are treated differently for VAT; our guide to <a href="/guides/how-to-buy-gold-in-saudi-arabia/">buying gold in Saudi Arabia</a> sets out the ZATCA rules, the official marks and the invoice to ask for.</p>

<h2>Inspections in Riyadh's gold shops</h2>
<p>The Ministry of Commerce inspects gold and jewellery outlets as part of its monthly rounds: it reported more than 28,000 inspection rounds across the Kingdom in August 2026 and more than 58,000 in September 2026, both including gold and jewellery outlets. In one Riyadh case reported by Sabq on 19 October 2020, a joint team from the Ministry of Commerce, the Ministry of Human Resources and the tax authority found a hidden room in a gold shop that it said might be used for money laundering, along with an expired commercial registration, items without the required stamp and imitations of known brands; the shop was closed. Before you pay, check that the piece is stamped with its fineness, such as 875 for 21K, and that the invoice names the shop and its VAT number.</p>

<h2>Leaving Riyadh with gold</h2>
<p>King Khalid International Airport applies the national rule: no gram limit, but gold, jewellery and cash worth SAR 40,000 or more must be declared on the way out. Our guide on <a href="/guides/leaving-saudi-arabia-with-gold/">leaving Saudi Arabia with gold</a> explains the declaration, and the <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a> compares a Gulf price with the price at home. For the national picture, see the <a href="/gold-price/sar/">gold price in Saudi Arabia</a> page.</p>''',
      faqs=[("What is the 21K gold rate in Riyadh today?", f"Riyadh jewellers set their own boards from the world price. On 22 December 2026 at 8 pm the Joyalukkas Saudi Arabia board showed SAR {_ry_board['21K']:,.2f} per gram for 21K before the making charge and 15% VAT. The live card on this page follows the world price; a shop board is usually a few per cent higher."),
            ("Is there an official gold rate in Riyadh?", "No. Unlike Bangladesh or Pakistan, Saudi Arabia has no association or government body that publishes a daily retail gold rate. Each shop sets its board from the world price and the fixed rate of 3.75 riyals to the dollar."),
            ("Where is the gold souq in Riyadh?", "The oldest is the Deerah (Dirah) Gold Souq beside Al Masmak Fortress in Al Dirah district, next to the Batha gold market on Abi Ayoub Al-Ansari Street. In the north, Taiba Markets on the King Fahd Road and Olaya Street strip has a large gold section."),
            ("Why is the shop price higher than the gold price in the news?", "Daily price lists in the press are worked out from the world price. A shop's board adds its margin, about 4% on 24K on 22 December 2026, and the bill then adds a making charge and 15% VAT.")],
      tools=[("/gold-price/sar/", "Gold price in Saudi Arabia"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("21K board, 22 Dec 2026", f"SAR {_ry_board['21K']:,.2f} per gram"), ("VAT on jewellery", "15%"), ("Planned gold centres", "2 in 2028, about 300 shops")],
      date="2026-12-22",
      sources=[("MeltValue: Gold rate in Riyadh (as of 22 December 2026, 8 pm Riyadh time; Joyalukkas Saudi Arabia board, spot value)", "https://meltvalue.com/sa/gold-rate/riyadh.md"),
               ("MeltValue: سعر الذهب في السعودية اليوم (checked 22 December 2026, 12:20 pm Riyadh time)", "https://meltvalue.com/sa/sier-al-dhahab.md"),
               ("Banker: أسعار الذهب في السعودية اليوم الاثنين 7 ديسمبر 2026", "https://www.banker.news/164929"),
               ("About Msr: سعر الذهب في السعودية اليوم الأربعاء 16 ديسمبر (16 December 2026)", "https://aboutmsr.com/%D8%B3%D8%B9%D8%B1-%D8%A7%D9%84%D8%B0%D9%87%D8%A8-%D9%81%D9%8A-%D8%A7%D9%84%D8%B3%D8%B9%D9%88%D8%AF%D9%8A%D8%A9-%D8%A7%D9%84%D9%8A%D9%88%D9%85-%D8%A7%D9%84%D8%A3%D8%B1%D8%A8%D8%B9%D8%A7%D8%A1-16-2/"),
               ("Al Eqtisadiah: مليار ريال استثمار بمجمعين للذهب في الرياض ودخول 300 متجر جديد في 2028 (22 November 2026)", "https://www.aleqt.com/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D9%85%D9%84%D9%8A%D8%A7%D8%B1-%D8%B1%D9%8A%D8%A7%D9%84-%D8%A7%D8%B3%D8%AA%D8%AB%D9%85%D8%A7%D8%B1-%D8%A8%D9%85%D8%AC%D9%85%D8%B9%D9%8A%D9%86-%D9%84%D9%84%D8%B0%D9%87%D8%A8-%D9%81%D9%8A-%D8%A7%D9%84%D8%B1%D9%8A%D8%A7%D8%B6-%D9%88%D8%AF%D8%AE%D9%88%D9%84-300-%D9%85%D8%AA%D8%AC%D8%B1-%D8%AC%D8%AF%D9%8A%D8%AF-%D9%81%D9%8A-2028-16714"),
               ("Al Eqtisadiah: بيع محل تجاري بأسواق طيبة في الرياض بـ22.3 مليون (16 November 2026)", "https://www.aleqt.com/%D8%A7%D9%84%D8%B9%D9%82%D8%A7%D8%B1%D8%A7%D8%AA/%D8%A8%D9%8A%D8%B9-%D9%85%D8%AD%D9%84-%D8%AA%D8%AC%D8%A7%D8%B1%D9%8A-%D8%A8%D8%A3%D8%B3%D9%88%D8%A7%D9%82-%D8%B7%D9%8A%D8%A8%D8%A9-%D9%81%D9%8A-%D8%A7%D9%84%D8%B1%D9%8A%D8%A7%D8%B6-%D8%A8223-%D9%85%D9%84%D9%8A%D9%88%D9%86-141-%D8%A3%D9%84%D9%81-%D8%B1%D9%8A%D8%A7%D9%84-%D9%84%D9%84%D9%85%D8%AA%D8%B1-16506"),
               ("Al Eqtisadiah: الطلب والسياحة وتركيبة المتسوقين تقفز بأسعار محال أسواق طيبة في الرياض (4 October 2025)", "https://www.aleqt.com/2025/10/04/article_2767451.html"),
               ("House of Saud: Buying Gold in Saudi Arabia: Souqs, Prices and Tips (18 April 2026; Deerah and Batha hours, making charges)", "https://houseofsaud.com/saudi-gold-shopping/"),
               ("Life in Saudi Arabia: 8 shops and markets to buy gold in Riyadh (2015, updated 10 March 2024)", "https://lifeinsaudiarabia.net/where-to-buy-gold-in-riyad/"),
               ("Saudi Gazette via Zawya: Gold loses luster in Riyadh market (16 January 2010; Batha, over 100 shops)", "https://www.zawya.com/en/business/gold-loses-luster-in-riyadh-market-auwakgrt"),
               ("Visit Saudi: Souq Taibah in Riyadh (hours)", "https://visitsaudi.com/en/destinations/riyadh/attractions/souq-taibah-in-riyadh"),
               ("Ministry of Commerce: more than 28,000 inspection rounds in August 2026", "https://mc.gov.sa/ar/mediacenter/News/Pages/01-09-26-01.aspx"),
               ("Ministry of Commerce: more than 58,000 inspection rounds in September 2026", "https://mc.gov.sa/ar/mediacenter/News/Pages/01-10-26-01.aspx"),
               ("Sabq: الجهات الرقابية بالرياض تكشف مخبأ سريًّا ومخالفات عدة بأحد محال الذهب (19 October 2020)", "https://sabq.org/article/EKiAUI4")])
