_uk_steps = [
    ("Sort what you sold into currency and other gold", "Sovereigns minted in 1837 or later and Britannia gold coins are sterling currency and exempt. Gold bars, foreign coins and jewellery are not."),
    ("Find the gain on each item", "Take the sale price and subtract what you paid. Keep your workings, because HMRC asks you to attach calculations."),
    ("Apply the personal possessions rules where they fit", "Jewellery and pre 1837 sovereigns sold for £6,000 or less carry no gain to tax, and between £6,000 and £15,000 the gain is capped. These rules do not apply to foreign coins."),
    ("Add up the tax year", "Combine your gains for the tax year, which runs from 6 April to 5 April."),
    ("Subtract the annual exempt amount", "The first £3,000 of total taxable gains is tax free for 2026 to 2027."),
    ("Apply the rate", "Individuals pay 18% or 24% on the rest, depending on their taxable income."),
    ("Report and pay", "Use the real time Capital Gains Tax service or your Self Assessment return, and keep records of prices, dates and calculations."),
]

_gbp = g(24, "GBP")


def _uk_tax_dated():
    """Dated gold value in pounds of a sovereign and a 100 g bar, to show which sale can carry a taxable gain
    (A41, queue row 82). Gold value only, from the reference spot price; empty without it."""
    from registry import REF, REF_FX, ref_has, money_ref, OZT_G
    if not REF or not ref_has("GBP"):
        return ""
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    gr = REF["oz"] / OZT_G
    return (f'<p>At the spot price of {when}, the gold in one sovereign was worth {money_ref(gr * 7.3224, "GBP", 0)} and the gold in a 100 g bar '
            f'{money_ref(gr * 100, "GBP", 0)}. Any gain on the sovereign is tax free; a gain on the bar counts towards your capital gains for the year. '
            f'Live figures: <a href="/gold-price/gbp/">gold price in pounds</a> and, for 22 carat sovereigns, the <a href="/gold-price/22k/">22K gold price</a>.</p>')




def _chat_gain(sale, cost):
    """Personal possession: no gain at £6,000 or less; from £6,000 to £15,000, the lower of the gain and 5/3 of the excess."""
    gain = sale - cost
    if sale <= 6000:
        return 0.0
    if sale <= 15000:
        return min(gain, 5 / 3 * (sale - 6000))
    return gain


_sov = 20 * 7.3224 * _gbp
_bar = 100 * _gbp
_kr = 2 * OZT * _gbp
_rows = [
    ["20 sovereigns minted in 1837 or later", money(_sov, "GBP"), money(_sov * 0.70, "GBP"), money(_sov * 0.30, "GBP"), "£0: sterling currency, exempt"],
    ["100 g gold bar", money(_bar, "GBP"), money(_bar * 0.70, "GBP"), money(_bar * 0.30, "GBP"), money(_bar * 0.30, "GBP") + " unless HMRC confirms a relief applies"],
    ["2 x 1 oz Krugerrand", money(_kr, "GBP"), money(_kr * 0.70, "GBP"), money(_kr * 0.30, "GBP"), money(_kr * 0.30, "GBP") + ": non sterling coin, no chattels exemption"],
    ["Gold necklace", "£5,500", "£3,000", "£2,500", "£0: sold for £6,000 or less"],
    ["Gold bracelet", "£7,000", "£4,000", "£3,000", money(_chat_gain(7000, 4000), "GBP") + ": capped at 5/3 of £1,000"],
]

