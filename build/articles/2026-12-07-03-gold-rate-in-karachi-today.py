def _kr_latest(kind="lede"):
    """Latest association rate (A33, 19 Dec), from src/static/data/local-rates.json via national_rate("pkr"), kept current by A04.
    A04 stores the announced 24K rate per gram; 22K is calculated at 91.67% unless stored. Falls back to the dated 22 December record."""
    from content_prices import national_rate
    e, when = national_rate("pkr")
    gr = (e or {}).get("gold", {})
    if not e or "24" not in gr:
        return None
    c22 = "" if "22" in gr else " (calculated at 91.67%)"
    g22 = gr.get("22", round(gr["24"] * 0.9167))
    t24, t22 = gr["24"] * TOLA, g22 * TOLA
    if kind == "faq":
        return (f"The latest rate in our record, of {when}, was Rs {gr['24']:,} per gram for 24K, about Rs {t24:,.0f} per tola, and Rs {g22:,} per gram for 22K{c22}, "
                f"about Rs {t22:,.0f} per tola, as announced by the All Pakistan Sarafa Gems and Jewellers Association. Check the day's rate with your jeweller before you pay.")
    if kind == "key":
        return (f"24K, {when}", f"Rs {t24:,.0f} per tola")
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'On {when} it was Rs {gr["24"]:,} per gram for 24K, about Rs {t24:,.0f} per tola, and Rs {g22:,} per gram for 22K{c22}, about Rs {t22:,.0f} per tola.</strong>{cite} '
            'Per tola figures are the per gram rate multiplied by 11.6638, so they can differ by a few rupees from the announced tola rate.')


def _kr_lede():
    rec = ("On Tuesday 22 December 2026 it was Rs 381,636 per tola and Rs 327,191 per 10 g for 24K, down Rs 5,900 per tola in a day, with gold at $3,591 an ounce internationally, "
           "according to the association's rates reported by MM News.")
    head = ("<p><strong>The gold rate in Karachi is the sarafa rate announced each trading day by the All Pakistan Sarafa Gems and Jewellers Association, "
            "quoted for 24K gold per tola and per 10 grams. ")
    tail = ("The live card above shows today's value from the world price. The rate is the price of the gold only. "
            "Jewellers add a making charge, and the karat of the piece decides how much of the 24K rate applies.</p>")
    latest = _kr_latest()
    if latest is None:
        return (head + rec + "</strong> At 22K purity (91.67%) that 24K rate works out to about Rs 349,846 per tola and Rs 299,936 per 10 g. " + tail)
    return (head + latest + " " + tail + "\n<p>" + rec.replace("it was", "the rate was", 1)
            + " At 22K purity (91.67%) that works out to about Rs 349,846 per tola and Rs 299,936 per 10 g; the karat table further down uses these 22 December figures.</p>")


_kr_t24 = 381636
_kr_g10 = 327191
_kr_hist = [["1 December 2026", "Rs 386,936", "Rs 331,735", "$3,644"],
            ["2 December 2026", "Rs 384,936", "Not reported", "Not reported"],
            ["3 December 2026", "Rs 391,536", "Rs 335,679", "$3,690"],
            ["5 December 2026", "Rs 401,936", "Rs 344,595", "$3,794"],
            ["11 December 2026", "Rs 389,136", "Rs 333,621", "$3,666"],
            ["12 December 2026", "Rs 395,536", "Rs 339,108", "$3,730"],
            ["22 December 2026", "Rs 381,636", "Rs 327,191", "$3,591"]]
_kr_k = [(24, 1.0), (22, 0.9167), (21, 0.875), (18, 0.75)]
_kr_rows = [[f"{k}K", f"Rs {_kr_t24 * p:,.0f}", f"Rs {_kr_g10 * p:,.0f}", f"Rs {_kr_g10 * p / 10:,.0f}"] for k, p in _kr_k]
_kr_ex = [[f"{k}K", money(g(k, "PKR"), "PKR", 0), money(g(k, "PKR") * TOLA, "PKR", 0)] for k in (24, 22, 21)]

