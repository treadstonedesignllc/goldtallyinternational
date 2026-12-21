_uk_neck = 20 * g(22, "GBP") * 1.15
_uk_neck_duty = _uk_neck * 0.02
_uk_neck_vat = (_uk_neck + _uk_neck_duty) * 0.20
_uk_bar = 20 * g(24, "GBP")
_uk_bar_duty = _uk_bar * 0.02
_uk_bar_vat_if_taxed = (_uk_bar + _uk_bar_duty) * 0.20


def _uk_gbp_dated(faq=False):
    """Dated grams of gold worth GBP 390 from the reference price (A43, 21 Dec); plain fallback without it."""
    from registry import REF, ref_has, ref_karat_g, REF_FX
    if not REF or not ref_has("GBP"):
        if faq:
            return ("It depends on the day's price. Divide 390 by the price per gram in pounds for your carat, shown on the gold price in the UK page "
                    "on this site. New jewellery is valued at what you paid, so with making charges fewer grams fit.")
        return ('<p>The grams that fit inside £390 depend on the day\'s price; the <a href="/gold-price/gbp/">gold price in the UK</a> '
                'page has today\'s rate per gram in pounds.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    fx = REF_FX["rates"]["GBP"]
    a9, a18, a22 = (390 / (ref_karat_g(k) * fx) for k in (9, 18, 22))
    if faq:
        return (f"At the last reported world price ({when}), £390 was the gold value of about {a18:,.1f} g of 18ct or {a22:,.1f} g of 22ct. "
                "A shop price includes making charges, so the weight of new jewellery that fits inside the allowance is smaller.")
    return (f"<p><strong>At the last reported world price ({when}), £390 was the gold value of about {a9:,.1f} g of 9ct, {a18:,.1f} g of 18ct "
            f"or {a22:,.1f} g of 22ct.</strong> A Gulf or South Asian 22ct necklace of 15 to 20 g is well over the allowance on gold value alone.</p>")


guide("bringing-gold-to-the-uk", "Bringing Gold to the UK: Allowance, Duty and VAT", "Bringing gold to the UK",
      "How much gold you can bring into the UK: the £390 allowance, 2% duty on jewellery above it, 20% import VAT, VAT-free investment gold, hallmarks.",
      "dubai", 7, f'''
<p><strong>The UK sets no gram limit on gold. Gold jewellery, coins and bars you bring into Great Britain count towards the £390 allowance for "other goods" (£270 if you arrive by private plane or boat). If what you bring goes over £390, you pay duty and import VAT on the whole value, not just the part above £390. Declared online, jewellery pays a simplified customs duty rate of 2%, then 20% import VAT on the value plus duty. Investment gold (bars of at least 995 fineness and qualifying gold coins) is exempt from import VAT. Cash of £10,000 or more must be declared separately.</strong></p>
<p>These rules come from GOV.UK's pages on bringing goods into the UK for personal use, the simplified rates guidance (last updated 8 October 2026), the Border Force leaflet Travelling to the UK (updated 8 December 2026), HMRC VAT Notices 701/21 and 701/21A, and the Office for Product Safety and Standards' hallmarking guidance, all opened on 21 December 2026. They describe Great Britain (England, Scotland and Wales); Northern Ireland follows different rules for goods from the EU, set out below.</p>
{_uk_gbp_dated()}

<h2>The rules in one table</h2>
{tbl(["What you bring in", "Rule", "Source"], [
    ["Jewellery you owned before the trip", "No specific rule on the allowance pages; the allowance is for goods you bring in from abroad, so carry proof of ownership for valuable pieces", "GOV.UK, arriving in Great Britain"],
    ["New gold jewellery, gifts and other goods", "Free up to £390 in total (£270 by private plane or boat); allowances cannot be combined with anyone else's", "GOV.UK, arriving in Great Britain"],
    ["Goods over £390", "Duty and import VAT on the total value of the goods, not only the excess", "GOV.UK, arriving in Great Britain"],
    ["Jewellery declared online", "Simplified customs duty rate 2% (also 2% for watches and clocks)", "GOV.UK simplified rates, 8 October 2026"],
    ["Goods made in the EU, carried from the EU", "0% duty if the conditions for the preferential rate are met; import VAT still applies", "GOV.UK simplified rates"],
    ["Import VAT", "20% of the value plus any duty", "GOV.UK simplified rates; GOV.UK VAT rates"],
    ["Investment gold bars and coins", "Imports exempt from VAT (bars 995 fineness or more; coins 900 or more, minted after 1800, legal tender, sold at no more than 180% of gold value, or on HMRC's list)", "VAT Notice 701/21, paras 2.1 and 8.1; Notice 701/21A"],
    ["Cash", "Declare £10,000 or more, entering or leaving Great Britain, online from 72 hours before or on form BOR 9011", "Travelling to the UK, 8 December 2026"],
], "UK customs rules for gold brought in by travellers")}

<h2>The £390 allowance and the full-value trap</h2>
<p>GOV.UK says you can bring in other goods worth up to £390 without paying tax or duty, as long as you carry them yourself and use them or give them as gifts. Two lines on the same page matter most for gold. First, "If you go over your allowance, you pay tax and duty on the total value of the goods, not just the value above the allowance." Second, "You cannot combine your personal allowance with anyone else's", so a couple cannot treat a £700 bangle as two halves of £350. A single new gold piece over £390 is dutiable in full.</p>
<p>Gold is not named on the allowance page; it is ordinary "other goods". The allowance pages do not deal with jewellery you owned before you left, and Border Force can ask about expensive pieces, so carry an old receipt, a valuation or a dated photo of anything of high value to show it was not bought on the trip.</p>

<h2>How duty and VAT are worked out</h2>
<p>If you declare online, the service uses simplified rates when your other goods total more than £630: <strong>2% for jewellery</strong>, 2% for watches and clocks, 2% for "all other goods", 0% for antiques and works of art. If the total is £630 or less, a 2.5% flat rate applies only to clothing, televisions, carpets, fabrics, tableware, glassware and footwear; jewellery stays at its lower 2% rate. Import VAT is then charged at 20% on the value plus the duty.</p>
<p>You can choose instead to make an oral declaration to Border Force on arrival. GOV.UK says that if you do, the customs tariff rates apply to all the goods you declare, not the simplified ones. Goods made in the EU and carried from an EU country can enter at 0% duty if you meet the preferential origin conditions, but import VAT is still due once you pass the allowance.</p>

<h2>Gold bars and coins: the VAT exemption</h2>
<p>HMRC VAT Notice 701/21 (paragraph 8.1) says imports of investment gold from outside the UK are exempt from VAT. Investment gold is (paragraph 2.1):</p>
<ul>
<li>gold bars or wafers of at least 995 thousandths purity, in a weight accepted by the bullion markets; or</li>
<li>a gold coin minted after 1800, at least 900 thousandths fine, that is or has been legal tender in its country of origin, and normally sells for no more than 180% of the open market value of its gold; or</li>
<li>a coin on the list HMRC publishes with Notice 701/21A (last updated 3 July 2026, list file dated 15 June 2026).</li>
</ul>
<p>Coins outside these definitions, and gold jewellery, pay VAT at the standard rate. The exemption removes VAT, not duty: a bar or coin over the allowance still goes on your declaration. Notice 701/21 tells importers to claim the exemption with customs procedure code 40 00 073, so say at the red channel or in the online form that the gold is investment gold, and carry the dealer invoice showing fineness and weight.</p>

<h2>Worked example: home to Manchester from Dubai</h2>
{EX}
<p>A man lands at Manchester after a family wedding in Dubai. He wears his own 18ct wedding band. In his bag are a new 20 g 22ct necklace he bought for his wife, paid with a 15% making charge on top of the gold value, and a 20 g 24ct bar (999.9 fine) with its invoice. He declares online before landing.</p>
{tbl(["Item", "Example value", "How UK customs treats it"], [
    ["His own 18ct wedding band", "Not counted", "Owned before the trip, not bought abroad; a dated photo or old receipt answers any question"],
    ["New 20 g 22ct necklace", money(_uk_neck, "GBP", 0), f"Over £390, so the whole value is dutiable: duty 2% ({money(_uk_neck_duty, 'GBP', 0)}), then VAT 20% on value plus duty ({money(_uk_neck_vat, 'GBP', 0)})"],
    ["20 g 24ct bar, 999.9", money(_uk_bar, "GBP", 0), f"Investment gold: no import VAT. Online, \"all other goods\" duty 2% ({money(_uk_bar_duty, 'GBP', 0)})"],
], "Worked example: gold brought into Great Britain by a returning resident")}
<p>The necklace costs about {money(_uk_neck_duty + _uk_neck_vat, "GBP", 0)} in duty and VAT, about {(_uk_neck_duty + _uk_neck_vat) / _uk_neck * 100:.1f}% of what he paid, because the 20% VAT is charged on the price plus the duty. Had the bar been an ordinary taxable item, VAT on it would have been about {money(_uk_bar_vat_if_taxed, "GBP", 0)}; the investment gold exemption removes that. The necklace and the bar together use up his £390 allowance many times over, so both are declared. Check the gold value of each piece before you fly with the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>

<h2>How to declare gold</h2>
<ol>
<li><strong>Online, before you land.</strong> GOV.UK lets you declare goods from 5 days (120 hours) before you arrive and pay the simplified rates. Keep the reference number and receipt.</li>
<li><strong>Or at the red channel or red-point phone,</strong> if you did not declare online, you do not want the simplified rates, or the goods are for business. GOV.UK lists all three as reasons to use the red channel.</li>
<li><strong>Declare cash separately.</strong> £10,000 or more in cash entering or leaving Great Britain is declared online from 72 hours before arrival or on form BOR 9011 at red-channel ports.</li>
<li><strong>Keep the paperwork.</strong> The invoice sets the value; the customs receipt proves the gold entered legally when you later sell it.</li>
</ol>
<p>If you do not declare, GOV.UK says your goods and any vehicle used to carry them may be seized, and you may be fined or prosecuted. For how other countries compare, see <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>.</p>

<h2>Northern Ireland</h2>
<p>Arriving in Northern Ireland from an EU country, you pay no UK duty or tax on goods you carry yourself, use or give as gifts, if tax and duty were paid where you bought them. From outside the EU, the same £390 (or £270) allowance and full-value rule apply as in Great Britain. The cash rule differs too: GOV.UK's Take cash in and out of the UK page says you must declare cash of €10,000 or more carried between Northern Ireland and any non-EU country, or when arriving in Northern Ireland from Great Britain, and that in or out of Northern Ireland this includes gold coins, bullion or nuggets. Northern Ireland also still recognises EU hallmarks, which Great Britain stopped doing on 1 January 2021.</p>

<h2>Selling gold you brought in: hallmarks</h2>
<p>Bringing unhallmarked jewellery in for yourself is not an offence, but selling it in the UK can be. The Office for Product Safety and Standards says any item described as gold must carry a hallmark, that "Selling unhallmarked goods is a crime", and that the exemption weight for gold is 1 gram. Since 1 January 2021 Great Britain no longer recognises EU hallmarks; new stock needs a UK hallmark or the Common Control Mark of the Hallmarking Convention. A Dubai or Indian hallmark alone does not meet the UK rule, so a piece over 1 g would need assaying at a UK assay office before anyone could sell it as gold. Tax on a later sale is covered in <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">tax on selling gold in the UK</a>.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Paying only on the amount over £390.</strong> Once you go over, duty and VAT are due on the full value.</li>
<li><strong>Pooling allowances.</strong> Each traveller's £390 is separate and cannot be combined.</li>
<li><strong>Assuming all gold is VAT free.</strong> Only investment gold is; jewellery and non-qualifying coins pay 20%.</li>
<li><strong>Counting gold towards the £10,000 cash rule in Great Britain.</strong> The cash declaration is a separate duty; gold goes on the goods declaration.</li>
<li><strong>Buying jewellery abroad to resell in the UK.</strong> Goods for sale cannot use the allowance, and anything over 1 g needs a UK-recognised hallmark before it is sold as gold.</li>
<li><strong>Leaving the invoice in checked luggage.</strong> The value on it is what you declare.</li>
</ul>
<p>For the price per gram in pounds, see the <a href="/gold-price/gbp/">gold price in the UK</a>; for buying at home, see <a href="/guides/how-to-buy-gold-in-the-uk/">how to buy gold in the UK</a>. If you buy in Dubai before flying, the UAE side asks travellers to declare gold and cash over AED 60,000: see <a href="/guides/dubai-gold-customs-allowance/">the UAE gold customs rule</a>. This page explains the published rules; it is not advice to buy or move gold. Allowances and rates can change, so check GOV.UK before you travel.</p>''',
      faqs=[("How much gold can I bring into the UK duty free?", "Gold counts towards the £390 allowance for other goods (£270 by private plane or boat). There is no gram limit, but if your new goods total more than £390 you pay duty and import VAT on the whole value, not just the excess. Carry proof of ownership for valuable jewellery you took abroad with you."),
            ("What is the import duty on gold jewellery in the UK?", "Declared online, jewellery pays a simplified customs duty rate of 2%, then import VAT at 20% on the value plus duty. If you make an oral declaration to Border Force instead, the customs tariff rates apply."),
            ("Do I pay VAT on gold bars brought into the UK?", "No, if they are investment gold: bars of at least 995 fineness are exempt from import VAT under HMRC VAT Notice 701/21, paragraph 8.1. Qualifying gold coins are exempt too. Gold jewellery pays 20%."),
            ("How many grams of gold is £390?", _uk_gbp_dated(faq=True)),
            ("Can I sell gold jewellery from abroad in the UK?", "Only if it is hallmarked to UK rules. Items described as gold over 1 g must carry a UK hallmark or the Hallmarking Convention's Common Control Mark; Great Britain stopped recognising EU hallmarks on 1 January 2021.")],
      tools=[("/gold-price/gbp/", "Gold price in the UK"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home")],
      keyfigs=[("Goods allowance", "£390"), ("Duty on jewellery", "2% + 20% VAT"), ("Cash to declare", "£10,000")],
      date="2026-12-21",
      sources=[("GOV.UK: Bringing goods into the UK for personal use, arriving in Great Britain", "https://www.gov.uk/duty-free-goods/arriving-in-Great-Britain"),
               ("GOV.UK: Bringing goods into the UK for personal use, arriving in Northern Ireland", "https://www.gov.uk/duty-free-goods/arriving-in-northern-ireland"),
               ("GOV.UK: When to declare goods", "https://www.gov.uk/duty-free-goods/when-to-declare-goods"),
               ("HMRC: Simplified rates for bringing personal goods into the UK (last updated 8 October 2026)", "https://gov.uk/guidance/simplified-rates-for-bringing-personal-goods-into-the-uk"),
               ("GOV.UK: VAT rates", "https://www.gov.uk/vat-rates"),
               ("Border Force: Travelling to the UK (updated 8 December 2026)", "https://www.gov.uk/government/publications/travelling-to-the-uk/travelling-to-the-uk"),
               ("HMRC: Gold acquisitions, imports, investments and VAT (VAT Notice 701/21)", "https://www.gov.uk/guidance/gold-acquisitions-imports-investments-and-vat-notice-70121"),
               ("HMRC: Investment gold coins and VAT (VAT Notice 701/21A, last updated 3 July 2026)", "https://www.gov.uk/guidance/investment-gold-coins-and-vat-notice-70121a"),
               ("Office for Product Safety and Standards: Hallmarking in the UK, consumer protection", "https://www.gov.uk/guidance/hallmarking-in-the-uk-consumer-protection"),
               ("Office for Product Safety and Standards: Hallmarking requirements and the EU", "https://www.gov.uk/guidance/hallmarking-requirements-and-the-eu")])
