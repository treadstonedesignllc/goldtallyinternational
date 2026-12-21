def _pw_latest(kind="p"):
    """Latest All Pakistan Sarafa Gems and Jewellers Association rate from src/static/data/local-rates.json via national_rate("pkr"),
    kept current by A04. 22K falls back to 91.67% of 24K and is labelled when only 24K is held."""
    from content_prices import national_rate
    e, when = national_rate("pkr")
    gr = (e or {}).get("gold", {})
    if not e or "24" not in gr:
        if kind == "faq":
            return ("There are two figures. The national rate of the All Pakistan Sarafa Gems and Jewellers Association was Rs 388,236 per tola for 24K on "
                    "19 December 2026; the Peshawar bazaar board that day was Rs 415,000. Ask the shop which one it is using.")
        if kind == "key":
            return ("24K, 19 Dec 2026 (APGJSA)", "Rs 388,236 per tola")
        return ""
    c22 = "" if "22" in gr else " (calculated at 91.67%)"
    g22 = gr.get("22", round(gr["24"] * 0.9167))
    t24, t22 = gr["24"] * TOLA, g22 * TOLA
    if kind == "faq":
        return (f"The latest national association rate in our record, of {when}, was Rs {gr['24']:,} per gram for 24K, about Rs {t24:,.0f} per tola, and Rs {g22:,} "
                f"per gram for 22K{c22}, about Rs {t22:,.0f} per tola, before making charges and tax. The Peshawar bazaar board usually quotes well above it: "
                "Rs 415,000 per tola for 24K on 19 December 2026, so ask the shop which rate it is using.")
    if kind == "key":
        return (f"24K, {when} (APGJSA)", f"Rs {t24:,.0f} per tola")
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest national rate: on {when} the All Pakistan Sarafa Gems and Jewellers Association rate was Rs {gr["24"]:,} per gram for 24K, '
            f'about Rs {t24:,.0f} per tola, and Rs {g22:,} per gram for 22K{c22}, about Rs {t22:,.0f} per tola</strong>{cite}, before making charges and tax. '
            'Per tola figures are the per gram rate multiplied by 11.6638. Peshawar shops usually quote a higher bazaar board, explained below.</p>')


# 19 December 2026, 24K per tola. National rate: APGJSA as carried by UrduPoint (Rs 388,236 per tola, Rs 332,849 per 10 g, 22K Rs 305,112 per 10 g).
# City boards: Pakera (19 Dec 2026, Karachi Saraf Jewellers Association board via SarafaRate, buying rate).
_pw_apg, _pw_apg10, _pw_apg22_10 = 388236, 332849, 305112
_pw_board = 415000
_pw_boards = [("Peshawar", 415000), ("Gilgit", 405500), ("Quetta", 405000), ("Rawalpindi", 403500), ("Karachi", 403300), ("Islamabad", 403200), ("Lahore", 403000)]
_pw_board_rows = [[c, f"Rs {v:,}", (f"Rs {v - 403300:,} more" if v > 403300 else f"Rs {403300 - v:,} less") if c != "Karachi" else "reference", f"Rs {v - _pw_apg:,}", f"{(v / _pw_apg - 1) * 100:.1f}%"] for c, v in _pw_boards]
_pw_gap_apg = _pw_board - _pw_apg
_pw_gap_pct = (_pw_board / _pw_apg - 1) * 100

# What rate websites showed as "the Peshawar rate" for 24K per tola, opened 21 Dec 2026.
_pw_sites = [("Sarafa.pk", "21 Dec 2026, 06:57", 378600, "not stated"),
             ("UrduPoint", "19 Dec 2026 (announced)", 388236, "national association rate"),
             ("PakGold", "20 Dec 2026, 22:19", 398100, "Rawalpindi and Islamabad sarafa benchmark"),
             ("Hamariweb", "21 Dec 2026, 10:33", 402700, "national rate, not a Peshawar board"),
             ("todaygoldrate.pk", "21 Dec 2026, 10:30", 414700, "Peshawar, Rs 12,000 above its national figure"),
             ("Gold.pk", "19 Dec 2026, 18:51", 415700, "Peshawar board, asking (bidding Rs 414,700)")]
