_us_buy = 40 * g(22, "USD") * 1.15


def _us_duty(value, people):
    """Duty on goods bought abroad by returning residents travelling together (19 CFR 148.33, 148.34, 148.101 to 148.103).
    Exemption $800 a person, then up to $1,000 a person at the 3% flat rate, then the jewellery tariff rate of 5.5% (HTSUS 7113.19.50)."""
    free = min(value, 800 * people)
    flat = min(max(value - free, 0), 1000 * people)
    rest = max(value - free - flat, 0)
    return free, flat, flat * 0.03, rest, rest * 0.055


_us_f1, _us_fl1, _us_d1, _us_r1, _us_t1 = _us_duty(_us_buy, 1)
_us_f3, _us_fl3, _us_d3, _us_r3, _us_t3 = _us_duty(_us_buy, 3)


def _us_usd_dated(faq=False):
    """Dated grams of gold worth USD 800 from the reference price (A43, 22 Dec); plain fallback without it."""
    from registry import REF, ref_has, ref_karat_g
    if not REF or not ref_has("USD"):
        if faq:
            return ("It depends on the day's price. Divide 800 by the price per gram in dollars for your karat, shown on the gold price page "
                    "on this site. The exemption uses the retail price you paid, so with making charges fewer grams fit.")
        return ('<p>The grams that fit inside $800 depend on the day\'s price; the <a href="/gold-price/usd/">gold price per ounce today</a> '
                'page has the price in dollars.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    a14, a18, a22 = (800 / ref_karat_g(k) for k in (14, 18, 22))
    if faq:
        return (f"At the last reported world price ({when}), $800 was the gold value of about {a18:,.1f} g of 18K or {a22:,.1f} g of 22K. "
                "The exemption is measured on the retail price you paid abroad, making charges included, so the weight of new jewellery that fits is smaller.")
    return (f"<p><strong>At the last reported world price ({when}), $800 was the gold value of about {a14:,.1f} g of 14K, {a18:,.1f} g of 18K "
            f"or {a22:,.1f} g of 22K.</strong> One 22K chain or a pair of bangles from a Gulf or South Asian jeweller can use up a whole exemption on its own.</p>")


guide("bringing-gold-to-the-usa", "Bringing Gold to the USA: Exemption, Duty and FinCEN 105", "Bringing gold to the USA",
      "How much gold you can bring into the US: the $800 exemption, family pooling, the 3% flat rate, 5.5% jewellery duty, FinCEN 105 and gold bars.",
      "dubai", 8, f'''
<p><strong>The United States sets no gram limit on gold. Gold jewellery, coins and bars a US resident buys abroad count towards the $800 personal exemption (more than 48 hours away, not used in the last 30 days), and a family living in one household can pool its exemptions. The next $1,000 of goods per person pays a flat 3% duty; jewellery above that pays the tariff rate, 5.5% for most gold jewellery. Gold bars and most bullion coins are not "monetary instruments" on the FinCEN 105 cash report, but they are still goods you declare to CBP. Gold of Russian origin may not be imported.</strong></p>
<p>These rules come from the US customs regulations in 19 CFR Part 148 (eCFR, up to date as of 22 October 2026), the FinCEN Form 105 instructions and FinCEN ruling FIN-2011-R001 (7 April 2011), the Harmonized Tariff Schedule line for gold jewellery, and the Treasury and OFAC notices on Russian gold (28 June 2022, FAQ updated 22 December 2023), all opened on 22 December 2026. US Customs and Border Protection's own travel pages could not be opened for this update, so the figures below are taken from the regulations CBP applies.</p>
{_us_usd_dated()}

<h2>The rules in one table</h2>
{tbl(["What you bring in", "Rule", "Source"], [
    ["Jewellery you took abroad with you", "Duty free on return; foreign-made pieces should be registered with CBP before you leave", "19 CFR 148.31, 148.32"],
    ["Gold bought abroad: personal exemption", "$800 a person in fair retail value, if away 48 hours or more and the exemption was not used in the previous 30 days", "19 CFR 148.33, 148.35, 148.36"],
    ["From American Samoa, Guam, Northern Mariana Islands, US Virgin Islands", "$1,600, of which no more than $800 bought elsewhere", "19 CFR 148.33(a)(3)"],
    ["Short trip or exemption used in last 30 days", "$200 a person; family members cannot pool it", "19 CFR 148.51"],
    ["Family travelling together", "Members of one household may group their $800 exemptions, whoever owns each piece", "19 CFR 148.34"],
    ["The next $1,000 a person", "Flat duty of 3% of the retail value (1.5% for goods from the four US insular areas)", "19 CFR 148.101, 148.102"],
    ["Gold jewellery above that", "Tariff rate: 5.5% for most gold jewellery (HTSUS 7113.19.50), free if it qualifies under some trade agreements", "Harmonized Tariff Schedule of the United States"],
    ["Cash and monetary instruments over $10,000", "File FinCEN Form 105; gold bars are not on its list, coins count only if they pass FinCEN's currency test", "FinCEN Form 105 instructions; FIN-2011-R001"],
    ["Gold of Russian Federation origin", "Import prohibited, unless it was outside Russia before 28 June 2022", "Treasury, 28 June 2022; OFAC FAQ 1070"],
], "US customs rules for gold brought in by travellers")}

<h2>The $800 exemption and its conditions</h2>
<p>Under 19 CFR 148.33, a returning resident may bring in articles bought abroad for personal or household use, or as genuine gifts, free of duty up to an aggregate fair retail value of $800 in the country where they were bought. That value is the price you paid, so a jeweller's making charge counts. Three conditions decide whether you get $800 at all:</p>
<ul>
<li><strong>48 hours.</strong> You must have been outside the US for at least 48 hours, counted to the minute (148.35). Leave at 1:30 p.m. on 1 June and the 48 hours end at 1:30 p.m. on 3 June. Arrivals direct from Mexico are exempt from the 48 hour rule.</li>
<li><strong>Once in 30 days.</strong> If you used the exemption in the 30 days before you arrive, you do not get it again (148.36). The day of arrival is left out of the count.</li>
<li><strong>Carried with you.</strong> The $800 covers goods that accompany you, except arrivals direct from a beneficiary country or the US insular areas. An unused part of the exemption cannot be saved for a later trip (148.33(f)).</li>
</ul>
<p>If you miss the 48 hours or used the exemption recently, 148.51 allows only $200 of goods free, and family members cannot group it. 148.33(b) also says the exemption is applied first to the articles with the highest duty rates, which works in the traveller's favour when gold jewellery is in the same bag as goods at lower rates.</p>

<h2>Family pooling: the rule most travellers miss</h2>
<p>Unlike the UK, the US lets a family group its exemptions. Section 148.34 says members of a family residing in one household who travel together may group their articles "regardless of the ownership" of each one. A couple with one child can bring in $2,400 of goods free, even if all of it is one mother's necklace. The family must be related by blood, marriage, domestic relationship or adoption, and have lived together at their last permanent home; roommates do not count. The flat rate band can be pooled in the same way (148.103). Each family member must be entitled to the exemption in their own right, so someone who used it in the last 30 days does not add $800 to the pool.</p>

<h2>Above the exemption: 3% then the tariff rate</h2>
<p>19 CFR 148.101 and 148.102 set a flat duty of 3% on the next $1,000 of goods per person (1.5% for goods bought in American Samoa, Guam, the Northern Mariana Islands or the US Virgin Islands). It applies to personal goods and gifts, not to goods for sale, and like the exemption it can be used once every 30 days (148.104). Above that band each item pays its tariff rate. The Harmonized Tariff Schedule general rate for gold jewellery under subheading 7113.19.50 is 5.5%. Chains sold by length and clasps sit on neighbouring lines (rope 5%, mixed link 5.8%, clasps 5.8%).</p>
<p>The same line lists a free rate for goods that qualify under US trade agreements and programmes, including those with Australia, Bahrain, Chile, Colombia, Israel, Jordan, Korea, Morocco, Oman, Panama, Peru and Singapore. Qualifying depends on where the piece was made, not where you bought it. Jewellery made in the UAE, Saudi Arabia, India or Pakistan has no such preference.</p>

<h2>Worked example: a family home from Dubai</h2>
{EX}
<p>Two parents and their daughter, all US residents living together, fly home to New York after ten days in Dubai. None of them has used the exemption in the last 30 days. The mother bought 40 g of 22K jewellery made in the UAE, paying the gold value plus a 15% making charge. Nothing else was bought.</p>
{tbl(["Step", "Travelling as a family of three", "If she travelled alone"], [
    ["Price paid for 40 g of 22K", money(_us_buy, "USD", 0), money(_us_buy, "USD", 0)],
    ["Personal exemption", f"{money(_us_f3, 'USD', 0)} free ($800 × 3)", f"{money(_us_f1, 'USD', 0)} free"],
    ["Flat rate 3%", f"{money(_us_fl3, 'USD', 0)} at 3% = {money(_us_d3, 'USD', 0)}", f"{money(_us_fl1, 'USD', 0)} at 3% = {money(_us_d1, 'USD', 0)}"],
    ["Tariff rate 5.5% on the rest", f"{money(_us_r3, 'USD', 0)} at 5.5% = {money(_us_t3, 'USD', 0)}", f"{money(_us_r1, 'USD', 0)} at 5.5% = {money(_us_t1, 'USD', 0)}"],
    ["Total duty", money(_us_d3 + _us_t3, "USD", 0), money(_us_d1 + _us_t1, "USD", 0)],
], "Worked example: duty on gold jewellery brought into the US by returning residents")}
<p>Grouping the family's exemptions cuts the bill to about {money(_us_d3 + _us_t3, "USD", 0)}, against {money(_us_d1 + _us_t1, "USD", 0)} for the same jewellery carried by one traveller. The duty in both cases is a small share of the price, but only if it is declared: the invoice from the Dubai jeweller is what proves the value. Check the gold value of a piece before you fly with the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>

<h2>Gold bars, coins and FinCEN Form 105</h2>
<p>FinCEN Form 105 is the report for carrying more than $10,000 in currency or monetary instruments into or out of the US at one time. Its instructions list coin and currency, traveller's checks, bearer negotiable instruments and bearer securities. Gold bars are not on the list. A coin counts as currency only if it is legal tender, circulates, and is customarily accepted as a medium of exchange in the country that issued it. In ruling FIN-2011-R001 (7 April 2011), asked about Canadian Silver Maple Leaf coins, FinCEN said it "will not provide case-by-case confirmation" and that a coin failing any one of the three tests is not currency for the report.</p>
<p>The same ruling makes the practical point: items that are not reported on FinCEN 105 may still have to be declared to CBP on the customs declaration. So a 100 g bar bought in Dubai is not a FinCEN 105 item, but it is goods acquired abroad and goes on your declaration like jewellery. Failing to file a FinCEN 105 that was required can lead to seizure of the money and, in some cases, a fine of up to $500,000 and up to ten years in prison, according to the form's instructions.</p>

<h2>Russian gold is banned</h2>
<p>On 28 June 2022 the Treasury Department applied the import ban in Executive Order 14068 to "gold of Russian Federation origin, with immediate effect". OFAC FAQ 1070, updated 22 December 2023, says gold of Russian origin that was outside Russia before 28 June 2022 is not covered. The FAQ does not deal separately with jewellery or travellers' personal belongings, so anyone carrying gold bought in Russia, or bars from a Russian refinery bought elsewhere, should ask OFAC before travelling rather than assume an exception.</p>

<h2>Jewellery you take with you, and work done abroad</h2>
<p>Personal effects taken abroad come back free of duty (19 CFR 148.31), but the same section says foreign-made articles should be registered with CBP before you leave, so a foreign-made gold watch or a ring bought on an earlier trip is not mistaken for a new purchase. Section 148.32 lets the port director examine an article before departure and issue a certificate of registration. Two rules in 148.31(b) catch people who take gold to a family jeweller abroad:</p>
<ul>
<li>The cost of repairs or alterations made abroad is dutiable, unless your exemption covers it.</li>
<li>A piece "changed into a different article", such as old bangles melted and remade into a new necklace, is dutiable at its full value.</li>
</ul>
<p>Keep the jeweller's bill for the work, and declare it.</p>

<h2>Selling gold you brought in</h2>
<p>Section 148.38 says that an article brought in under the exemption and later sold is not dutiable or liable to forfeiture because of the sale, if you really bought it for personal use and not for sale. Buying abroad in order to sell at home is excluded from the exemption from the start (148.33(e)). Tax on a later sale is a separate question, covered in <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">tax on selling gold in the US</a>, and <a href="/guides/how-to-sell-gold-in-the-usa/">how to sell gold in the USA</a> covers getting a fair price.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Counting gold against the $10,000 cash rule.</strong> Bars are not monetary instruments for FinCEN 105; they are goods, declared to CBP whatever their value.</li>
<li><strong>Forgetting the 48 hour rule.</strong> A weekend trip of 47 hours gives $200, not $800.</li>
<li><strong>Not pooling.</strong> A family in one household can group its exemptions and its flat rate bands.</li>
<li><strong>Declaring the gold value instead of the price paid.</strong> The exemption is measured on the fair retail value where you bought it, making charges included.</li>
<li><strong>Having old gold remade abroad.</strong> A new piece made from your old gold is dutiable at its full value.</li>
<li><strong>Assuming gold from anywhere is fine.</strong> Gold of Russian origin is banned under the 2022 determination.</li>
</ul>

<h2>Visitors to the United States</h2>
<p>The $800 exemption and the family pooling rule are for returning residents. Non-residents have a separate gift exemption (HTSUS 9804.00.30), and someone not entitled to it may still bring $200 of goods free under 148.51. The FinCEN 105 rule and the Russian gold ban apply to everyone. If you are buying gold before you leave Dubai, the UAE side asks travellers to declare gold and cash over AED 60,000: see <a href="/guides/dubai-gold-customs-allowance/">the UAE gold customs rule</a>. For buying at home, read <a href="/guides/how-to-buy-gold-in-the-usa/">how to buy gold in the USA</a>, and for other countries, <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>. This page explains the published rules; it is not advice to buy or move gold. Exemptions and rates can change, so confirm with CBP before you travel.</p>''',
      faqs=[("How much gold can I bring into the US duty free?", "There is no gram limit. A US resident can bring in $800 of goods bought abroad free of duty, gold included, after at least 48 hours away and if the exemption was not used in the previous 30 days (19 CFR 148.33, 148.35, 148.36). A family living in one household can pool its exemptions. The next $1,000 a person pays a flat 3%."),
            ("What is the US import duty on gold jewellery?", "After the $800 exemption and the $1,000 band at the 3% flat rate, gold jewellery pays its tariff rate. The general rate for most gold jewellery, HTSUS 7113.19.50, is 5.5%; jewellery made in countries with a qualifying US trade agreement can enter free."),
            ("Do I need to file FinCEN 105 for gold bars?", "No. Gold bars are not on FinCEN Form 105's list of monetary instruments. Coins count only if they are legal tender, circulate and are customarily accepted as money where they were issued (FinCEN ruling FIN-2011-R001). Gold still goes on your customs declaration as goods."),
            ("How many grams of gold is $800?", _us_usd_dated(faq=True)),
            ("Can I bring Russian gold into the US?", "No. Since 28 June 2022 the import of gold of Russian Federation origin is prohibited under Executive Order 14068, unless the gold was outside Russia before that date (OFAC FAQ 1070).")],
      tools=[("/gold-price/usd/", "Gold price per ounce today"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home")],
      keyfigs=[("Personal exemption", "$800"), ("Flat rate, next $1,000", "3%"), ("Gold jewellery tariff", "5.5%")],
      date="2026-12-22",
      sources=[("eCFR: 19 CFR Part 148, Subpart D, Exemptions for Returning Residents (148.31 to 148.39, up to date as of 22 October 2026)", "https://www.ecfr.gov/current/title-19/chapter-I/part-148/subpart-D"),
               ("19 CFR 148.51, Special exemption for personal or household articles ($200)", "https://www.law.cornell.edu/cfr/text/19/148.51"),
               ("19 CFR 148.101, Applicability of flat rate of duty", "https://www.law.cornell.edu/cfr/text/19/148.101"),
               ("19 CFR 148.102, Flat rate of duty (3%)", "https://www.law.cornell.edu/cfr/text/19/148.102"),
               ("19 CFR 148.103, Family grouping of flat rate allowance", "https://www.law.cornell.edu/cfr/text/19/148.103"),
               ("FinCEN: Form 105, Report of International Transportation of Currency or Monetary Instruments, with instructions", "https://www.fincen.gov/system/files/shared/fin105_cmir.pdf"),
               ("FinCEN: Ruling FIN-2011-R001, FinCEN Form 105, Currency and Other Monetary Instruments Report (7 April 2011)", "https://www.fincen.gov/resources/statutes-regulations/administrative-rulings/fincen-form-105-currency-and-other-monetary"),
               ("U.S. Treasury: Treasury prohibits Russian gold imports (28 June 2022)", "https://home.treasury.gov/news/press-releases/jy0838"),
               ("OFAC: FAQ 1070, gold-related determination under E.O. 14068 (updated 22 December 2023)", "https://ofac.treasury.gov/faqs/added/2022-06-28"),
               ("Harmonized Tariff Schedule of the United States, 7113.19.50 (USITC data, ustariffrates.com)", "https://ustariffrates.com/hts/7113.19.50"),
               ("U.S. Customs and Border Protection: Types of exemptions", "https://www.cbp.gov/travel/international-visitors/kbyg/types-exemptions")])
