_in_steps = [
    ("List every piece", "Write down each item of jewellery, each coin and each bar, with weight, karat or fineness, marks, serial numbers and photographs."),
    ("Put a value on each piece", "Work out the gold value from weight and purity, then get a written valuation or appraisal for valuable or older pieces. Insurers usually want replacement value."),
    ("Read your current policy limits", "Find the single item limit, the total limit for valuables and any theft limit for jewellery in your home or contents policy."),
    ("Name items above the limit", "Ask your insurer to list (specify or schedule) any piece worth more than the single item limit, or arrange a separate jewellery policy."),
    ("Check cover away from home and in storage", "See whether jewellery is covered when you wear it outside, when you travel, and when gold is kept in a bank locker or vault."),
    ("Review the values regularly", "The gold price changes, so update your list and valuations, and tell your insurer if the total value rises."),
]

_pieces = [("22K necklace", 40, 22), ("22K bangles, pair", 30, 22), ("18K ring", 6, 18), ("1 oz gold coin", OZT, 24), ("100 g bar", 100, 24)]


def _in_when():
    from registry import REF
    return REF["updated"].strftime("%d %B %Y").lstrip("0") if REF else ""


def _in_ref_table():
    """Dated gold value of the example collection in USD, GBP and INR (A41, queue row 79); example table without a reference price."""
    from registry import REF, ref_has, money_ref, OZT_G, PURITY
    if not REF or not all(ref_has(c) for c in ("GBP", "INR")):
        return ""
    pg = REF["oz"] / OZT_G
    vals = [(_n, _w, _k, _w * PURITY[_k] * pg) for _n, _w, _k in _pieces]
    tot = sum(v[3] for v in vals)
    rows = [[_n, f"{_w:.2f} g" if _w == OZT else f"{_w:g} g", f"{_k}K", money_ref(_v, "USD", 0), money_ref(_v, "GBP", 0), money_ref(_v, "INR", 0)] for _n, _w, _k, _v in vals]
    rows.append(["Total", f"{sum(x[1] for x in _pieces):.1f} g", "", money_ref(tot, "USD", 0), money_ref(tot, "GBP", 0), money_ref(tot, "INR", 0)])
    return (f'<p><strong>At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({_in_when()}), the gold alone in this small collection is worth about '
            f'{money_ref(tot, "USD", 0)}, {money_ref(tot, "GBP", 0)} or {money_ref(tot, "INR", 0)}</strong>, many times a typical $1,500 or £1,500 jewellery limit. The <a href="/gold-price/">gold price today</a> page shows the live rate.</p>'
            + tbl(["Piece", "Weight", "Karat", "USD", "GBP", "INR"], rows, f"Gold value of a small collection on {_in_when()}"))