_pw_site_rows = [[n, d, f"Rs {v:,}", b] for n, d, v, b in _pw_sites]
_pw_site_spread = max(v for _, _, v, _ in _pw_sites) - min(v for _, _, v, _ in _pw_sites)

# Karats: national 24K and 22K published; Peshawar board 24K published; other cells calculated by purity.
_pw_r22 = _pw_apg22_10 / _pw_apg10
assert abs(_pw_r22 - 0.9167) < 0.0005
_pw_k = [("24K", 1.0, "published (both)"), ("22K", _pw_r22, "national published, board calculated"), ("21K", 0.875, "calculated"), ("18K", 0.75, "calculated")]
_pw_k_rows = [[k, f"Rs {_pw_apg * p:,.0f}", f"Rs {_pw_board * p:,.0f}", f"Rs {_pw_board * p / TOLA:,.0f}", s] for k, p, s in _pw_k]

# Example: a 2 tola 22K piece priced off each rate, with making at 8% (machine made) and 20% (handmade or bridal), per the ranges
# todaygoldrate.pk gives for Peshawar (machine made 8 to 12%, handmade tribal 15 to 25%, bridal sets 20 to 30%). Before sales tax.
_pw_bill = []
for _lbl, _r24 in (("National rate (APGJSA)", _pw_apg), ("Peshawar board", _pw_board)):
    _gv = _r24 * _pw_r22 * 2
    for _m in (8, 20):
        _mk = _gv * _m / 100
        _pw_bill.append([_lbl, f"{_m}%", f"Rs {_gv:,.0f}", f"Rs {_mk:,.0f}", f"Rs {_gv + _mk:,.0f}"])
_pw_bill_gap = (_pw_board - _pw_apg) * _pw_r22 * 2

