# Jeddah gold rate page (A44, 23 Dec 2026, expansion-plan A44 queue item 15). Every figure below was read on 23 Dec 2026 from the sources listed at the end.

# Jeweller board per gram before 15% VAT, Joyalukkas Saudi Arabia board as shown on MeltValue's Jeddah page ("As of Dec 23, 2026, 8:40 AM GMT+3"), with the 24K spot value in the same page's first table.
_jd_board = {"24K": 451.00, "22K": 412.00, "21K": 393.00, "18K": 337.00}
_jd_spot24 = 433.22
_jd_frac = {"24K": 24, "22K": 22, "21K": 21, "18K": 18}
_jd_gap = {k: (v / (_jd_spot24 * _jd_frac[k] / 24) - 1) * 100 for k, v in _jd_board.items()}

# What different sources showed as "the gold price in Jeddah", 24K and 21K per gram.
# SPA via Malay Mail, 15 Mar 2026 (pre-Eid market report, Jeddah dateline). Monitoring Money, read 23 Dec 2026, page undated.
_jd_spa = (605.25, 529.59, 453.94)
_jd_mm24, _jd_mm21 = 360.83, 315.73
_jd_cmp = [
    ["Jeweller board (Joyalukkas, via MeltValue)", "23 Dec 2026, 8:40 am", f"SAR {_jd_board['24K']:,.2f}", f"SAR {_jd_board['21K']:,.2f}", f"{_jd_board['21K'] / _jd_board['24K'] * 100:.1f}%", f"{(_jd_board['24K'] / _jd_spot24 - 1) * 100:+.1f}%"],
    ["Spot value (MeltValue)", "23 Dec 2026, 8:40 am", f"SAR {_jd_spot24:,.2f}", f"SAR {_jd_spot24 * 21 / 24:,.2f}", "87.5%", "0.0%"],
    ["Monitoring Money 'Jeddah gold rate today'", "read 23 Dec 2026, no date on page", f"SAR {_jd_mm24:,.2f}", f"SAR {_jd_mm21:,.2f}", f"{_jd_mm21 / _jd_mm24 * 100:.1f}%", f"{(_jd_mm24 / _jd_spot24 - 1) * 100:+.1f}%"],
    ["Saudi Press Agency market report, Jeddah", "15 Mar 2026", f"SAR {_jd_spa[0]:,.2f}", f"SAR {_jd_spa[1]:,.2f}", f"{_jd_spa[1] / _jd_spa[0] * 100:.1f}%", "not comparable (March)"],
]

# Traders' ranges in the Jeddah souqs reported by Arab News (1 Jun 2026), SAR per gram.
_jd_an = {"21K": (480, 496), "22K": (520, 547)}

# Example bills for 10 g of 21K at the 23 Dec board: souq making charge SAR 8 per gram (inside Monitoring Money's SAR 5 to 10 for souq dealers) against a showroom charge of SAR 25 per gram (inside its SAR 15 to 30).
_jd_g = 10
_jd_gold = _jd_g * _jd_board["21K"]
def _jd_bill(mk):
    m = _jd_g * mk
    v = (_jd_gold + m) * 0.15
    return m, v, _jd_gold + m + v
_jd_s = _jd_bill(8.0)
_jd_m = _jd_bill(25.0)
_jd_rows = [["Gold: 10 g × SAR 393.00 (21K board, 23 Dec 2026)", f"SAR {_jd_gold:,.2f}", f"SAR {_jd_gold:,.2f}"],
            ["Making charge per gram (example)", "SAR 8", "SAR 25"],
            ["Making charge for 10 g", f"SAR {_jd_s[0]:,.2f}", f"SAR {_jd_m[0]:,.2f}"],
            ["VAT at 15% on gold and making", f"SAR {_jd_s[1]:,.2f}", f"SAR {_jd_m[1]:,.2f}"],
            ["Total", f"SAR {_jd_s[2]:,.2f}", f"SAR {_jd_m[2]:,.2f}"]]

