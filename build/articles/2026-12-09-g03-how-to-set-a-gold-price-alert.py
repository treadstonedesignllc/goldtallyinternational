_al_steps = [
    ("Check today's price", "Open the live price page in your currency and note the 24K price per gram, so your target starts from a real figure."),
    ("Convert your target to 24K per gram", "If you think in tola, bhori, 10 g, ounces or 22K, convert the figure first. Our alerts use the 24K price per gram."),
    ("Open the alerts page", "Go to the gold price alerts page, enter your email, choose your currency and type the target price per gram."),
    ("Confirm your email", "Click the link in the confirmation email. The alert does not start until you confirm."),
    ("Wait for the email", "When 24K gold crosses your target, in either direction, you receive one email with the price, its source and the time."),
    ("Set a new alert if you need one", "Each alert is sent once and then ends. Set a fresh target if you want to keep watching."),
]

_k22 = 0.9167
_ex = [("10 grams of 24K", 10, 1.0), ("1 tola of 24K", TOLA, 1.0), ("1 tola of 22K", TOLA, _k22), ("1 troy ounce of 24K", OZT, 1.0), ("1 gram of 22K", 1, _k22)]
_rows = []
for _n, _w, _p in _ex:
    _t = g() * _w * _p * 0.97
    _rows.append([_n, money(_t), f"{_w:g} g × {_p * 100:.2f}%".replace("100.00%", "100%"), money(_t / _w / _p)])

guide("how-to-set-a-gold-price-alert", "How to set a gold price alert, step by step", "Gold price alerts",
      "How to set a gold price alert: pick a target, convert it to 24K per gram, confirm your email and get one message when gold reaches it. Free, with examples.",
      "tola", 6, f'''
<p><strong>To set a gold price alert, choose a target price, convert it to the unit the alert uses, enter it with your email on an alerts page and confirm the email.</strong> On Gold Tally International, <a href="/alerts/">gold price alerts</a> use the 24K price per gram in your currency, and you get one email when the price crosses your target, showing the price, its source and the time. Alerts are free and end after they fire, so you are never sent a stream of messages.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _al_steps)}</ol>

<h2>How a gold price alert works</h2>
<p>A price alert compares the latest price with a number you choose and tells you when the price passes it. Our system checks the price about every 30 minutes and records whether 24K gold is above or below your target. When it moves from one side to the other, it sends the email and closes the alert. This means it works for a target above today's price as well as one below it.</p>
<p>The price in the alert is spot based: the wholesale price of pure gold converted to your currency, before tax, dealer premium and making charges. A shop or dealer will quote more than this. If you watch a local shop rate, compare the gap between that rate and spot first, and set your target with the gap in mind. Our guide to the <a href="/guides/gold-spot-price-explained/">spot price</a> explains why the two differ.</p>
{tbl(["Feature", "Gold Tally International alerts"], [
    ["Price watched", "24K gold, per gram, in the currency you choose"],
    ["Price basis", "Spot, before tax, premiums and making charges"],
    ["How often checked", "About every 30 minutes"],
    ["Direction", "Fires when the price crosses your target, upwards or downwards"],
    ["Messages per alert", "One. The alert then ends"],
    ["Cost", "Free"],
    ["What we keep", "Your email, currency, target and preferences, only for these emails"],
], "How our gold price alerts work")}
<p>You can also tick a box to receive a short weekly summary of prices, a chart and new guides. We never send predictions, tips or messages telling you to buy or sell, and every email has a one click unsubscribe link.</p>

<h2>Can I get a gold price alert on my phone?</h2>
<p>Yes. Our alerts arrive by email, so with email notifications turned on, the alert appears on your phone like any other message. There is no app to install and nothing to keep open. Brokers and trading apps also send push notifications, but those watch the instrument they trade, such as gold futures or an ETF, not the price of physical gold per gram in your currency. Our alerts are sent by email only, not by text message or chat apps.</p>

<h2>Converting your target to 24K per gram</h2>
<p>Many buyers think in tola, bhori, 10 grams, ounces or 22K. Convert the figure before you type it in: divide by the number of grams, then divide by the purity. For 22K, the purity is 91.67%. The table uses our <strong>example</strong> price of {money(g())} per gram of 24K and a target 3% below it, to show the method.</p>
{tbl(["Your target is for", "Example target", "Divide by", "Target to enter, 24K per gram"], _rows, "Example: converting a gold price target to 24K per gram")}
<p>Each row returns the same per gram figure because each target is 3% below the same example price. Use the <a href="/tools/gold-unit-converter/">unit converter</a> for tola, bhori, tael and ounces, and the <a href="/tools/karat-purity-converter/">karat and purity converter</a> for other karats. The exact unit sizes are on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>

<h2>Choosing a sensible target</h2>
<p>A target is your own figure, not a forecast. People usually set one for a practical reason:</p>
<ul>
<li><strong>A budget.</strong> You have saved a sum for a set weight of gold, such as wedding jewellery, and want to know when it covers that weight.</li>
<li><strong>A record of value.</strong> You want to know when the gold you hold passes a value that matters for insurance, zakat or an estate.</li>
<li><strong>A selling decision you have already made.</strong> You want to be told when the price reaches a level you chose in advance.</li>
</ul>
<p>Check the target against your costs. A buyer pays a premium over spot and a seller usually receives less than spot, so the price in the alert is not what you will pay or receive. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows how to work out the full cost, and <a href="/guides/how-to-calculate-gold-value-at-home/">how to calculate gold value</a> shows how to value pieces you already own.</p>

<h2>Other kinds of gold alert</h2>
<p>Brokers and trading apps offer alerts on gold futures, gold ETFs and percentage moves, often by push notification. They follow the instrument you hold, which may not match the price of physical gold in your currency. Local apps in some countries send the daily rate set by a trade body. Whatever you use, check which price it watches, in which unit and currency, and how often it checks. For a wider view of the sources behind these prices, read <a href="/guides/how-to-track-the-gold-price/">how to track the gold price</a>. To follow the value of pieces you own, add them to <a href="/my-gold/">My Gold Vault</a>.</p>''',
      faqs=[("Are gold price alerts free?", "Yes. Gold Tally International alerts are free. You need only an email address, a currency and a target price per gram of 24K gold."),
            ("How often will I get an alert email?", "Once. When 24K gold crosses your target, we send one email and the alert ends. You can set a new one at any time."),
            ("Can I set an alert for 22K gold or a tola?", "Our alerts watch the 24K price per gram. Convert your target first: divide a tola price by 11.6638, then divide a 22K figure by 0.9167."),
            ("Why is the alert price lower than my jeweller's price?", "The alert uses the spot price before tax, premium and making charges. Shop prices add these costs, so they are higher."),
            ("Can I get a gold price alert on my phone?", "Yes. The alert is an email, so it shows on your phone when email notifications are on. No app is needed. Alerts are sent by email only, not by text message or chat apps."),
            ("How do I stop gold price emails?", "Every email has a one click unsubscribe link. The price alert also ends on its own once it has been sent.")],
      tools=[("/alerts/", "Gold price alerts"), ("/gold-price/", "Live gold price"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("Price watched", "24K per gram"), ("Checked", "About every 30 min"), ("Emails per alert", "One")],
      howto=_al_steps, date="2026-12-09", updated="2026-12-15", cat="howto")
