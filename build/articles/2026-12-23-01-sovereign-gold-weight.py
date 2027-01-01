_SV_COINS = [("Quarter sovereign", 2.0, "13.50 mm"), ("Half sovereign", 3.99, "19.30 mm"), ("Sovereign", 7.98, "22.05 mm"),
             ("Double sovereign", 15.98, "28.40 mm"), ("Five sovereign piece", 39.9, "36.00 mm")]
_sv_coin_rows = [[n, f"{w:g} g", d, f"{w * 0.9167:.2f} g", money(melt(w, 22, "GBP"), "GBP")] for n, w, d in _SV_COINS]
_sv_conv = [["1 sovereign coin", "7.98 g", f"{7.98 / OZT:.4f}", f"{7.98 / TOLA:.4f}", "22K (916.7)"],
            ["1 pawn or jewellery sovereign", "8 g", f"{8 / OZT:.4f}", f"{8 / TOLA:.4f}", "Any karat, usually 22K"],
            ["Half pawn", "4 g", f"{4 / OZT:.4f}", f"{4 / TOLA:.4f}", "Any karat"],
            ["5 pawn", "40 g", f"{40 / OZT:.4f}", f"{40 / TOLA:.4f}", "Any karat"],
            ["10 pawn", "80 g", f"{80 / OZT:.4f}", f"{80 / TOLA:.4f}", "Any karat"]]
_sv_val = [["1 sovereign coin (7.98 g, 22K)", money(melt(7.98, 22)), money(melt(7.98, 22, "GBP"), "GBP"), money(melt(7.98, 22, "LKR"), "LKR", 0), money(melt(7.98, 22, "INR"), "INR", 0)],
           ["1 pawn of 22K (8 g)", money(melt(8, 22)), money(melt(8, 22, "GBP"), "GBP"), money(melt(8, 22, "LKR"), "LKR", 0), money(melt(8, 22, "INR"), "INR", 0)],
           ["1 pawn of 24K (8 g)", money(melt(8, 24)), money(melt(8, 24, "GBP"), "GBP"), money(melt(8, 24, "LKR"), "LKR", 0), money(melt(8, 24, "INR"), "INR", 0)]]


def _sv_dated(faq=False):
    """Dated metal value of one sovereign coin and one 22K pawn at the reference spot price; plain fallback without it."""
    from registry import REF, ref_has, ref_karat_g, money_ref
    if not REF:
        return ("Multiply 8 g by the price of one gram of 22K gold for a pawn, or 7.98 g for a sovereign coin. "
                "The live Sri Lanka and UK price pages show today's figures.")
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    coin = f"{money_ref(7.98 * ref_karat_g(22))}"
    pawn = f"{money_ref(8 * ref_karat_g(22))}"
    lkr = f" ({money_ref(8 * ref_karat_g(22), 'LKR', 0)})" if ref_has("LKR") else ""
    gbp = f" ({money_ref(7.98 * ref_karat_g(22), 'GBP')})" if ref_has("GBP") else ""
    s = (f"At the last reported spot price ({when}), the gold in one sovereign coin was worth about {coin}{gbp}, "
         f"and the gold in one 8 g pawn of 22K about {pawn}{lkr}, before any dealer's premium, making charge or buyer's deduction.")
    return s if faq else f"<p>{s} Prices move every day: see the live <a href=\"/gold-price/lkr/\">gold price in Sri Lanka</a> per pawn and the <a href=\"/gold-price/gbp/\">gold price in pounds</a>.</p>"


