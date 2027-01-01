from registry import ref_mk
_m916 = "".join(f'<a class="mk" href="{{CURBASE}}{_c.lower()}/{{CURSUFFIX}}">{ref_mk(_c, _n, 22)}</a>' for _c, _n in (("INR", "India"), ("AED", "United Arab Emirates"), ("MYR", "Malaysia"), ("SGD", "Singapore")))
_m916 = f'<div class="markets" data-markets="INR,AED,MYR,SGD" data-base="{{CURBASE}}" data-suffix="{{CURSUFFIX}}" style="margin:18px 0">{_m916}</div>'
_u916 = [["1 gram", "Unit for world prices", 1.0], ["8 grams", "Pavan or sovereign, South India and Sri Lanka", 8.0], ["10 grams", "Rate quote in India", 10.0], ["1 tola", "Pakistan and India", 11.6638], ["1 vori (bhori)", "Bangladesh", 11.664]]
_u916 = [[_n, _w_use, f"{_g:g} g", f"{_g * 22 / 24:.3f} g", f"{_g * 2 / 24:.3f} g"] for _n, _w_use, _g in _u916]
_r916 = [[f"{_w} g", f"{_w * 0.9167:.3f} g", money(melt(_w, 22)), money(melt(_w, 22, "INR"), "INR", 0), money(melt(_w, 22, "AED"), "AED")] for _w in (1, 5, 10, 20, 50)]

