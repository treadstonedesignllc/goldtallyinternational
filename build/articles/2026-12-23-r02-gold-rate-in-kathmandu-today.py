# Kathmandu gold rate page (A44, 23 Dec 2026 UTC, expansion-plan A44 queue item 16). Every figure below was read in this run (23 Dec 2026 UTC) from the sources listed at the end.

_kt_tola = 11.664

# FENEGOSIDA daily rates, Rs per tola: (date, fine/hallmark, tejabi or None, source label).
_kt_rates = [
    ("3 December 2026", 249700, 249000, "ShareSansar"),
    ("13 December 2026", 252700, None, "NEPSE Trading"),
    ("14 December 2026", 250900, None, "NEPSE Trading ('Kathmandu local market')"),
    ("15 December 2026", 249300, 248600, "ShareSansar"),
    ("20 December 2026", 248200, 247500, "ShareSansar, NEPSE Trading"),
]
_kt_now, _kt_tej = 248200, 247500
_kt_rows = [[d, f"Rs {f:,}", (f"Rs {t:,}" if t else "not given"), f"Rs {f / _kt_tola * 10:,.0f}", s] for d, f, t, s in _kt_rates]

# World value of fine gold per gram in rupees, MeltValue Nepal page: last close 22 Dec 2026 and the reading at 11:41 pm Nepal time on 23 Dec 2026.
_kt_w22, _kt_w23 = 17151.42, 17219.0
_kt_wt22 = _kt_w22 * _kt_tola
_kt_gap = (_kt_now / _kt_wt22 - 1) * 100

# Kathmandu Post, 30 Aug 2025: federation rate Rs 200,600 per tola; jewellery with making charges Rs 220,000 to 230,000 per tola.
_kt_kp = (200600, 220000, 230000)
_kt_kp_lo = (_kt_kp[1] / _kt_kp[0] - 1) * 100
_kt_kp_hi = (_kt_kp[2] / _kt_kp[0] - 1) * 100

# Example bill: a 2 tola necklace at the 20 Dec 2026 fine rate, with a 7% making charge against 15% (the ceiling the department's director general said some jewellers charge).
_kt_w = 2
_kt_gold = _kt_w * _kt_now
def _kt_bill(p):
    m = round(_kt_gold * p)
    f = round((_kt_gold + m) * 0.005)
    return m, f, _kt_gold + m + f
_kt_a, _kt_b = _kt_bill(0.07), _kt_bill(0.15)
_kt_bill_rows = [["Gold: 2 tola × Rs 248,200 (fine rate, 20 Dec 2026)", f"Rs {_kt_gold:,}", f"Rs {_kt_gold:,}"],
                 ["Making charge (jyala)", f"7%: Rs {_kt_a[0]:,}", f"15%: Rs {_kt_b[0]:,}"],
                 ["Skill promotion fee, 0.5%", f"Rs {_kt_a[1]:,}", f"Rs {_kt_b[1]:,}"],
                 ["Total", f"Rs {_kt_a[2]:,}", f"Rs {_kt_b[2]:,}"]]

# Gold seizures reported by police, by Nepali fiscal year (Kathmandu Post, 10 Oct 2026).
_kt_seize = [("2016/17", "48 kg 277 g"), ("2017/18", "214 kg 194 g"), ("2018/19", "61 kg 2 g"), ("2019/20", "34 kg 368 g"), ("2020/21", "37 kg 576 g"),
             ("2021/22", "31 kg 378 g"), ("2022/23", "20 kg 659 g"), ("2023/24", "53 kg 714 g"), ("2024/25", "45 kg 619 g"), ("2025/26", "32 kg 432 g")]