guide("how-to-insure-gold", "Gold Insurance: How to Insure Gold Jewellery and Bullion", "Insuring gold",
      "Insuring gold: typical $1,500 and £1,500 jewellery limits, how to schedule pieces, what your gold is worth today, bank locker liability and vault cover.",
      "bill", 8, f'''
<p><strong>To insure gold, list and value each piece, check the single item and jewellery limits in your home or contents policy, and name any item worth more than those limits on the policy or on a separate jewellery policy.</strong> Standard home policies usually cap jewellery cover at a low amount: the Insurance Information Institute puts the typical US theft limit at about $1,500, and Which? says UK single item limits are often around £1,500. Gold in a bank locker or vault needs separate checks, because the bank or vault may not insure it for you.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _in_steps)}</ol>

<h2>How much does a standard home policy cover?</h2>
<p>A home or contents policy covers jewellery, but with limits that a few gold pieces can pass quickly.</p>
{tbl(["Country", "What the source says", "Source"], [
    ["United States", "Standard homeowners policies have a theft limit for jewellery of generally about $1,500", "Insurance Information Institute"],
    ["United States", "Raising the limit still leaves caps, for example $2,000 per piece and $5,000 in total", "Insurance Information Institute"],
    ["United Kingdom", "Single item limits are often around £1,500, but can be higher or lower depending on the insurer", "Which?, January 2024"],
    ["United Kingdom", "Which? Best Buy home policies must offer an unspecified single item limit of at least £2,000", "Which?"],
    ["India", "Banks must not offer insurance on locker contents; bank liability for theft or fire is 100 times the annual locker rent", "Reserve Bank of India, 2021"],
], "Home and locker insurance limits for jewellery, by country")}
<p>Sources: Insurance Information Institute pages on <a href="https://www.iii.org/article/special-coverage-for-jewelry-and-other-valuables" rel="noopener" target="_blank">coverage for jewellery and valuables</a>, <a href="https://www.which.co.uk/news/article/adding-high-value-items-to-home-insurance-costs-25-more-this-year-aidCV3m5qVAP" rel="noopener" target="_blank">Which? on high value items (January 2024)</a>, <a href="https://www.which.co.uk/money/insurance/home-and-mobile-insurance/home-insurance-reviews/best-and-worst-home-insurance-abtdC2Z1qveJ" rel="noopener" target="_blank">Which? best home insurance companies 2026</a> and the <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12146&amp;Mode=0" rel="noopener" target="_blank">RBI circular of 18 August 2021</a>. Limits differ by insurer and policy, so read your own schedule.</p>

<h2>What is your gold worth for insurance?</h2>
<p>Start with the gold value: weight times purity times the price per gram.</p>
{_in_ref_table() or ('<p>The table shows the method at our <strong>example</strong> price.</p>' + tbl(["Piece", "Weight", "Karat", "Example gold value"], [
    [_n, f"{_w:.2f} g" if _w == OZT else f"{_w:g} g", f"{_k}K", money(melt(_w, _k))] for _n, _w, _k in _pieces
] + [["Total", f"{sum(x[1] for x in _pieces):.1f} g", "", money(sum(melt(x[1], x[2]) for x in _pieces))]], "Example gold value of a small collection"))}
<p>Gold value is a floor, not the insured value. Replacing a necklace means paying making charges and tax again, and a coin or bar costs a premium over spot. Insurers generally ask for replacement value, so a valuer's figure for jewellery is usually well above melt value. Use the <a href="/tools/gold-value-calculator/">gold value calculator</a> for your own pieces, and <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> for what replacement would cost.</p>

<h2>Specifying, scheduling and floaters</h2>
<p>The Insurance Information Institute describes two ways to cover more in the US. You can raise the jewellery limit on the policy, which costs less but keeps per item and total caps. Or you can buy a floater, also called scheduling, which lists each item with its value and covers more kinds of loss, including accidental loss such as a ring lost down a drain. It says items must be professionally appraised before a floater is issued.</p>
<p>In the UK the usual term is specifying: you name each item above the single item limit and its value. Which? notes that an item worth more than the single item limit is only partly paid for in a claim unless it has been declared to the insurer for its own cover. Personal possessions cover is what protects jewellery you wear outside the home.</p>

<h2>Gold in a bank locker</h2>
<p>A locker protects gold from home theft but is not insurance. Under the Reserve Bank of India's revised locker rules, in force since 1 January 2022, a bank's liability for loss from fire, theft, burglary, dacoity, robbery, building collapse or fraud by its staff is limited to 100 times the current annual locker rent. The bank is not liable for loss from natural disasters or acts of God, and banks must not sell insurance for locker contents. If gold in a locker is worth more than that liability, check whether your own home or jewellery policy covers items kept in a bank, and on what terms. Other countries have their own rules, so ask your bank in writing what it will pay. Our guide to <a href="/guides/how-to-store-gold-in-a-bank-locker/">keeping gold in a bank locker</a> covers the deposit, nominee, alerts and records under the Indian rules.</p>

<h2>Gold in a professional vault</h2>
<p>Bullion dealers and vault companies often include insurance in their storage fee. Before you rely on it, ask who the insurer is, whether your metal is allocated to you by serial number, what the cover limit is per customer, and what happens if the vault company fails. Our guide on <a href="/guides/how-to-store-gold-safely/">how to store gold safely</a> compares home safes, lockers and vaults.</p>

<h2>Keep records that support a claim</h2>
<p>A claim is easier to prove with original invoices, valuation certificates, assay cards, clear photographs on a plain background, and close ups of hallmarks and serial numbers. Keep copies away from the gold itself, such as in cloud storage. <a href="/my-gold/">My Gold Vault</a> lets you record each piece with its weight and karat and see its gold value today, and our guides on <a href="/guides/gold-hallmarks-explained/">gold hallmarks</a> and <a href="/guides/how-to-read-a-gold-assay-card/">assay cards</a> explain which marks to photograph. If you inherited the gold, <a href="/guides/how-to-value-inherited-gold/">how to value inherited gold</a> covers getting a valuation.</p>
<p>This guide is general information, not insurance advice. Policy terms vary widely, so read your own policy wording and ask your insurer or a licensed broker.</p>''',
      faqs=[("Does home insurance cover gold jewellery?", "Usually, but with low limits. The Insurance Information Institute says standard US policies typically limit jewellery theft to about $1,500, and Which? says UK single item limits are often around £1,500."),
            ("How do I insure gold worth more than my policy limit?", "Ask your insurer to specify or schedule each item above the limit with its valued amount, or take out a separate jewellery policy. A professional appraisal is usually required."),
            ("Is gold in a bank locker insured?", "Not by the bank in India. RBI rules cap bank liability at 100 times the annual locker rent for theft, fire and similar events, and banks may not sell insurance for locker contents."),
            ("Should gold be insured at melt value or replacement value?", "Insurers usually work on replacement value, which for jewellery includes making charges and tax and is higher than melt value. Ask your insurer which basis your policy uses."),
            ("How often should I revalue my gold for insurance?", "Whenever the gold price or your collection changes significantly. Reviewing the list at each renewal is a simple routine.")],
      tools=[("/my-gold/", "My Gold Vault"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator")],
      keyfigs=[("US jewellery theft limit", "About $1,500"), ("UK single item limit", "Often about £1,500"), ("RBI locker liability", "100 × annual rent")],
      howto=_in_steps, date="2026-12-09", updated="2026-12-17", cat="howto",
      sources=[("Insurance Information Institute: Special coverage for jewelry and other valuables", "https://www.iii.org/article/special-coverage-for-jewelry-and-other-valuables"),
               ("Reserve Bank of India: Safe Deposit Locker/Safe Custody Article Facility provided by the banks, Revised Instructions (18 August 2021)", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12146&Mode=0"),
               ("Which?: Adding high-value items to your home insurance will cost 25% more this year (26 January 2024)", "https://www.which.co.uk/news/article/adding-high-value-items-to-home-insurance-costs-25-more-this-year-aidCV3m5qVAP"),
               ("Which?: Best home insurance companies 2026", "https://www.which.co.uk/money/insurance/home-and-mobile-insurance/home-insurance-reviews/best-and-worst-home-insurance-abtdC2Z1qveJ"),
               ("Which?: Widespread misconceptions could mean your home insurance policy isn't up to scratch (25 September 2026)", "https://www.which.co.uk/news/article/widespread-misconceptions-could-mean-your-home-insurance-policy-isnt-up-to-scratch-aTGJ27b1K2ow")])