guide("sovereign-gold-weight", "Sovereign Gold Weight: 7.98 g Coin and the 8 g Pawn", "Sovereign gold weight",
      "A gold sovereign coin weighs 7.98 g of 22K gold, about 7.32 g pure. In Sri Lanka and South India, a sovereign or pawn of jewellery gold means 8 g.",
      "tola", 6, EX + f'''
<p><strong>A British gold sovereign coin weighs 7.98 grams and is struck in 22 carat gold, so it holds about 7.32 grams of pure gold. In Sri Lanka, a sovereign or pawn (pawuma) of gold is a unit of weight, not a coin: it means 8 grams, and jewellery sold or pawned by the pawn is usually 22 carat.</strong> The two are 0.02 grams apart in weight and are easy to mix up when you read a price.</p>
{_sv_dated()}
<p>The <a href="/tools/gold-unit-converter/">gold unit converter</a> turns pawn, grams, troy ounces and tola into each other and shows the value at today's price.</p>

<h2>How much does a sovereign coin weigh?</h2>
<p>The Royal Mint, which strikes the coin, gives the weight of a sovereign as 7.98 g, its diameter as 22.05 mm and its alloy as 22 carat gold. It lists the fineness as 0.9167 and the gold content as 7.322. The Royal Mint says the sovereign was first struck in 1817, for George III.</p>
<p>The Royal Mint strikes the sovereign in five sizes. All are 916.7 gold (22 carat), so each size holds the same share of pure gold.</p>
{tbl(["Coin", "Weight", "Diameter", "Pure gold (weight × 0.9167)", "Example gold value"], _sv_coin_rows, "Gold sovereign coin weights and sizes")}
<p>Weights and diameters are the Royal Mint's. The pure gold column is our calculation from those weights, and the value column uses our <strong>example</strong> price, before any dealer's premium. Coin dealers sell sovereigns above their gold value and buy them back below it; <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a> explains how those prices are set, and <a href="/guides/how-to-spot-fake-gold-coins/">how to spot fake gold coins</a> shows how weight and diameter are used to check a coin. Before you buy one, <a href="/guides/how-to-buy-gold-sovereigns/">how to buy gold sovereigns</a> compares bullion, proof and dated coins and the premium on each.</p>

<h2>What is a pawn of gold in Sri Lanka?</h2>
<p>In Sri Lanka, jewellers quote gold by the sovereign, which The Sunday Times (Sri Lanka) describes as 8 grams of gold, commonly called pawuma. The Morning also gives one pawn as 8 grammes. The unit takes its name from the coin, but it is rounded to a whole 8 g and is used for jewellery of any karat. When a shop quotes "22 carat per pawn", it means the price of 8 g of 22K gold; a 24 carat or 18 carat price per pawn is the price of 8 g of that karat.</p>
<p>The Sunday Times of 14 September 2025 quoted one Colombo retailer at Rs 300,000 per sovereign for 24 carat gold, Rs 275,000 to Rs 280,000 for 22 carat and Rs 235,000 for 18 carat. A banker in the same report said the gold most commonly pawned is 22 carat. Those are dated retail quotes from one shop, not today's price; our <a href="/guides/gold-rate-in-colombo-today/">gold rate in Colombo</a> page tracks the Sea Street sovereign rate by date.</p>
<p>The Central Bank of Sri Lanka publishes a daily gold price in rupees per troy ounce. It derives the figure from the US dollar price of one troy ounce on Reuters or Bloomberg at the start of the business day and the bank's indicative US dollar spot exchange rate. To turn that into a price per pawn of 24K, divide by 31.1035 and multiply by 8. Shops then add their margin, and for jewellery a making charge. Our <a href="/gold-price/lkr/">gold price in Sri Lanka</a> page shows the result per pawn for 24K and 22K, and <a href="/guides/how-to-buy-gold-in-sri-lanka/">how to buy gold in Sri Lanka</a> shows how a shop adds the making charge and, at a VAT registered jeweller, 18% VAT to that rate.</p>

<h2>Sovereign in South India</h2>
<p>In Chennai, the daily 22K rate is also quoted per sovereign of 8 grams, next to the price per gram. Our <a href="/guides/gold-rate-in-chennai-today/">gold rate in Chennai</a> page gives the dated rate per gram and per sovereign, and the reported daily rate is the gram rate multiplied by 8. Check which unit a quote uses before you compare it with a price per gram.</p>

<h2>Sovereign and pawn conversions</h2>
{tbl(["Amount", "Grams", "Troy ounces", "Tola", "Karat"], _sv_conv, "Sovereign and pawn converted to grams, troy ounces and tola")}
<p>A troy ounce is 31.1035 g and a tola is 11.6638 g. Other local units, such as the vori, tael and baht, are compared in <a href="/guides/gold-weight-units-around-the-world/">gold weight units around the world</a>, and the standard figures are on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>

<h2>Is a pawn of 22K the same gold as a sovereign coin?</h2>
<p>Nearly. Both are 22 carat, but a pawn is 8 g while the coin is 7.98 g. A pawn of 22K gold therefore holds about {8 * 0.9167:.3f} g of pure gold, against the Royal Mint's 7.322 g for the coin: a difference of about 0.01 g. That gap is small next to the gap between what a coin dealer charges for a sovereign and what a jeweller charges for 8 g of 22K jewellery, which carries a making charge. The 916 mark that 22K jewellery carries is explained in <a href="/guides/what-is-916-gold/">what is 916 gold</a>.</p>

<h2>Example values</h2>
<p>All figures are <strong>examples</strong> at our example gold price and exchange rates. They are the value of the gold only.</p>
{tbl(["Item", "US dollars", "Pounds", "Sri Lankan rupees", "Indian rupees"], _sv_val, "Example gold value of a sovereign coin and a pawn")}''',
      faqs=[("How many grams is 1 sovereign of gold?", "A sovereign coin weighs 7.98 grams of 22 carat gold, according to the Royal Mint. As a jewellery unit in Sri Lanka and South India, one sovereign or pawn means 8 grams."),
            ("How many grams is 1 pawn of gold in Sri Lanka?", "One pawn (pawuma) is 8 grams of gold. The karat is stated separately: a 22 carat price per pawn is the price of 8 grams of 22 carat gold."),
            ("How much pure gold is in a sovereign coin?", "About 7.32 grams. The Royal Mint lists the coin at 7.98 grams with a fineness of 0.9167 and a gold content of 7.322."),
            ("How much does a half sovereign weigh?", "3.99 grams, with a diameter of 19.30 mm, in the same 22 carat gold as the full sovereign. That is about 3.66 grams of pure gold."),
            ("How much is a sovereign of gold worth today?", _sv_dated(faq=True))],
      tools=[("/tools/gold-coin-melt-value/", "Gold Coin Melt Value"), ("/tools/gold-unit-converter/", "Gold Unit Converter"), ("/gold-price/lkr/", "Gold price in Sri Lanka"), ("/gold-price/gbp/", "Gold price in pounds")],
      keyfigs=[("Sovereign coin", "7.98 g, 22K"), ("Pure gold in a sovereign", "7.322 g"), ("1 pawn (Sri Lanka)", "8 g")],
      sources=[("The Royal Mint: The Sovereign 2018 gold bullion coin (weight, fineness, gold content, first struck 1817)", "https://www.royalmint.com/collect/archive/the-sovereign-2018-gold-bullion-coin/"),
               ("The Royal Mint: Sovereign weight (five sizes, diameters, 916.7 alloy)", "https://lifestyle.royalmint.com/sovereign/weight"),
               ("The Royal Mint: The Sovereign 2022 gold proof coin (22 carat, 7.98 g, 22.05 mm)", "https://royalmint.com/sovereign/sovereign-2022-gold-coin"),
               ("Central Bank of Sri Lanka: Gold price (in LKR), how the daily price is derived", "https://www.cbsl.gov.lk/en/node/2615"),
               ("The Sunday Times (Sri Lanka), 14 September 2025: Gold sovereign price on the boil", "https://www.sundaytimes.lk/250914/news/gold-sovereign-price-on-the-boil-driven-by-record-highs-in-global-markets-612204.html"),
               ("The Morning, 28 March 2022: Local gold prices hit all time high (one pawn is 8 g)", "https://www.themorning.lk/local-gold-prices-hit-all-time-high")],
      date="2026-12-23")