guide("how-to-pay-tax-on-selling-gold-in-the-uk", "Do You Pay Tax on Gold in the UK? Capital Gains Tax Rules", "Tax on gold UK",
      "Do you pay tax on gold in the UK? Sovereigns and Britannias are free of CGT; bars, Krugerrands and jewellery can be taxed at 18% or 24%. Worked examples.",
      "sell", 8, EX + f'''
<p><strong>Whether you pay tax on gold in the UK depends on what you sell, because gold is only partly tax free. Gains on gold sovereigns minted in 1837 or later and on Britannia gold coins are free of capital gains tax, because HMRC treats them as sterling currency. Gains on gold bars, foreign coins such as the Krugerrand, and jewellery can be taxed at 18% or 24% once your total gains for the year pass the £3,000 annual exempt amount.</strong> Jewellery sold for £6,000 or less is covered by the personal possessions rules, but foreign gold coins are not. When you buy, investment gold (bars of 995 fineness or more and qualifying coins) is exempt from VAT under HMRC VAT Notice 701/21, while jewellery carries VAT.</p>
{_uk_tax_dated()}
<p>This page covers tax when you sell. For VAT and buying, see <a href="/guides/how-to-buy-gold-in-the-uk/">how to buy gold in the UK</a>. The figures are those published on GOV.UK for the 2026 to 2027 tax year. Confirm the current rates on GOV.UK before you report. Selling elsewhere? See tax on selling gold in <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">the US</a> and <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">India</a>.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _uk_steps)}</ol>

<h2>The figures that apply</h2>
{tbl(["Rule", "Figure", "Source"], [
    ["Annual exempt amount per person, 2026 to 2027", "£3,000 (same in 2024 to 2025 and 2025 to 2026)", "GOV.UK, Capital Gains Tax rates and allowances"],
    ["Rate for individuals from 30 October 2024", "18% or 24%, depending on taxable income", "GOV.UK, Capital Gains Tax rates and allowances"],
    ["Rate for trustees and personal representatives", "24%", "GOV.UK, Capital Gains Tax rates and allowances"],
    ["Personal possession sold for £6,000 or less", "No gain to calculate", "HMRC helpsheet HS293 (2026)"],
    ["Cap on the gain when sold for £6,000 to £15,000", "5/3 of the amount above £6,000", "HMRC helpsheet HS293 (2026)"],
    ["Total sale proceeds that must be reported even if gains are under £3,000, if you are registered for Self Assessment", "More than £50,000", "GOV.UK, work out if you need to pay"],
    ["Real time service: report by", "31 December in the tax year after the gain", "GOV.UK, report and pay your Capital Gains Tax"],
    ["Real time service: pay by", "31 January after that", "GOV.UK, report and pay your Capital Gains Tax"],
], "UK capital gains tax figures relevant to selling gold, 2026 to 2027")}
<p>GOV.UK states that people who are not resident in the UK do not pay tax on capital gains of this kind. This page is for UK residents.</p>

<h2>Which gold coins are exempt?</h2>
<p>HMRC's Capital Gains Manual (CG78305) says a coin is currency only if it was legal tender when you acquired it or when you disposed of it. It names gold sovereigns minted in 1837 and later, and Britannia gold coins, as sterling currency. Sterling is exempt under section 21(1)(b) of the Taxation of Chargeable Gains Act 1992, so a gain on these coins is not taxed.</p>
{tbl(["Coin", "How HMRC treats it (CG78305)", "Tax on a gain"], [
    ["Sovereign minted in 1837 or later", "Sterling currency", "Exempt"],
    ["Britannia gold coin", "Sterling currency", "Exempt"],
    ["Sovereign minted before 1837", "Not legal tender, so a chattel", "Taxable, but can qualify for the chattels exemption"],
    ["Krugerrand and other non sterling coins", "Chargeable asset; chattels exemption does not apply", "Taxable"],
], "How HMRC treats gold coins for capital gains tax")}
<p>The point about foreign coins matters. Under section 262(6)(b) of the same Act, the £6,000 chattels exemption does not apply to coins that are non sterling currency, so a gain on a single Krugerrand can be taxable however small its value; <a href="/guides/how-to-buy-krugerrands/">how to buy Krugerrands</a> sets out the Royal Mint's VAT and capital gains position on the coin. Our guide to <a href="/guides/how-to-buy-gold-coins/">bullion coins</a> lists the main coins and their gold content.</p>

<h2>How jewellery is taxed</h2>
<p>GOV.UK lists jewellery, paintings, antiques, coins and stamps, and sets of things among the personal possessions on which you may pay capital gains tax when you sell one for £6,000 or more. HMRC's helpsheet HS293 and the GOV.UK personal possessions pages set out the rules for each item:</p>
<ul>
<li><strong>Sold for £6,000 or less:</strong> there is no gain to calculate.</li>
<li><strong>Sold for between £6,000 and £15,000:</strong> subtract £6,000 from the sale price and multiply by 1.667 (five thirds). Your taxable gain is the lower of that figure and the actual gain.</li>
<li><strong>Sets:</strong> items in a set sold to the same person, or to connected people, share one £6,000 limit.</li>
<li><strong>Joint owners:</strong> each owner is exempt on the first £6,000 of their share.</li>
<li><strong>Losses:</strong> on an item sold for less than £6,000, work out the loss as if you had sold it for £6,000.</li>
</ul>

<h2>What about gold bars?</h2>
<p>Gold bars are not currency, so the sterling exemption does not cover them, and gains on them can be taxable. HMRC's personal possessions helpsheet does not mention bullion. If a bar sells for less than £15,000, ask HMRC or a tax adviser whether any chattels relief applies before you rely on it.</p>

<h2>How to pay less capital gains tax on gold, legally</h2>
<p>There is no special relief for gold, but the general capital gains rules on GOV.UK can lower or remove the tax on a gold sale. These are the rules that apply most often. None of them hides a gain: if you sell, the gain is still yours to report where the rules require it.</p>
{tbl(["Rule", "What GOV.UK and HMRC say", "What it means for gold"], [
    ["Sterling gold coins", "Sovereigns minted in 1837 or later and Britannias are sterling currency (CG78305)", "A gain on these coins is not taxed at all"],
    ["Tax free allowance", "£3,000 of total taxable gains a year per person; joint owners pay on their own share of the gain", "Gold owned jointly is split, and each owner sets their share against their own allowance"],
    ["Tax year", "Gains are added up per tax year, 6 April to 5 April", "Gains made in different tax years are counted against different allowances"],
    ["Gifts to a husband, wife or civil partner", "No capital gains tax, unless you separated and did not live together at all in that tax year", "The gain is not removed: if they sell later, their gain runs from the value when you first owned the gold"],
    ["Losses", "A loss is deducted from gains in the same tax year; unused losses can be carried forward; claim within 4 years after the end of the tax year of the sale", "A loss on one bar or coin can reduce the taxable gain on another"],
    ["Gifts to charity", "No capital gains tax on assets you give to a charity", "Applies to a gift; a sale to a charity below market value can still carry a gain"],
    ["ISAs", "No capital gains tax on gains made inside an ISA", "Covers only investments held in the ISA, not gold you keep at home or in a vault"],
], "Capital gains tax rules that can reduce tax on a gold sale, UK residents")}
<p>Two limits apply. GOV.UK says you cannot claim a loss on an asset given or sold to your spouse or civil partner, and a loss on a disposal to a family member can only be set against a gain from the same person. For jewellery, items in a set sold to the same person share one £6,000 limit, so splitting a set between sales to that person does not raise the limit. For your own case, ask HMRC or a qualified tax adviser.</p>

<h2>Worked examples</h2>
<p>The table uses our <strong>example</strong> price of {money(_gbp, "GBP")} per gram of pure gold for the coins and the bar, and an <strong>example</strong> purchase cost of 70% of that value. The jewellery figures are <strong>examples</strong> too. A sovereign holds 7.3224 g of pure gold and a 1 oz coin holds 31.1035 g (see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>).</p>
{tbl(["Item sold", "Example sale price", "Example cost", "Actual gain", "Gain that counts"], _rows, "Example UK capital gains on gold at example prices")}
<p>If the bar and the Krugerrands were your only taxable gains in the tax year, you would add their gains together, subtract the £3,000 annual exempt amount, and pay 18% or 24% on the rest, depending on your taxable income. Run your own weights through the <a href="/tools/gold-value-calculator/">gold value calculator</a> and check today's sterling price on the <a href="/gold-price/gbp/">gold price in pounds</a> page.</p>

<h2>Do you need to report a gold sale?</h2>
<p>GOV.UK says there is no tax to pay if your total taxable gains for the year are under the annual exempt amount. If you are registered for Self Assessment, you must still report your gains on your tax return when the total sale proceeds for the year were more than £50,000, even when your gains are below the allowance. Where to sell, and what UK buyers ask for, is covered in <a href="/guides/how-to-sell-gold-in-the-uk/">how to sell gold in the UK</a>.</p>

<h2>How to report and pay</h2>
<ul>
<li><strong>Self Assessment:</strong> report the gain on your return in the tax year after the sale.</li>
<li><strong>Real time Capital Gains Tax service:</strong> UK residents can use it for the 2025 to 2026 and 2026 to 2027 tax years. Report by 31 December in the tax year after the gain and pay by 31 January. For example, a gain made in 2025 to 2026 is reported by 31 December 2026 and paid by 31 January 2027.</li>
</ul>
<p>Either way, HMRC asks you to attach your calculations.</p>

<h2>Records to keep</h2>
<p>GOV.UK asks you to keep records of the price you paid and the price you sold for, the dates, your calculations, and any costs and reliefs you claim. For gold, that usually means the purchase invoice, the dealer's buy back statement and any fee receipts. <a href="/my-gold/">My Gold Vault</a> lets you list each piece with its weight and purity.</p>
<p>If you inherited the gold, read <a href="/guides/how-to-value-inherited-gold/">how to value inherited gold</a> and ask HMRC or a tax adviser which value to use as your starting point. For the sale itself, see <a href="/guides/how-to-sell-gold-bars/">how to sell a gold bar</a>, <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a> and <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a>. Tax rules change, so confirm the current figures on GOV.UK and ask a qualified adviser about your own case.</p>''',
      faqs=[("Is gold tax free in the UK?", "Partly. Gains on sovereigns minted in 1837 or later and on Britannia gold coins are free of capital gains tax because HMRC treats them as sterling currency. Gains on gold bars, foreign coins such as Krugerrands and jewellery sold for more than £6,000 can be taxed at 18% or 24% once your total gains for the year pass the £3,000 annual exempt amount. Investment gold is also exempt from VAT when you buy it."),
            ("Do you pay capital gains tax on gold sovereigns?", "Not on sovereigns minted in 1837 or later. HMRC treats them as sterling currency, which is exempt under section 21(1)(b) of the Taxation of Chargeable Gains Act 1992. Sovereigns minted before 1837 are not legal tender and are treated as chattels."),
            ("Is gold jewellery exempt from capital gains tax?", "A piece sold for £6,000 or less has no gain to calculate. Between £6,000 and £15,000, the taxable gain is the lower of the actual gain and five thirds of the amount above £6,000. Items in a set sold to the same person share one £6,000 limit."),
            ("How can I avoid capital gains tax on gold legally?", "Gains on sovereigns minted in 1837 or later and on Britannias are not taxed. For other gold, each owner has a £3,000 tax free allowance per tax year, gifts to a husband, wife or civil partner carry no tax at the time (they may pay when they sell), losses can be set against gains, and gifts to charity carry no capital gains tax. Ask HMRC or a tax adviser about your own case."),
            ("Do I have to report a gold sale if no tax is due?", "GOV.UK says that if you are registered for Self Assessment you must report your gains on your tax return when your total sale proceeds for the year were more than £50,000, even if your gains are under the £3,000 allowance.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/gbp/", "Gold price in pounds"), ("/my-gold/", "My Gold Vault")],
      keyfigs=[("Annual exempt amount", "£3,000"), ("CGT rates", "18% and 24%"), ("Chattels limit", "£6,000")],
      howto=_uk_steps, date="2026-12-10", updated="2026-12-31", cat="howto",
      corrections=[("2026-12-31", "The reporting section said that people not registered for Self Assessment must report a sale when total proceeds pass £50,000. GOV.UK sets two conditions together: proceeds of more than £50,000 and being registered for Self Assessment. The section, the figures table and the FAQ now say so.")],
      sources=[("GOV.UK: Capital Gains Tax, gifts to your spouse or charity", "https://www.gov.uk/capital-gains-tax/gifts"),
               ("GOV.UK: Capital Gains Tax, if you make a loss", "https://www.gov.uk/capital-gains-tax/losses"),
               ("GOV.UK: Capital Gains Tax, what you pay it on", "https://www.gov.uk/capital-gains-tax/what-you-pay-it-on"),
               ("GOV.UK: Capital Gains Tax rates and allowances", "https://www.gov.uk/guidance/capital-gains-tax-rates-and-allowances"),
               ("HMRC: Gold acquisitions, imports, investments and VAT (VAT Notice 701/21), definition of investment gold", "https://www.gov.uk/guidance/gold-acquisitions-imports-investments-and-vat-notice-70121"),
               ("HMRC Capital Gains Manual: CG78305, foreign currency", "https://www.gov.uk/hmrc-internal-manuals/capital-gains-manual/cg78305"),
               ("GOV.UK: Capital Gains Tax on personal possessions", "https://www.gov.uk/capital-gains-tax-personal-possessions"),
               ("GOV.UK: Personal possessions, work out your gain", "https://www.gov.uk/capital-gains-tax-personal-possessions/work-out-your-gain"),
               ("HMRC: Personal possessions and Capital Gains Tax 2026 (HS293)", "https://www.gov.uk/government/publications/chattels-and-capital-gains-tax-hs293-self-assessment-helpsheet/personal-possessions-and-capital-gains-tax-2026-hs293"),
               ("GOV.UK: Capital Gains Tax, work out if you need to pay", "https://www.gov.uk/capital-gains-tax/work-out-need-to-pay"),
               ("GOV.UK: Report and pay your Capital Gains Tax, other capital gains", "https://www.gov.uk/report-and-pay-your-capital-gains-tax/if-you-have-other-capital-gains-to-report"),
               ("GOV.UK: Report and pay your Capital Gains Tax", "https://www.gov.uk/report-and-pay-your-capital-gains-tax")])
