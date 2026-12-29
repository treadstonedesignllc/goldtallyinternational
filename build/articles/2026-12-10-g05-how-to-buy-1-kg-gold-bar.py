_kg_steps = [
    ("Check the full cost per gram", "Ask for the all in price, including delivery, insurance and any tax, and divide it by the grams of pure gold in the bar: 1,000 g times its fineness."),
    ("Confirm the fineness and refiner", "Retail kilobars from national mints are 999.9 fine. Bars for some trading markets may be 995. Make sure the invoice names the refiner and the fineness you are paying for."),
    ("Ask for the buy back price first", "A kilobar is sold whole, so ask the dealer what it would pay for the same bar today and whether it would test the bar before paying."),
    ("Have identification ready", "Dealers may ask for identification on a purchase of this size under anti money laundering rules. Pay by a traceable method and keep the receipt."),
    ("Plan storage and insurance before delivery", "Decide where the bar will be kept and confirm that your insurance covers its full value from the day it arrives."),
    ("Inspect the bar on delivery", "Match the refiner, weight, fineness and serial number with the invoice, measure and weigh the bar, and keep the invoice and any certificate together."),
]

_kg_oz = 1000 / OZT
_kg_tola = 1000 / TOLA
_cur = ["USD", "EUR", "GBP", "AED", "INR", "SGD"]
_val_rows = [[c, money(g(24, c) * 1000 * 0.9999, c, dp=0), money(g(24, c) * 1000 * 0.995, c, dp=0)] for c in _cur]

_units = [
    ["Grams", "1,000 g"],
    ["Troy ounces", f"{_kg_oz:.4f} oz"],
    ["Tola", f"{_kg_tola:.3f} tola"],
    ["Pure gold in a 999.9 bar", "999.9 g"],
    ["Pure gold in a 995 bar", "995.0 g"],
    ["Same weight in 1 oz bars", f"about {_kg_oz:.1f} bars"],
]

_specs = [
    ["Royal Mint 1 kg cast bar", "999.9", "999.9 g (32.148 oz) pure gold", "53.00 x 118.00 mm, 8 mm thick", "Unique serial number"],
    ["Perth Mint 1 kg cast bar", "99.99%", "32.148 oz gold, minimum gross weight 1,000.010 g", "Maximum 112.00 x 52.00 x 9.00 mm", "Serial numbered"],
    ["Shanghai Gold Exchange 1 kg ingot (SGEB1-2019)", "Au99.99 only", "Treated as 1,000.00 g, no negative tolerance", "115 mm by 52.5 mm, each plus or minus 2 mm", "Weight label and serial number"],
]

def _kg_inr(n):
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


def _kg_ref_line():
    """Dated answer-first value of a 1 kg bar (A41, queue row 75) from the reference spot price; empty without it."""
    from registry import REF, money_ref, OZT_G
    if not REF:
        return ""
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return (f'<p><strong>At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), the gold in a 1 kg bar of 999.9 fine gold '
            f'was worth {money_ref(REF["oz"] / OZT_G * 999.9, "USD", 0)}.</strong> Dealers add a premium when they sell and usually pay a little less when they buy. '
            'Values in other currencies are in the table below.</p>')


def _kg_india():
    """Latest IBJA 24K rate times 1,000 g, from local-rates.json via national_rate("inr"); empty without a dated rate."""
    from content_prices import national_rate
    e, when = national_rate("inr")
    g24 = ((e or {}).get("gold") or {}).get("24")
    if not g24:
        return ""
    return (f'<p><strong>1 kg gold price in India:</strong> at the India Bullion and Jewellers Association (IBJA) 24K (999) rate of ₹{_kg_inr(g24)} per gram on {when}, '
            f'1 kg of 24K gold came to ₹{_kg_inr(g24 * 1000)}, before 3% GST. Indian rates include import duty and local market costs and are set on their own date, so they differ from the spot value in rupees above. '
            'See the <a href="/gold-price/inr/">gold rate in India today</a> for the live figure.</p>')