guide("what-is-916-gold", "What Is 916 Gold? 22 Carat, 91.6% Pure, Hallmark Meaning", "916 gold",
      "916 gold is 22 carat gold, 91.6% pure. What 916 and 22K916 mean on hallmarks in India, the UK, the Gulf and Malaysia, and its value per gram.",
      "karat", 7, EX + f'''
<p><strong>916 gold is 22 karat gold, also written 22 carat or 22K.</strong> The number means 916 parts of pure gold in every 1,000, or 91.6%. The remaining 8.4% is other metals, usually copper and silver, which make the gold harder and adjust its colour. If a ring, chain or bangle is stamped 916, it is being sold as 22K, and its gold is worth 91.67% of the price of pure gold, gram for gram.</p>

<h2>Where the number 916 comes from</h2>
<p>Karats measure gold in parts of 24. 22 karat means 22 parts gold out of 24, and 22 divided by 24 is 0.9167. Hallmarks express purity in parts per thousand, so 0.9167 becomes 916 (some markets round it to 917). Both describe the same alloy. <a href="/guides/gold-karats-explained/">Gold karats explained</a> sets out the same sum for every karat from 24K to 9K.</p>
{tbl(["Hallmark", "Karat", "Pure gold"], [["999 or 995", "24K", "99.9% or 99.5%"], ["958", "23K", "95.8%"], ["916", "22K", "91.6%"], ["875", "21K", "87.5%"], ["750", "18K", "75%"], ["585", "14K", "58.5%"], ["375", "9K", "37.5%"]], "Hallmark numbers and karats")}
<p>For any other purity, the <a href="/tools/karat-purity-converter/">karat and purity converter</a> gives the percentage, the hallmark and the value per gram.</p>

<h2>How much pure gold is in 916 jewellery?</h2>
<p>Every gram of 916 gold holds 0.9167 g of pure gold and 0.0833 g of other metals. To find the pure gold in a piece, multiply its weight by 22 and divide by 24. A 20 g chain stamped 916 holds 18.333 g of pure gold. The table works this out for the units jewellers quote in different countries; the unit weights are on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>
{tbl(["Unit", "Where it is used", "Weight", "Pure gold in 916", "Other metals"], _u916, "Pure gold in 916 (22K) gold, by unit")}
<p>The melt value of a 916 piece is its pure gold weight times the price of one gram of pure gold. A shop buying it back starts from that figure and deducts its margin, and the weight of any stones is taken off first. Use the <a href="/tools/gold-unit-converter/">gold unit converter</a> for other units.</p>

<h2>How 916 is stamped in different countries</h2>
<ul>
<li><strong>India:</strong> hallmarked 22K jewellery carries the BIS logo, the purity grade written as 22K916, and a six character alphanumeric HUID code that is unique to the piece. Since 1 April 2023, hallmarked gold jewellery sold in India must carry a HUID. Our guide on <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> shows how to verify it.</li>
<li><strong>United Arab Emirates:</strong> Federal Law No. 11 of 2015 lists 22 karat gold at a fineness of 916 as one of the legal standards. The official hallmark shows the type of metal, the fineness, and a shape approved by the Ministry that identifies the hallmarking body.</li>
<li><strong>Saudi Arabia:</strong> the Implementing Regulation of the Law of Precious Metals and Gemstones (2025) lists 22 karat at 916 among four legal standards for gold jewellery. A piece must carry the Kingdom's hallmark, a registered trademark and its fineness.</li>
<li><strong>United Kingdom:</strong> 22 carat is one of the legal standards and carries the 916 fineness mark inside a hallmark struck by an assay office.</li>
<li><strong>Malaysia:</strong> under the Trade Descriptions rules, gold articles must be marked with their fineness in numbers, such as 916 or 999. See <a href="/guides/how-to-buy-gold-in-malaysia/">how to buy gold in Malaysia</a>.</li>
<li><strong>Sri Lanka:</strong> hallmarking is voluntary, and the Sri Lankan Assay Office in Colombo marks 22 carat gold at 916. Jewellers sell it per sovereign (pawn) of 8 g; see <a href="/guides/how-to-buy-gold-in-sri-lanka/">how to buy gold in Sri Lanka</a> for the bill and the 18% VAT. On 19 December 2026 Colombo shop boards put a 22 carat sovereign at Rs 318,304 and a 24 carat sovereign at Rs 346,000, so the 916 rate was 92.0% of the 24 carat rate, a little above the gold content; the <a href="/guides/gold-rate-in-colombo-today/">gold rate in Colombo today</a> shows how the Sea Street board compares with world gold.</li>
<li><strong>Turkey:</strong> 22 karat gold is sold as 22 ayar, including the bilezik bracelets many families buy. See <a href="/guides/how-to-buy-gold-in-turkey/">how to buy gold in Turkey</a>. Keep the jeweller's invoice: Türkiye lets travellers take out personal jewellery worth up to USD 15,000 freely, and more only with an entry declaration or proof it was bought there, as set out in <a href="/guides/bringing-gold-to-turkey/">bringing gold to Turkey</a>.</li>
<li><strong>Elsewhere:</strong> many jewellers stamp 916 or 22K without an independent assay. A stamp on its own is the maker's claim, so buy from sellers who give a written invoice stating the karat. <a href="/guides/how-to-buy-gold-in-nigeria/">How to buy gold in Nigeria</a> shows these checks in a market where the stamp is often the only mark.</li>
</ul>

<h2>How to read a 916 hallmark</h2>
<p>A full hallmark is a set of marks, not one number. The 916 tells you the purity. The other marks tell you who made the piece and who tested it. This table lists what each country's rules require on 22K jewellery.</p>
{tbl(["Country", "Purity mark for 22K", "Other required marks", "Rule"], [["India", "22K916", "BIS logo, six character HUID code", "BIS hallmarking scheme, IS 1417"], ["United Kingdom", "916", "Sponsor's mark (maker or importer), assay office mark", "Hallmarking Act 1973"], ["United Arab Emirates", "916 or 22", "Mark for the metal type, shape identifying the hallmarking body", "Federal Law No. 11 of 2015, Article 7"], ["Saudi Arabia", "916", "Kingdom's hallmark, registered trademark", "Implementing Regulation, Articles 3 and 4"]], "What a 22K hallmark shows, by country")}
<p>Read the marks in this order. First find the purity: 916, 22K916 or 22. Then look for the testing mark, such as the BIS logo in India or the assay office mark in the UK. A piece with only "916" and a shop's initials carries the maker's claim but no independent test. If the purity mark is missing, worn or does not match the invoice, ask for an XRF test before you pay or sell. A piece too small for a stamp may come with an identification card instead, which UAE and Saudi rules both allow.</p>
{diagram("916-hallmark-parts", "Schematic of a 916 hallmark on Indian 22K jewellery: three marks in a row, the BIS standard mark, the purity grade 22K916 and a six character HUID code", "The three parts of a BIS hallmark on 22K jewellery in India: the BIS mark, the purity grade 22K916 and the HUID code. Schematic drawing; the HUID shown is an example.")}

<h2>916 gold price per gram today</h2>
<p>The 22K line on each card below is the live value of one gram of 916 gold, worked out from the world spot price and today's exchange rate. Shops quote their own 22K rate, which adds making charges and tax when you buy and deducts a margin when you sell. For the local trade rates see <a href="/gold-price/inr/">the gold rate in India</a>, <a href="/gold-price/myr/">the gold price in Malaysia</a> and <a href="/gold-price/sgd/">the gold price in Singapore</a>. How far each market's published 916 rate sits above the gold value, and the price per 8 g sovereign, is on <a href="/guides/916-gold-rate-today/">916 gold rate today</a>.</p>
{_m916}
<p>The value of 916 gold is its weight multiplied by 0.9167 and by the price of pure gold. The table uses the example price to show the method in three currencies.</p>
{tbl(["Weight", "Pure gold inside", "Value in USD", "Value in INR", "Value in AED"], _r916, "Example values of 916 gold")}
<p>For today's figure, use the <a href="/tools/gold-value-calculator/">gold value calculator</a> or the <a href="/gold-price/22k/">22K gold price</a> page, which shows the live price per gram, per 10 grams and per tola in 36 currencies.</p>

<h2>Why 22K is so popular for jewellery</h2>
<p>22K sits at a balance point. It is close enough to pure gold to hold its value well and keep a deep yellow colour, while the small share of other metals makes it firm enough for bangles, chains and wedding sets. In India, Pakistan, Bangladesh and among South Asian buyers in the Gulf, it is the standard karat for traditional jewellery, including most bridal sets (see <a href="/guides/how-to-buy-gold-for-a-wedding/">how to buy gold for a wedding</a>). Pure 24K gold is too soft for most jewellery that is worn every day.</p>
<p>The trade off is that 22K scratches and bends more easily than 18K or 14K. It is less suited to settings that hold small stones, which is why diamond jewellery is usually made in 18K. Our comparison of <a href="/guides/22k-vs-24k-gold/">22K and 24K gold</a> goes into the differences.</p>

<h2>916 and KDM</h2>
<p>Older shops sometimes describe 22K jewellery as "KDM". The term refers to cadmium based solder once used to join pieces, not to the purity of the gold. Purity is shown by the hallmark, so judge a piece by its 916 or 22K916 mark and the invoice, not by the word KDM.</p>

<h2>Buying and selling 916 gold</h2>
<ul>
<li>When buying, the price is the 22K rate per gram times the weight, plus making charges and tax. See <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a>.</li>
<li>When selling, buyers pay a share of the melt value. Work out the melt value first, then compare offers as a percentage of it.</li>
<li>Exchanging 916 jewellery for new pieces at the same shop usually gets a better rate than a cash sale, but ask for both figures in writing.</li>
</ul>''',
      faqs=[("Is 916 gold real gold?", "Yes. 916 is the hallmark for 22 karat gold, which contains 91.6% pure gold (22 divided by 24 is 0.9167, written 916 or sometimes 917). The rest is other metals that make it harder."),
            ("Can a 916 stamp be fake?", "Yes. A 916 stamp is struck with a punch, and the number on its own proves nothing about the metal underneath. In India, type the six character HUID on the piece into the BIS CARE app under \"Verify HUID\": it should show the jeweller, the purity and the type of article, and all three should match what you hold (see <a href='/guides/check-bis-hallmark-huid/'>how to check a BIS hallmark and HUID</a>). In the UK, 916 counts only inside a full hallmark struck by an assay office. Where no independent office marks the piece, only an assay or an XRF test confirms that it is 22K."),
            ("What is the price of 916 gold per gram today?", "One gram of 916 gold is worth 0.9167 times the price of one gram of pure gold. The cards on this page show that 22K value live in Indian rupees, UAE dirhams, Malaysian ringgit and Singapore dollars. Jewellers add making charges and tax to it when they sell."),
            ("Is 916 gold better than 24K?", "Not better or worse, but different. 24K is purer and softer and is mostly used for bars and coins. 916 is harder and is the standard for traditional jewellery."),
            ("What does 22K916 mean on Indian jewellery?", "It is the BIS purity grade for 22 karat gold. It appears with the BIS logo and a six character alphanumeric HUID code on hallmarked jewellery sold in India.")],
      tools=[("/gold-price/22k/", "22K gold price today"), ("/tools/karat-purity-converter/", "Karat and Purity Converter"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("916 gold", "22 karat"), ("Pure gold", "91.67%"), ("Other metals", "8.33%")],
      sources=[("Sujani Jewellers, Colombo: Daily gold rate in Sri Lanka (19 December 2026 board rates per sovereign)", "https://www.sujanijewellers.com/daily-gold-rate-sri-lanka/"),
               ("UK Hallmarking Act 1973, Schedule 2: standards of fineness (916 for 22 carat)", "https://www.legislation.gov.uk/ukpga/1973/43/schedules"),
               ("Bureau of Indian Standards: hallmarking FAQ (IS 1417 grade 22K916, HUID)", "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/hallmarking-faq"),
               ("UAE Federal Law No. 11 of 2015 on trade in and stamping of precious stones and metals (Article 2: 22 karat at 916; Article 7: hallmark contents)", "https://uaelegislation.gov.ae/en/legislations/1055/download"),
               ("Saudi Arabia, Implementing Regulation of the Law of Precious Metals and Gemstones, Ministerial Decision 74 of 2025 (Articles 3 and 4)", "https://qanoniah.com/en/File/R3BwpVm2vnpwrAP71AgM0bXra-Implementing-Regulation-of-the-Law-of-Precious-Metals-and-Gemstones")],
      date="2026-12-06", updated="2026-12-30")
