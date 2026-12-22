_sh_hist = [("9 Dec", 454.00, 420.50), ("8 Dec", 453.00, 419.25), ("7 Dec", 457.25, 423.50), ("6 Dec", 457.25, 423.50), ("5 Dec", 454.25, 420.75),
            ("4 Dec", 451.75, 418.25), ("3 Dec", 441.25, 408.75), ("2 Dec", 435.25, 403.00), ("1 Dec", 437.00, 404.75), ("30 Nov", 440.25, 407.75)]
_sh_rows = [[d + (" 2026"), f"AED {a:,.2f}", f"AED {b:,.2f}", f"AED {b * 11.6638:,.0f}"] for d, a, b in _sh_hist]
_hi = max(x[1] for x in _sh_hist)
_lo = min(x[1] for x in _sh_hist)

def _sh_latest():
    """Latest Dubai Jewellery Group rates per gram (A33, 15 Dec), from local-rates.json via national_rate("aed"); empty without a dated rate."""
    from content_prices import national_rate
    e, when = national_rate("aed")
    g = (e or {}).get("gold", {})
    if not e or "24" not in g or "22" not in g:
        return ""
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    rows = [[f"{k}K", f"AED {g[k]:,.2f}", f"AED {g[k] * 11.6638:,.0f}"] for k in ("24", "22", "21", "18") if k in g]
    return (tbl(["Karat", "Per gram", "Per tola (11.6638 g)"], rows, f"Gold rate in Sharjah and the UAE on {when}, before VAT and making charges")
            + '<p class="sm">Per tola figures are our calculation. Rates change during the day; the live card above follows the world price.</p>')


def _sh_lede():
    """Answer-first lede (A33, 19 Dec): the latest dated UAE rate leads; falls back to the 9 December record."""
    from content_prices import national_rate
    e, when = national_rate("aed")
    g = (e or {}).get("gold", {})
    head = "<p><strong>Gold in Sharjah is sold at the same daily per gram rates used across the UAE, which follow the world gold price and the dirham's peg to the US dollar. "
    tail = " Shops add a making charge, and 5% VAT applies to the full price of jewellery.</p>"
    if not e or "24" not in g or "22" not in g:
        return head + "On 9 December 2026, Goodreturns listed AED 454.00 per gram for 24K, AED 420.50 for 22K and AED 345.50 for 18K in Sharjah, the same figures it listed for Abu Dhabi.</strong>" + tail
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (head + f'On {when} the Dubai Jewellery Group rate, which shops across the UAE use, was AED {g["24"]:,.2f} per gram for 24K and AED {g["22"]:,.2f} for 22K, before making charges and VAT.</strong>{cite}' + tail)


def _sh_faq_today():
    from content_prices import national_rate
    e, when = national_rate("aed")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return "Sharjah shops use the UAE daily rates. On 9 December 2026 Goodreturns listed AED 454.00 per gram for 24K and AED 420.50 for 22K, before making charges and VAT. Check the live card on this page for a current figure."
    return (f"Sharjah shops use the same daily rates as the rest of the UAE. On {when} the Dubai Jewellery Group rate was AED {g['24']:,.2f} per gram for 24K and AED {g['22']:,.2f} for 22K"
            + (f", AED {g['21']:,.2f} for 21K and AED {g['18']:,.2f} for 18K" if '21' in g and '18' in g else "")
            + ", before making charges and 5% VAT. Check the live card on this page for a current figure.")


