_sv_rm_weight = "https://lifestyle.royalmint.com/sovereign/weight"
_sv_rm_1978 = "https://www.royalmint.com/sovereign/all/The-1978-Gold-Bullion-Sovereign/"
_sv_vat = "https://www.gov.uk/guidance/investment-gold-coins-and-vat-notice-70121a"
_sv_cg = "https://www.gov.uk/hmrc-internal-manuals/capital-gains-manual/cg76881"

_sv_sizes = [
    ("Quarter sovereign", 2.0, "13.50 mm"),
    ("Half sovereign", 3.99, "19.30 mm"),
    ("Sovereign", 7.98, "22.05 mm"),
    ("Double sovereign", 15.98, "28.40 mm"),
    ("Five sovereign piece", 39.94, "36.02 mm"),
]
_sv_pur = 0.9167


def _sv_fine(w):
    return w * _sv_pur


_sv_rows = [[n, f"{w:g} g", d, f"{_sv_fine(w):.2f} g", money(_sv_fine(w) * g(24, "GBP"), "GBP")] for n, w, d in _sv_sizes]

_sv_full_gold = _sv_fine(7.98) * g(24, "GBP")
_sv_ex_bullion = round(_sv_full_gold * 1.05)
_sv_ex_dated = round(_sv_full_gold * 1.25)
_sv_ex_half_gold = _sv_fine(3.99) * g(24, "GBP")
_sv_ex_half = round(_sv_ex_half_gold * 1.09)


def _sv_prem(price, gold):
    return f"{(price / gold - 1) * 100:.1f}%"


_sv_ex_rows = [
    ["Bullion sovereign, recent year", money(_sv_full_gold, "GBP"), money(_sv_ex_bullion, "GBP", 0), _sv_prem(_sv_ex_bullion, _sv_full_gold), money(_sv_ex_bullion / _sv_fine(7.98), "GBP")],
    ["Older dated sovereign sold on its date", money(_sv_full_gold, "GBP"), money(_sv_ex_dated, "GBP", 0), _sv_prem(_sv_ex_dated, _sv_full_gold), money(_sv_ex_dated / _sv_fine(7.98), "GBP")],
    ["Bullion half sovereign", money(_sv_ex_half_gold, "GBP"), money(_sv_ex_half, "GBP", 0), _sv_prem(_sv_ex_half, _sv_ex_half_gold), money(_sv_ex_half / _sv_fine(3.99), "GBP")],
]

_sv_steps = [
    ("Choose bullion or collector coins", "Bullion sovereigns are priced mainly on their gold. Proof coins, sets and rare dates are priced as collectables and cost more than their gold value."),
    ("Work out the gold value", "A full sovereign weighs 7.98 g at 916.7 fineness, so it holds about 7.32 g of pure gold. Multiply that by the day's price per gram of pure gold."),
    ("Turn each quote into a premium", "Divide the dealer's price by the gold value. Compare premiums, not prices, and compare different sizes on the price per gram of pure gold."),
    ("Check the coin on delivery", "Weigh it on a scale that reads to 0.01 g and measure the diameter: 7.98 g and 22.05 mm for a full sovereign."),
    ("Keep the invoice", "Keep the dealer's name, the coin, its year and condition, the date and the price. You need it to sell and for tax records."),
]

