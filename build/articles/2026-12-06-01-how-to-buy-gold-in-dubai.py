_ag = 22
_rows = []
for _w in (5, 10, 20, 50):
    _gv = _w * g(_ag, "AED")
    _mk = _w * 40
    _vat = (_gv + _mk) * 0.05
    _rows.append([f"{_w} g", money(_gv, "AED"), money(_mk, "AED"), money(_vat, "AED"), money(_gv + _mk + _vat, "AED")])

guide("how-to-buy-gold-in-dubai", "How to buy gold in Dubai: rates, making charges and VAT", "Buying gold in Dubai",
      "How Dubai gold is priced, what the daily rate board means, how making charges and 5% VAT are added, and how visitors claim the VAT back at departure.",
      "dubai", 9, EX + f'''
<p>Gold jewellery in Dubai is sold by weight. The price of a piece is its weight in grams multiplied by the day's rate for its karat, plus a making charge, plus 5% VAT. Visitors who leave the UAE with the goods can usually claim most of that VAT back. Knowing those three parts lets you compare shops in minutes and check any bill before you pay.</p>

<h2>Where the daily rate comes from</h2>
<p>Most jewellers in Dubai display the same daily rates. They come from the Dubai Jewellery Group (often called the Dubai Gold and Jewellery Group), the industry body for the city's gold trade, which publishes suggested retail rates per gram for 24K, 22K, 21K and 18K gold. In late 2025 it also began publishing a 14K rate. The rates follow the international gold price and the dirham, which is pegged to the US dollar, so they move during the day when the world price moves.</p>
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
<p>The making charge pays for design and labour. In Dubai it is usually quoted per gram for plain gold, and as a fixed amount or a percentage for detailed or gem set pieces. It is the part of the price most open to negotiation, and it varies widely between a simple chain and a handmade necklace. Our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> explains how to turn any quote into a figure you can compare.</p>

<h2>VAT on gold in the UAE</h2>
<p>The UAE has charged VAT at 5% since 1 January 2018. For jewellery, VAT applies to the whole price of the piece, including the making charge. Investment gold of 99% purity or more, such as bars and some coins, is treated differently and is not charged VAT on a normal retail sale. Check the invoice: it should show the weight, karat, rate, making charge, VAT and the shop's tax registration number (TRN).</p>

<h2>A worked example</h2>
<p>The table below prices 22K jewellery at the example rate, with an example making charge of AED 40 per gram, and adds 5% VAT on the total.</p>
{tbl(["Weight", "Gold value", "Making (AED 40/g)", "VAT 5%", "Total"], _rows, "Example 22K jewellery bills in Dubai")}
<p>Put your own numbers into the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>. It adds the making charge and tax in the right order and shows each line.</p>

<h2>Claiming the VAT back as a visitor</h2>
<p>Tourists can reclaim VAT through the UAE's Tourist Refund Scheme, run by the Federal Tax Authority with its operator, Planet. In outline:</p>
<ul>
<li>Buy from a shop that takes part in the scheme and ask for a tax free transaction when you pay. A minimum spend applies.</li>
<li>Keep the tax invoice and the tax free record with your passport details.</li>
<li>Validate the purchase when you leave the UAE by air, land or sea. The goods must leave with you and may be inspected.</li>
<li>Choose a refund to your card or in cash. A processing fee is deducted, so you receive most, not all, of the VAT.</li>
</ul>
<p>The rules, limits and time windows are set by the Federal Tax Authority and can change, so confirm them on the FTA or Planet website before you travel.</p>

<h2>What to check before you pay</h2>
<ul>
<li><strong>The rate:</strong> compare the shop's rate for your karat with the published rate for that day.</li>
<li><strong>The weight:</strong> watch the piece being weighed on a calibrated scale and check the figure on the bill.</li>
<li><strong>The hallmark:</strong> look for the karat or fineness stamp. Our <a href="/guides/gold-hallmarks-explained/">hallmarks guide</a> lists what each number means.</li>
<li><strong>Stones:</strong> ask whether the stated weight includes stones. Gold should be priced on gold weight only.</li>
<li><strong>Buy back terms:</strong> ask what the shop deducts if you sell or exchange the piece later. Our guide on <a href="/guides/how-to-sell-gold-safely/">selling gold safely</a> covers what to expect.</li>
</ul>

<h2>Is it cheaper than at home?</h2>
<p>Often, but not always. Dubai's rates sit close to the world price, VAT is low and refundable for visitors, and making charges are competitive. Your home country may add import duty when you return, and allowances differ by country. The <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a> compares the full cost, and our guide <a href="/guides/is-gold-cheaper-in-dubai/">Is gold cheaper in Dubai?</a> explains the duty side. Check your own customs rules before you buy; our guide to <a href="/guides/dubai-gold-customs-allowance/">how much gold you can take from Dubai</a> covers the UAE declaration rule and the home allowances of common destinations. Rates are the same across the emirates; for local markets see the <a href="/guides/gold-rate-in-abu-dhabi-today/">gold rate in Abu Dhabi</a> and the <a href="/guides/gold-rate-in-sharjah-today/">gold rate in Sharjah</a>.</p>''',
      faqs=[("Who sets the gold rate in Dubai?", "Most shops display the suggested daily retail rates published by the Dubai Jewellery Group, which follow the international gold price and the dirham's peg to the US dollar."),
            ("Is there VAT on gold jewellery in Dubai?", "Yes. Jewellery is charged 5% VAT on its full price, including the making charge. Investment gold of 99% purity or more is treated differently."),
            ("Can tourists get the VAT back on gold?", "Yes, through the Tourist Refund Scheme run by the Federal Tax Authority and Planet, at participating shops. You validate the purchase when you leave, and a processing fee is deducted."),
            ("Are making charges negotiable in Dubai?", "The gold rate is fixed for the day, but making charges vary by shop and design and are often open to negotiation.")],
      tools=[("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home"), ("/gold-price/aed/", "Gold rate in Dubai today")],
      keyfigs=[("UAE VAT", "5%"), ("22K purity", "91.67%"), ("21K purity", "87.5%")],
      date="2026-12-06")
