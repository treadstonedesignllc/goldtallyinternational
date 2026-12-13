"""Revenue and partnerships: the free embeddable gold price widget (lead magnet and referral visits; its credit link is nofollow, see widget/gold-price.js)
and the Partner with us page (sponsorship packages with an enquiry form)."""
from registry import page, DOMAIN, BRAND, COMPANY
import ui

UNIT_OPTS = [("g", "Per gram"), ("10g", "Per 10 grams"), ("tola", "Per tola"), ("vori", "Per vori (bhori)"), ("oz", "Per troy ounce"), ("kg", "Per kilogram")]
KS = [24, 22, 21, 18, 14]

widget_body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Free gold price widget for your website: live gold rate by karat</h1>
<p class="lede">Copy one line of code below and paste it into your page: it shows the live gold price for 24K, 22K, 21K and 18K (or 14K) in your currency, per gram, 10 grams, tola, vori, troy ounce or kilogram. It is free, needs no account or API key, and works in plain HTML, WordPress, Shopify, Wix and Webflow.</p></div></div></section>
<section class="band"><div class="wrap wb-grid">
<form id="wb" class="wb-form">
<div class="field"><label for="wb-cur">Currency</label>{ui.cur_select("wb-cur", "cur")}</div>
<div class="field"><label for="wb-unit">Unit</label><select id="wb-unit" name="unit">{"".join(f'<option value="{v}">{t}</option>' for v, t in UNIT_OPTS)}</select></div>
<fieldset class="field"><legend>Karats</legend><div class="wb-ks">{"".join(f'<label><input type="checkbox" name="k" value="{k}"{" checked" if k in (24, 22, 21, 18) else ""}> {k}K</label>' for k in KS)}</div></fieldset>
<div class="field"><label for="wb-theme">Style</label><select id="wb-theme" name="theme"><option value="dark">Dark</option><option value="light">Light</option></select></div>
<div class="field"><label for="wb-code">Your code</label><textarea id="wb-code" rows="4" readonly>&lt;script src="https://www.goldtallyinternational.com/widget/gold-price.js" data-currency="USD" data-unit="g" data-karats="24,22,21,18" data-theme="dark" async&gt;&lt;/script&gt;</textarea><button type="button" class="btn" id="wb-copy">Copy code</button></div>
<p class="sm">Paste the code where you want the prices to appear, in any HTML page, WordPress (Custom HTML block), Shopify, Wix or Webflow. Prices update automatically.</p>
</form>
<div><p class="wb-label">Live preview</p><div id="wb-preview" class="wb-preview"></div>
<div class="callout mt2"><b>Want it in your brand colours, without our link, or with your own shop rates?</b> The white-label widget is part of our <a href="/partners/">partner packages</a>.</div></div>
</div></section>
<section class="band"><div class="wrap narrow prose"><h2>Settings you can change in the code</h2>
<p>Every setting is an attribute on the one script tag. Change the value and the widget follows it; leave one out and the default applies.</p>
<div class="tbl-wrap"><table><thead><tr><th>Attribute</th><th>What it sets</th><th>Values</th><th>Default</th></tr></thead><tbody>
<tr><td>data-currency</td><td>Currency of the prices</td><td>A three-letter code, for example USD, INR, AED, BDT, PKR, GBP</td><td>USD</td></tr>
<tr><td>data-unit</td><td>Weight the price is for</td><td>g, 10g, tola (11.6638 g), vori (11.664 g), oz (troy ounce, 31.1035 g), kg</td><td>g</td></tr>
<tr><td>data-karats</td><td>Which karat rows to show</td><td>Any of 24, 23, 22, 21, 20, 18, 14, 10, 9, separated by commas</td><td>24,22,21,18</td></tr>
<tr><td>data-theme</td><td>Colours</td><td>dark or light</td><td>dark</td></tr>
<tr><td>data-width</td><td>Maximum width in pixels</td><td>Any number, for example 300</td><td>360</td></tr>
</tbody></table></div>
<p>Each karat price is the spot price of pure gold multiplied by its purity, for example 22K at 91.67% and 18K at 75%. See the <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> for every purity and unit, and our <a href="/methodology/">methodology</a> for how the prices are worked out.</p>
</div></section>
<section class="band band-cream2"><div class="wrap narrow prose"><h2>Questions</h2>
<details class="faq"><summary>Is the gold price widget really free?</summary><p>Yes. The standard widget is free for any website, with a small link to {BRAND} under the prices.</p></details>
<details class="faq"><summary>Where do the prices come from?</summary><p>The live spot gold price from xaus.com, converted with daily exchange rates and multiplied by the purity of each karat. They are spot-based and do not include making charges or tax, and the widget says so.</p></details>
<details class="faq"><summary>How often does the widget update the gold price?</summary><p>Each time a visitor opens your page, the widget fetches the spot price, which it reuses for up to 5 minutes in that visitor's browser. Exchange rates are reused for up to 6 hours, then fetched again. The time of the price is shown in the widget. For the full price tables, see <a href="/gold-price/">live gold prices in 36 currencies</a>.</p></details>
<details class="faq"><summary>Does the widget price include making charges?</summary><p>No. It shows the value of the gold only. A shop adds making charges and tax on top; our <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> shows how a full price is built.</p></details>
<details class="faq"><summary>Will it slow my site down?</summary><p>No. The script is small, loads asynchronously and keeps its styles inside its own box so it cannot affect your design.</p></details>
</div></section>
<script src="/widget/builder.js" defer></script>'''

page("/tools/gold-price-widget/", "Free Gold Price Widget for Websites: Live Rate by Karat",
     "Copy one line of code to show the live gold rate for 24K, 22K, 21K and 18K on your website, in 36 currencies, per gram, tola or ounce. Free, no sign-up.",
     widget_body, crumbs=[("/tools/", "Tools"), (None, "Gold price widget")], nav="tools", priority="0.7")

PACKS = [
    ("Featured jeweller", "USD 49", "per city, per month",
     ["A labelled sponsored listing on our gold rate page for your city", "Your shop name, area, phone and website link", "Shown to people checking today's rate before they buy", "Cancel any month"]),
    ("Market Signal sponsor", "USD 299", "per month, one sponsor at a time",
     ["Your brand on the Gold Market Signal and the daily market reports", "Labelled sponsorship line with your link", "Mentioned in the weekly email summary", "Never inside the analysis itself"]),
    ("White-label widget", "USD 19", "per month",
     ["The live gold price widget in your colours and fonts", "No Gold Tally International link", "Your own shop rates and making charges shown beside spot", "Any currency and unit, including tola and vori"]),
    ("Gold data API", "From USD 99", "per month",
     ["Spot price by karat in 36 currencies as JSON", "Local units: gram, tola, vori, ounce", "For apps, jewellery POS systems and finance sites", "Fair-use limits agreed per plan"]),
]
packs = "".join(f'''<div class="pk"><h3>{n}</h3><p class="pk-p"><b>{p}</b><span>{u}</span></p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul>
<a class="btn btn-line" href="#enquire" data-pack="{n}">Enquire</a></div>''' for n, p, u, items in PACKS)

partners_body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Partner with {BRAND}</h1>
<p class="lede">Reach people at the moment they check the gold price, value their jewellery or follow the market. For jewellers, bullion dealers, finance apps and brands in every country we cover.</p></div></div></section>
<section class="band"><div class="wrap">
<div class="sec-head"><div><h2>Who you reach</h2><p>Our readers are gold owners and buyers: families valuing their jewellery in My Gold Vault, shoppers checking the rate before they buy, and people following the market on the Gold Market Signal. The site works in 15 languages and 36 currencies, with new guides every day.</p></div></div>
<div class="pk-grid">{packs}</div>
<p class="sm mt2">Prices exclude any applicable VAT. Invoiced by {COMPANY}, Dubai. Launch pricing for the first partners in each city.</p>
</div></section>
<section class="band band-cream2"><div class="wrap two">
<div class="prose"><h2>Our rules, so readers keep trusting us, and you</h2>
<ul><li>Every sponsored placement is clearly labelled.</li><li>Sponsors never appear inside calculators, prices or the market analysis.</li><li>We never predict prices or tell readers to buy or sell, for anyone.</li><li>We accept partners whose products are lawful where they are shown and who treat customers fairly. We can decline any placement.</li></ul>
<p>See our <a href="/disclosures/">disclosures</a> and <a href="/editorial-policy/">editorial policy</a>. Want something free first? Add the <a href="/tools/gold-price-widget/">free gold price widget</a> to your site.</p></div>
<div id="enquire"><h2>Enquire</h2>
<form class="alert-form" name="partners" method="POST" data-netlify="true" netlify-honeypot="company_url" action="{{THANKS}}" data-success="Thank you. We will reply within two working days.">
<input type="hidden" name="form-name" value="partners"><p class="hp" aria-hidden="true"><label>Website <input name="company_url" tabindex="-1" autocomplete="off"></label></p>
<div class="fgrid">
<div class="field"><label for="pt-n">Your name</label><input id="pt-n" name="name" required autocomplete="name"></div>
<div class="field"><label for="pt-b">Business name</label><input id="pt-b" name="business" required autocomplete="organization"></div>
<div class="field"><label for="pt-e">Email</label><input id="pt-e" name="email" type="email" required autocomplete="email"></div>
<div class="field"><label for="pt-c">City and country</label><input id="pt-c" name="location" required></div>
<div class="field full"><label for="pt-i">Interested in</label><select id="pt-i" name="interest">{"".join(f"<option>{n}</option>" for n, *_ in PACKS)}<option>Something else</option></select></div>
<div class="field full"><label for="pt-m">Message</label><textarea id="pt-m" name="message" rows="4"></textarea></div>
<div class="field full"><button class="btn" type="submit">Send enquiry</button><small>We reply within two working days. We never share your details.</small><p class="form-msg" role="status" hidden></p></div>
</div></form></div>
</div></section>'''

page("/partners/", "Partner with Gold Tally International: advertise to gold buyers",
     "Sponsored listings for jewellers, Market Signal sponsorship, a white-label gold price widget and a gold data API. Reach gold buyers in 36 currencies.",
     partners_body, crumbs=[(None, "Partner with us")], nav=None, priority="0.6")