guide("gold-rate-in-sharjah-today", "Gold rate in Sharjah today: Central Souk and VAT", "Gold rate in Sharjah",
      "Gold rate in Sharjah today: ten days of 24K and 22K rates per gram, the Central Souk and other gold markets, and how making charges and 5% VAT are added.",
      "dubai", 8, live("AED", "Sharjah") + featured("gold-rate-in-sharjah-today") + f'''
{_sh_lede()}
{_sh_latest()}

<h2>Gold rates in Sharjah over ten days</h2>
<p>The table is a dated record of rates per gram before making charges and VAT, with the 22K rate also shown per tola of 11.6638 g. It is not today's rate. On 9 December 2026, Goodreturns listed AED 454.00 per gram for 24K, AED 420.50 for 22K and AED 345.50 for 18K in Sharjah, the same figures it listed for Abu Dhabi.</p>
{tbl(["Date", "24K per gram", "22K per gram", "22K per tola"], _sh_rows, "Gold rates in Sharjah, 30 November to 9 December 2026")}
<p class="sm">Source: Goodreturns, Sharjah gold rates, 9 December 2026. Per tola figures are our calculation.</p>
<p>Over these ten days the 24K rate ranged from AED {_lo:,.2f} to AED {_hi:,.2f} per gram, a spread of AED {_hi - _lo:,.2f}. A difference of this size on a 20 g purchase is worth checking before you buy, so compare the rate on the day with the live card above or our <a href="/gold-price/aed/">gold rate in the UAE</a> page.</p>

<h2>Who sets the rate</h2>
<p>Most UAE jewellers display the daily rates published by the Dubai Jewellery Group, the trade body for the gold and jewellery sector in Dubai, which publishes per gram rates for 24K, 22K, 21K and 18K, and has also published a 14K rate since late November 2025. According to Khaleej Times, these rates follow the global gold price, and a Dubai jeweller interviewed by the paper said daily rates are standard across legitimate retailers. The rate covers the gold only. What differs between shops, and between Sharjah and other emirates, is the making charge and any offers.</p>

<h2>The Central Souk and other gold markets</h2>
<p>Sharjah's best known gold market is the Central Souq, also called the Blue Souk or Souq Al Markazi. Gulf News reports that it opened in 1978 and houses around 600 shops in two wings, two storeys high, beside Khalid Lagoon. Jewellery, watches and fashion are on the ground floor, with carpets and traditional goods upstairs. Bayut says it was designed by the British architects Michael Lyle and Partners under the guidance of the Ruler of Sharjah, Sheikh Sultan bin Mohammed Al Qasimi, and lists its hours as 10 am to 10:30 pm daily, and 4 pm to 10:30 pm on Friday. The building appears on the UAE's five dirham note.</p>
<p>The gold trade in the area is older than the building. Gulf News reports that the first gold shop there was opened in 1965 by a trader who came from India, 13 years before the Central Souq opened, and in July 2024 it reported that Sharjah's Department of Economic Development counted 727 commercial licences for traders in gold, precious stones and pearls. Bayut also lists jewellers in Rolla and the Al Yarmouk area, including branches of Joyalukkas and Damas. Traders told Gulf News that heritage pieces such as AlMurtaza and AlMaria necklaces remain in demand alongside modern designs.</p>

<h2>The Watch and Jewellery Middle East Show</h2>
<p>Sharjah also hosts one of the region's main jewellery trade fairs, the Watch and Jewellery Middle East Show at Expo Centre Sharjah. The 57th edition opened in June 2026 with 400 exhibitors from 19 countries over 30,000 square metres, organised by Expo Centre Sharjah with the support of the Sharjah Chamber of Commerce and Industry, according to Gulf News. The 58th edition ran from 30 September to 4 October 2026 with more than 500 brands, according to Sharjah24.</p>

<h2>How a Sharjah jewellery bill is built</h2>
<p>A bill has three parts: the gold value, which is the weight times the day's rate for the karat; the making charge, quoted per gram, as a percentage or as a fixed amount; and VAT at 5% on the total, including the making charge. For example, 10 g of 22K at the 9 December 2026 rate of AED 420.50 is AED 4,205.00 of gold. With an <strong>example</strong> making charge of AED 35 per gram the subtotal is AED 4,555.00, and 5% VAT brings the total to AED 4,782.75. Put your own figures into the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and read <a href="/guides/gold-making-charges-explained/">gold making charges explained</a> to compare offers quoted in different ways.</p>

<h2>Checks before you pay</h2>
<ul>
<li>Compare the shop's rate with the published rate for the day.</li>
<li>Check the purity mark, such as 916 for 22K or 875 for 21K. Our guide to <a href="/guides/gold-hallmarks-explained/">gold hallmarks</a> explains each number.</li>
<li>Watch the piece being weighed and make sure stones are not priced as gold.</li>
<li>Ask for a tax invoice showing the karat, weight, rate, making charge and VAT.</li>
<li>Ask about buy back and exchange deductions. Our guide on <a href="/guides/how-to-sell-gold-safely/">selling gold safely</a> explains what to expect.</li>
</ul>
<p>Visitors can claim back VAT on eligible purchases through the UAE Tourist Refund Scheme at participating shops, validating the purchase when they leave the country. A processing fee is deducted, and the rules are set by the Federal Tax Authority, so check them before you travel. If you are taking gold home, check your country's customs allowance with the <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a>. For the neighbouring emirates, see the <a href="/guides/gold-rate-in-abu-dhabi-today/">gold rate in Abu Dhabi</a> and <a href="/guides/how-to-buy-gold-in-dubai/">how to buy gold in Dubai</a>.</p>''',
      faqs=[("What is the gold rate in Sharjah today?", _sh_faq_today()),
            ("Is gold cheaper in Sharjah than in Dubai?", "The gold rate per gram is the same across the UAE, because shops use the same daily rates. Any difference in price comes from making charges and offers, which vary by shop."),
            ("What was the 22K gold rate in Sharjah on 9 December 2026?", "AED 420.50 per gram, before making charges and 5% VAT, according to Goodreturns."),
            ("Where is the gold market in Sharjah?", "The main one is the Central Souq, or Blue Souk, beside Khalid Lagoon, which opened in 1978 and has around 600 shops. Gold is also sold in Rolla and the Al Yarmouk area."),
            ("Is VAT charged on gold jewellery in Sharjah?", "Yes. 5% VAT applies to the full price of jewellery, including the making charge. Visitors can reclaim it at participating shops through the Tourist Refund Scheme."),
            ("When is the Sharjah jewellery show?", "The Watch and Jewellery Middle East Show is held at Expo Centre Sharjah. In 2026 the 57th edition was in June and the 58th ran from 30 September to 4 October.")],
      tools=[("/gold-price/aed/", "Gold rate in the UAE"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("22K, 9 Dec 2026", "AED 420.50 per gram"), ("UAE VAT", "5%"), ("Central Souq shops", "About 600")],
      sources=[('Khaleej Times, 29 November 2025: 14K gold price revealed for first time in Dubai (Dubai Jewellery Group rates for 24K, 22K, 21K, 18K and 14K)', 'https://www.khaleejtimes.com/uae-14k-gold-price-revealed-for-first-time-in-dubai'),
               ("Gulf News, 18 July 2025: Over 47 years on, Sharjah's Central Souq remains a timeless treasure (opened 1978, about 600 shops)", 'https://gulfnews.com/uae/over-47-years-on-sharjahs-central-souq-remains-a-timeless-treasure-1.500201632')],
      date="2026-12-09", updated="2026-12-19")