guide("gold-rate-in-jeddah-today", "Gold Rate in Jeddah Today: Board Rate, Al Balad Souqs", "Gold rate in Jeddah",
      "Gold rate in Jeddah today: the 21K, 22K and 24K board rates per gram, which online Jeddah rates to distrust, the Al Balad gold souqs, making charges and VAT.",
      "dubai", 8, live("SAR", "Jeddah") + featured("gold-rate-in-jeddah-today") + f'''
<p><strong>Jeddah's jewellers price gold from the same national board as the rest of Saudi Arabia, and no Jeddah body publishes a separate city rate. At 8:40 am Jeddah time on 23 December 2026 the Joyalukkas Saudi Arabia board read SAR {_jd_board['21K']:,.2f} per gram for 21K, SAR {_jd_board['22K']:,.2f} for 22K, SAR {_jd_board['24K']:,.2f} for 24K and SAR {_jd_board['18K']:,.2f} for 18K, all before the making charge and 15% VAT.</strong> The live card above tracks the world spot price in riyals, the price for gold delivered now; futures prices quoted in market news are for later months (see <a href="/guides/how-to-understand-gold-futures/">how gold futures work</a>). A shop in Al Balad or a mall showroom will quote a little above it, and every shop may round its own board.</p>

<h2>Which "Jeddah gold rate" to trust</h2>
<p>Search for the gold rate in Jeddah and you meet several figures that disagree by a wide margin. We set four of them side by side, with the 24K figure compared with the spot value MeltValue showed at the same moment on 23 December 2026:</p>
{tbl(["Source", "Time", "24K per gram", "21K per gram", "21K as share of 24K", "24K against spot"], _jd_cmp, "What different sources show as the gold price in Jeddah")}
<p class="sm">Shares and gaps are our calculation from the published figures. MeltValue's page gives two spot readings for 24K, SAR {_jd_spot24:,.2f} and SAR 432.79; we use the first.</p>
<p>Three things stand out. First, the jeweller board was {_jd_gap['24K']:.1f}% above spot on 24K but only {_jd_gap['21K']:.1f}% above on 21K, so a Jeddah shop's built-in margin is thinner on the karat most people buy. Second, one rate site that labels its figure "Jeddah gold rate today" showed SAR {_jd_mm24:,.2f} for 24K, about {abs((_jd_mm24 / _jd_spot24 - 1) * 100):.0f}% below the spot value and with no date on the page: a stale or wrong figure that no shop would honour. Third, the Saudi Press Agency's Jeddah market report of 15 March 2026 gave karat rows that are exact fractions of 24K (21K at exactly 87.5%, 18K at exactly 75.0%), which marks them as values worked out from the world price, not prices read off a shop board. Check that any rate you rely on carries a time and sits near the live card.</p>

<h2>What traders in the souqs quote</h2>
<p>In a report from Jeddah published on 1 June 2026, just after the Hajj season, Arab News quoted traders giving 21K at SAR {_jd_an['21K'][0]} to {_jd_an['21K'][1]} per gram and 22K at SAR {_jd_an['22K'][0]} to {_jd_an['22K'][1]} per gram, a spread of SAR {_jd_an['21K'][1] - _jd_an['21K'][0]} on 21K between shops. (Another passage of the same report puts 21K at around SAR 530 to 550, a figure it does not reconcile with the first.) One of them, Mohammed Akbar, keeps a shop in the Mahmoud Saeed gold market. Another trader, Mohammed Salem, told the paper that demand holds up through the Hajj months as pilgrims buy small pieces and gifts to take home, and buyers from India and <a href="/guides/how-to-buy-gold-in-kuwait/">Kuwait</a> quoted in the piece said the design and the making charge weighed as much as the gold rate. The point for a buyer is the spread: the same karat varied by about 3% between Jeddah shops quoted in one report.</p>
<p>The Saudi Press Agency's 15 March 2026 report described the same seasonal pattern for Eid: sales in Jeddah's gold markets climb through Ramadan and peak in the days before Eid al-Fitr, when families buy gold as gifts.</p>

<h2>Jeddah's gold markets</h2>
<p><strong>Souq Qabel (Qabel Street)</strong>, in the historic Al Balad district, opens with gold, diamond and jewellery shops before giving way to money changers and sweet shops. Al Madina newspaper reported on 5 June 2021 that the street runs from Al Nuriya in the east to Bab Al Bant in the west, that it is named after Sheikh Sulayman Qabel, mayor of Jeddah from 1334 to 1343 AH, and that it opened as a commercial street around 1336 AH (about 1918), citing the Jeddah historian Khalid Salah Abu Al Jadayel. Sayidaty magazine's guide to Historic Jeddah (21 July 2024) still describes it as a main location for gold shops and currency exchange.</p>
<p><strong>Souq Al Khasikiya</strong> crosses the middle of Qabel Street. Sayidaty dates it to 1813 and lists jewellery and prayer beads of semi precious stones among its trades. A short walk east, near Bab Makkah, the old covered <strong>Souq Al Badu</strong> once had gold shops along both sides; Al Watan reported in March 2012 that those traders had moved out and the market now sells mainly fabric. The Saudi Press Agency noted in 2010 that a revival programme encouraged the gold and silver polishing shops still there to stay.</p>
<p><strong>Jeddah International Market (Souq Jeddah Al Dawli)</strong> was one of the city's best known gold destinations: Okaz reported on 2 October 2024 that it had stood for more than 46 years on about 22,000 m², with 255 shops, close to 100 of them selling gold and jewellery. A fire that week took firefighters about 14 hours to put out. Jewellery specialist Ahmed Al Amoudi told Okaz that many of the gold shops carried no insurance because the conditions were hard to meet, and that gold kept in each shop's safe might be recovered after cleaning. Before you go, check that the shop you are looking for has reopened.</p>
<p>Jeddah's malls hold the national chains, and the price split is the one buyers expect: a souq shop will usually bargain on the making charge, a mall showroom less often. Monitoring Money, a rate site, puts basic making charges at SAR 5 to 10 per gram with souq dealers and SAR 15 to 30 in modern showrooms. These ranges are that site's, not an official figure, so ask each shop for its own.</p>

<h2>A Jeddah jewellery bill, souq against showroom</h2>
<p>A bill has three lines: the gold at the board rate times the weight, the making charge, and VAT at 15% on both. Example only, for a 10 g 21K chain at the 23 December 2026 board, with a souq making charge and a showroom making charge from the ranges above:</p>
{tbl(["Line", "Souq example", "Showroom example"], _jd_rows, "Example 21K bills in Jeddah (illustration, not shop quotes)")}
<p>On the same gold the making charge alone moved the total by SAR {_jd_m[2] - _jd_s[2]:,.2f}, more than the 21K rate moves on most days. The <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> runs the same sum with your figures, and <a href="/guides/gold-making-charges-explained/">gold making charges explained</a> shows how to compare a charge per gram with one quoted as a percentage. Bars and coins of 99% purity and above follow different VAT rules, set out in our guide to <a href="/guides/how-to-buy-gold-in-saudi-arabia/">buying gold in Saudi Arabia</a>.</p>

<h2>Rules Jeddah shops must follow</h2>
<p>Gold trade in Saudi Arabia runs under the Precious Metals and Precious Stones Law. As Okaz set out on 19 January 2024, Article 14 punishes cheating on karat or weight with up to two years in prison and a fine of up to SAR 400,000, Article 15 punishes trading without a licence with up to six months and up to SAR 90,000, and a repeat offence within five years can close a shop for up to three years. The same report cited Ministry of Commerce figures for the second quarter of 2023: 1,797 inspection rounds of gold markets and outlets across the Kingdom and 272 violations, among them pieces without the hallmark stamp, invoices missing required details and shops without a licence.</p>
<p>Jeddah has seen the hard end of these rules. On 27 July 2022 the Ministry of Commerce announced that, after three months of watching, its inspectors had closed a gold workshop inside a residential villa in Jeddah where 49 workers were making and selling gold and jewellery without a commercial registration or licence. About 7 kg of gold worth more than SAR 2 million was held and samples sent for testing, and the case was referred under the precious metals law and the Anti Concealment Law. The ministry takes reports on 1900 or through its Balagh Tejari app. For a buyer, the protection is simple: buy from a licensed shop, check that the piece is stamped with its fineness, such as 875 for 21K, and keep an invoice that shows the weight, karat, price, making charge, VAT and the shop's VAT number.</p>

<h2>Flying out of Jeddah with gold</h2>
<p>King Abdulaziz International Airport, the gateway for most Hajj and Umrah pilgrims, applies the national rule: no gram limit, but gold, jewellery and cash worth SAR 40,000 or more in total must be declared on departure. Our guide on <a href="/guides/leaving-saudi-arabia-with-gold/">leaving Saudi Arabia with gold</a> explains the declaration. If you are comparing a Jeddah price with the price at home, the <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a> does the sum, and the <a href="/guides/gold-rate-in-riyadh-today/">gold rate in Riyadh</a> page covers the capital's souqs. For the national picture, see the <a href="/gold-price/sar/">gold price in Saudi Arabia</a>.</p>''',
      faqs=[("What is the 21K gold rate in Jeddah today?", f"Jeddah uses the national jeweller board. At 8:40 am on 23 December 2026 the Joyalukkas Saudi Arabia board showed SAR {_jd_board['21K']:,.2f} per gram for 21K, before the making charge and 15% VAT. The live card on this page follows the world price; a shop board sits a few per cent above it."),
            ("Is the gold rate in Jeddah different from Riyadh?", "There is no separate city rate. The same chain boards apply in both cities, and each souq shop may round its own board slightly. Traders quoted by Arab News on 1 June 2026 gave a spread of about 3% on 21K between Jeddah shops on the same day, so comparing shops matters more than comparing cities."),
            ("Where is the gold market in Jeddah?", "The historic gold street is Souq Qabel (Qabel Street) in Al Balad, which opens with gold and jewellery shops, crossed by Souq Al Khasikiya. The Mahmoud Saeed gold market and the city's malls also have many jewellers. Jeddah International Market had about 100 gold shops before a fire in October 2024."),
            ("Why does a website show a much lower Jeddah gold rate?", f"Some rate sites show undated or stale figures. On 23 December 2026 one showed SAR {_jd_mm24:,.2f} for 24K under 'Jeddah gold rate today', about {abs((_jd_mm24 / _jd_spot24 - 1) * 100):.0f}% below the spot value. A rate you can rely on carries a time and sits close to the live price.")],
      tools=[("/gold-price/sar/", "Gold price in Saudi Arabia"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("21K board, 23 Dec 2026", f"SAR {_jd_board['21K']:,.2f} per gram"), ("21K spread between shops (Jun 2026)", "SAR 480 to 496"), ("VAT on jewellery", "15%")],
      date="2026-12-23",
      sources=[("MeltValue: Gold rate in Jeddah (as of 23 December 2026, 8:40 am Jeddah time; Joyalukkas Saudi Arabia board, spot value)", "https://meltvalue.com/sa/gold-rate/jeddah.md"),
               ("Monitoring Money: Jeddah gold rate today (read 23 December 2026, undated; making charge ranges)", "https://www.monitoring-money.com/gold-rate-today/saudi-arabia/jeddah"),
               ("Malay Mail (Bernama, Saudi Press Agency): Gold shines brightest in Jeddah's pre-Eid shopping spree (15 March 2026)", "https://www.malaymail.com/news/life/2026/03/15/gold-shines-brightest-in-jeddahs-pre-eid-shopping-spree/212700"),
               ("Arab News: Demand holds steady despite rising gold prices (Jeddah, 1 June 2026)", "https://www.arabnews.pk/node/2645658"),
               ("Al Madina: شارع قابل بجدة .. وجهة عشاق الأناقة (5 June 2021)", "https://www.al-madina.com/ampArticle/734603"),
               ("Sayidaty: أهم أسواق ومطاعم منطقة جدة التاريخية (21 July 2024)", "https://www.sayidaty.net/node/1789756"),
               ("Al Watan: سوق البدو رحلة الحاضر بطعم الماضي (March 2012)", "https://www.alwatan.com.sa/ampArticle/129621"),
               ("Al Eqtisadiah (Saudi Press Agency): سوق البدو في جدة يجاهد للبقاء أمام الأسواق الحديثة (3 September 2010)", "https://www.aleqt.com/2010/09/03/article_437660.html"),
               ("Okaz: خبير ذهب يتوقع خسائر كبيرة لمحلات الذهب في حريق سوق جدة (2 October 2024)", "https://www.okaz.com.sa/news/local/2171014"),
               ("Gulf News: Gold, a major casualty of Jeddah market blaze (3 October 2024)", "https://gulfnews.com/amp/world/gulf/saudi/saudi-arabia-gold--a-major-casualty-of-jeddah-market-blaze-1.104283159"),
               ("Okaz: إنهم يسرقون البريق (19 January 2024; precious metals law penalties, Ministry of Commerce Q2 2023 inspections)", "https://www.okaz.com.sa/news/local/2153297"),
               ("Ministry of Commerce: closure of a gold workshop in a Jeddah villa with 49 workers (27 July 2022)", "https://mc.gov.sa/ar/mediacenter/News/Pages/27-07-22-01.aspx")])