guide("how-to-buy-gold-sovereigns", "How to Buy Gold Sovereigns: Sizes, Premiums, VAT and Checks", "How to buy gold sovereigns",
      "How to buy gold sovereigns: gold content of each size, bullion versus proof and dated coins, premium over gold value, UK VAT and how to check a coin.",
      "karat", 8, f'''
<p><strong>To buy gold sovereigns, work out the gold a coin contains, then compare dealers on the premium they charge above that gold value.</strong> A full sovereign weighs 7.98 g of 22 carat gold (916.7 fineness), which is about 7.32 g of pure gold, according to the Royal Mint's specifications. Bullion sovereigns are priced mainly on their gold; proof coins, sets and sought after dates cost more because collectors pay for them.</p>
<p>This guide covers the buying side: the sizes, what you pay above the gold, how VAT works in the UK and how to check a coin. For the weight of a sovereign in grams and the sovereign used as a unit in South India and Sri Lanka, see <a href="/guides/sovereign-gold-weight/">sovereign gold weight</a>.</p>

<h2>How much gold is in each size of sovereign?</h2>
<p>The Royal Mint strikes the sovereign in five sizes, all in the same 916.7 alloy. The pure gold column multiplies each weight by 0.9167; the value column is an <strong>example</strong> at the example gold price used across this site, not today's price.</p>
{tbl(["Coin", "Weight", "Diameter", "Pure gold", "Example gold value"], _sv_rows, "Gold sovereign sizes and gold content")}
{EX}
<p>For a value at today's price, enter the weight and 22 carat in the <a href="/tools/gold-value-calculator/">gold value calculator</a>, or see the <a href="/gold-price/gbp/">gold price in pounds</a>. Standard purity figures are on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>

<h2>Bullion, proof or dated: which sovereign are you buying?</h2>
<ul>
<li><strong>Bullion sovereigns</strong> are struck for investors. The Royal Mint lists its bullion coins by quality, and says its bullion prices include the precious metal price and any premium.</li>
<li><strong>Proof sovereigns and sets</strong> are struck to a higher finish for collectors. The gold is the same; the price is set by the collector market and can be far above the gold value.</li>
<li><strong>Dated and older coins</strong> sold by a named year, monarch or condition carry a collector premium on top of their gold.</li>
</ul>
<p>If what you want is the gold, the useful figure is the premium over the gold value. If you are paying for a year or a finish, the gold value tells you how much of the price you could lose if the collector demand is not there when you sell.</p>

<h2>How to compare a dealer's price</h2>
<p>Divide each price by the coin's gold value. The figures below are <strong>examples</strong> at the site's example gold price, with premiums we chose to show the method; they are not quotes from any dealer.</p>
{tbl(["Example coin", "Gold value", "Example price", "Premium", "Price per gram of pure gold"], _sv_ex_rows, "Example: premium over gold value for sovereigns")}
<p>The last column lets you compare sizes and coins fairly: a half sovereign can look cheap on its price and still cost more for each gram of gold than a full sovereign. Ask for the dealer's buy back price on the same day, because the gap between selling and buy back prices is a cost you pay when you sell. Our guide to the <a href="/guides/gold-premium-over-spot/">gold premium over spot</a> explains what drives the margin.</p>

<h2>Are gold sovereigns VAT free in the UK?</h2>
<p>Sovereigns can be bought without VAT in the UK when they count as investment gold. HMRC's VAT Notice 701/21A sets the test for a gold coin:</p>
{tbl(["Condition", "What HMRC requires", "A sovereign"], [
    ["Minted after", "1800", "The notice names the British sovereign as a coin type produced for almost 2 centuries"],
    ["Purity", "Not less than 900 thousandths", "916.7 thousandths"],
    ["Legal tender", "Is, or has been, legal tender in its country of origin", "Check with the dealer for the coin you buy"],
    ["Price", "Normally sold at no more than 180% of the open market value of its gold", "Divide the price by the gold value to check"]], "HMRC investment gold coin conditions (VAT Notice 701/21A)")}
<p>HMRC publishes a list of coins that meet the conditions as a separate spreadsheet, last updated in July 2026. A coin type normally sold above 180% of its gold value is not investment gold, so ask the dealer whether VAT is included in the price. Outside the UK, VAT or sales tax on 22 carat coins follows local rules: in New Zealand, for example, 22 carat coins carry GST, as our <a href="/guides/how-to-buy-gold-in-new-zealand/">New Zealand buying guide</a> explains.</p>

<h2>Are sovereigns free of capital gains tax?</h2>
<p>HMRC's Capital Gains Manual says coins that are sterling currency are not chargeable assets, and that only coins which are legal tender count as currency. Our guide to <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">capital gains tax on gold in the UK</a> sets out which sovereigns this covers, including the cut off year, and how bars and foreign coins are treated. This is a summary, not tax advice; confirm your position with HMRC or a tax adviser.</p>

<h2>How to check a sovereign</h2>
<p>A genuine full sovereign weighs 7.98 g and measures 22.05 mm across, and a half sovereign 3.99 g and 19.30 mm, according to the Royal Mint. A scale that reads to 0.01 g and a caliper catch most crude fakes. A fake can match one measurement and miss the other, so check both. Our guide on <a href="/guides/how-to-spot-fake-gold-coins/">spotting fake gold coins</a> covers the magnet, ring and density checks, and dealers can test a coin without damaging it.</p>

<h2>Where to buy and where to sell later</h2>
<p>Sovereigns are sold by the Royal Mint, bullion dealers and jewellers. Whoever you buy from, get an invoice that names the coin, its year and quality, the price and the date. When you sell, the same premium question works in reverse: compare the buy back price with the gold value. See <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a>, and for other coins and the wider choice, <a href="/guides/how-to-buy-gold-coins/">how to buy gold coins</a> and <a href="/guides/how-to-buy-gold-in-the-uk/">how to buy gold in the UK</a>.</p>

<p>This guide explains how buying sovereigns works. It does not recommend any coin, dealer or purchase. For personal investment or tax decisions, speak to a licensed adviser in your country.</p>''',
      faqs=[("How much gold is in a sovereign?", "A full sovereign weighs 7.98 g at 916.7 fineness, so it contains about 7.32 g of pure gold. A half sovereign weighs 3.99 g and holds about 3.66 g."),
            ("Are gold sovereigns VAT free?", "In the UK, a sovereign counts as investment gold and is exempt from VAT when it meets HMRC's conditions: minted after 1800, at least 900 thousandths pure, legal tender, and normally sold at no more than 180% of its gold value."),
            ("Are sovereigns free of capital gains tax in the UK?", "HMRC treats coins that are sterling currency as not chargeable assets. Which sovereigns qualify depends on whether they are legal tender; our UK capital gains guide gives the detail."),
            ("Do half sovereigns cost more per gram than full sovereigns?", "Compare them on the price per gram of pure gold. Divide each price by the coin's gold content: 7.32 g for a full sovereign and 3.66 g for a half."),
            ("What is the difference between a bullion and a proof sovereign?", "They contain the same gold. A proof coin is struck to a higher finish for collectors and is priced well above its gold value; a bullion coin is priced mainly on its gold.")],
      tools=[("/tools/gold-coin-melt-value/", "Gold Coin Melt Value"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/gbp/", "Gold price in pounds"), ("/gold-price/22k/", "22K gold price")],
      keyfigs=[("Full sovereign", "7.98 g, 22 carat"), ("Pure gold", "About 7.32 g"), ("UK VAT price test", "Up to 180% of gold value")],
      howto=_sv_steps, date="2026-12-25", cat="howto",
      sources=[("The Royal Mint: Sovereign weight (five sizes, diameters, 916.7 alloy)", _sv_rm_weight),
               ("The Royal Mint: The 1978 Gold Bullion Sovereign (22 carat, 7.98 g, 22.05 mm, bullion quality)", _sv_rm_1978),
               ("The Royal Mint: The Sovereign 2026 Five-Coin Gold Proof Set (39.94 g and 36.02 mm five sovereign piece, 2.00 g quarter)", "https://www.royalmint.com/sovereign/all/the-sovereign-2026-five-coin-gold-proof-set/"),
               ("HMRC: Investment gold coins (VAT Notice 701/21A)", _sv_vat),
               ("HMRC Capital Gains Manual: CG76881, Chattels: coins and bank notes", _sv_cg)])
