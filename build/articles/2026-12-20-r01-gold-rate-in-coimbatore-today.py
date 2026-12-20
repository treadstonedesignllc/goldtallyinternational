def _cb_inr(n):
    s = str(int(round(n)))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts) + "," + tail


def _cb_ibja():
    """Latest IBJA national benchmark from src/static/data/local-rates.json via national_rate("inr") (kept current by A04);
    empty when no dated rate is held. Excludes GST and making charges."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g = (e or {}).get("gold", {})
    if not e or "22" not in g or "24" not in g:
        return ""
    src = e.get("source_url", "")
    cite = f' (<a href="{src}" rel="noopener" target="_blank">source</a>)' if src else ""
    return (f'<p><strong>Latest national benchmark: the India Bullion and Jewellers Association (IBJA) rate on {when} was ₹{_cb_inr(g["22"])} per gram '
            f'(₹{_cb_inr(g["22"] * 8)} per 8 g sovereign) for 22K (916) and ₹{_cb_inr(g["24"])} per gram for 24K (999)</strong>{cite}, '
            'before GST and making charges. The Coimbatore Jewellers Association publishes its own daily rate list for the city, shown below.</p>')


# Coimbatore Jewellers Association rate list, website update time 19 Dec 2026, 3:48 PM (read 20 Dec 2026), per gram.
_cb_cja = {"22": 11685, "coin": 11985, "18": 9565, "ret": 10633, "sov": 93480, "silver": 165}
_cb_cja_rows = [["22K gold (jewellery rate)", f"₹{_cb_inr(_cb_cja['22'])}", f"₹{_cb_inr(_cb_cja['22'] * 8)}", "the reference for a 22K bill"],
                ["22K coin rate", f"₹{_cb_inr(_cb_cja['coin'])}", f"₹{_cb_inr(_cb_cja['coin'] * 8)}",
                 f"₹{_cb_inr(_cb_cja['coin'] - _cb_cja['22'])} per gram above the jewellery rate"],
                ["18K gold", f"₹{_cb_inr(_cb_cja['18'])}", f"₹{_cb_inr(_cb_cja['18'] * 8)}",
                 f"{_cb_cja['18'] / _cb_cja['22'] * 100:.1f}% of the 22K rate"],
                ["22K return rate", f"₹{_cb_inr(_cb_cja['ret'])}", f"₹{_cb_inr(_cb_cja['ret'] * 8)}",
                 f"{_cb_cja['ret'] / _cb_cja['22'] * 100:.1f}% of the 22K rate"],
                ["Silver", f"₹{_cb_cja['silver']}", f"₹{_cb_cja['silver'] * 8:,}", "per gram"]]
assert _cb_cja["22"] * 8 == _cb_cja["sov"]
_cb_retpct = _cb_cja["ret"] / _cb_cja["22"] * 100

# Policybazaar Coimbatore table (read 20 Dec 2026), per 10 g, excluding GST and making charges: (date, 24K, 22K).
_cb_pb = [("10 Dec 2026", 126260, 120250), ("11 Dec 2026", 122430, 116600), ("12 Dec 2026", 124580, 118650),
          ("13 Dec 2026", 124580, 118650), ("14 Dec 2026", 123640, 117750), ("15 Dec 2026", 123110, 117250),
          ("16 Dec 2026", 122960, 117100), ("17 Dec 2026", 122850, 117000), ("18 Dec 2026", 122590, 116750),
          ("19 Dec 2026", 122690, 116850)]
_cb_pb_rows = [[d, f"₹{_cb_inr(a / 10)}", f"₹{_cb_inr(b / 10)}", f"₹{_cb_inr(b / 10 * 8)}"] for d, a, b in _cb_pb]
_cb_hi = max(_cb_pb, key=lambda r: r[2])
_cb_lo = min(_cb_pb, key=lambda r: r[2])

# Selling back at the CJA return rate versus buying at the 22K rate (gold value only, before making and GST).
_cb_sell = []
for _n, _sv in (("1 sovereign (8 g)", 1), ("5 sovereigns (40 g)", 5), ("10 sovereigns (80 g)", 10)):
    _buy = _cb_cja["22"] * 8 * _sv
    _get = _cb_cja["ret"] * 8 * _sv
    _cb_sell.append([_n, f"₹{_cb_inr(_buy)}", f"₹{_cb_inr(_get)}", f"₹{_cb_inr(_buy - _get)}"])

# Example 22K bill at the CJA rate of 19 Dec 2026 with an example 10% making charge and 3% GST.
_cb_bill = []
for _n, _w in (("1 sovereign", 8), ("2 sovereigns", 16), ("5 sovereigns", 40)):
    _gv = _cb_cja["22"] * _w
    _mk = _gv * 0.10
    _gst = (_gv + _mk) * 0.03
    _cb_bill.append([f"{_n} ({_w} g)", f"₹{_cb_inr(_gv)}", f"₹{_cb_inr(_mk)}", f"₹{_cb_inr(_gst)}", f"₹{_cb_inr(_gv + _mk + _gst)}"])

guide("gold-rate-in-coimbatore-today", "Gold Rate in Coimbatore Today: 22K per Sovereign and Gram", "Gold rate in Coimbatore",
      "Gold rate in Coimbatore today: 22K per gram and 8 g sovereign, the Coimbatore Jewellers Association rate and return rate, Big Bazaar Street, BIS Coimbatore.",
      "bill", 8, live("INR", "Coimbatore") + _cb_ibja() + featured("gold-rate-in-coimbatore-today") + f'''
<p><strong>The Coimbatore Jewellers Association listed 22K gold at ₹11,685 per gram, or ₹93,480 per sovereign of 8 grams, at 3:48 PM on 19 December 2026. The same list gave a 22K return rate of ₹10,633 per gram, the price for gold sold back, which is {_cb_retpct:.1f}% of the selling rate.</strong> Policybazaar showed the same ₹11,685 for Coimbatore 22K that day and says its figure excludes making charges and 3% GST, which a jeweller adds on the bill. Check the live card above for a current figure converted from the world price.</p>

<h2>Who publishes the Coimbatore gold rate</h2>
<p>The city's retail trade body is the <strong>Coimbatore Jewellers Association (CJA)</strong>, at 70 Hanumantharayar Koil Street, Coimbatore 641001. Its website names B. Sabarinath as president, D. A. S. Badri as secretary and C. B. B. Sharavanan as treasurer, and it posts a rate list with an update time. The list goes beyond the single 22K figure most rate websites show: it gives a separate 22K coin rate, an 18K rate, a silver rate and a 22K <strong>return rate</strong>, plus the 8 gram figure Coimbatore buyers use.</p>
<p>Coimbatore counts gold in sovereigns of 8 grams, as Chennai does, and the city's 22K rate moves with the Tamil Nadu market. Policybazaar's Coimbatore 22K figure for 18 December 2026, ₹11,675 per gram, is the same as the Chennai association rate for that day recorded on our <a href="/guides/gold-rate-in-chennai-today/">gold rate in Chennai</a> page. Ask the counter for the day's association rate and whether it is before or after GST.</p>

<h2>The Coimbatore Jewellers Association rate list</h2>
<p>The table reproduces the association's list as updated at 3:48 PM on 19 December 2026, per gram, with the sovereign figure (8 grams) and how each line compares with the 22K rate. This is a dated record, not today's rate.</p>
{tbl(["Line on the CJA list", "Per gram", "Per sovereign (8 g)", "Compared"], _cb_cja_rows, "Coimbatore Jewellers Association rates, 19 December 2026, 3:48 PM")}
<p>Two lines matter most to a buyer. The <strong>coin rate</strong> is ₹{_cb_inr(_cb_cja['coin'] - _cb_cja['22'])} per gram above the jewellery rate, so a 22K coin is priced higher per gram than the 22K reference used for jewellery, although jewellery then adds a making charge. The <strong>return rate</strong> is the association's figure for buying 22K gold back from customers: on 19 December it was {100 - _cb_retpct:.1f}% below the selling rate.</p>

<h2>What you get back when you sell in Coimbatore</h2>
<p>The gap between the selling rate and the return rate is the cost of a round trip in gold, before any making charge, which is not refunded. The table works it out for common weights at the CJA rates of 19 December 2026.</p>
{tbl(["Weight", "Value at the 22K rate", "Value at the return rate", "Difference"], _cb_sell, "Selling versus return value of 22K gold at the Coimbatore Jewellers Association rates, 19 December 2026 (gold value only)")}
<p>A shop may pay more than the association's return rate for its own jewellery, or less for pieces with stones or low purity, so ask for the rate and the deduction in writing before you sell. Work out the gold value first with our <a href="/tools/gold-value-calculator/">gold value calculator</a>, and see <a href="/guides/scrap-gold-explained/">scrap gold explained</a> for how buyers price old gold.</p>

<h2>Recent gold rates in Coimbatore</h2>
<p>The table records Policybazaar's Coimbatore rates from 10 to 19 December 2026, converted from its per 10 gram figures to per gram and per sovereign. Policybazaar says these figures exclude GST, and the 22K figures also exclude making charges. Its 12 and 13 December rows are identical.</p>
{tbl(["Date", "24K per gram", "22K per gram", "22K per sovereign (8 g)"], _cb_pb_rows, "Coimbatore gold rates, 10 to 19 December 2026 (Policybazaar), before GST and making charges")}
<p>Across those ten days the 22K sovereign moved between ₹{_cb_inr(_cb_lo[2] / 10 * 8)} on {_cb_lo[0]} and ₹{_cb_inr(_cb_hi[2] / 10 * 8)} on {_cb_hi[0]}. For the national figure and its history, see the <a href="/gold-price/inr/">gold price in India</a> page.</p>

<h2>Coimbatore, a gold jewellery manufacturing centre</h2>
<p>Coimbatore makes gold jewellery as well as selling it. ETV Bharat reported on 2 February 2026 that the district ranks third in India for gold jewellery manufacturing after Mumbai and Kolkata, with about 25,000 jewellery workshops and 45,000 goldsmiths, and about 100 tonnes of jewellery made in the district each year. About one lakh (100,000) people depend on the trade directly and indirectly, the report said.</p>
<p>In the same report Muthu Venkatraman, president of the Coimbatore District Gold Jewellery Manufacturers Association, said about 200 kilograms of gold jewellery were made and sold each day in normal times, and that sales had fallen by 85% after gold reached almost ₹16,000 per gram; it stood at ₹13,950 per gram at the time. He said thousands of workers had lost their jobs and gone back to their home towns, and asked the central government to cut the import duty on gold to 2% and GST to 1.5%. Those are the association's requests, not current rates: GST on gold is 3%.</p>

<h2>Where people buy gold in Coimbatore</h2>
<p>The main retail district is around Town Hall in the old city, where Big Bazaar Street and Oppanakara Street are the two main shopping streets. Oppanakara Street runs for about 1.5 km and has hundreds of textile, jewellery and footwear shops, including showrooms of the large South Indian jewellery chains. Jewellery buying peaks at Diwali, Pongal and Ramzan. Compare a quote from an old town shop with a showroom quote for the same weight, karat and making charge.</p>

<h2>How a Coimbatore jewellery bill is built</h2>
<p>A bill has four parts: net gold weight, the rate for the karat, the making charge and GST. GST on gold jewellery is 3% of the full value, including the making charge. Policybazaar puts making charges in Coimbatore at 5% to 35%, depending on the design. The table uses the CJA 22K rate of 19 December 2026 and an <strong>example</strong> making charge of 10%.</p>
{tbl(["Weight", "22K gold at ₹11,685/g", "Making at 10% (example)", "GST 3%", "Total"], _cb_bill, "Example 22K jewellery bills at the Coimbatore Jewellers Association rate of 19 December 2026")}
<p>Put your own shop's figures into the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and see <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> for the full method.</p>

<h2>Hallmarks and the BIS Coimbatore Branch Office</h2>
<p>Gold jewellery sold in Coimbatore must carry the BIS logo, the purity grade (for example 22K916) and a six character HUID, and the jeweller must be registered with BIS. Enter the HUID in the BIS CARE app to see the jeweller's registration, the purity and the hallmarking centre that tested the piece; our guide to <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> walks through it.</p>
<p>The Bureau of Indian Standards Coimbatore Branch Office (CTBO) covers seven districts of western Tamil Nadu: Coimbatore, Tiruppur, Erode, Namakkal, Salem, Dharmapuri and the Nilgiris. BIS says the office holds more than 5,000 hallmarking licences and more than 1,000 product certification licences. Its branch page, updated 25 August 2026, gives the address as BSNL DTAX Building, 3rd floor, Race Course, Coimbatore 641018 (phone 0422 2240141, email ctbo@bis.gov.in); an older BIS page gives Kovai Towers, Dr Balasundaram Road, so call before you visit. A complaint about a hallmarked piece that fails its purity goes to BIS.</p>

<h2>Paying, tax and gold from abroad</h2>
<ul>
<li><strong>Payment.</strong> Indian tax law bars a jeweller from taking ₹2 lakh or more in cash from one customer for one transaction, so large purchases are paid by card, UPI or bank transfer; see <a href="/guides/how-to-buy-gold-in-india/">how to buy gold in India</a> for the bill checks.</li>
<li><strong>Tax on selling.</strong> Gains on gold held longer than 24 months are taxed at 12.5% as long term capital gains; see <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">how to pay tax on selling gold in India</a>.</li>
<li><strong>Coming from abroad.</strong> Allowances and duty for gold brought home from the Gulf and elsewhere are in <a href="/guides/bringing-gold-to-india-from-abroad/">how much gold you can bring to India</a>.</li>
</ul>
<p>Tax and duty rates change with budgets, so confirm current rates with CBIC and the Income Tax Department. Nearby rate pages: <a href="/guides/gold-rate-in-chennai-today/">Chennai</a>, <a href="/guides/gold-rate-in-kerala-today/">Kerala</a>, which counts in the same 8 gram pavan, and <a href="/guides/gold-rate-in-bangalore-today/">Bangalore</a>.</p>''',
      faqs=[("What is the gold rate per sovereign in Coimbatore?", "The Coimbatore Jewellers Association listed 22K gold at ₹93,480 per sovereign of 8 grams, ₹11,685 per gram, at 3:48 PM on 19 December 2026. Making charges and 3% GST are added on the bill."),
            ("What is the return rate on the Coimbatore gold rate list?", "It is the association's rate for buying 22K gold back from customers. On 19 December 2026 it was ₹10,633 per gram, 91.0% of the ₹11,685 selling rate."),
            ("Is the Coimbatore gold rate the same as Chennai?", "Usually it is very close. Policybazaar's Coimbatore 22K rate for 18 December 2026, ₹11,675 per gram, matched the Chennai association rate for that day."),
            ("Where is the BIS office for hallmark complaints in Coimbatore?", "The BIS Coimbatore Branch Office, which covers Coimbatore, Tiruppur, Erode, Namakkal, Salem, Dharmapuri and the Nilgiris. Its page updated 25 August 2026 gives the BSNL DTAX Building, Race Course, Coimbatore 641018.")],
      tools=[("/gold-price/inr/", "Gold price in India"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("22K, 19 Dec 2026 (CJA)", "₹93,480 per sovereign"), ("22K return rate", "₹10,633 per gram"), ("1 sovereign", "8 grams")],
      date="2026-12-20",
      sources=[("Coimbatore Jewellers Association: rate list and office bearers (update time 19 December 2026, 3:48 PM; read 20 December 2026)", "https://coimbatorejewellery.org/"),
               ("Bureau of Indian Standards: Coimbatore Branch Office (CTBO)", "https://www.bis.gov.in/ctbo/?lang=en"),
               ("Bureau of Indian Standards: Coimbatore Branch Office contact (updated 25 August 2026)", "https://www.bis.gov.in/branches/southern-region-office/coimbatore-branch-office"),
               ("Bureau of Indian Standards: History of CTBO (jurisdiction and licences)", "https://www.bis.gov.in/history-of-ctbo/?lang=en"),
               ("Policybazaar: Gold rate in Coimbatore, 10 to 20 December 2026", "https://www.policybazaar.com/gold-rate/coimbatore/"),
               ("ETV Bharat: Skyrocketing price of gold takes its toll on jewellery manufacturing hub of Coimbatore (2 February 2026)", "https://www.etvbharat.com/en/state/skyrocketing-price-of-gold-takes-its-toll-on-jewellery-manufacturing-hub-of-tamil-nadus-coimbatore-enn26020206423"),
               ("Wikipedia: Townhall, Coimbatore", "https://en.wikipedia.org/wiki/Townhall,_Coimbatore"),
               ("Wikipedia: Oppanakara Street", "https://en.wikipedia.org/wiki/Oppanakara_Street")])