guide("gold-rate-in-karachi-today", "Gold Rate in Karachi Today: 24K, 22K per Tola and 10 Gram", "Gold rate in Karachi",
      "Gold rate in Karachi today per tola and 10 grams: the latest dated sarafa rate for 24K, 22K and 21K, who sets it, making charges and purity testing.",
      "tola", 8, live("PKR", "Karachi") + featured("gold-rate-in-karachi-today") + EX + f'''
{_kr_lede()}

<h2>Who sets the Karachi gold rate</h2>
<p>The daily rate reported by Pakistan's newspapers is announced in Karachi. ARY News attributed the 3 December 2026 figures to the All Pakistan Sarafa Gems and Jewellers Association, and Dawn has reported its rates in the same way through 2025 and 2026. The Competition Commission of Pakistan, in its assessment of the gold market, describes the Karachi Sarafa Association as playing a central role in the daily rate announcements. The rate follows the international price per ounce and the rupee exchange rate, and the association publishes the international figure it used alongside the local one.</p>

<h2>Recent Karachi rates</h2>
<p>The table shows 24K rates reported for December 2026 by Pakistan Observer, ARY News and Business Recorder, with the international price the association cited. They are a dated record, not today's rate. The 5 December rate was the highest in this record: ARY News reported Rs 401,936 per tola, and Rs 315,890 per 10 g for 22K.</p>
{tbl(["Date", "24K per tola", "24K per 10 g", "International, per ounce"], _kr_hist, "Karachi sarafa gold rates, 1 to 22 December 2026")}
<p>On 3 December silver was Rs 5,049 per tola; the <a href="/silver-price/pkr/">silver price today in Pakistan</a> gives the current spot-based figure per tola and 10 grams. For scale, Dawn reported 24K at Rs 551,662 per tola on 29 January 2026, near the year's high. Past rates do not indicate future prices.</p>

<h2>Rates by karat</h2>
<p>The association quotes 24K. Lower karats are priced from it by purity, and the reported 22K rate per 10 g matches the 24K rate multiplied by 0.9167. The table applies the same method to the 22 December 2026 rate. Only the 24K per tola and per 10 g figures were published; the rest are calculated. Our <a href="/ur/gold-price/pkr/" hreflang="ur">Urdu gold rate page</a> gives the 24K, 22K, 21K and 18K rates per tola in Urdu.</p>
{tbl(["Karat", "Per tola", "Per 10 g", "Per gram"], _kr_rows, "Gold rates by karat calculated from the 22 December 2026 Karachi 24K rate")}
<p>One tola is 11.6638 g, so the per 10 g rate is the tola rate divided by 1.16638. Our <a href="/guides/tola-to-grams/">tola to grams</a> guide explains the unit, and <a href="/guides/21k-gold-explained/">21K gold explained</a> covers the karat most often used for Karachi jewellery.</p>

<h2>How the rate relates to the world price</h2>
<p>You can rebuild a tola rate from the world price: divide the price per troy ounce by 31.1035 to get the price per gram, multiply by 11.6638 for a tola, then convert at the dollar to rupee rate. The table uses our example price and exchange rate, not the Karachi rate.</p>
{tbl(["Karat", "Per gram (example)", "Per tola (example)"], _kr_ex, "Example gold value per gram and tola in rupees")}
<p>The published Karachi rate will not always match a figure built this way exactly, so treat the method as a check, not a quote. The live figure is on our <a href="/gold-price/pkr/">gold price in Pakistan</a> page. If you are weighing a purchase in the Gulf against the Karachi rate, our guide to the <a href="/guides/bringing-gold-to-pakistan/">gold allowance at Pakistan airports</a> explains what you may bring in and how to declare it.</p>

<h2>Where Karachi buys gold</h2>
<p>A 2014 Dawn report described the Sarafa Bazaar in Kharadar, in Karachi's old city, as the city's biggest gold market, with narrow lanes of jewellers, goldsmiths and polishers working on site. Shopkeepers there told Dawn that their jewellery was made in 21K and their gold biscuits (small bars) were 24K. Wherever you buy in the city, ask which day's association rate the shop is applying.</p>

<h2>Making charges and buy back</h2>
<p>Karachi jewellers add a making charge, often called labour or mazdoori. It may be quoted per tola, per gram or as a total. One Kharadar jeweller told Dawn in 2014 that the making charge is not counted when you sell a piece back. In other words, when you sell, you are paid for the gold, less any deduction, and not for the work. Ask for the making charge and the buy back deduction in writing before you pay. Our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> shows how to compare quotes, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> builds a full bill.</p>

<h2>Testing purity in Karachi</h2>
<p>The Competition Commission of Pakistan reports that more than 90% of the country's gold trade takes place outside formal channels and points to weak compliance with hallmarking and quality standards. A stated karat is not always independently checked, so:</p>
<ul>
<li>Ask for an electronic or XRF test and see the reading.</li>
<li>Have the karat written on the receipt.</li>
<li>For a large purchase, get a second test from another shop or a laboratory.</li>
</ul>
<p>Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains what each test can and cannot show.</p>

<h2>Receipts and records</h2>
<p>A Karachi receipt should show the shop's name and address, the karat, the weight in tola and grams, the rate used and its date, the making charge and the total. Keep it with a photo of the piece and the test reading. Our guide on <a href="/guides/how-to-buy-gold-in-pakistan/">how to buy gold in Pakistan</a> covers the full process, and the <a href="/guides/gold-rate-in-lahore-today/">gold rate in Lahore</a> page covers Lahore's markets. In the capital, shops quote a bazaar board that ran about Rs 15,000 a tola above the association rate on 19 December 2026; see the <a href="/guides/gold-rate-in-islamabad-today/">gold rate in Islamabad</a>. Peshawar's board runs about Rs 11,700 a tola above Karachi's; see the <a href="/guides/gold-rate-in-peshawar-today/">gold rate in Peshawar</a>. Faisalabad sat within Rs 100 of Karachi on 21 December 2026; see the <a href="/guides/gold-rate-in-faisalabad-today/">gold rate in Faisalabad</a>.</p>''',
      faqs=[("Who announces the gold rate in Karachi?", "The All Pakistan Sarafa Gems and Jewellers Association announces the daily 24K rate per tola and per 10 g. Newspapers such as Dawn and ARY News report it."),
            ("What is the latest reported gold rate in Karachi?", _kr_latest("faq") or "On 22 December 2026, 24K gold was Rs 381,636 per tola and Rs 327,191 per 10 g, according to the association's rates reported by MM News. At 22K purity that is about Rs 349,846 per tola. Check the day's rate with your jeweller before you pay."),
            ("How is the 22K rate worked out from the 24K rate?", "Multiply the 24K rate by 0.9167, the purity of 22K gold. The 3 December 2026 figures follow this: Rs 335,679 times 0.9167 is about Rs 307,716 per 10 g."),
            ("Is the gold rate the same in Karachi and Lahore?", "The association's daily rate is reported nationally and shops across Pakistan start from it. Ask each shop which rate it is applying and compare making charges.")],
      tools=[("/gold-price/pkr/", "Gold price in Pakistan"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[_kr_latest("key") or ("24K, 22 Dec 2026", "Rs 381,636 per tola"), ("1 tola", "11.6638 g"), ("22K purity", "91.67%")],
      date="2026-12-07", updated="2026-12-23",
      corrections=[("2026-12-19", "The opening answer, the latest rate FAQ and the key figure gave only the 12 December rate on a page about today's rate. They now show the latest rate announced by the association, updated with each new announcement; the 12 December figures stay as a dated record.")],
      sources=[("MM News: Gold prices fall Rs5,900 per tola in Pakistan (APSGJA rates, 22 December 2026)", "https://mmnews.tv/gold-prices-fall-rs5900-per-tola-in-pakistan-as-silver-drops/"),
               ("Business Recorder: Gold price per tola gains Rs6,400 in Pakistan (APGJSA rates, 12 December 2026)", "https://www.brecorder.com/news/40453296/gold-price-per-tola-gains-rs6400-in-pakistan"),
               ("Business Recorder: Gold price per tola plunges Rs11,500 in Pakistan (APGJSA rates, 11 December 2026)", "https://www.brecorder.com/news/40453160/gold-price-per-tola-plunges-rs11500-in-pakistan"),
               ("ARY News: Gold surges to Rs401,936 per tola (All Pakistan Sarafa Gems and Jewellers Association, 5 December 2026)", "https://arynews.tv/gold-surges-to-rs401936-per-tola-as-international-prices-rally"),
               ("Express Tribune: Gold crosses Rs400,000 per tola (APGJSA rates, 5 December 2026)", "https://tribune.com.pk/story/2644096/gold-crosses-rs400000-per-tola")])
