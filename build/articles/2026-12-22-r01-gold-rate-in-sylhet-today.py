_sy_vori = 11.664
# Rates come from src/static/data/bajus-history.json (newest verified BAJUS change, with its report URLs), as on the Dhaka and Chattogram pages.
import json as _sy_json, datetime as _sy_dt
_sy_last = _sy_json.load(open(_os.path.join(_os.path.dirname(__file__), "..", "src", "static", "data", "bajus-history.json"), encoding="utf-8"))["rows"][-1]
_sy_d = _sy_dt.date.fromisoformat(_sy_last["effective"])
_sy_date = f"{_sy_d.day} {_sy_d.strftime('%B %Y')}"
_sy_short = f"{_sy_d.day} {_sy_d.strftime('%b %Y')}"
_sy_src = " and ".join(x["publisher"] for x in _sy_last["sources"])
_sy_rows = [[k, f"Tk {p:,}", f"Tk {p / _sy_vori:,.0f}", f"Tk {p / 16:,.0f}"]
            for k, p in [("22K", _sy_last["k22"]), ("21K", _sy_last["k21"]), ("18K", _sy_last["k18"]), ("Traditional", _sy_last["trad"])]]

# 22 December 2026 BAJUS cut (Jugantor via Outlook Bangla, 22 Dec 2026 10:51): shown only while our verified record is older.
_sy_dec22 = {"22K": 200504, "21K": 191523, "18K": 164521, "trad": 134078}
_sy_newer = _sy_d < _sy_dt.date(2026, 12, 22)
_sy_note = ("" if not _sy_newer else
            f" Jugantor reported on 22 December 2026 that BAJUS cut the rate again that day, to Tk {_sy_dec22['22K']:,} per vori for 22K; our record adds a change once a second report confirms it.")

# What MarketsHost showed as "gold price in Sylhet", opened 22 Dec 2026 (page stamp 11:30 AM +06), per gram.
_sy_mh = {"24K": 18446.40, "22K": 16909.20, "18K": 13834.81}
_sy_mh_steps = [["World spot price, 24K per gram", "US$115.90"], ["Times its exchange rate (124.93 taka per dollar)", "Tk 14,479"],
                ["Plus its 25% \"import duty\"", "Tk 18,099"], ["Plus its 4% \"retail premium\"", "Tk 18,823"],
                ["Less its 2% \"Sylhet local market adjustment\"", "Tk 18,446"]]
_sy_cmp = [["22K", f"Tk {_sy_dec22['22K']:,}", f"Tk {_sy_mh['22K'] * _sy_vori:,.0f}", f"{(_sy_mh['22K'] * _sy_vori / _sy_dec22['22K'] - 1) * 100:+.1f}%"],
           ["18K", f"Tk {_sy_dec22['18K']:,}", f"Tk {_sy_mh['18K'] * _sy_vori:,.0f}", f"{(_sy_mh['18K'] * _sy_vori / _sy_dec22['18K'] - 1) * 100:+.1f}%"],
           ["24K", "no BAJUS grade", f"Tk {_sy_mh['24K'] * _sy_vori:,.0f}", "not comparable"]]

# Selling: BAJUS terms in the 19 and 22 Dec 2026 notices (Jugantor): exchange 9%, cash purchase of old gold 15%, making at least 8%.
_sy_sell_vori = 2
_sy_gold = _sy_last["k22"] * _sy_sell_vori
_sy_sell_rows = [["Gold value of 2 vori 22K at the " + _sy_short + " rate", f"Tk {_sy_gold:,}"],
                 ["Exchange for new jewellery (9% deducted)", f"Tk {_sy_gold * 0.91:,.0f}"],
                 ["Cash sale of old gold (15% deducted)", f"Tk {_sy_gold * 0.85:,.0f}"],
                 ["Making charge on a new 2 vori piece at the 8% minimum", f"Tk {_sy_gold * 0.08:,.0f}"]]

# Osmani airport, 26 Nov 2026 (UNB): 681 g of raw 24K gold from 8 passengers, Tk 2,91,926 realised. 681 / 11.664 = 58.385 vori; x Tk 5,000 = Tk 291,924.
_sy_air_vori = 681 / _sy_vori
_sy_air_duty = _sy_air_vori * 5000

