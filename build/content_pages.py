"""Company, policy and utility pages."""
from registry import page, DOMAIN, BRAND, COMPANY, COMPANY_URL, EMAIL, AUTHOR, TODAY, tool_grid, ORG_ID, org_node, TOOLS
import art, ui
from datetime import date

# Real review dates, changed by hand only when the page's content changes. A date that moves on every build would misstate freshness.
UPDATED = "6 December 2026"
EDITORIAL_UPDATED = "25 December 2026"  # A33: corrections log page linked
TERMS_UPDATED = "12 December 2026"  # A35: open data licence exception
PRIVACY_UPDATED = "31 December 2026"  # A33: Cloudflare Web Analytics paragraph (D118)
# The tool count follows the TOOLS list (A41, 16 Dec: the page said eight while the grid shows more).
_N_TOOLS = {8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen"}.get(len(TOOLS), str(len(TOOLS)))


def simple(path, title, desc, h1, lede, prose, artsvg=None, nav=None, crumbs=None, noindex=False, aside="", priority="0.5", schema=None):
    a = f'<div class="art">{artsvg}</div>' if artsvg else ""
    side = f'<aside class="aside">{aside}</aside>' if aside else ""
    lay = "layout" if aside else ""
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>{h1}</h1><p class="lede">{lede}</p></div>{a}</div></section>
<section class="band"><div class="wrap {lay}"><div class="prose">{prose}</div>{side}</div></section>'''
    page(path, title, desc, body, crumbs=crumbs or [(None, h1)], nav=nav, noindex=noindex, priority=priority, schema=schema)


POLICY_ASIDE = f'''<div class="card"><h2>Policies</h2><ul><li><a href="/methodology/">Methodology and sources</a></li><li><a href="/editorial-policy/">Editorial policy</a></li><li><a href="/corrections/">Corrections log</a></li>
<li><a href="/disclosures/">Disclosures</a></li><li><a href="/privacy/">Privacy</a></li><li><a href="/terms/">Terms of use</a></li><li><a href="/contact/">Contact</a></li></ul></div>'''

simple("/about/", "About Gold Tally International", "Gold Tally International is a free gold price and calculator site owned by Treadstone Design LLC, a Dubai-based digital asset holding company.",
       "About Gold Tally International", "Every gold calculation, in one place, made for people who want the number and the working behind it.",
       f'''<h2>What Gold Tally International is for</h2>
<p>People ask the same gold questions all over the world. What is my chain worth? What is the 22K rate today? Why is the bill so much higher than the gold? How much zakat do I owe? Is it cheaper to buy in Dubai? The answers involve a handful of formulas and a reliable price, but they are often buried under advertising, guesswork and predictions.</p>
<p>Gold Tally International puts those answers in one place. {_N_TOOLS.capitalize()} free tools cover the calculations people make most, from the price of a gram in 36 currencies to the zakat due on a mix of 22K and 18K jewellery. Our guides explain the reasoning in plain language, with worked examples you can check by hand.</p>
<h2>How we work</h2>
<ul><li><strong>Numbers first, sources always.</strong> Every price shows where it came from and when it was updated.</li>
<li><strong>Formulas on every tool.</strong> Each result shows the calculation filled in with your numbers.</li>
<li><strong>No predictions.</strong> We never forecast prices, and we never tell anyone to buy or sell.</li>
<li><strong>Clear separation.</strong> Any affiliate link or sponsorship is labelled and is never placed inside a calculator or the price board.</li></ul>
<h2>How our guides are written and checked</h2>
<p>Guides are written and maintained by the {AUTHOR}. Each guide follows the same process, so you can check our work for yourself:</p>
<ul><li><strong>Primary sources, linked.</strong> Facts about weights, purity, hallmarks, tax and customs come from laws, government agencies, central banks, standards bodies, assay offices, mints and exchanges. Guides list them under "Sources" at the end, with links; we are adding these lists to our older guides one by one. If we cannot source a fact, we leave it out.</li>
<li><strong>Dates you can see.</strong> Every guide shows the date it was published and, when its substance changes, the date it was updated. Rules that change, such as tax rates and customs allowances, are given with their date and source.</li>
<li><strong>Corrections in the open.</strong> When we correct a fact, figure or calculation, the guide carries a dated note saying what changed, and every such note is collected in our <a href="/corrections/">corrections log</a>.</li>
<li><strong>Example prices labelled.</strong> Worked examples use a fixed example price, marked as an example, so the method can be checked by hand; live prices are on the price pages.</li></ul>
<p>The full rules are in our <a href="/editorial-policy/">editorial policy</a>, including <a href="/editorial-policy/#sources">how we choose sources</a> and <a href="/editorial-policy/#corrections">how to report an error</a>. Where every price and constant comes from is set out in <a href="/methodology/">methodology and sources</a>, and the standard units and purities we use are collected, with their sources, in <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>.</p>
<h2>Who runs Gold Tally International</h2>
<p>Gold Tally International was founded by <strong>Martin</strong>, who runs it as founder and publisher. Martin sets what the site covers and the standards in our editorial policy, and is responsible for the site as a whole. Questions for him can be sent through the <a href="/contact/">contact page</a>.</p>
<h2>Who owns Gold Tally International</h2>
<p>Gold Tally International is owned and operated by <a href="{COMPANY_URL}" rel="noopener">{COMPANY}</a>, a digital asset holding company based in Dubai, United Arab Emirates. For more than five years the company has built, operated and held online assets: free tools, trusted guides and the audiences around them. Gold Tally International is its first complete digital ecosystem, and all its domains and accounts are owned by the company.</p>
<h2>Get in touch</h2>
<p>Questions, corrections and partnership enquiries are welcome through our <a href="/contact/">contact page</a> or by email at {EMAIL}.</p>''',
       art.hero_bars(), nav="about", aside=POLICY_ASIDE, priority="0.6",
       schema=[{"@context": "https://schema.org", "@type": "AboutPage", "name": "About Gold Tally International", "url": DOMAIN + "/about/",
                "mainEntity": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}},
               {"@context": "https://schema.org", "@type": "Person", "@id": DOMAIN + "/about/#martin", "name": "Martin",
                "jobTitle": "Founder and publisher", "worksFor": {"@id": ORG_ID}, "url": DOMAIN + "/about/"}, org_node()])

simple("/editorial-policy/", "Editorial policy", "How Gold Tally International researches, writes, checks and corrects its gold guides and tools, and how we stay independent of advertisers.",
       "Editorial policy", "How we research, write, check and correct everything on Gold Tally International.",
       f'''<p class="muted small">Last updated {EDITORIAL_UPDATED}</p>
<h2>Who writes our content</h2>
<p>Guides and tool explanations are written and maintained by the {AUTHOR}. Every guide carries a byline, the date it was first published and, when it has changed since, the date it was last updated.</p>
<h2>Our standards</h2>
<ul><li><strong>Accuracy.</strong> Facts about purity, weights, tax rules and hallmarking are checked against primary sources such as government agencies, assay offices, standards bodies, central banks, mints and exchanges.</li>
<li><strong>Working shown.</strong> Every worked example can be repeated by hand from the figures on the page.</li>
<li><strong>Example figures are labelled.</strong> Where a guide uses an example price to illustrate a method, we say so next to it.</li>
<li><strong>No predictions or promotion.</strong> We do not forecast gold prices, rate gold as a good or bad investment, or urge anyone to buy or sell.</li>
<li><strong>Plain language.</strong> We write for a worldwide audience and explain local terms such as tola, bhori and making charge.</li></ul>
<h2 id="sources">How we choose and cite sources</h2>
<p>We prefer, in this order: laws and official notices; government agencies, regulators and central banks; standards bodies and assay offices; exchanges, mints and trade associations; established news organisations reporting those bodies. We use other sources only when no primary source covers a fact, and we name them in the text.</p>
<p>Guides list their sources at the end under "Sources", with links where the source is online. Where a fact depends on a date, such as a tax rate or a local shop rate, the guide states the date and asks readers to confirm the current figure. If we cannot find a source for a fact, we leave the fact out.</p>
<h2>Religious topics</h2>
<p>Our zakat tools and guide explain the common method of calculation and describe where schools of thought differ. They are not religious rulings. We ask readers to confirm what applies to them with a scholar they trust.</p>
<h2>Independence</h2>
<p>Advertisers, sponsors and affiliate partners have no say in what we write, which tools we build or how any calculation works. Paid placements are labelled and are never placed inside a calculator or the price board. See our <a href="/disclosures/">disclosures</a>.</p>
<h2>Reviews and updates</h2>
<p>We review guides when a rule they describe changes, such as a tax rate or a hallmarking requirement, and at least once a year. When we change the substance of a guide, we change its "Updated" date. We do not change the date for small edits such as fixing a typo or a link.</p>
<h2 id="corrections">Corrections</h2>
<p>If you find an error, please tell us through the <a href="/contact/">contact page</a> or at {EMAIL}, with the page address and, if you can, a source. We check every report against primary sources and correct confirmed errors promptly.</p>
<p>When a correction changes a fact, figure or calculation, we add a dated note in a "Corrections" box at the end of the guide that says what was wrong and what it says now. The same note is added to our <a href="/corrections/">corrections log</a>, which lists every correction on the site, newest first. Small fixes to spelling, wording or broken links are made without a note.</p>''',
       nav=None, aside=POLICY_ASIDE)

# Corrections log (A33, 25 Dec 2026): built from the corrections boxes of every guide, so a correction added to a guide lists itself here.
def _corrections_page():
    from content_guides import CORRECTIONS, _human_date
    from html import escape as _e
    rows = sorted(CORRECTIONS, key=lambda c: (c[0], c[1]), reverse=True)
    if not rows:
        return
    n_pages = len({c[1] for c in rows})
    items = "".join(f'<li><time datetime="{d}">{_human_date(d)}</time>, <a href="{p}">{_e(t)}</a>: {txt}</li>' for d, p, t, txt in rows)
    simple("/corrections/", "Corrections log", "Every correction Gold Tally International has made to a fact, figure or calculation in its gold guides, newest first, with the date and what changed.",
           "Corrections log", "Every correction we have made to a fact, figure or calculation in our guides, newest first.",
           f'''<p class="muted small">Latest correction {_human_date(rows[0][0])}. {len(rows)} corrections on {n_pages} pages.</p>
<p>When we find that a guide got a fact, figure or calculation wrong, we correct it and add a dated note to a "Corrections" box at the end of that guide. This page collects all of those notes in one place, so you can see what we have got wrong and what each page says now. Small fixes to spelling, wording or broken links are made without a note, as our <a href="/editorial-policy/#corrections">editorial policy</a> explains.</p>
<p>If you find an error, tell us through the <a href="/contact/">contact page</a> or at {EMAIL}, with the page address and, if you can, a source. We check every report against primary sources.</p>
<h2>All corrections</h2>
<ul class="corrections-log">{items}</ul>''', nav=None, aside=POLICY_ASIDE, priority="0.3")


_corrections_page()

simple("/methodology/", "Methodology and data sources", "How Gold Tally International gets its gold and currency prices, the formulas and constants every tool uses, rounding rules and known limits.",
       "Methodology and data sources", "Where our numbers come from, and exactly how every tool turns them into an answer.",
       f'''<p class="muted small">Last updated {UPDATED}</p>
<h2>Price data</h2>
<p>Gold and silver spot prices in US dollars per troy ounce come from <a href="https://xaus.com/api" rel="noopener">xaus.com</a>, which publishes the XAU/USD spot rate continuously during market hours, along with daily closing prices used for our history charts and the daily change.</p>
<p>Currency exchange rates come from <a href="https://www.exchangerate-api.com" rel="noopener">Rates By Exchange Rate API</a> and update once a day. Gold moves far more during a day than most exchange rates, so the gold price is the figure that changes on screen.</p>
<p>Your browser requests these prices directly and keeps them for 60 seconds, so every page shows the time of the last update next to its figures. Weekend prices are the last price from Friday's close.</p>
<p>If a source cannot be reached, the site shows a fixed example set labelled <strong>Example figures, not live</strong> rather than an old price presented as current. Always confirm the price with your dealer before you buy or sell.</p>
<h2>Constants</h2>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Constant</th><th scope="col">Value</th></tr></thead><tbody>
<tr><th scope="row">Troy ounce</th><td>31.1034768 g</td></tr><tr><th scope="row">Tola</th><td>11.6638 g</td></tr><tr><th scope="row">Pennyweight</th><td>1.55517384 g</td></tr>
<tr><th scope="row">Tael (Hong Kong)</th><td>37.429 g</td></tr><tr><th scope="row">Tael (mainland China)</th><td>50 g</td></tr>
<tr><th scope="row">Gold nisab</th><td>85 g pure gold</td></tr><tr><th scope="row">Silver nisab</th><td>595 g pure silver</td></tr><tr><th scope="row">Zakat rate</th><td>2.5%</td></tr></tbody></table></div>
<h2>Purity</h2>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Karat</th><th scope="col">Purity used</th><th scope="col">Note</th></tr></thead><tbody>
<tr><th scope="row">24K</th><td>1.0</td><td>Sold as 99.9% or finer and priced from spot</td></tr><tr><th scope="row">22K</th><td>0.9167</td><td>Hallmark 916</td></tr>
<tr><th scope="row">21K</th><td>0.875</td><td>Hallmark 875</td></tr><tr><th scope="row">18K</th><td>0.75</td><td>Hallmark 750</td></tr><tr><th scope="row">14K</th><td>0.585</td><td>Hallmark 585</td></tr>
<tr><th scope="row">10K</th><td>0.417</td><td>Hallmark 417</td></tr><tr><th scope="row">9K</th><td>0.375</td><td>Hallmark 375</td></tr></tbody></table></div>
<h2>Core formulas</h2>
<ul><li>Price per gram of pure gold = spot per troy ounce × exchange rate ÷ 31.1034768</li>
<li>Price per gram at a karat = price per gram of pure gold × purity</li>
<li>Melt value = weight in grams × purity × price per gram of pure gold</li>
<li>Jewellery total = gold value + making charge + other charges + tax on all three</li>
<li>Zakat = 2.5% × total zakatable wealth, when the total is at or above the nisab</li>
<li>Savings per month = gold still needed × purity × today's price ÷ months</li></ul>
<h2>Rounding</h2>
<p>Every tool calculates at full precision and rounds only the figure it displays, usually to two decimal places, or three for currencies divided into 1,000 parts. A displayed result can therefore differ by a cent from a sum of displayed parts.</p>
<h2>What our prices are not</h2>
<p>Spot-based prices are not shop prices. Retail prices add dealer premiums, duty, tax and making charges, and buyers pay less than melt value. Starting values for tax and duty in our tools are common published rates; they are editable because rules and shops differ.</p>
<h2>Accessibility and performance</h2>
<p>Tools work with a keyboard and screen readers, respect reduced-motion settings and load quickly on ordinary phones. If something does not work for you, please <a href="/contact/">tell us</a>.</p>''',
       art.art_price(), nav="method", aside=POLICY_ASIDE, priority="0.6")

simple("/disclosures/", "Disclosures", "Gold Tally International's disclosures on affiliate links, sponsorship, ownership and why our content is not financial, tax or religious advice.",
       "Disclosures", "How Gold Tally International is funded, how paid placements are labelled, and what our content is and is not.",
       f'''<p class="muted small">Last updated {UPDATED}</p>
<h2>Ownership</h2>
<p>Gold Tally International is owned and operated by {COMPANY}, Dubai, United Arab Emirates. The company does not trade gold and is not a dealer, refiner, bank or broker.</p>
<h2>Affiliate links</h2>
<p>Some pages may link to dealers, storage providers or other services that pay us a commission if you buy through the link. Every such link is labelled <strong>Affiliate</strong> next to it. The price you pay is not affected. Affiliate links never appear inside a calculator, in a calculation result or on the price board.</p>
<h2>Sponsorship and advertising</h2>
<p>Any sponsored section is labelled <strong>Sponsored</strong> and kept visually separate from our own content. Sponsors do not review, approve or influence our guides, tools or figures.</p>
<h2>Not financial advice</h2>
<p>Gold Tally International provides information and calculations only. Nothing on the site is a recommendation to buy, sell or hold gold or any other asset, and we never predict prices. Consider your own circumstances and, where appropriate, speak to a licensed financial adviser.</p>
<h2>Not tax advice</h2>
<p>Tax rates and duties shown in our tools and guides are general information and starting values. Rules change and depend on your circumstances. Confirm with the seller, your tax authority or a tax adviser.</p>
<h2>Not religious advice</h2>
<p>Our zakat calculator and guide explain the common method of calculation. They are not religious rulings. Please confirm what applies to you with a scholar you trust.</p>
<h2>Accuracy of prices</h2>
<p>Prices come from xaus.com and ExchangeRate-API, shown with their source and time. Data can be delayed or interrupted. Always confirm the price with your dealer before you buy or sell.</p>''',
       aside=POLICY_ASIDE)

simple("/privacy/", "Privacy policy", "How Gold Tally International collects, uses and protects personal information for price alerts, the newsletter and contact messages.",
       "Privacy policy", "We collect as little as we can, use it only for what you asked for, and never sell it.",
       f'''<p class="muted small">Last updated {PRIVACY_UPDATED}</p>
<h2>Who we are</h2>
<p>Gold Tally International (goldtallyinternational.com) is operated by {COMPANY}, Dubai, United Arab Emirates, which is responsible for your personal information on this site. Contact: {EMAIL}.</p>
<h2>What we collect</h2>
<ul><li><strong>Price alerts and newsletter:</strong> your email address, the currency and target price you choose, and whether you asked for the weekly summary.</li>
<li><strong>Contact form:</strong> your name, email address and message.</li>
<li><strong>Technical data:</strong> our hosting provider records standard server logs, such as IP address, browser type and pages requested, to keep the site secure and working.</li>
<li><strong>Your country:</strong> when you first open the site, our hosting provider works out your country from your IP address so prices can open in your currency. Only the two-letter country code reaches the page; we do not store your IP address or the country, and you can change the country at any time.</li>
<li><strong>Your device:</strong> your currency and country choices are saved in your browser's local storage so pages open in your currency. They never leave your device.</li></ul>
<p>We do not use advertising cookies or tracking pixels.</p>
<h2>Visitor counts</h2>
<p>We use Cloudflare Web Analytics to count page views and measure how fast our pages load. It sets no cookies, stores nothing in your browser's local storage and does not track individual visitors across websites. Its script loads from static.cloudflareinsights.com, so, like the price services below, Cloudflare receives your IP address and browser details when your browser connects to it. We see only totals, such as visits per page, country and device type. Cloudflare's handling of this data is described in its <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">privacy policy</a>.</p>
<h2>How we use it</h2>
<p>We use your information only to send the alerts and emails you asked for, to reply to your messages, and to keep the site secure. Our legal bases are your consent (alerts and newsletter) and our legitimate interest in answering enquiries and running the site safely.</p>
<h2>Who processes it</h2>
<p>To show live prices, your browser requests data directly from xaus.com (gold and silver) and open.er-api.com (currency rates). Like any website, these services receive your IP address and browser details when your browser connects to them; we send them no personal information.</p>
<p>Our site is hosted by Netlify, which also receives form submissions. Alert and newsletter emails are sent through an email delivery provider acting on our instructions. These providers may store data outside your country under appropriate safeguards. We do not sell or rent personal information to anyone.</p>
<h2>How long we keep it</h2>
<p>Alert and newsletter details are kept until you unsubscribe or delete your alert. Contact messages are kept for up to two years unless we need them longer to resolve an issue. Server logs are kept by our host for a limited period.</p>
<h2>Your rights</h2>
<p>Depending on where you live, you can ask to access, correct, delete or export your information, object to its use, or withdraw consent at any time. Every price alert email includes an unsubscribe link, and mail apps that support it also show a one-click unsubscribe button. To make a request, email {EMAIL}. You may also complain to your local data protection authority.</p>
<h2>Children</h2>
<p>Gold Tally International is intended for adults and does not knowingly collect information from children.</p>
<h2>Changes</h2>
<p>We will post any changes on this page with a new date. Significant changes will be emailed to subscribers.</p>''',
       aside=POLICY_ASIDE, priority="0.3")

simple("/terms/", "Terms of use", "The terms that apply when you use Gold Tally International's gold prices, calculators and guides.",
       "Terms of use", "The rules for using Gold Tally International, written as plainly as we can.",
       f'''<p class="muted small">Last updated {TERMS_UPDATED}</p>
<h2>About these terms</h2>
<p>These terms apply to your use of goldtallyinternational.com, operated by {COMPANY}, Dubai, United Arab Emirates. By using the site you agree to them. If you do not agree, please do not use the site.</p>
<h2>Information only</h2>
<p>Gold Tally International provides prices, calculations and general information. It does not provide financial, investment, tax, legal or religious advice, and nothing on the site is an offer or recommendation to buy or sell anything. See our <a href="/disclosures/">disclosures</a>.</p>
<h2>Prices and calculations</h2>
<p>We work to keep prices accurate and current and to show their source and time. Market data can be delayed, interrupted or corrected by its provider, and calculations depend on the inputs you enter. Results are estimates. Confirm prices and terms with your dealer, jeweller or adviser before acting on them. Figures labelled as examples are for illustration only.</p>
<h2>Your use of the site</h2>
<p>You may use Gold Tally International for personal and internal business purposes. You may not copy the site or its data in bulk, scrape it automatically, interfere with its security or operation, or use it for anything unlawful. Short quotations with a link back to the source page are welcome. Datasets we offer for download and mark with the Creative Commons Attribution 4.0 licence (CC BY 4.0) may be copied, shared and adapted under that licence, as explained on the page that offers them.</p>
<h2>Intellectual property</h2>
<p>The Gold Tally International name, logo, design, text, tools and illustrations belong to {COMPANY} or its licensors. Market data belongs to its providers and is shown under licence. The CC BY 4.0 licence covers only the datasets marked with it on their download pages, not live prices, market data from providers, our name or logo, or the rest of the site.</p>
<h2>Links to other sites</h2>
<p>We may link to other websites. We are not responsible for their content or practices. Paid links are labelled as described in our disclosures.</p>
<h2>Liability</h2>
<p>To the extent permitted by law, the site is provided as it is, without warranties, and {COMPANY} is not liable for any loss arising from your use of, or reliance on, the site, including losses from decisions to buy or sell gold. Nothing in these terms limits liability that cannot be limited by law.</p>
<h2>Changes</h2>
<p>We may update these terms. The date at the top shows the latest version, which applies from the date it is posted.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the United Arab Emirates as applied in the Emirate of Dubai. Mandatory consumer protections in your country of residence still apply.</p>
<h2>Contact</h2>
<p>Questions about these terms: {EMAIL}.</p>''',
       aside=POLICY_ASIDE, priority="0.3")

contact_form = f'''<form class="card calc-card" name="contact" method="POST" data-netlify="true" netlify-honeypot="company" action="{{THANKS}}" data-success="Thank you. Your message has reached us.">
<input type="hidden" name="form-name" value="contact"><p class="hp" aria-hidden="true"><label>Company <input name="company" tabindex="-1" autocomplete="off"></label></p>
<div class="fgrid"><div class="field"><label for="ct-n">Your name</label><input id="ct-n" name="name" type="text" required autocomplete="name"></div>
<div class="field"><label for="ct-e">Email</label><input id="ct-e" name="email" type="email" required autocomplete="email"></div>
<div class="field full"><label for="ct-t">Topic</label><select id="ct-t" name="topic"><option>A question about a tool or price</option><option>Report an error</option><option>Price alerts or emails</option><option>Partnerships and advertising</option><option>Press</option><option>Something else</option></select></div>
<div class="field full"><label for="ct-m">Message</label><textarea id="ct-m" name="message" required></textarea></div>
<div class="field full"><button class="btn btn-ink" type="submit">Send message</button><small>We use your details only to reply. See our <a href="/privacy/">privacy policy</a>.</small><p class="form-msg" role="status" hidden></p></div></div></form>'''

page("/contact/", "Contact us", "Contact Gold Tally International with questions about gold prices or our calculators, corrections to a guide, partnership ideas or press enquiries.",
     f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Contact us</h1><p class="lede">Questions about a tool, a correction, or a partnership idea. We read every message.</p></div><div class="art">{art.art_convert()}</div></div></section>
<section class="band"><div class="wrap layout"><div>{contact_form}</div>
<aside class="aside"><div class="card"><h2>Email</h2><p class="mb0">{EMAIL}</p></div>
<div class="card"><h2>Company</h2><p class="mb0">{COMPANY}<br>Dubai, United Arab Emirates<br><a href="{COMPANY_URL}" rel="noopener">treadstonedesignfz-llc.com</a></p></div>
<div class="card"><h2>Before you write</h2><p class="mb0 small">We cannot give personal financial or religious advice, value items from photos, or buy or sell gold.</p></div></aside></div></section>''',
     crumbs=[(None, "Contact")], priority="0.5",
     schema=[{"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact Gold Tally International", "url": DOMAIN + "/contact/"}])

