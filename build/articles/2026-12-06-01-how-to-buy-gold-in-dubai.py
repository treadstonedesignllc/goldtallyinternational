_ag = 22
_rows = []
for _w in (5, 10, 20, 50):
    _gv = _w * g(_ag, "AED")
    _mk = _w * 40
    _vat = (_gv + _mk) * 0.05
    _rows.append([f"{_w} g", money(_gv, "AED"), money(_mk, "AED"), money(_vat, "AED"), money(_gv + _mk + _vat, "AED")])


def _dubai_dated(faq=False):
    """Dated per gram answer in dirhams (A41, queue row 47) from the reference spot price; plain fallback without it."""
    from registry import REF, ref_has, ref_karat_g, money_ref
    if not ref_has("AED"):
        return ("Today's dirham rate for each karat is on our live <a href=\"/gold-price/aed/\">gold rate in Dubai</a> page." if not faq
                else "The live gold rate in Dubai page on this site converts the current world price into dirhams per gram for 24K, 22K, 21K and 18K.")
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    k24, k22, k21, k18 = (money_ref(ref_karat_g(k), "AED", 2) for k in (24, 22, 21, 18))
    if faq:
        return (f"At the last reported world price ({when}), the gold in 22K is worth about {k22} per gram and 24K about {k24}. "
                "Shop boards follow the Dubai Jewellery Group's daily rate, which tracks the same world price, so expect a figure close to this. "
                "Making charges and 5% VAT are added on top.")
    return (f'<strong>At the last reported world price ({when}), gold is worth about {k24} per gram for 24K, {k22} for 22K, '
            f'{k21} for 21K and {k18} for 18K.</strong> The daily board rate in Dubai shops tracks the same world price, so it will be close to '
            'these figures; the live <a href="/gold-price/aed/">gold rate in Dubai</a> page updates them as the price moves.')