guide("gold-rate-in-peshawar-today", "Gold Rate in Peshawar Today: 24K, 22K per Tola, Andar Shehr", "Gold rate in Peshawar",
      "Gold rate in Peshawar today per tola: why the Peshawar board runs about Rs 11,700 above Karachi, Andar Shehr and Saddar markets, making charges.",
      "tola", 8, live("PKR", "Peshawar") + featured("gold-rate-in-peshawar-today") + EX + f'''
{_pw_latest()}
<p><strong>Gold in Peshawar is quoted on its own bazaar board, which runs well above the rest of Pakistan. On 19 December 2026 the Peshawar board was Rs 415,000 per tola for 24K, Rs 11,700 above Karachi's Rs 403,300, and Rs {_pw_gap_apg:,} ({_pw_gap_pct:.1f}%) above the national association rate of Rs 388,236.</strong> Before a shop weighs your gold, ask which rate it is applying and for which day. The live card above is converted from the world price and is neither of these.</p>

<h2>Why the Peshawar rate is higher than Karachi</h2>
<p>Pakistan's daily rate is set in Karachi. The All Pakistan Sarafa Gems and Jewellers Association announces a national rate that newspapers carry; city bazaars then quote their own boards around a Karachi reference. Pakera, a Pakistani news site, compared the boards for 19 December 2026 using the Karachi Saraf Jewellers Association board as recorded by the rate service SarafaRate, and found that Peshawar was Rs 11,700 a tola above Karachi on every one of the 22 board days it checked, the largest and steadiest gap of any city.</p>
{tbl(["City board, 19 Dec 2026", "24K per tola", "Against Karachi", "Above APGJSA (Rs)", "Above APGJSA (%)"], _pw_board_rows, "24K gold per tola on city bazaar boards against Karachi and the All Pakistan Sarafa Gems and Jewellers Association rate, 19 December 2026")}
<p>No official body explains the gap. Pakera reports that Peshawar traders say much of their gold comes from Dubai and Saudi Arabia and is settled in dollars, with buyers from across Khyber Pakhtunkhwa. The gap is not new: The Express Tribune reported in June 2011 that Peshawar closed at a record Rs 51,850 a tola when Karachi, Lahore, Islamabad and Faisalabad were at Rs 49,500, a gap of about 4.7%, and the Sarafa Association Peshawar put the rise down to the dollar's gain against the rupee.</p>

<h2>Which number is "the Peshawar rate"?</h2>
<p>Rate websites do not agree on what the Peshawar rate is, because some show the national rate, some a Rawalpindi benchmark and some the Peshawar board. These are the 24K per tola figures each showed for Peshawar when we opened them on 21 December 2026.</p>
{tbl(["Website", "Rate dated", "24K per tola", "What the figure is"], _pw_site_rows, "24K gold per tola shown as the Peshawar rate by six websites, opened 21 December 2026")}
<p>The spread is Rs {_pw_site_spread:,} a tola, close to 10%. On a 5 tola bridal set that is the difference between two quite different bills. Ask the shop to write on the receipt the rate it used, its date and whether it is the national rate or the Peshawar board. Gold.pk showed the Peshawar board's bidding and asking figures Rs 1,000 apart on 19 December 2026 (Rs 414,700 and Rs 415,700), the same spread as Karachi's.</p>

<h2>Rates by karat, per tola and gram</h2>
<p>The national association published 24K per tola and per 10 g, and 22K per 10 g, for 19 December 2026 (Rs 332,849 and Rs {_pw_apg22_10:,} per 10 g). The Peshawar board figure is 24K only. Every other cell is calculated by purity, so treat it as a guide, not a quote.</p>
{tbl(["Karat", "National rate per tola", "Peshawar board per tola", "Peshawar board per gram", "Figure"], _pw_k_rows, "Gold rates by karat in Peshawar, 19 December 2026: national association rate and Peshawar bazaar board")}
<p>Peshawar jewellers still weigh in tola, masha and ratti: a petition heard by the Peshawar High Court in July 2023 noted that these are the units used locally while the world uses grams. One tola is 11.6638 g and 12 masha; one masha is 8 ratti. Our <a href="/guides/tola-to-grams/">tola to grams</a> guide converts all three, and the <a href="/tools/karat-purity-converter/">karat and purity converter</a> works out any other karat.</p>

<h2>Gold markets in Peshawar</h2>
<ul>
<li><strong>Andar Shehr, the old city.</strong> Peshawar's main jewellery market, inside the walled city. The Express Tribune reported in April 2013 that it had more than 400 jewellery shops with about 6,000 people working in the trade, and that the market has its own body, the Ander Shehr Market Traders Association. An AFP report carried by Dawn in July 2011 said there are hundreds of shops in the main market and thousands more in the surrounding streets, that vehicles and pushcarts were barred from it for security, and that the market association sold the right to sweep its lanes, where workers sift the dust for gold filings, to a contractor for Rs 20,000.</li>
<li><strong>Saddar and the Cantonment.</strong> A second cluster of jewellers on Saddar Road. In June 2026 jewellers in Saddar Bazaar shut their shops and set up a protest camp on Saddar Road against FBR raids (ProPakistani). The rate site todaygoldrate.pk lists separate sarafa associations for Andar Shehr and for Peshawar Cantt, and says showrooms in the Cantonment add a retail premium over old city workshops.</li>
<li><strong>Qissa Khwani, Khyber Bazaar and Meena Bazaar.</strong> Old city streets near Andar Shehr. Dawn reported in April 2012 that bomb blasts in Meena Bazaar and Khyber Bazaar had driven customers away and that Peshawar jewellers were sending ornaments to Thailand and China to sell.</li>
<li><strong>Namak Mandi.</strong> Peshawar's gemstone market, where stones from Afghanistan are cut for export (The News, October 2022). It is the place for gem settings rather than the gold rate.</li>
</ul>
<p>Peshawar also supplies the wider province: a Kohat jeweller told Dawn in 2021 that he buys his raw material in Peshawar.</p>

<h2>Who represents Peshawar jewellers</h2>
<p>The trade's provincial body is the Jewellers and Goldsmiths Association of Khyber Pakhtunkhwa, whose provincial president Amin Hussain Babar was among the traders who met the Peshawar police chief in January 2026, when old city jewellers struck for three days across Peshawar and other cities of the province over the arrest of shopkeepers (The Express Tribune, 16 January 2026). In June 2026 the association led the Saddar shutdown against repeated FBR raids, saying jewellers were ready to pay tax but objected to surprise inspections (ProPakistani, 5 June 2026). Each market also has its own traders' association.</p>

<h2>Making charges and a sample bill</h2>
<p>Making charges (ujrat or mazdoori) are added to the gold rate, and no Peshawar body publishes them. Rate websites give ranges: todaygoldrate.pk puts them at 8% to 12% for machine made jewellery, 15% to 25% for handmade tribal pieces and 20% to 30% for full Pashtun bridal sets, and says old city workshops charge less than Cantonment showrooms; Goldz quotes Rs 1,500 to Rs 5,000 per tola depending on the bazaar. The table prices the same 2 tola (23.33 g) 22K piece at the national rate and at the Peshawar board of 19 December 2026, with making at 8% and 20%. The figures are examples, before sales tax.</p>
{tbl(["Rate used", "Making", "22K gold value", "Making charge", "Total before tax (example)"], _pw_bill, "Example bills for a 2 tola 22K piece in Peshawar, national rate against the Peshawar board, 19 December 2026")}
<p>The rate alone moves the gold value of this one piece by about Rs {_pw_bill_gap:,.0f}, more than many making charges. Sales tax on jewellery is set out in our guide to <a href="/guides/how-to-buy-gold-in-pakistan/">how to buy gold in Pakistan</a>. Ask for the making charge as a total in writing and compare shops with the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>; <a href="/guides/gold-making-charges-explained/">making charges explained</a> shows how quotes differ.</p>

<h2>Selling gold in Peshawar</h2>
<ul>
<li><strong>Ask which rate you are paid on.</strong> If you bought at the Peshawar board, check whether the shop buys back at the board or at the lower national rate; on 19 December 2026 that difference was about Rs {_pw_gap_apg:,} a tola for 24K.</li>
<li><strong>Making charges are not paid back.</strong> You are paid for the gold content, less any deduction for impurity or wastage the shop states.</li>
<li><strong>Bring the receipt.</strong> It shows the karat, the weight and the rate you paid, and helps the shop accept the piece without a dispute.</li>
</ul>
<p>Our guide to <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> shows how to check an offer against melt value.</p>

<h2>Purity, testing and the rules buyers asked the court for</h2>
<p>We found no public hallmarking or assay office for gold in Peshawar. In July 2023 the Peshawar High Court asked the government to reply to a petition by 35 residents seeking rules for the gold trade: one gold rate across the country, a standard manual for certification and laboratory testing, fixed labour and polish rates and a defined wastage allowance (Dawn, 15 July 2023). The respondents included the State Bank of Pakistan and the Pakistan Standards and Quality Control Authority's Peshawar zone. Until such rules exist, ask for an electronic or XRF test reading before you pay, have the karat written on the receipt, and for a large purchase get a second test at another shop. Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains what each test shows.</p>

<h2>Carrying gold to and from Peshawar</h2>
<p>Peshawar is the last city before the Torkham crossing, and the courts treat gold moving across the border as a serious offence. In December 2026 an anti-terrorism court in Peshawar sentenced ten men to between 3 and 10 years in a gold smuggling and terror financing case in which gold and cash worth about Rs 120 million were seized (Tribal News Network via MENAFN, 2 December 2026); in October 2025 a Peshawar anti-terrorism court heard a case over 6 kg of gold seized in Khyber district that was allegedly bound for Afghanistan through Torkham (Pakhtun Digital). Keep a receipt for any gold you carry. If you fly into Peshawar with jewellery bought abroad, the allowance and the duty are in our guide to <a href="/guides/bringing-gold-to-pakistan/">how much gold you can bring to Pakistan</a>. Other city pages: <a href="/guides/gold-rate-in-karachi-today/">Karachi</a>, <a href="/guides/gold-rate-in-islamabad-today/">Islamabad</a> and <a href="/guides/gold-rate-in-lahore-today/">Lahore</a>. Past rates do not indicate future prices.</p>''',
      faqs=[("What is the gold rate in Peshawar today?", _pw_latest("faq")),
            ("Why is gold more expensive in Peshawar than in Karachi?", "The Peshawar bazaar board runs above the Karachi reference: by Rs 11,700 a tola on 19 December 2026 and on each of the 22 board days Pakera checked. No official body explains it; Peshawar traders told Pakera much of their gold comes from Dubai and Saudi Arabia and is settled in dollars."),
            ("Where is the gold market in Peshawar?", "The main one is Andar Shehr in the walled old city, with more than 400 jewellery shops according to The Express Tribune (2013). A second cluster is in Saddar, on Saddar Road in the Cantonment."),
            ("What are making charges in Peshawar?", "No Peshawar body publishes them. Rate websites give 8% to 12% for machine made jewellery, 15% to 30% for handmade and bridal pieces, or Rs 1,500 to Rs 5,000 per tola. Get the total in writing before you pay."),
            ("How many grams is a masha?", "One masha is one twelfth of a tola, about 0.972 g, and one ratti is one eighth of a masha, about 0.1215 g. Peshawar jewellers still use tola, masha and ratti.")],
      tools=[("/gold-price/pkr/", "Gold price in Pakistan"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[_pw_latest("key"), ("Peshawar board, 19 Dec 2026", "Rs 415,000 per tola"), ("Above Karachi board", "Rs 11,700 per tola")],
      date="2026-12-21",
      sources=[("Pakera: Why the gold rate is not the same in every Pakistani city (city boards and APGJSA rate, 19 December 2026)", "https://pakera.pk/gold-rate-difference-cities-pakistan/"),
               ("UrduPoint: Gold rate in Peshawar (APGJSA rate announced 19 December 2026)", "https://www.urdupoint.com/business/peshawar-gold-rates.html"),
               ("Gold.pk: Gold rates in Peshawar (city board bidding and asking, 19 December 2026)", "https://gold.pk/gold-rates-peshawar-pew.php"),
               ("todaygoldrate.pk: Gold rate in Peshawar today (21 December 2026; markets and making charges)", "https://todaygoldrate.pk/gold-rate-peshawar/"),
               ("Hamariweb: Gold rate today Peshawar (21 December 2026)", "https://hamariweb.com/finance/gold_rate/peshawar"),
               ("PakGold: Gold rate in Peshawar today (20 December 2026)", "https://www.pakgold.net/gold-rate-peshawar"),
               ("Sarafa.pk: Gold rate in Peshawar today (21 December 2026)", "https://www.sarafa.pk/en/gold-rate/peshawar"),
               ("Goldz: Gold rate in Peshawar today (20 December 2026; making charges by bazaar)", "https://goldz.pk/gold-rate-peshawar/"),
               ("The Express Tribune: Unusual movement, gold hits record only in Peshawar (10 June 2011)", "https://tribune.com.pk/story/185887/unusual-movement-gold-hits-record-only-in-peshawar"),
               ("The Express Tribune: Demanding action, jewellers observe shutter-down strike (Andar Shehr, 26 April 2013)", "https://tribune.com.pk/story/540520/demanding-action-jewellers-observe-shutter-down-strike"),
               ("The Express Tribune: Jewellers' strike in K-P enters third day (16 January 2026)", "https://tribune.com.pk/story/2587358/jewellers-strike-in-k-p-enters-third-day"),
               ("ProPakistani: Peshawar gold market completely shut down after repeated FBR raids (5 June 2026)", "https://propakistani.pk/2026/06/05/peshawar-gold-market-completely-shut-down-after-repeated-fbr-raids/"),
               ("Dawn (AFP): Gold dust lures scavengers in Pakistan city (22 July 2011)", "https://www.dawn.com/news/645996"),
               ("Dawn: Violence forces jewellers to seek markets abroad (2 April 2012)", "https://www.dawn.com/news/707298"),
               ("Dawn: PHC seeks govt reply to plea asking for rules to regulate gold business (15 July 2023)", "https://www.dawn.com/news/1764737"),
               ("The News: Lost in Peshawar's gemstone market (25 October 2022)", "https://thenews.com.pk/print/1003330-lost-in-peshawar-s-gemstone-market"),
               ("Dawn: Kohat jeweller's items popular at home and abroad (9 March 2021)", "https://www.dawn.com/news/1611428"),
               ("MENAFN (Tribal News Network): 10 sentenced in Peshawar gold smuggling and terror financing case (2 December 2026)", "https://menafn.com/1112055257/10-Sentenced-In-Peshawar-Gold-Smuggling-And-Terror-Financing-Case"),
               ("Pakhtun Digital: Gold smuggling to Afghanistan, major breakthroughs in ongoing investigations (9 October 2025)", "https://pakhtundigital.com/gold-smuggling-to-afghanistan-major-breakthroughs-in-ongoing-investigations/")])