page("/alerts/", "Gold price alerts", "Free gold price alerts by email: choose a price per gram in your currency and we tell you once 24K gold reaches it. Optional weekly summary, no spam.",
     f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Gold price alerts</h1><p class="lede">Pick a price per gram in your currency. We email you once when 24K gold reaches it. Free, and one click to stop.</p></div><div class="art">{art.art_price()}</div></div></section>
<section class="band band-gold"><div class="wrap alert-grid"><div><h2>Set an alert</h2>
<ul class="steps-list mt1"><li>Enter your email, currency and target price per gram of 24K gold.</li><li>Confirm your email with the link we send.</li><li>We email you when the price reaches your target, with its source and time.</li></ul></div>
{ui.alert_form("pg-al")}</div></section>
<section class="band"><div class="wrap two"><div class="prose"><h2>What you will receive</h2><p>One email when your target is reached, showing the price, its source and the time. If you tick the weekly summary, you also get a short Monday email with the week's prices in your currency, a chart and any new guides.</p>
<p>We never send predictions, tips or "buy now" messages.</p>
<h2>Choosing a target</h2><p>The <a href="/gold-price/">live gold price</a> page shows today's price by karat with a chart of recent moves, and the <a href="/gold-market-signal/">Gold Market Signal</a> lists the events and price levels the market is watching, with sources.</p></div>
<div class="prose"><h2>Your data</h2><p>We keep only your email, currency, target and preferences, and use them only for these emails. Unsubscribe from any email in one click. Read the <a href="/privacy/">privacy policy</a>.</p></div></div></section>''',
     crumbs=[(None, "Price alerts")], priority="0.6")

page("/thank-you/", "Thank you", "Your form has been received.",
     '''<section class="band err-hero"><div class="wrap"><h1>Thank you</h1><p class="lede mt1">We have received your details. If you set a price alert, check your inbox for a confirmation email.</p>
<h2 class="mt2">While you wait</h2><ul class="mt1"><li><a href="/my-gold/">My Gold Vault</a>: add the gold you own and see what each piece is worth at today's price.</li><li><a href="/gold-market-signal/">Gold Market Signal</a>: what is moving the gold market, with sources.</li><li><a href="/gold-price/">Live gold price</a> by karat in 36 currencies.</li></ul>
<p class="mt2"><a class="btn btn-ink" href="/">Back to Gold Tally International</a> <a class="btn btn-line" href="/tools/">Explore the tools</a></p></div></section>''',
     noindex=True)

page("/404.html", "Page not found", "The page you were looking for could not be found.",
     f'''<section class="hero"><div class="wrap hero-grid" style="align-items:center"><div><h1>This page has gone off the scale.</h1>
<p class="lede">The address may be mistyped, or the page may have moved. These are the places most people are looking for.</p>
<p><a class="btn btn-ink" href="/">Gold Tally International home</a> <a class="btn btn-line" href="/gold-price/">Gold price today</a></p></div>
<div>{art.art_convert()}</div></div></section>
<section class="band band-cream2"><div class="wrap">{tool_grid(lambda x: x)}</div></section>''',
     noindex=True)