guide("how-to-buy-gold-in-dubai", "How to Buy Gold in Dubai: Rate per Gram, Making Charge, VAT", "Buying gold in Dubai",
      "Buying gold in Dubai: the dated 24K to 18K rate per gram in AED, how the bill adds making charges and 5% VAT, and how tourists get the VAT back.",
      "dubai", 9, EX + f'''
<p>Gold jewellery in Dubai is sold by weight. The price of a piece is its weight in grams multiplied by the day's rate for its karat, plus a making charge, plus 5% VAT. Visitors who leave the UAE with the goods can usually claim most of that VAT back. Knowing those three parts lets you compare shops in minutes and check any bill before you pay.</p>
<p>{_dubai_dated()}</p>

<h2>Where the daily rate comes from</h2>
<p>Most jewellers in Dubai display the same daily rates. They come from the Dubai Jewellery Group (often called the Dubai Gold and Jewellery Group), the industry body for the city's gold trade, which publishes suggested retail rates per gram for 24K, 22K, 21K and 18K gold. It added a 14K rate on 29 November 2025, Khaleej Times reported. The rates follow the international gold price and the dirham, which is pegged to the US dollar, so they move during the day when the world price moves.</p>
<p>The rate is the price of the gold only. It does not include the jeweller's making charge or VAT. You can see how the rate relates to the world price on our <a href="/gold-price/aed/">gold rate in Dubai</a> page, which converts the live international price into dirhams for every karat.</p>

<h2>Which karats are sold</h2>
{tbl(["Karat", "Hallmark", "Pure gold", "Typical use in Dubai"], [
    ["24K", "999 or 995", "99.9% or 99.5%", "Bars, coins, some plain pieces"],
    ["22K", "916", "91.67%", "Traditional South Asian jewellery, bangles, chains"],
    ["21K", "875", "87.5%", "Gulf and Arabic styles"],
    ["18K", "750", "75%", "Diamond and gem set pieces, modern designs"],
    ["14K", "585", "58.5%", "Lighter, lower priced pieces"]], "Karats sold in Dubai")}
<p>A lower karat is not lower quality. It contains less gold per gram, so it costs less per gram and is harder wearing. The <a href="/tools/karat-purity-converter/">karat and purity converter</a> shows how much pure gold any karat holds.</p>

<h2>How making charges work</h2>
<p>The making charge pays for design and labour. In Dubai it is usually quoted per gram for plain gold, and as a fixed amount or a percentage for detailed or gem set pieces. It is the part of the price most open to negotiation, and it varies widely between a simple chain and a handmade necklace. Our guide to <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> shows the full bill line by line, and our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> explains how to turn any quote into a figure you can compare.</p>

<h2>VAT on gold in the UAE</h2>
<p>The UAE has charged VAT at 5% since 1 January 2018. For jewellery, VAT applies to the whole price of the piece, including the making charge. Investment precious metals are zero rated: under Article 36 of the VAT Executive Regulation (Cabinet Decision No. 52 of 2017), that means gold, silver or platinum of 99% purity or more in a form traded in global bullion markets, so most bars and many bullion coins carry no VAT. Silver bars of 99% purity or more are covered by the same rule; the <a href="/silver-price/aed/">silver rate today in the UAE</a> gives their metal value per gram and kilo in dirhams. Check the invoice: it should show the weight, karat, rate, making charge, VAT and the shop's tax registration number (TRN).</p>

<h2>A worked example</h2>
<p>The table below prices 22K jewellery at the example rate, with an example making charge of AED 40 per gram, and adds 5% VAT on the total.</p>
{tbl(["Weight", "Gold value", "Making (AED 40/g)", "VAT 5%", "Total"], _rows, "Example 22K jewellery bills in Dubai")}
<p>Put your own numbers into the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>. It adds the making charge and tax in the right order and shows each line.</p>

<h2>Claiming the VAT back as a visitor</h2>
<p>Tourists can reclaim VAT through the UAE's Tourist Refund Scheme, run by the Federal Tax Authority (FTA) with its operator, Planet. The FTA's page on the scheme (last updated 25 August 2026) sets these conditions:</p>
<ul>
<li><strong>Who can claim:</strong> visitors aged 18 or over who entered the UAE on a tourist visa and are not UAE residents. Only the passport or GCC ID holder can validate, with the original document.</li>
<li><strong>Minimum spend:</strong> AED 250, excluding VAT, per tax free transaction at a shop that takes part in the scheme. Ask for a tax free transaction when you pay.</li>
<li><strong>Time limits:</strong> validate the purchase within 90 days of the tax invoice, and leave the UAE within 6 hours of validating. The goods must leave with you and may be inspected.</li>
<li><strong>What you get back:</strong> the VAT minus 13% of that VAT and AED 3.60 for each tax free transaction.</li>
<li><strong>How it is paid:</strong> to a card, in cash or to some digital wallets. Cash refunds are capped at AED 35,000; card refunds have no cap.</li>
</ul>
{tbl(["Item", "Amount"], [
    ["Jewellery price before VAT (example)", "AED 10,000.00"],
    ["VAT at 5%", "AED 500.00"],
    ["Less 13% of the VAT", "AED 65.00"],
    ["Less fee per transaction", "AED 3.60"],
    ["Refund to the visitor", "AED 431.40"]], "Example tourist VAT refund on one AED 10,000 purchase")}
<p><strong>Faster refunds since October 2026.</strong> On 21 October 2026 the FTA and Planet launched a paperless, app based validation at Dubai International, Zayed International in Abu Dhabi and Sharjah International airports. According to Khaleej Times and The National, eligible visitors complete the steps in the Planet app before departure, and the refund is paid in one business day, compared with about nine days before. Gulf News reports that smart gates handle any extra checks. The deduction and the conditions above did not change in these reports.</p>
<p>The government portal u.ae still describes an older split (85% of the VAT after an AED 4.80 fee per tag), so the exact deduction may differ when you travel. Confirm the current rules on the FTA or Planet website before you buy.</p>

<h2>What to check before you pay</h2>
<ul>
<li><strong>The rate:</strong> compare the shop's rate for your karat with the published rate for that day.</li>
<li><strong>The weight:</strong> watch the piece being weighed on a calibrated scale and check the figure on the bill.</li>
<li><strong>The hallmark:</strong> look for the karat or fineness stamp. Our <a href="/guides/gold-hallmarks-explained/">hallmarks guide</a> lists what each number means.</li>
<li><strong>Stones:</strong> ask whether the stated weight includes stones. Gold should be priced on gold weight only.</li>
<li><strong>Buy back terms:</strong> ask what the shop deducts if you sell or exchange the piece later. Our guide on <a href="/guides/how-to-sell-gold-safely/">selling gold safely</a> covers what to expect.</li>
</ul>

<h2>Is it cheaper than at home?</h2>
<p>Often, but not always. Dubai's rates sit close to the world price, VAT is low and refundable for visitors, and making charges are competitive. Your home country may add import duty when you return, and allowances differ by country. The <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a> compares the full cost, and our guide <a href="/guides/is-gold-cheaper-in-dubai/">Is gold cheaper in Dubai?</a> explains the duty side. Check your own customs rules before you buy; our guide to <a href="/guides/dubai-gold-customs-allowance/">how much gold you can take from Dubai</a> covers the UAE declaration rule and the home allowances of common destinations, <a href="/guides/bringing-gold-to-india-from-abroad/">how much gold you can bring to India</a> gives the Indian limits in full, and <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at the airport</a> walks through the red and green channels. Rates are the same across the emirates; for local markets see the <a href="/guides/gold-rate-in-abu-dhabi-today/">gold rate in Abu Dhabi</a> and the <a href="/guides/gold-rate-in-sharjah-today/">gold rate in Sharjah</a>. Buying in Egypt instead? See <a href="/guides/how-to-buy-gold-in-egypt/">how to buy gold in Egypt</a>.</p>''',
      faqs=[("How much is 22K gold per gram in Dubai today?", _dubai_dated(faq=True)),
            ("Who sets the gold rate in Dubai?", "Most shops display the suggested daily retail rates published by the Dubai Jewellery Group, which follow the international gold price and the dirham's peg to the US dollar."),
            ("Is there VAT on gold jewellery in Dubai?", "Yes. Jewellery is charged 5% VAT on its full price, including the making charge. Investment gold of 99% purity or more in a bullion form is zero rated."),
            ("Can tourists get the VAT back on gold?", "Yes, through the Tourist Refund Scheme run by the Federal Tax Authority and Planet, at participating shops, on purchases of at least AED 250 before VAT. You validate the purchase within 90 days when you leave, and the FTA deducts 13% of the VAT plus AED 3.60 per transaction."),
            ("Are making charges negotiable in Dubai?", "The gold rate is fixed for the day, but making charges vary by shop and design and are often open to negotiation."),
            ("How can I tell Dubai gold is real?", "Look for the karat or fineness stamp (999, 916, 875, 750 or 585), watch the piece being weighed, and ask for a tax invoice that shows the weight, karat, rate, making charge, VAT and the shop's TRN. Keep the invoice: you need it for the VAT refund and if you sell the piece later.")],
      tools=[("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home"), ("/gold-price/aed/", "Gold rate in Dubai today")],
      keyfigs=[("UAE VAT", "5%"), ("Tourist refund minimum", "AED 250 before VAT"), ("22K purity", "91.67%")],
      date="2026-12-06", updated="2026-12-27",
      sources=[("Federal Tax Authority: VAT refund for tourists", "https://tax.gov.ae/en/services/tourist.vat.refunds.aspx"),
               ("UAE Government portal: VAT refund for tourists", "https://u.ae/en/information-and-services/finance-and-investment/taxation/vat/tax-refund-for-tourists"),
               ("Ministry of Finance: Cabinet Decision No. 52 of 2017 on the Executive Regulation of the VAT Decree-Law, with amendments (Article 36)", "https://mof.gov.ae/wp-content/uploads/2026/10/Cabinet-Decision-No.-52-of-2017-of-the-Executive-Regulation-of-Federal-Decree-Law-No-8-of-2017-and-its-amendments_En.pdf"),
               ("The National: new platform cuts UAE tourist VAT refund time to one day (21 October 2026)", "https://www.thenationalnews.com/news/uae/2026/10/21/uaes-new-ai-platform-to-slash-vat-refund-time-for-tourists-to-one-day/"),
               ("Khaleej Times: UAE launches paperless VAT refund app for tourists (21 October 2026)", "https://www.khaleejtimes.com/business/uae-launches-paperless-ai-powered-vat-refund-app-tourists"),
               ("Gulf News: UAE tourist VAT refunds cut to one business day (21 October 2026)", "https://gulfnews.com/business/tax-news/uae-tourist-vat-refunds-cut-to-one-business-day-with-new-ai-platform-1.500718133"),
               ("Khaleej Times: 14K gold price revealed for first time in Dubai (29 November 2025)", "https://www.khaleejtimes.com/uae-14k-gold-price-revealed-for-first-time-in-dubai")])