guide("gold-rate-in-sylhet-today", "Gold Price in Sylhet Today: BAJUS Rate per Vori", "Gold price in Sylhet",
      "Gold price in Sylhet today: the BAJUS rate per vori and gram, why some Sylhet rate sites differ, Zindabazar markets, selling deductions and Osmani airport duty.",
      "tola", 8, live("BDT", "Sylhet") + featured("gold-rate-in-sylhet-today") + f'''
<p><strong>The gold price in Sylhet is the national rate set by the Bangladesh Jewellers Association (BAJUS), the same figure used in Dhaka and Chattogram. In the latest change in our verified record, effective {_sy_date}, 22K gold was Tk {_sy_last['k22']:,} per vori (bhori), about Tk {_sy_last['k22'] / _sy_vori:,.0f} per gram, with VAT included.</strong>{_sy_note} Sylhet shops add a making charge on top, and BAJUS now sets a minimum of 8% for it. A few rate websites publish a separate "Sylhet price" worked out from the world price; it is not the rate shops in Zindabazar charge.</p>

<h2>BAJUS rates that Sylhet shops use</h2>
<p>BAJUS announces one rate for the whole country, and it applies in every jewellery shop from the time stated in the notice. Sylhet's own press reports these national notices, not a city rate: Sylheter Kantho reported on 2 July 2026 that the BAJUS pricing committee met at 9 am and the new rate applied in all shops from 10 am the same day, and Sylhet Mirror carried the 22 May 2025 change the same way. We found no separate rate list from the Sylhet branch of BAJUS. The rates below took effect on {_sy_date}, as reported by {_sy_src}. Per gram and per ana figures are calculated, with 1 vori = 11.664 g = 16 ana.</p>
{tbl(["Grade", "Per vori, " + _sy_short, "Per gram (calculated)", "Per ana (calculated)"], _sy_rows, "BAJUS gold rates effective " + _sy_date + ", VAT included")}
<p>BAJUS changed its rate 159 times in 2026 up to 22 December, against 93 times in the whole of 2025, Outlook Bangla reported. Every change since November 2026 is in our <a href="/guides/bajus-gold-price-history/">BAJUS gold price history</a>, and the live card above shows the world price in taka.</p>

<h2>Why some "Sylhet gold price" sites show a different figure</h2>
<p>Search for the gold price in Sylhet and some results are not BAJUS rates at all. On 22 December 2026 (stamped 11:30 am Bangladesh time) MarketsHost showed 24K at Tk 18,446 per gram for Sylhet and described its own method, step by step:</p>
{tbl(["MarketsHost step", "24K per gram"], _sy_mh_steps, "How MarketsHost builds its Sylhet figure, 22 December 2026")}
<p>Its 22K and 18K figures are that result multiplied by 22/24 and 18/24. Against the BAJUS rate announced for the same day, the result looks like this:</p>
{tbl(["Grade", "BAJUS, 22 Dec 2026, per vori", "MarketsHost Sylhet, per vori (calculated)", "Difference"], _sy_cmp, "BAJUS rate against a formula-based Sylhet figure, 22 December 2026")}
<p>Three points show why this is not a shop rate. BAJUS publishes no 24K retail grade, so a 24K "Sylhet rate" has no shop equivalent. The 25% duty in the formula is not how Bangladesh charges a traveller: duty on a gold bar is a fixed Tk 5,000 per vori (see the airport section below). And the same page's header and 7 day table showed Tk 18,823 for Chittagong, the figure before its Sylhet adjustment. Use such pages only as a rough guide to the world price; the bill in a Sylhet shop starts from the BAJUS notice.</p>

<h2>Where Sylhet buys gold: Zindabazar and Bandar Bazar</h2>
<p>Most of the city's jewellers are in and around Zindabazar. Jewellers list shops in <strong>Al-Hamra Shopping City</strong> (for example shops 411 and 413) and in <strong>Sylhet Plaza</strong> on Hazrat Shahjalal Road, and a 2023 guide to Sylhet's markets names Shukriya Market in Zindabazar for jewellery shops. For weddings, the same guide describes <strong>City Super Market</strong>, at the junction of Bandar Bazar Road and Jail Road, as a place to buy wedding saris, jewellery and sherwanis in one building.</p>
<p>The trade body is the <strong>Sylhet district branch of BAJUS</strong>, with its office in Rangmahal Tower in the city. Its committee for 2026 to 2028 took office on 27 October 2026, Londonview24 reported, with a stated aim of protecting jewellery traders' interests. The branch also speaks for shops on security: after a jeweller on the fourth floor of Al-Hamra reported a loss of 250 vori in a theft on 9 January 2025, the branch held a rally at the Central Shaheed Minar in Chowhatta on 30 January (Prothom Alo). Kotwali police later reported three arrests in Cumilla and the recovery of 5 vori 12 ana.</p>

<h2>Making charges and what you get when you sell</h2>
<p>The BAJUS notices of 19 and 22 December 2026, as published by Jugantor, set out the terms every member shop follows, in Sylhet as elsewhere:</p>
<ul>
<li><strong>Making charge:</strong> set by design, at least 8% of the gold value.</li>
<li><strong>Exchange for new jewellery:</strong> 9% of the value deducted.</li>
<li><strong>Selling old gold for cash:</strong> 15% deducted.</li>
<li><strong>VAT:</strong> included in the rate; no separate VAT deduction on sale and no VAT added on gold.</li>
</ul>
<p>These terms have changed before. The BAJUS guidelines of July 2023 set 10% for exchange, 20% for a cash sale and a minimum making charge of Tk 300 per gram, and said a shop may buy old jewellery only from its owner, recording the seller's name, address, mobile number and national ID (The Financial Express). Bring your national ID and the original receipt when you sell. The table applies the December 2026 terms to an example piece:</p>
{tbl(["2 vori of 22K, example", "Amount"], _sy_sell_rows, "Exchange and cash sale value of 2 vori of 22K gold at the " + _sy_date + " BAJUS rate")}
<p>Shops may apply their own stone and design deductions on top, so ask for the figure in writing. Our guides to <a href="/guides/gold-making-charges-explained/">making charges</a> and <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">getting the best price for gold jewellery</a> show how to check a quote, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> builds the full bill.</p>

<h2>Gold through Osmani International Airport</h2>
<p>Biman flies to Sylhet direct from Dubai and Jeddah, and customs at Osmani airport check arriving passengers for gold. On 26 November 2026, UNB reported, National Security Intelligence and customs teams found 681 g of raw 24K gold on eight passengers from Jeddah on flight BG-236; customs valued it at Tk 1.15 crore and collected Tk 2,91,926 in revenue. That figure matches the fixed duty on gold bars: 681 g is {_sy_air_vori:.2f} vori, and {_sy_air_vori:.2f} × Tk 5,000 = Tk {_sy_air_duty:,.0f}. Larger undeclared loads are seized: customs found more than 23 kg on Dubai flight BG-248 on 8 December 2023 (Prothom Alo), and about 1.5 kg of gold paste on one passenger from Dubai on 25 April 2025 (The Daily Star).</p>
<p>The allowance is the same at all Bangladesh airports: jewellery up to 100 g duty free and one gold bar up to 117 g a year with duty. Our guide to the <a href="/guides/bringing-gold-to-bangladesh/">gold allowance at Bangladesh airports</a> sets out the rules and how to declare, and <a href="/guides/is-gold-cheaper-in-dubai/">Is gold cheaper in Dubai?</a> compares Gulf prices with Bangladesh.</p>

<h2>Checks before you pay in Sylhet</h2>
<ol>
<li>Ask which BAJUS notice the shop is using, with its date and time.</li>
<li>Check the karat mark on the piece: BAJUS rules since 2023 require hallmarked jewellery, and its notices list "21K hallmarked" as a grade.</li>
<li>Watch the weighing and get the weight in grams and in vori, ana and roti.</li>
<li>Agree the making charge as an amount in taka, not only a percentage.</li>
<li>Get a receipt with karat, weight, rate, making charge and total; you will need it to sell.</li>
</ol>
<p>The <a href="/tools/gold-unit-converter/">unit converter</a> turns vori and ana into grams. For other cities, see the <a href="/guides/gold-rate-in-dhaka-today/">gold price in Dhaka</a> and the <a href="/guides/gold-rate-in-chattogram-today/">gold price in Chattogram</a>; for the whole process, <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a>.</p>''',
      faqs=[("Is the gold price in Sylhet different from Dhaka?", "No. BAJUS sets one national rate that applies in every member shop from the time in its notice, so Sylhet and Dhaka shops start from the same rate per vori. Making charges differ by shop and design, with a BAJUS minimum of 8%."),
            ("What is the 22K gold price in Sylhet?", f"In the latest BAJUS change in our verified record, effective {_sy_date}, 22K gold was Tk {_sy_last['k22']:,} per vori, about Tk {_sy_last['k22'] / _sy_vori:,.0f} per gram, VAT included. Check the newest BAJUS notice on the day you buy."),
            ("Why does a website show a lower Sylhet gold price than BAJUS?", "Some sites calculate a figure from the world price, an exchange rate, an assumed duty and a premium, then apply a city adjustment. On 22 December 2026 one such site showed 22K at about Tk 197,229 per vori for Sylhet, 1.6% below the BAJUS rate of Tk 200,504. Shops charge the BAJUS rate."),
            ("How much is deducted when I sell gold in Sylhet?", "Under the BAJUS terms published in December 2026, 15% is deducted when you sell old gold for cash and 9% when you exchange it for new jewellery. Bring your national ID and the original receipt."),
            ("Where are the gold shops in Sylhet?", "Mostly in Zindabazar, including Al-Hamra Shopping City, Sylhet Plaza and Shukriya Market, with wedding jewellery also sold at City Super Market near Bandar Bazar.")],
      tools=[("/gold-price/bdt/", "Gold price in Bangladesh"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator")],
      keyfigs=[("22K, " + _sy_short, f"Tk {_sy_last['k22']:,} per vori"), ("Cash sale deduction", "15% (BAJUS, Dec 2026)"), ("Bar duty at Osmani airport", "Tk 5,000 per vori")],
      date="2026-12-22",
      sources=[(f"{x['publisher']}: {x['title']} (BAJUS rate effective {_sy_date})", x["url"]) for x in _sy_last["sources"]] + [
               ("Jugantor: 22 ক্যারেট স্বর্ণের ভরি কত? (22 December 2026; BAJUS notice, making charge minimum 8%, exchange 9%, cash sale 15%)", "https://www.jugantor.com/economics/1202548"),
               ("Outlook Bangla: স্বর্ণ ক্রেতাদের জন্য সুখবর (22 December 2026; BAJUS cut effective 22 December, 159 changes in 2026)", "https://outlookbangla.com/2026/12/22/%E0%A6%B8%E0%A7%8D%E0%A6%AC%E0%A6%B0%E0%A7%8D%E0%A6%A3-%E0%A6%95%E0%A7%8D%E0%A6%B0%E0%A7%87%E0%A6%A4%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B0-%E0%A6%9C%E0%A6%A8%E0%A7%8D%E0%A6%AF-%E0%A6%B8%E0%A7%81/"),
               ("Sylheter Kantho: দেশের বাজারে স্বর্ণের দাম ভরিতে বাড়লো ২২১৬ টাকা (2 July 2026; BAJUS rate applies in all shops from 10 am)", "https://sylheterkantho.net/2026/07/02/330538/"),
               ("Sylhet Mirror: Gold prices rise, bhori Tk 1.69 lakh (22 May 2025)", "https://sylhetmirror.com/2025/05/22/gold-prices-rise-bhori-tk-1-69-lakh"),
               ("MarketsHost: Gold price in Sylhet (opened 22 December 2026, stamped 11:30 am +06; formula method)", "https://www.marketshost.com/gold-price/bd/sylhet/"),
               ("Londonview24: বাজুস সিলেট জেলা শাখার নবনির্বাচিত কমিটির দায়িত্ব হস্তান্তর (29 October 2026; Rangmahal Tower office, 2026 to 2028 committee)", "https://londonview24.com/%E0%A6%AC%E0%A6%BE%E0%A6%9C%E0%A7%81%E0%A6%B8-%E0%A6%B8%E0%A6%BF%E0%A6%B2%E0%A7%87%E0%A6%9F-%E0%A6%9C%E0%A7%87%E0%A6%B2%E0%A6%BE-%E0%A6%B6%E0%A6%BE%E0%A6%96%E0%A6%BE%E0%A6%B0-%E0%A6%A8%E0%A6%AC/"),
               ("Prothom Alo: সিলেটে চুরি হওয়া ‘২৫০ ভরি’ সোনা উদ্ধারে উদ্যোগ নেওয়ার দাবিতে সমাবেশ (30 January 2025; BAJUS Sylhet rally, Al-Hamra)", "https://www.prothomalo.com/bangladesh/district/u3evh4ck3k"),
               ("BD Sylhet News: Al-Hamra Shopping Centre, Zindabazar, theft case, three arrests (4 February 2025)", "https://bdsylhetnews.net/news/details/102553/"),
               ("Goofly24: সিলেট শহরের মার্কেটসমূহ (9 June 2023; Shukriya Market, City Super Market)", "https://goofly24.com/%E0%A6%B8%E0%A6%BF%E0%A6%B2%E0%A7%87%E0%A6%9F%E0%A7%87%E0%A6%B0-%E0%A6%AE%E0%A6%BE%E0%A6%B0%E0%A7%8D%E0%A6%95%E0%A7%87%E0%A6%9F/"),
               ("Jhuma Gold and Diamond: branches (Al-Hamra Shopping City and Sylhet Plaza, Zindabazar)", "https://jhumagolddiamond.com/our-branches/"),
               ("The Financial Express: BAJUS rolls out new jewellery guidelines (21 July 2023)", "https://thefinancialexpress.com.bd/trade/bajus-rolls-out-new-jewellery-guidelines"),
               ("UNB: Gold worth Tk 1.15 crore seized from 8 passengers at Sylhet airport (26 November 2026)", "https://unb.com.bd/category/Bangladesh/gold-worth-tk-115-crore-seized-from-8-passengers-at-sylhet-airport/201353"),
               ("Prothom Alo: Large amount of gold seized from a flight at Sylhet airport (8 December 2023)", "https://en.prothomalo.com/bangladesh/f6ictrtq91"),
               ("The Daily Star: 1.5kg liquid gold seized at airport (25 April 2025)", "https://www.thedailystar.net/node/3879931")])
