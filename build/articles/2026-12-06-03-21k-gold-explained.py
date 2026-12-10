_m21 = "".join(f'<a class="mk" href="{{CURBASE}}{_c.lower()}/{{CURSUFFIX}}"><span class="mk-h"><b>{_c}</b><small>{_n}</small></span><span class="mk-v">…<small>24K per gram</small></span><span class="mk-s">21K …</span></a>' for _c, _n in (("SAR", "Saudi Arabia"), ("AED", "United Arab Emirates"), ("EGP", "Egypt"), ("KWD", "Kuwait")))
_m21 = f'<div class="markets" data-markets="SAR,AED,EGP,KWD" data-k2="21" data-base="{{CURBASE}}" data-suffix="{{CURSUFFIX}}" style="margin:18px 0">{_m21}</div>'
_r21 = [[f"{_w} g", f"{_w * 0.875:.3f} g", money(melt(_w, 21)), money(melt(_w, 21, "SAR"), "SAR"), money(melt(_w, 21, "AED"), "AED")] for _w in (1, 5, 10, 20, 50, 100)]
_cmp = [[f"{_k}K", f"{_p * 100:g}%", money(g(_k)), f"{_p / 0.875 * 100:.1f}%"] for _k, _p in ((24, 1.0), (22, 0.9167), (21, 0.875), (18, 0.75))]

guide("21k-gold-explained", "21K Gold: 87.5% Purity, 875 Hallmark and Price Today", "21K gold",
      "21K gold is 87.5% pure and stamped 875. See the live 21K price per gram in riyals, dirhams and pounds, how to check the mark, and what your piece is worth.",
      "karat", 7, EX + f'''
<p><strong>21K gold is 87.5% pure gold.</strong> It is made of 21 parts gold and 3 parts other metals, and it is hallmarked 875. It is the everyday jewellery karat in Saudi Arabia and Egypt and is widely sold across the Gulf. Its price per gram is the pure gold price multiplied by 0.875, so 10 grams of 21K hold 8.75 grams of pure gold.</p>

<h2>What 21 karat means</h2>
<p>Karats count gold in parts of 24. 21 out of 24 is 0.875, which is why 21K gold is stamped 875: 875 parts of pure gold in every 1,000. The other 12.5% is usually copper and silver. Copper gives a slightly warmer colour and makes the metal harder.</p>
{tbl(["Karat", "Pure gold", "Price per gram (example)", "Gold compared with 21K"], _cmp, "21K compared with other karats")}
<p>A gram of 22K contains about 4.8% more gold than a gram of 21K, and a gram of 18K about 14% less. That difference carries straight through to the price. For the full scale from 24K to 9K, see <a href="/guides/gold-karats-explained/">gold karats explained</a>.</p>

<h2>Where 21K is the standard</h2>
<ul>
<li><strong>Saudi Arabia:</strong> 21K is the most common karat for everyday and bridal jewellery, and it is the karat most people mean when they ask about the gold price. The <a href="/gold-price/sar/">gold price in Saudi Arabia</a> page shows 21K per gram in riyals, and <a href="/guides/how-to-buy-gold-in-saudi-arabia/">how to buy gold in Saudi Arabia</a> covers VAT, marks and invoices.</li>
<li><strong>Egypt:</strong> 21K is the most widely traded jewellery standard, especially for traditional and bridal pieces, alongside 18K. See the <a href="/gold-price/egp/">gold price in Egypt</a>.</li>
<li><strong>UAE and the rest of the Gulf:</strong> 21K sits beside 22K and 18K in most shops. The Dubai Jewellery Group publishes a daily 21K rate along with its other karats.</li>
<li><strong>Elsewhere:</strong> 21K is uncommon in Europe and North America, so pieces bought in the Gulf often surprise buyers abroad. In the Philippines, 21K jewellery brought home from the Gulf is often called "Saudi gold".</li>
</ul>

<h2>Why the Gulf prefers 21K</h2>
<p>In these markets gold jewellery is bought by weight and kept as savings as well as worn. 21K holds a high share of gold, so its value follows the gold price closely, but it is harder than 22K and 24K and stands up better to daily wear. It is a practical middle ground between investment value and durability.</p>

<h2>21K gold price per gram today</h2>
<p>The 21K line on each card below is the live value of one gram of 21K gold, worked out from the world spot price and today's exchange rate. Shops quote their own 21K rate, which adds making charges and VAT when you buy and deducts a margin when you sell. In Dubai, retailers publish a daily rate for each karat, 21K included. For the local picture see <a href="/gold-price/sar/">the gold price in Saudi Arabia</a>, <a href="/gold-price/aed/">the gold rate in the UAE</a> and <a href="/gold-price/egp/">the gold price in Egypt</a>.</p>
{_m21}

<h2>What 21K gold is worth</h2>
<p>Multiply the weight in grams by 0.875 and by the price of pure gold per gram. The table shows the method at the example price.</p>
{tbl(["Weight", "Pure gold inside", "USD", "SAR", "AED"], _r21, "Example values of 21K gold")}
<p>For today's numbers, use the <a href="/gold-price/21k/">21K gold price</a> page or enter your own weight in the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>

<h2>How to recognise 21K gold</h2>
<ul>
<li>Look for an 875 or 21K stamp, usually on the clasp, the inside of a ring or a small tag.</li>
<li>Gulf jewellery may also carry the shop's or maker's mark next to the purity stamp.</li>
<li>If there is no stamp, or the stamp is unclear, have the piece tested. An XRF test at a jeweller or assay office reads the purity without damaging the piece. Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">telling if gold is real</a> covers the common tests.</li>
</ul>

<h2>Selling 21K outside the Gulf</h2>
<p>Buyers in countries where 21K is rare sometimes value it as 18K, which pays you for less gold than the piece contains. Before you sell, test or confirm the karat, calculate the melt value at 87.5%, and ask each buyer for a price per gram for 21K specifically. Compare offers as a share of melt value. Our <a href="/guides/how-to-sell-gold-safely/">guide to selling gold safely</a> lists the questions to ask.</p>''',
      faqs=[("What is the price of 21K gold per gram today?", "One gram of 21K gold is worth 0.875 times the price of one gram of pure gold. The cards on this page show that 21K value live in Saudi riyals, UAE dirhams, Egyptian pounds and Kuwaiti dinars. Jewellers add making charges and VAT when they sell."),
            ("Is 21K gold real gold?", "Yes. 21K gold contains 87.5% pure gold. It is hallmarked 875."),
            ("What is the difference between 21K and 22K gold?", "22K is 91.67% gold and 21K is 87.5%. 22K costs about 4.8% more per gram and is slightly softer."),
            ("Why is 21K called Saudi gold?", "21K is the main jewellery karat in Saudi Arabia, so jewellery bought there and taken abroad, for example to the Philippines, is often called Saudi gold."),
            ("How do I calculate the price of 21K gold per gram?", "Multiply the price of pure 24K gold per gram by 0.875.")],
      tools=[("/gold-price/21k/", "21K gold price today"), ("/gold-price/sar/", "Gold price in Saudi Arabia"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("21K purity", "87.5%"), ("Hallmark", "875"), ("vs 22K", "4.8% less gold")],
      sources=[("Khaleej Times, 18 September 2026: Dubai gold rates per gram for 24K, 22K, 21K, 18K and 14K", "https://www.khaleejtimes.com/business/gold-prices-hold-steady-in-dubai-as-21k-trades-at-dh400-per-gram")],
      date="2026-12-06", updated="2026-12-10")
