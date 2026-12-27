_ih_steps = [
    ("Gather everything in one place", "Collect all jewellery, coins and bars, with any invoices, certificates, assay cards and old valuations you can find."),
    ("List each piece", "Give each item a number, a short description, a photograph and a note of any hallmark, stamp or serial number."),
    ("Weigh and identify the purity", "Weigh each piece in grams on an accurate scale and read its karat or fineness mark. Have unmarked pieces tested by a jeweller or assay office."),
    ("Work out the gold value", "Multiply weight by purity by the price per gram on the valuation date. This gives the melt value, the lowest sensible figure."),
    ("Get a professional valuation where needed", "Ask a qualified valuer for antique, designer, gem set or high value pieces, and for any figure you must report to a tax authority or court."),
    ("Record the date of death value", "Many tax rules use the value on the date the person died, so keep the valuation and the price used on that date."),
]

PUR_K = {24: 1.0, 22: 0.9167, 18: 0.75}
_ihx = [("22K bangles", 48.0, 22), ("22K chain", 15.5, 22), ("18K ring with stone (gold only)", 4.2, 18), ("Sovereign coin (7.32 g gold)", 7.32 / 0.9167, 22), ("50 g bar", 50.0, 24)]

guide("how-to-value-inherited-gold", "How to value inherited gold: a step by step guide", "Valuing inherited gold",
      "How to value inherited gold: list and weigh each piece, work out melt value, know when to get a professional valuation, and the UK, US and India tax rules.",
      "sell", 9, EX + f'''
<p><strong>To value inherited gold, list every piece, weigh it, identify its karat, and multiply the pure gold weight by the gold price on the valuation date.</strong> That gives the melt value, the minimum the gold is worth. Antique, designer and gem set pieces, and any estate that must report values to a tax authority, usually need a professional valuation as well. For tax, the value that counts is normally the open market value on the date of death.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _ih_steps)}</ol>

<h2>A worked example</h2>
<p>Suppose an estate contains the items below. The values use our example price and count only the gold, not any stones or craftsmanship.</p>
{tbl(["Item", "Weight", "Karat", "Pure gold", "Example melt value"], [
    [_n, f"{_w:.2f} g", f"{_k}K", f"{_w * PUR_K[_k]:.2f} g", money(melt(_w, _k))] for _n, _w, _k in _ihx
] + [["Total", f"{sum(x[1] for x in _ihx):.2f} g", "", f"{sum(x[1] * PUR_K[x[2]] for x in _ihx):.2f} g", money(sum(melt(x[1], x[2]) for x in _ihx))]], "Example: melt value of an inherited gold collection")}
<p>The sovereign is entered at its gross weight of 7.99 g of 22K gold, which holds 7.32 g of pure gold. Weigh gem set pieces as they are, then ask a jeweller to estimate the gold weight without the stones. The <a href="/tools/gold-value-calculator/">gold value calculator</a> does this arithmetic for any weight and karat, and <a href="/guides/how-to-calculate-gold-value-at-home/">how to calculate gold value at home</a> explains each step.</p>

<h2>Melt value, resale value and replacement value</h2>
{tbl(["Value", "What it means", "When it is used"], [
    ["Melt value", "Pure gold weight times the spot price", "A floor for any gold item; quick check on offers"],
    ["Resale or open market value", "What the item would sell for", "Tax on estates, dividing an estate, selling"],
    ["Replacement value", "What it would cost to buy a similar new item", "Insurance"],
], "Three kinds of value for inherited gold")}
<p>Buyers pay less than melt value for plain gold and sometimes more for collectable coins or signed pieces. The American Society of Appraisers notes that fair market value is the standard for tax purposes and replacement value for insurance, and that a credible jewellery valuation can take several weeks. Ask any valuer which value their report shows. If you plan to sell broken or unwanted pieces, <a href="/guides/scrap-gold-explained/">scrap gold explained</a> shows how buyers value old gold.</p>

<h2>United Kingdom: inheritance tax and capital gains</h2>
<p>For inheritance tax, gov.uk tells executors to value items such as jewellery at what they would have sold for, and says a professional valuation is advisable for anything worth over £1,500. The nil rate band is £325,000, fixed until 5 April 2031, and the residence nil rate band is £175,000 until 5 April 2030. Tax is charged at 40% on the part of an estate above the threshold, or 36% if at least 10% of the net estate goes to charity. Read <a href="https://www.gov.uk/valuing-estate-of-someone-who-died/estimate-estate-value" rel="noopener" target="_blank">valuing the estate of someone who has died</a>.</p>
<p>If you later sell, HMRC treats sovereigns minted in 1837 or later and Britannia gold coins as sterling currency, which is exempt from capital gains tax. Krugerrands and other non sterling coins are chargeable. See HMRC manual CG78305.</p>

<h2>United States: stepped up basis and estate tax</h2>
<p>According to IRS Publication 551, the basis of inherited property is generally its fair market value on the date of death, or on the alternate valuation date if the estate chooses it. When you sell, your gain is measured from that value, not from what the person who died paid. IRS Topic 409 says net gains on collectibles such as coins are taxed at a maximum rate of 28%. Ask a tax professional how this applies to bullion you inherited, and keep the date of death valuation with your records.</p>
<p>Federal estate tax applies only to large estates. According to the IRS, the basic exclusion amount is $15,000,000 for people who die in 2026, up from $13,990,000 in 2025, after Public Law 119-21 (signed on 4 July 2025) raised it. The IRS table gives $15,480,000 for deaths in 2027. An estate below the amount for the year of death owes no federal estate tax, though the executor may still need a date of death value for every item, gold included.</p>

<h2>India: cost and holding period carry over</h2>
<p>The Income Tax Department says receiving an asset under a will or by inheritance is not a transfer, so no capital gain arises then. When an heir sells, the cost is what the previous owner paid, and the holding period runs from the date the previous owner acquired it. According to the CBDT's Budget 2024 FAQs, gold held for more than 24 months is long term, and long term gains on transfers from 23 July 2024 are taxed at 12.5% without indexation. Old bills therefore matter: find them if you can. Inherited jewellery kept at home also needs papers in an income tax search: see <a href="/guides/how-much-gold-can-you-keep-at-home-in-india/">how much gold you can keep at home in India</a>.</p>

<h2>Other countries</h2>
<p>Rules differ widely. Many countries value estate assets at market value on the date of death, and some tax the heir rather than the estate. Check the tax authority's own guidance where the person lived, and confirm current rates, as they change.</p>

<h2>Records to keep</h2>
<p>Keep the list, photographs, weights, the price used and its date and source, and any valuation reports. For a date from 14 October 2026 on, our <a href="/tools/gold-price-on-a-date/">gold price on a date</a> tool shows that day's closing spot price per gram, ounce and tola by karat; for an earlier date, use the price your valuer or tax authority accepts. These help if the estate is divided among several heirs, which our guide to <a href="/guides/how-to-divide-family-gold/">dividing family gold</a> covers, and if you later insure or sell. <a href="/my-gold/">My Gold Vault</a> records each piece and shows its value today. For insurance, read <a href="/guides/how-to-insure-gold/">how to insure gold</a>, and for offers, <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a>. Muslim heirs who keep the gold can use the same weights and values for zakat: see <a href="/guides/how-to-pay-zakat-on-gold-step-by-step/">how to pay zakat on gold step by step</a>.</p>
<p>This guide is general information, not legal or tax advice. For an estate, speak to a solicitor, lawyer or tax adviser in the relevant country.</p>''',
      faqs=[("How do I find the value of inherited gold?", "Weigh each piece, identify its karat, multiply the weight by the purity and by today's price per gram. That is the melt value. For tax or high value pieces, get a professional valuation."),
            ("What value is used for inherited gold for tax?", "Usually the open market value on the date of death. In the US, IRS Publication 551 sets the heir's basis at fair market value on that date. In the UK, executors value jewellery at what it would sell for."),
            ("Do I pay tax when I inherit gold in India?", "According to the Income Tax Department, inheriting an asset is not a transfer, so no capital gains tax arises when you receive it. If you sell later, the previous owner's cost and purchase date are used to work out your gain."),
            ("Do I need a professional valuation for inherited jewellery?", "For UK inheritance tax, gov.uk says a professional valuation is advisable for any item worth over £1,500. Antique, designer and gem set pieces are hard to value by weight alone."),
            ("Is there US estate tax on inherited gold?", "Only if the whole estate is above the federal basic exclusion amount, which the IRS gives as $15,000,000 for deaths in 2026 and $15,480,000 for deaths in 2027. Gold counts at its fair market value on the date of death."),
            ("Are inherited gold sovereigns free of capital gains tax in the UK?", "HMRC treats sovereigns minted in 1837 or later and Britannia coins as sterling currency, which is exempt from capital gains tax.")],
      tools=[("/my-gold/", "My Gold Vault"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity")],
      keyfigs=[("UK nil rate band", "£325,000"), ("US basis", "Value at date of death"), ("India LTCG on gold", "12.5% after 24 months")],
      howto=_ih_steps, date="2026-12-09", updated="2026-12-27", cat="howto",
      sources=[('GOV.UK: valuing the estate of someone who has died', 'https://www.gov.uk/valuing-estate-of-someone-who-died/estimate-estate-value'),
               ("IRS: What's new, estate and gift tax (basic exclusion amounts 2025 to 2027)", 'https://www.irs.gov/businesses/small-businesses-self-employed/whats-new-estate-and-gift-tax'),
               ('IRS: tax inflation adjustments for tax year 2026, IR-2025-103 (9 October 2025)', 'https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill')])
