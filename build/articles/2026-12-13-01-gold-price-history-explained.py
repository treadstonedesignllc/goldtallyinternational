import json as _gph_json, datetime as _gph_dt


def _gph_load():
    """Last two months of daily closes from the site's price feed (src/static/data/gold-closes.json), read at build time.
    Returns [] if the file is missing, older than 7 days or too short, and the section is then left out."""
    try:
        d = _gph_json.load(open(_os.path.join(_AD, "..", "..", "src", "static", "data", "gold-closes.json"), encoding="utf-8"))
        upd = _gph_dt.datetime.fromisoformat(d["updated"].replace("Z", "+00:00"))
        if (_gph_dt.datetime.now(_gph_dt.timezone.utc) - upd).days > 7:
            return []
        pts = [p for p in d["points"] if float(p["c"]) > 0]
        return pts if len(pts) >= 12 else []
    except Exception:
        return []


def _gph_day(s):
    d = _gph_dt.date.fromisoformat(s)
    return f"{d.day} {d.strftime('%B %Y')}"


_gph_pts = _gph_load()
_gph_recent = ""
if _gph_pts:
    _hi = max(_gph_pts, key=lambda p: p["c"])
    _lo = min(_gph_pts, key=lambda p: p["c"])
    _first, _last = _gph_pts[0], _gph_pts[-1]
    _chg = (_last["c"] / _first["c"] - 1) * 100
    _rows = [["First close in the period", _gph_day(_first["d"]), f"${_first['c']:,.2f}"],
             ["Highest close", _gph_day(_hi["d"]), f"${_hi['c']:,.2f}"],
             ["Lowest close", _gph_day(_lo["d"]), f"${_lo['c']:,.2f}"],
             ["Latest close", _gph_day(_last["d"]), f"${_last['c']:,.2f}"]]
    _gph_recent = (f'<h2>The last two months of daily closes</h2>'
                   f'<p>For the most recent history, our price feed records the daily closing price of gold in US dollars per troy ounce. Over the {len(_gph_pts)} trading days from {_gph_day(_first["d"])} to {_gph_day(_last["d"])}, the close moved as follows:</p>'
                   + tbl(["Point", "Date", "Close (USD per troy ounce)"], _rows, "Daily gold closes, last two months, from our price feed") +
                   f'<p>From the first to the latest close in this period, the price changed by {_chg:+.1f}%. ')
else:
    _gph_recent = "<h2>The most recent prices</h2><p>"