def _kg_value():
    """Dated value table in six currencies; falls back to the example table when no reference price is held."""
    from registry import REF, REF_FX, ref_has, money_ref, OZT_G
    if not REF:
        return (f'<p>Multiply 1,000 g by the fineness and by the price per gram of pure gold. The table uses our <strong>example</strong> spot price of {money(SPOT)} per troy ounce and example exchange rates. It shows the gold value only, before any premium, tax or dealer margin.</p>'
                + tbl(["Currency", "999.9 bar (example)", "995 bar (example)"], _val_rows, "Example gold value of a 1 kg bar in six currencies")
                + f'<p>The difference between a 999.9 bar and a 995 bar is 4.9 g of pure gold, worth {money(4.9 * g(24))} at the example price.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    pg = REF["oz"] / OZT_G
    curs = [c for c in _cur if ref_has(c)]
    rows = [[c, money_ref(pg * 999.9, c, 0), money_ref(pg * 995.0, c, 0)] for c in curs]
    fx = f" and exchange rates of {REF_FX['updated'].strftime('%d %B %Y').lstrip('0')}" if REF_FX and len(curs) > 1 else ""
    return (f'<p>Multiply 1,000 g by the fineness and by the price per gram of pure gold. The table uses the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}){fx}. '
            'It shows the gold value only, before any premium, tax or dealer margin.</p>'
            + tbl(["Currency", "999.9 bar", "995 bar"], rows, f"Gold value of a 1 kg bar on {when}")
            + f'<p>The difference between a 999.9 bar and a 995 bar is 4.9 g of pure gold, worth {money_ref(pg * 4.9, "USD", 0)} at that price.</p>'
            + _kg_india())


def _kg_faq_value():
    from registry import REF, money_ref, OZT_G
    base = "A 1 kg bar of 999.9 fine gold holds 999.9 g of pure gold, so its gold value is 999.9 times the price of a gram of pure gold, plus the dealer's premium when you buy."
    if not REF:
        return base
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return base + f" At the spot price of {when} that gold was worth about {money_ref(REF['oz'] / OZT_G * 999.9, 'USD', 0)}."


_prem = [("1 troy oz bar", OZT, 0.03), ("100 g bar", 100.0, 0.02), ("1 kg bar", 1000.0, 0.01)]
_prem_rows = [[n, f"{p * 100:.0f}%", money(g(24) * (1 + p)), money(w * g(24) * p, dp=0)] for n, w, p in _prem]

guide("how-to-buy-1-kg-gold-bar", "1 kg Gold Bar: Size in cm, Price Today and How to Buy", "1 kg gold bar",
      "A 1 kg gold bar is about 11 to 12 cm long, 5 to 5.3 cm wide and under 1 cm thick. Sizes by mint, its gold value today in six currencies and how to buy one.",
      "tola", 8, EX + f'''
<p><strong>A 1 kg gold bar is about 11 to 12 cm long, 5 to 5.3 cm wide and under 1 cm thick, roughly the size of a smartphone, and weighs 1,000 grams: {_kg_oz:.4f} troy ounces or {_kg_tola:.3f} tola.</strong> A 999.9 fine kilobar contains 999.9 g of pure gold, and its value is that weight times the price per gram, plus the dealer's premium. A kilobar is sold whole, buyers may test it before paying, and it needs secure, insured storage.</p>
{_kg_ref_line()}
<p>This guide covers the kilobar only. For bar sizes in general, marks and refiners, read <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a>.</p>

<h2>How much does a 1 kg gold bar weigh in other units?</h2>
<p>The kilogram is a metric unit, so a kilobar weighs 1,000 g. Gold prices are quoted per troy ounce of 31.1034768 g, and in South Asia and the Gulf per tola of 11.6638 g.</p>
{tbl(["Measure", "1 kg gold bar"], _units, "A 1 kg gold bar in other units")}
<p>The <a href="/tools/gold-unit-converter/">unit converter</a> turns any weight into grams, ounces, tola and tael, and <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> lists the exact unit definitions.</p>

<h2>How much is a 1 kg gold bar worth?</h2>
{_kg_value()}
<p>For the live figure in your currency, see the <a href="/gold-price/24k/">24K gold price</a> page and multiply the price per gram by 1,000 and by the bar's fineness.</p>

<h2>What size is a 1 kg gold bar in cm?</h2>
<p>Kilobars are flat rectangles about 11.2 to 11.8 cm long, 5.2 to 5.3 cm wide and 0.8 to 0.9 cm thick, roughly the size of a smartphone but far heavier. The exact size depends on the maker. Gold is so dense, 19.3 g per cubic centimetre according to the Royal Society of Chemistry, that 1 kg of it fills only about 52 cm³: melted into a cube, it would measure about 3.7 cm on each side. The figures below are as published by two national mints and by the Shanghai Gold Exchange in its gold ingot standard.</p>
{tbl(["Bar", "Fineness", "Gold content", "Size", "Marking"], _specs, "Published specifications of 1 kg gold bars")}
<p>The Perth Mint describes its kilobar as a cast bar, made by melting metal in bar shaped moulds. The Shanghai Gold Exchange standard sets three ingot weights, 1 kg, 3 kg and 12.5 kg, and allows only the Au99.99 grade for the 1 kg size. Measuring a bar and comparing it with the maker's published size is one of the simplest checks you can make; our guide on <a href="/guides/how-to-spot-fake-gold-bars/">spotting fake gold bars</a> explains why size and weight together matter, and <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> shows the density check.</p>

<h2>999.9 or 995: which fineness are kilobars?</h2>
<p>The kilobars that the Royal Mint, the Perth Mint and the Shanghai Gold Exchange standard describe are all 999.9 fine, often called four nines. In the wholesale and futures markets the minimum is lower. The COMEX gold futures contract, which covers 100 troy ounces, can be settled with one 100 oz bar or three 1 kilo bars, each at least 995 fine and of a brand approved by the exchange. The London Bullion Market Association's Good Delivery bars, the only bars accepted to settle a loco London contract, hold 350 to 430 fine troy ounces at a minimum of 995.0.</p>
<p>Both grades count as 24 karat. What matters is that you pay for the gold the bar contains, so check that the fineness stamped on the bar matches the invoice.</p>

<h2>Is the premium lower on a 1 kg bar?</h2>
<p>Usually the premium is a smaller percentage on a larger bar, because making, testing and shipping one bar costs much the same whatever its weight. The table uses <strong>illustrative premiums</strong> chosen only to show the arithmetic. They are not quotes from any dealer, and real premiums depend on the maker, the market and demand at the time.</p>
{tbl(["Bar", "Illustrative premium", "Cost per gram (example)", "Premium in money (example)"], _prem_rows, "Illustrative premiums on a 1 oz, 100 g and 1 kg bar")}
<p>Even a small percentage is a large sum on a kilobar, so compare dealers on the full price and on the buy back price. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows how to work it out from a real quote.</p>

<h2>How to buy a 1 kg gold bar, step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _kg_steps)}</ol>

<h2>What happens when you sell a kilobar?</h2>
<p>You cannot sell part of a bar. If you may need only some of the money, several 100 g or 1 oz bars give more flexibility, at a higher cost per gram. Buyers may test a bar of this value before they pay, which can take time and may carry a fee. A bar with its serial number on the original invoice, from a known maker, is easier to sell than an unbranded one. Read <a href="/guides/how-to-sell-gold-bars/">how to sell a gold bar</a> for what buyers check and what paperwork to bring.</p>

<h2>Identity checks on large purchases</h2>
<p>A kilobar is a high value purchase. Dealers may ask for identification and proof of address under anti money laundering rules, and may limit cash payments. Paying by bank transfer gives you a record of the purchase. A seller who offers a kilobar for cash, well below the market price and without an invoice, is showing a common warning sign: see <a href="/guides/how-to-avoid-gold-scams/">gold scams and how to avoid them</a>.</p>

<h2>Storing and insuring a kilobar</h2>
<p>A bar of this value needs a plan before it arrives. Owners use professional vaults, bank safe deposit boxes or home safes, and each has different costs and insurance terms. Home contents policies often limit cover for valuables, so check yours. Our guides on <a href="/guides/how-to-store-gold-safely/">storing gold safely</a> and <a href="/guides/how-to-insure-gold/">insuring gold</a> compare the options, and <a href="/my-gold/">My Gold Vault</a> keeps a private record of the bar's serial number and purchase price.</p>

<h2>Tax on buying and selling</h2>
<p>Tax depends on where you live. The Royal Mint states that its kilobar is VAT free for private individuals in the UK who are not VAT registered. Gains on selling a bar may be taxable: see <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">capital gains tax on gold in the UK</a>, <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">tax on selling gold in the US</a> and <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">tax on selling gold in India</a>. Confirm the current rules with your tax authority or a licensed adviser.</p>''',
      faqs=[("How much is a 1 kg gold bar worth today?", _kg_faq_value()),
            ("How many ounces are in a 1 kg gold bar?", f"A 1 kg gold bar weighs {_kg_oz:.4f} troy ounces. Gold is priced in troy ounces of 31.1034768 g, not the 28.35 g ounce used for food."),
            ("How many tola is 1 kg of gold?", f"One kilogram is {_kg_tola:.3f} tola, using the tola of 11.6638 g."),
            ("What is the size of a 1 kg gold bar in cm?", "About 11 to 12 cm long, 5 to 5.3 cm wide and under 1 cm thick. The Royal Mint's cast kilobar is 11.8 by 5.3 cm and 0.8 cm thick, the Perth Mint's is at most 11.2 by 5.2 by 0.9 cm, and the Shanghai Gold Exchange standard ingot is 11.5 by 5.25 cm."),
            ("How big is 1 kg of gold?", "About 52 cubic centimetres. Gold weighs 19.3 g per cubic centimetre (Royal Society of Chemistry), so 1,000 g would make a cube about 3.7 cm on each side. As a flat kilobar it is about the length and width of a smartphone and under 1 cm thick."),
            ("Is a 1 kg gold bar 24 karat?", "Yes. Kilobars are usually 999.9 fine, and bars of 995 used in futures markets also count as 24 karat."),
            ("Can I sell part of a 1 kg gold bar?", "No. A bar is sold whole. If you may want to sell in stages, smaller bars give more flexibility at a higher cost per gram.")],
      tools=[("/tools/gold-unit-converter/", "Unit Converter"), ("/gold-price/24k/", "24K gold price today"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("1 kg in troy ounces", f"{_kg_oz:.4f} oz"), ("1 kg in tola", f"{_kg_tola:.3f}"), ("Retail fineness", "999.9")],
      howto=_kg_steps, date="2026-12-10", updated="2026-12-29", cat="howto",
      corrections=[("2026-12-29", "The specifications table gave the gold content of the Royal Mint 1 kg cast bar as 32.150 oz pure gold. A 1,000 g bar at 999.9 fineness holds 999.9 g of pure gold, which is 32.148 troy ounces of 31.1034768 g (NIST Handbook 44), the same figure the Perth Mint gives for its kilobar; 32.150 oz is the gross weight of 1,000 g. The table now reads 999.9 g (32.148 oz) pure gold.")],
      sources=[("Karnataka Commercial Taxes Department: Updated schedule of CGST rates on goods as on 31 March 2021, under Notification 1/2017-Central Tax (Rate) (Schedule V, 1.5% central GST: headings 7108 and 7113)", "https://gst.kar.nic.in/Documents/General/GSTratescheduleforgoodsason31032021.pdf"),
               ("Royal Mint: 1kg gold bar cast", "https://www.royalmint.com/invest/bullion/bullion-bars/gold-bars/1-kg-gold-bar-cast/"),
               ("The Perth Mint: 1kg gold cast bar", "https://perthmint.com/shop/bullion/cast-bars/1-kilo-gold-cast-bar"),
               ("Royal Society of Chemistry: Periodic table, gold (density 19.3 g/cm³)", "https://periodic-table.rsc.org/element/79/gold"),
               ("Shanghai Gold Exchange: Gold ingot standard SGEB1-2019", "https://en.sge.com.cn/upload/file/202001/17/SzezpDJeHMoSlnON.pdf"),
               ("CME Group: COMEX Rulebook chapter 113, Gold Futures", "https://www.cmegroup.com/content/dam/cmegroup/rulebook/COMEX/1a/113.pdf"),
               ("LBMA: About Good Delivery", "https://www.lbma.org.uk/good-delivery/about-good-delivery"),
               ("LBMA: Good Delivery technical specifications", "https://www.lbma.org.uk/publications/good-delivery-rules/technical-specifications"),
               ("India Bullion and Jewellers Association: daily rates", "https://www.ibjarates.com/")])