guide("gold-rate-in-kathmandu-today", "Gold Rate in Kathmandu Today: Tola Rate, New Road, Jyala", "Gold rate in Kathmandu",
      "Gold rate in Kathmandu today per tola and 10 grams: the federation rate for hallmark and tejabi gold, the gap to the world price, New Road and making charges.",
      "bill", 8, live("NPR", "Kathmandu") + featured("gold-rate-in-kathmandu-today") + f'''
<p><strong>Kathmandu's jewellers sell at the rate the Federation of Nepal Gold and Silver Dealers' Association (FENEGOSIDA) sets each trading day, quoted per tola of 11.664 g for fine (hallmark) gold and for tejabi gold. On 20 December 2026 the federation set fine gold at Rs {_kt_now:,} per tola and tejabi gold at Rs {_kt_tej:,}, which is Rs {_kt_now / _kt_tola * 10:,.0f} per 10 g of fine gold.</strong> The rate is the same across Nepal; Kathmandu reporters call it the rate of the "Kathmandu local market". The live card above follows the world price in rupees, which sits well below the shop rate for the reasons set out below.</p>

<h2>The federation rate in December 2026</h2>
<p>The federation publishes one fine rate and one tejabi rate a day, and Kathmandu's business press reports them in the late morning (ShareSansar's reports of 3, 15 and 20 December are time stamped between 10:33 and 11:17 am). These are the rates we read for this page:</p>
{tbl(["Date", "Fine (hallmark) per tola", "Tejabi per tola", "Fine per 10 g", "Reported by"], _kt_rows, "FENEGOSIDA gold rates in December 2026")}
<p class="sm">Per 10 g figures are our conversion at 1 tola = 11.664 g. On every day both grades were reported, tejabi gold was exactly Rs 700 per tola below fine gold.</p>
<p>Two habits of the Kathmandu market follow from this. First, a shop on New Road and a shop in Lalitpur or Bhaktapur start from the same figure, so the difference between them is the making charge, not the gold rate. Second, the rate can move by thousands of rupees in a day: between 13 and 14 December it fell by Rs 1,800 per tola, and on 3 December it rose by Rs 5,400. Ask which day's rate a quote uses.</p>

<h2>Why the Kathmandu rate is above the world price</h2>
<p>MeltValue's Nepal page put the world value of fine gold at Rs {_kt_w22:,.2f} per gram at the close on 22 December 2026, or Rs {_kt_wt22:,.0f} per tola. The federation's fine rate two days earlier, Rs {_kt_now:,}, was about {_kt_gap:.0f}% higher. (Late on 23 December MeltValue showed Rs {_kt_w23:,.0f} per gram, so the gap held.) The customs duty on imported gold, which the 2083/84 budget doubled from 10% to 20% (Republica, 31 May 2026), explains most of that gap; the rest is added somewhere between the banks that import the gold and the federation's rate, and none of the reports we read breaks it down. The live card is useful for seeing which way the world price has moved since the morning rate was set, not as a price you can buy at in Kathmandu. It shows spot, the price for gold delivered now, which is not the same as the futures prices quoted in market news; <a href="/guides/how-to-understand-gold-futures/">how gold futures work</a> explains the difference.</p>
<p>The supply route explains why. Gold enters Nepal legally only through commercial banks. The Kathmandu Post reported on 10 October 2026 that Nepal Rastra Bank releases about 25 kg a day through the banks, against domestic use that Tej Ratna Shakya, a former FENEGOSIDA president, put at about 30 kg a day. Demand swings hard with the season: in a Kathmandu report dated 23 November (2026, by its figures), Republica quoted traders estimating about 40 kg a day traded as prices fell, against 4 to 5 kg on off-season days. In August 2025 the federation's then vice president Dharma Sundar Bajracharya told the Kathmandu Post that in past peak wedding seasons dealers handled up to 70 kg a day.</p>

<h2>Where Kathmandu buys gold</h2>
<p><strong>New Road</strong> is the city's best known gold street, packed with bullion and jewellery stores (the Kathmandu Post described them crowded with wedding buyers on 24 November 2021). The Himalayan Times reported on 29 October 2023, when gold reached a then record of Rs 117,000 per tola, that demand was up "for all the stores around the New Road area" and that more jewellery stores were opening there. Family shops, some named <em>sun chandi pasal</em> (gold and silver shop), trade across the valley in neighbourhoods such as Kalimati, Kilagal and Wotu, where the purity checks described below took place.</p>
<p>The Valley has long been the country's main market. Nepali Times reported in March 2001 that about 60% of the gold Nepal imported was consumed in the Kathmandu Valley, and that more than 60% of the craftsmen in shops selling contemporary styles came from India. A decade later, in a Kantipur report carried by ShareSansar on 22 August 2011, the jewellers' association estimated about 50,000 jewellery workers in Nepal, 60% of them Indian, with skilled goldsmiths earning Rs 10,000 to more than Rs 100,000 a month. Both are old figures, but they show how much of the valley's jewellery is made by workers from India.</p>

<h2>Making charges (jyala) in Kathmandu</h2>
<p>The federation sets the gold rate, but no one sets the making charge, and this is where Kathmandu bills differ most. Kantipur reported on 14 December 2024 that Rajan Paudel, director general of the Department of Commerce, Supply and Consumer Protection, said jewellers were charging up to 15% in wages, some without telling the customer first, and that a directory of standard making charges promised 11 years earlier had never been made. The Kathmandu Post's report of 30 August 2025 gives a market range: with the federation rate at Rs {_kt_kp[0]:,} per tola, jewellery cost Rs {_kt_kp[1]:,} to {_kt_kp[2]:,} per tola with making charges, which works out at {_kt_kp_lo:.0f}% to {_kt_kp_hi:.0f}% above the gold (our calculation).</p>
<p>Example only, for a 2 tola necklace at the 20 December 2026 fine rate, comparing a 7% charge with the 15% ceiling the director general described:</p>
{tbl(["Line", "7% making charge", "15% making charge"], _kt_bill_rows, "Example Kathmandu jewellery bills (illustration, not shop quotes)")}
<p>The gap between the two bills, Rs {_kt_b[2] - _kt_a[2]:,}, is more than the federation rate moves on most days. Ask for the making charge as a separate line before the piece is weighed, and compare two or three shops on New Road for the same design. The 0.5% skill promotion fee and the Rs 1 million bank payment rule are explained in our guide to <a href="/guides/how-to-buy-gold-in-nepal/">buying gold in Nepal</a>, and <a href="/guides/gold-making-charges-explained/">gold making charges explained</a> shows how to compare a percentage with a fixed charge.</p>

<h2>Purity: what Kathmandu inspections found</h2>
<p>Hallmarking of jewellery has never been put into practice in Nepal (see our guide to <a href="/guides/how-to-buy-gold-in-nepal/">buying gold in Nepal</a>), so purity rests on the shop's word and its bill. On 11 September 2015 the Kathmandu Post (carried by ShareSansar) reported that the Department of Commerce and Supply Management inspected six jewellery outlets in Kathmandu and found gold sold as 24 carat at about 80% purity, after tests at the Nepal Bureau of Standards and Metrology. Four stores in Kalimati, Kilagal and Wotu faced action under the Consumer Protection Act, and 21 other shops pulled down their shutters as inspectors arrived. The department's director said it treated 98% as normal for 24 carat. For a buyer, the lesson still holds: get a bill that names the karat and weight, and use our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> before you sell or exchange a piece.</p>

<h2>Smuggled gold and Kathmandu</h2>
<p>Because legal supply is rationed through the banks, Kathmandu is also where much smuggled gold is caught. On 8 October 2026 police recovered 21.75 kg of semi-solid gold, plus two bars in a car, from a house in Budhanilkantha, on the northern edge of the city, where they said three Chinese nationals ran a smelting and bar casting workshop; the Kathmandu Post put the value at Rs 546 million. At Tribhuvan International Airport, four Uzbek nationals off flydubai flight FZ 575 from Dubai were stopped at the terminal gate on 26 February 2025 after clearing customs, carrying 3.745 kg of gold melted into 24 pellets (Onlinekhabar, 27 February 2025). The largest airport case remains July 2023, when 60 kg hidden in motorcycle brake shoes from Hong Kong cleared customs at the airport.</p>
{tbl(["Fiscal year", "Gold seized by police"], _kt_seize, "Gold seized in Nepal by fiscal year (police figures)")}
<p class="sm">Source: Kathmandu Post, 10 October 2026: 579 kg 219 g in ten years and 768 arrests. Figures are national, not only Kathmandu.</p>
<p>For a buyer the point is simple: keep the bill in your own name. It is your proof of where a piece came from if you sell it or carry it abroad. If you are flying into Kathmandu with jewellery, our guide on <a href="/guides/bringing-gold-to-nepal/">bringing gold to Nepal</a> sets out the duty free amounts at the airport.</p>

<h2>Days without a rate</h2>
<p>The federation can stop publishing. When jewellers across Nepal shut their shops in July 2025 to protest a 2% luxury tax on jewellery in the finance bill, the federation published no rate from 3 July, the last rate being Rs 192,100 per tola; its senior vice president Dharma Sundar Bajracharya told Onlinekhabar that with no transactions there was "no point in publishing prices". The tax stayed: from September 2025 it was charged only on the sale to the consumer, and the budget for 2083/84 replaced it with a 0.5% skill promotion fee from mid-July 2026 (see our guide to <a href="/guides/how-to-buy-gold-in-nepal/">buying gold in Nepal</a>). If you see no rate for the day, check the news before you trust a figure on a rate site. For the national picture and the rate history, see the <a href="/gold-price/npr/">gold price in Nepal</a>.</p>''',
      faqs=[("What is the gold rate in Kathmandu today?", f"Kathmandu uses the daily rate set by the Federation of Nepal Gold and Silver Dealers' Association. On 20 December 2026 it was Rs {_kt_now:,} per tola for fine (hallmark) gold and Rs {_kt_tej:,} for tejabi gold, before making charges. The live card on this page follows the world price, which is lower than the shop rate."),
            ("Is the gold rate in Kathmandu different from the rest of Nepal?", "No. The federation's rate applies across Nepal. Kathmandu shops differ from each other, and from shops in other cities, in the making charge they add, which can range from about 7% to 15%."),
            ("What is the difference between hallmark and tejabi gold?", "They are the two grades the federation quotes. In December 2026 tejabi gold was Rs 700 per tola below fine (hallmark) gold on every day both rates were reported."),
            ("Where is the gold market in Kathmandu?", "New Road has the best known group of bullion and jewellery stores. Family gold and silver shops trade across the valley, in neighbourhoods such as Kalimati and Kilagal.")],
      tools=[("/gold-price/npr/", "Gold price in Nepal"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("Fine gold, 20 Dec 2026", f"Rs {_kt_now:,} per tola"), ("Tejabi below fine", "Rs 700 per tola"), ("Making charge range", "up to 15%")],
      date="2026-12-23",
      sources=[("ShareSansar: Gold price falls by thousand in tola; silver rises (20 December 2026)", "https://www.sharesansar.com/newsdetail/gold-price-falls-by-thousand-in-tola-silver-rises-2026-12-20"),
               ("ShareSansar: Gold falls below two lakhs fifty thousand (15 December 2026)", "https://www.sharesansar.com/newsdetail/gold-falls-below-two-lakhs-fifty-thousand-silver-trades-at-around-rs-3100-2026-12-15"),
               ("ShareSansar: Gold price rises by 5,400; silver by 185 (3 December 2026)", "https://www.sharesansar.com/newsdetail/gold-price-rises-by-5400-silver-by-185-2026-12-03"),
               ("NEPSE Trading: Gold price falls Rs 1,800 per tola in Kathmandu market (14 December 2026)", "https://nepsetrading.com/news/gold-price-falls-rs-1800-per-tola-in-kathmandu-market-14-december-2026"),
               ("NEPSE Trading: Gold price drops by Rs 1,000 per tola (20 December 2026)", "https://nepsetrading.com/news/gold-price-drops-by-rs-1000-per-tola-while-silver-rises-20-december-2026"),
               ("MeltValue: Gold price in Nepal (world value in rupees, read 23 December 2026, 11:41 pm Nepal time)", "https://meltvalue.com/np/gold-price.md"),
               ("The Kathmandu Post: Nepal's gold smuggling networks survive crackdown after crackdown (10 October 2026)", "https://kathmandupost.com/national/2026/10/10/nepal-s-gold-smuggling-networks-survive-crackdown-after-crackdown"),
               ("Republica: Demand for gold jumps tenfold as prices retreat from record high (Kathmandu, 23 November)", "https://myrepublica.nagariknetwork.com/news/gold-demand-soars-to-40-kg-a-day-as-price-drops-rs-81700-per-tola-from-hist-21-92.html"),
               ("The Kathmandu Post: Gold past Rs200,000 a tola, adding to Nepalis' wedding costs (30 August 2025)", "https://kathmandupost.com/money/2025/08/30/gold-past-rs200-000-a-tola-adding-to-nepalis-wedding-costs"),
               ("The Kathmandu Post: Gold sales soar on pent-up purchases for weddings (24 November 2021)", "https://kathmandupost.com/money/2021/11/24/gold-sales-soar-on-pent-up-purchases-for-weddings"),
               ("The Himalayan Times: Gold glitters amid economic slowdown (29 October 2023)", "https://thehimalayantimes.com/business/gold-glitters-amid-economic-slowdown"),
               ("Nepali Times: All that glitter (2 March 2001)", "https://nepalitimes.com/all-that-glitter"),
               ("ShareSansar (Kantipur): Indian goldsmiths raking in the moolah (22 August 2011)", "https://www.sharesansar.com/newsdetail/indian-goldsmiths-raking-in-the-moolah"),
               ("Kantipur: Even in 11 years, the gold wage directory was not made (14 December 2024)", "https://ekantipur.com/business/2024/12/14/en/even-in-11-years-the-gold-wage-demand-directory-was-not-made-55-30.html"),
               ("ShareSansar (Kathmandu Post): Four jewellery stores face action (11 September 2015)", "https://www.sharesansar.com/newsdetail/four-jewellery-stores-face-action"),
               ("Onlinekhabar: Nearly 4 kg gold seized after clearing customs at TIA (27 February 2025)", "https://english.onlinekhabar.com/nearly-4-kg-gold-seized-after-clearing-customs-at-tia.html"),
               ("Republica: Gold price jumps Rs 20,500 per tola as government doubles customs rate to 20% (31 May 2026)", "https://myrepublica.nagariknetwork.com/index.php/news/gold-price-jumps-by-rs-20500-per-tola-as-govt-doubles-customs-rate-to-20-pc-41-57.html"),
               ("Onlinekhabar: Gold price unset for a week amid nationwide jewellers' protest (10 July 2025)", "https://english.onlinekhabar.com/gold-price-unset-for-a-week-amid-nationwide-jewellers-protest.html")])