guide("gold-price-history-explained", "Gold Price History: Key Prices From 1971 to 2025", "Gold price history",
      "Gold price history in US dollars per ounce: the fixed $35 price to 1971, the 1980 high, the 1999 to 2001 lows and the record 2025 average, with sources.",
      "tola", 8, f'''
<p><strong>Gold was fixed at $35 per troy ounce until 15 August 1971, when the United States stopped exchanging dollars for gold. Since then the price has been set by the market: it reached a record London afternoon fix of $850 on 21 January 1980, averaged about $270 to $280 from 1999 to 2001, and averaged a record $3,431 in 2025. In the third quarter of 2026 it averaged $4,262, according to the World Gold Council.</strong> All figures on this page are US dollars per troy ounce (31.1035 g), the unit the world gold price is quoted in. This page records what happened. It does not forecast what the price will do next.</p>

<h2>Gold price history at a glance</h2>
{tbl(["Date or period", "Gold price (USD per troy ounce)", "What it was", "Source"], [
    ["Up to 15 August 1971", "$35", "Official price at which the US exchanged dollars for gold", "Federal Reserve History; US State Department"],
    ["17 January 1980", "$800", "First reached, a record at the time", "Christian Science Monitor, 18 January 1980"],
    ["21 January 1980", "$850", "London afternoon fix, record high of that era", "Christian Science Monitor, 22 January 1980"],
    ["1999 (average)", "$278.98", "Annual average", "Royal Mint"],
    ["2000 (average)", "$279.11", "Annual average", "Royal Mint"],
    ["2001 (average)", "$271.04", "Annual average", "Royal Mint"],
    ["2024 (average)", "$2,386.2", "LBMA PM price, annual average", "World Gold Council"],
    ["2025 (average)", "$3,431.5", "LBMA PM price, highest annual average on record", "World Gold Council"],
    ["October to December 2025 (average)", "$4,135.2", "Record quarterly average at the time", "World Gold Council"],
    ["April to June 2026 (average)", "$4,506.3", "Quarterly average", "World Gold Council, Q3 2026 report"],
    ["July to September 2026 (average)", "$4,262.2", "Quarterly average, up 23% on a year earlier", "World Gold Council, Q3 2026 report"],
], "Gold price milestones in US dollars per troy ounce")}
<p>The averages are not the price on any single day. An annual average smooths out the highs and lows inside the year, so a year's peak is always above its average and its low is always below it.</p>

<h2>What was the price of gold before 1971?</h2>
<p>Under the Bretton Woods system, US dollars could be exchanged for gold at a fixed rate of $35 an ounce, a price set by the US Congress. On the evening of 15 August 1971, President Nixon announced that the "gold window" would close: foreign governments could no longer exchange their dollars for gold. The Federal Reserve's history of the event says the international monetary system in effect became a fiat one, meaning money no longer backed by gold.</p>
<p>The fixed system did not end at once. In the Smithsonian Agreement of December 1971, the leading economies set new fixed exchange rates around a devalued dollar. According to the US State Department's history office, market pressure forced a further devaluation of the dollar in February 1973, and in March 1973 six European Community members floated their currencies jointly against the dollar, which effectively ended the Bretton Woods fixed rate system. From then on, the gold price has moved with supply and demand rather than an official rate.</p>

<h2>The 1980 high and the long fall that followed</h2>
<p>Once the price was free to move, it rose fast. The Royal Mint records that gold topped $800 an ounce in January 1980. Reports in the Christian Science Monitor at the time date the first $800 price to Thursday 17 January 1980, after news of fighting in Afghanistan, and the peak to Monday 21 January 1980, when gold reached $852 on European markets and was fixed in London that afternoon at $850. The price then spent much of the next two decades well below that level. The Royal Mint gives annual averages of $278.98 in 1999, $279.11 in 2000 and $271.04 in 2001, about a third of the 1980 high in nominal terms.</p>
<p>The Royal Mint then traces the climb that followed: back over $300 in 2002, over $400 in 2004, $600 in 2006, well over $900 in 2009 and above $1,200 in 2010.</p>

<h2>What was the average gold price each year from 2021 to 2025?</h2>
<p>The yearly average gold price rose from $1,799 per troy ounce in 2021 to $3,431.5 in 2025, according to the World Gold Council's full year Gold Demand Trends reports. Each figure below is the annual average of the LBMA Gold Price PM in US dollars per troy ounce, as published by the World Gold Council, read on the report named in the row. The per gram column divides that figure by 31.1035 grams; it is the price of pure 24 karat gold, before any dealer premium, making charge or tax.</p>
{tbl(["Year", "Average (USD per troy ounce)", "Average (USD per gram, 24K)", "Change on the year before", "Source and date"], [
    ["2021", "$1,799", "$57.84", "About 2% higher than 2020, as stated", "WGC Gold Demand Trends Full Year 2021, 28 January 2022"],
    ["2022", "$1,800.09", "$57.87", "+0.1%, our calculation from the two figures", "WGC Gold Demand Trends Full Year 2023, 31 January 2024 (the Full Year 2022 report, 31 January 2023, gives $1,800)"],
    ["2023", "$1,940.54", "$62.39", "8% higher than 2022, as stated", "WGC Gold Demand Trends Full Year 2023, 31 January 2024"],
    ["2024", "$2,386.2", "$76.72", "+23%, as stated", "WGC Gold Demand Trends Full Year 2024, 5 February 2025"],
    ["2025", "$3,431.5", "$110.33", "+44%, as stated", "WGC Gold Demand Trends Full Year 2025, 29 January 2026"],
], "Yearly average gold price 2021 to 2025, LBMA Gold Price PM, World Gold Council")}
<p>Each of 2022, 2023, 2024 and 2025 set a new record annual average at the time it was reported. 2021 and 2022 were almost level: the 2022 average was only about one dollar above 2021, even though the price moved widely inside both years. From 2023 the averages climbed faster, and the 2025 average was nearly twice the 2021 one. Earlier full year reports for 2019 and 2020 state quarterly averages and year end prices but no annual average, so those years are not in this table. For the price per gram in your own currency and karat today, see the <a href="/gold-price/usd/">gold price in US dollars</a> page and the other currency pages it links.</p>

<h2>2025: the record year</h2>
<p>The World Gold Council's Gold Demand Trends report for full year 2025, published on 29 January 2026, gives the clearest recent figures:</p>
{tbl(["Measure (2025)", "Figure", "Change or comparison"], [
    ["Annual average gold price (LBMA PM)", "$3,431.5 per troy ounce", "Up 44% on 2024 ($2,386.2)"],
    ["New all time highs in the year", "53", "LBMA PM price"],
    ["Fourth quarter average price", "$4,135.2 per troy ounce", "Up 55% on a year earlier"],
    ["Total gold demand, including over the counter", "5,002.3 tonnes", "Above 5,000 tonnes for the first time"],
    ["Value of that demand", "US$555 billion", "Up 45% on 2024"],
    ["Central bank purchases", "863 tonnes", "Bought by central banks during the year"],
    ["Inflows into gold ETFs", "801 tonnes", "Added to gold exchange traded funds"],
], "Gold market figures for 2025, World Gold Council")}
<h2>2026 so far</h2>
<p>The World Gold Council's Gold Demand Trends report for the third quarter of 2026, published on 3 November 2026, gives these figures. The full year 2026 report is due after the year ends, so this table will be updated then.</p>
{tbl(["Measure", "Figure", "Change or comparison"], [
    ["Average gold price, April to June 2026 (LBMA PM)", "$4,506.3 per troy ounce", "Quarterly average"],
    ["Average gold price, July to September 2026 (LBMA PM)", "$4,262.2 per troy ounce", "Up 23% on a year earlier ($3,456.5); third highest quarterly average on record"],
    ["Total gold demand in the third quarter", "1,369 tonnes", "Down 1% on a year earlier"],
    ["Value of that demand", "US$188 billion", "Up 22% on a year earlier"],
    ["Central bank purchases in the third quarter", "321 tonnes", "675 tonnes in the first nine months of 2026"],
    ["Inflows into gold ETFs in the third quarter", "211 tonnes", "Global ETF holdings a record 4,256 tonnes"],
], "Gold market figures for 2026 to the end of September, World Gold Council")}
<p>The third quarter average was below the second quarter's, but higher than any full year average before 2026. For the price on any day since 14 October 2026, see the daily closes below. Our page <a href="/guides/gold-price-2026/">Gold in 2026: the year in data</a> sets out the quarterly averages per gram in US dollars, dirhams and riyals.</p>

<p>The LBMA PM price is the afternoon London benchmark, and the World Gold Council uses it for its average prices. The <a href="/guides/gold-spot-price-explained/">gold spot price explained</a> guide shows how spot and benchmark prices differ.</p>

{_gph_recent}The <a href="/gold-price/usd/">gold price in the USA</a> page shows the live price and a history chart that updates every day. To look up the closing price on one day, by karat and per gram, ounce or tola, use <a href="/tools/gold-price-on-a-date/">gold price on a date</a>, which covers each trading day from 14 October 2026.</p>

<h2>How to read a gold price history chart</h2>
<ul>
<li><strong>Check the currency.</strong> Long run charts are almost always in US dollars. In your own currency the history can look very different, because exchange rates move too. Our country pages, such as the <a href="/guides/bajus-gold-price-history/">BAJUS gold price history</a> for Bangladesh, show local prices.</li>
<li><strong>Check the unit.</strong> World prices are per troy ounce of pure gold. Divide by 31.1035 for the price per gram, and multiply by the purity for a karat; <a href="/guides/troy-ounce-vs-ounce/">troy ounce vs ounce</a> explains the unit.</li>
<li><strong>Check whether the line is daily or averaged.</strong> A chart of annual averages hides the peaks and dips inside each year.</li>
<li><strong>Check whether it is adjusted for inflation.</strong> Most charts show nominal prices, the dollars of each day. An inflation adjusted chart restates past prices in today's money, which makes the 1980 high look much larger next to recent prices.</li>
</ul>
<p>A history chart shows where the price has been. It does not show where it will go, and nothing on Gold Tally International predicts prices. To value gold you own at today's price, use the <a href="/tools/gold-value-calculator/">gold value calculator</a>, and for every standard unit and purity see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>.</p>''',
      faqs=[("What was the price of gold in 1971?", "$35 per troy ounce, the official price at which the United States exchanged dollars for gold, until President Nixon closed the gold window on 15 August 1971."),
            ("What was the highest gold price in 1980?", "$850 per troy ounce, the London afternoon fix on 21 January 1980, after gold traded as high as $852 on European markets that day. It first reached $800 on 17 January 1980."),
            ("What was the average gold price in 2025?", "$3,431.5 per troy ounce, according to the World Gold Council's full year 2025 report using the LBMA PM price. It was the highest annual average on record, up 44% on 2024."),
            ("What was the average gold price in 2023?", "$1,940.54 per troy ounce, about $62.39 per gram, according to the World Gold Council's full year 2023 report using the LBMA PM price. It was a record annual average at the time, 8% higher than 2022."),
            ("How many record highs did gold set in 2025?", "53. The World Gold Council reports that the LBMA PM gold price set 53 new all time highs during 2025."),
            ("What was the average gold price in 2026?", "The full year figure is not yet published. The World Gold Council reports that the LBMA PM price averaged $4,506.3 per troy ounce from April to June 2026 and $4,262.2 from July to September 2026, 23% higher than a year earlier."),
            ("Does gold price history predict future prices?", "No. Past prices show what happened under past conditions. They do not tell you what the price will do next, and this page makes no forecast.")],
      tools=[("/gold-price/usd/", "Gold Price in USD"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("Fixed price to 1971", "$35 per oz"), ("21 January 1980", "$850"), ("2025 average", "$3,431.5")],
      date="2026-12-13", updated="2026-12-19",
      sources=[("Federal Reserve History: Nixon Ends Convertibility of U.S. Dollars to Gold", "https://www.federalreservehistory.org/essays/gold_convertibility_ends"),
               ("US Department of State, Office of the Historian: Nixon and the End of the Bretton Woods System, 1971 to 1973", "https://history.state.gov/milestones/1969-1976/nixon-shock"),
               ("World Gold Council: Gold Demand Trends, Q3 2026 (3 November 2026)", "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-q3-2026"),
               ("World Gold Council press release: Central bank buying and ETF inflows support gold demand in Q3 (3 November 2026)", "https://www.gold.org/news-and-events/press-releases/central-bank-buying-and-etf-inflows-support-gold-demand-q3"),
               ("World Gold Council: Gold Demand Trends, Full Year 2025 (29 January 2026)", "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025"),
               ("World Gold Council: Gold Demand Trends, Full Year 2024 (5 February 2025)", "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2024"),
               ("World Gold Council: Gold Demand Trends, Full Year 2023 (31 January 2024)", "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2023"),
               ("World Gold Council: Gold Demand Trends, Full Year 2022 (31 January 2023)", "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2022"),
               ("World Gold Council: Gold Demand Trends, Full Year 2021 (28 January 2022)", "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2021"),
               ("The Royal Mint: Past performance of gold", "https://www.royalmint.com/gold-price/past-performance-of-gold/"),
               ("Christian Science Monitor: Gold hits $800 an ounce on news of Afghan clash (18 January 1980)", "https://csmonitor.com/layout/set/amphtml/1980/0118/011815.html"),
               ("Christian Science Monitor: Gold hits $852 in Europe, $1,000 in futures sales (22 January 1980)", "https://m.csmonitor.com/1980/0122/012214.html")])
