_tr_g = 12
_tr_paid = _tr_g * g(22, "EUR") * 1.12


def _tr_tax(value, rate):
    """Passenger goods above the EUR 430 exemption and within the EUR 1,500 ceiling pay one flat rate on the part above 430
    (Ministry of Trade, Passenger transactions FAQ, 22 Aug 2024: 30% from EU member states, 60% from other countries)."""
    if value > 1500:
        return None
    return max(value - 430, 0) * rate


_tr_eu = _tr_tax(_tr_paid, 0.30)
_tr_other = _tr_tax(_tr_paid, 0.60)


def _tr_usd_dated(faq=False):
    """Dated grams of gold worth USD 15,000 from the reference price (A43, 22 Dec); plain fallback without it."""
    from registry import REF, ref_has, ref_karat_g
    if not REF or not ref_has("USD"):
        if faq:
            return ("It depends on the day's price. Divide 15,000 by the dollar price per gram for your karat on the gold price page of this site. "
                    "The rule is about the value of the jewellery, so making charges and stones count too.")
        return ('<p>How many grams fit inside USD 15,000 depends on the day\'s price; the <a href="/gold-price/try/">gold price in Turkish lira</a> '
                'page has the gram rates.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    a18, a22, a24 = (15000 / ref_karat_g(k) for k in (18, 22, 24))
    if faq:
        return (f"At the last reported world price ({when}), USD 15,000 was the gold value of about {a22:,.0f} g of 22 ayar or {a18:,.0f} g of 18 ayar. "
                "Jewellery is valued as a finished piece, so with workmanship and stones the weight that fits is lower.")
    return (f"<p><strong>At the last reported world price ({when}), USD 15,000 was the gold value of about {a24:,.0f} g of 24 ayar, {a22:,.0f} g of 22 ayar "
            f"or {a18:,.0f} g of 18 ayar.</strong> A set of wedding bilezik, a few tam coins on a chain and a necklace can pass that line together.</p>")


guide("bringing-gold-to-turkey", "Bringing Gold to Turkey: USD 15,000 Rule, Allowance, Tax", "Bringing gold to Turkey",
      "Bringing gold into or out of Türkiye: the USD 15,000 jewellery rule, the EUR 430 allowance, 30% or 60% flat tax, gold bars, and cash over EUR 10,000.",
      "dubai", 8, f'''
<p><strong>Türkiye sets no gram limit on gold jewellery. Under Article 7(5) of Decree No. 32 on the protection of the value of the Turkish currency, a traveller may bring in and take out personal jewellery of precious metal or stones worth up to USD 15,000 that is not for trade. To take out jewellery worth more, you must have declared it when you arrived or be able to prove you bought it in Türkiye. New gold bought abroad counts towards the customs allowance of EUR 430 a passenger (EUR 150 under 15); above that, one flat tax of 30% (goods from the EU) or 60% (other countries) applies up to EUR 1,500. Gold bars are a different matter: only the Central Bank and licensed precious metal firms may import unprocessed gold.</strong></p>
<p>These rules come from the consolidated texts of Decree No. 32 and its Communiqué No. 2008-32/34 published by the Ministry of Treasury and Finance (latest amendment in the Resmi Gazete of 9 July 2025), the Ministry of Trade's passenger questions and answers (22 August 2024), the Ministry of Trade cash controls circular 2024/01, and the Ministry of Culture and Tourism travel pages, all opened on 22 December 2026. The Ministry of Trade's customs guide site could not be opened for this update.</p>
{_tr_usd_dated()}

<h2>The rules in one table</h2>
{tbl(["What you carry", "Rule", "Source"], [
    ["Personal jewellery of gold, other precious metal or stones, not for trade", "Free to bring in and take out up to USD 15,000 in value", "Decree No. 32, Art. 7(5)"],
    ["Jewellery worth more than USD 15,000, leaving Türkiye", "Allowed only if declared on entry or bought in Türkiye, with proof", "Decree No. 32, Art. 7(5)"],
    ["New goods and gifts in your baggage, gold included", "Free up to EUR 430 a passenger, EUR 150 under 15, valued from the invoice", "Ministry of Trade, passenger Q&A (22 Aug 2024)"],
    ["The part above EUR 430, up to EUR 1,500 a passenger over 18", "One flat tax: 30% if brought directly from an EU country, 60% from other countries", "Ministry of Trade, passenger Q&A"],
    ["Baggage goods worth more than EUR 1,500", "The ordinary import taxes for each item apply instead", "Ministry of Trade, passenger Q&A"],
    ["Gold bars and other unprocessed gold", "Import only by the Central Bank and licensed precious metal intermediaries, delivered to Borsa Istanbul within three working days", "Decree No. 32, Art. 7(2)(b), as amended 23 Feb 2023"],
    ["Foreign currency cash leaving Türkiye", "Declare more than EUR 10,000 or its equivalent on the cash declaration form", "Communiqué 2008-32/34, Art. 4(2)"],
    ["Turkish lira cash leaving Türkiye", "Declare more than TL 185,000", "Communiqué 2008-32/34, Art. 3(5); Decree No. 32, Art. 3(d)"],
], "Turkish rules for gold and cash carried by travellers")}

<h2>The USD 15,000 jewellery rule</h2>
<p>Article 7(5) of Decree No. 32 is the rule that matters most for anyone who travels with family gold. Travellers may bring into Türkiye and take out of it articles of jewellery made of precious metals and stones that belong to them, are not for trade, and are worth no more than USD 15,000. The limit is on value, not weight, and it covers everything you carry together, worn or packed.</p>
<p>Above USD 15,000 the rule only bites on the way out. The decree makes taking out more valuable jewellery conditional on one of two things: it was declared at customs when you entered, or you can document that you bought it in Türkiye. So the practical steps are simple:</p>
<ul>
<li><strong>Arriving with a lot of jewellery:</strong> declare it at the red channel and keep the stamped record. The Ministry of Culture and Tourism also tells visitors that jewellery is among the belongings to declare on entry and that valuable items should be registered with customs, so you can leave with them.</li>
<li><strong>Buying in Türkiye:</strong> keep the jeweller's invoice (fatura) for every piece. It is your proof at departure, and the same invoice is what customs uses to value goods.</li>
</ul>
<p>The Ministry of Culture and Tourism page still says jewellery under USD 15,000 may be brought in and taken out freely, which matches the decree. Figures of USD 25,000 that appear on some private websites were not found in the consolidated decree or communiqué.</p>

<h2>The EUR 430 allowance and the 30% or 60% flat tax</h2>
<p>Jewellery you already own is one thing; gold you bought abroad and bring in as new goods or gifts is another. The Ministry of Trade's passenger questions and answers, updated 22 August 2024 and based on Article 167 of Customs Law No. 4458, set a duty and tax exemption for items worth no more than EUR 430 in total per passenger, or EUR 150 for passengers under 15. Above that, for goods worth up to EUR 1,500 for each passenger over 18, customs charges a single flat tax on the part above the exempt amount: 30% if the goods come directly from an EU member state and 60% if they come from any other country. If the goods in your baggage are worth more than EUR 1,500, the ordinary import tax rates for each item apply instead.</p>
<p>Customs values the goods from the invoice, sales slip or proof of payment you show. If you show none, or the value looks too low, customs sets the value itself. Older Ministry of Trade leaflets still online give the flat rate as 18% and 20%; the 30% and 60% figures are from the newer page.</p>

<h2>Worked example: a new bracelet from Germany or from Dubai</h2>
{EX}
<p>A Turkish resident flies home with a new {_tr_g} g bracelet of 22 ayar gold, bought at the gold value plus a 12% workmanship charge. Nothing else new is in the baggage. She is over 18, and the jewellery is under USD 15,000, so the only question is the customs allowance.</p>
{tbl(["Step", "Bought in Germany (EU)", "Bought in Dubai"], [
    ["Price on the invoice", money(_tr_paid, "EUR", 0), money(_tr_paid, "EUR", 0)],
    ["Exempt", money(430, "EUR", 0), money(430, "EUR", 0)],
    ["Part above the exemption", money(max(_tr_paid - 430, 0), "EUR", 0), money(max(_tr_paid - 430, 0), "EUR", 0)],
    ["Flat tax rate", "30%", "60%"],
    ["Tax to pay", money(_tr_eu, "EUR", 0) if _tr_eu is not None else "Ordinary import taxes (over EUR 1,500)",
     money(_tr_other, "EUR", 0) if _tr_other is not None else "Ordinary import taxes (over EUR 1,500)"],
], "Worked example: flat tax on new gold jewellery brought into Türkiye by a passenger")}
<p>The same bracelet costs twice as much tax when it comes from outside the EU. Workmanship charges count, because the tax follows the price on the invoice, not the gold value. To see what the gold in a piece is worth before you fly, use the <a href="/tools/gold-value-calculator/">gold value calculator</a>, and compare it with the lira price on the <a href="/gold-price/try/">gold price in Turkish lira</a> page.</p>

<h2>Gold bars and coins</h2>
<p>Since the amendment of 23 February 2023 (Presidential Decision 6833), Article 7(2)(b) of Decree No. 32 says the import of standard and non-standard unprocessed precious metals is carried out only by the Central Bank of the Republic of Türkiye and precious metal intermediary institutions, which must deliver what they import to Borsa Istanbul within three working days. The passenger rule in Article 7(5) covers jewellery, not bars. Article 7(7)(c) lets the Ministry of Treasury and Finance set rules for travellers carrying standard unprocessed gold "if needed", and we found no such rule in the consolidated communiqué. If you plan to carry a gold bar into Türkiye, ask the customs office at your arrival airport first; do not assume it is treated like jewellery.</p>
<p>Turkish Cumhuriyet coins such as the çeyrek and tam are 22 ayar jewellery gold, often worn on chains and bracelets, and in practice they travel as jewellery. Their weights and gold content are on our guide to <a href="/guides/how-to-buy-gold-in-turkey/">buying gold in Turkey</a>.</p>

<h2>Gold is not cash on the Turkish form</h2>
<p>In the EU, gold coins and bullion count as cash for the EUR 10,000 declaration. Türkiye's rule is narrower. The Ministry of Trade cash controls circular 2024/01 covers Turkish lira, foreign currency, and bills, cheques and traveller's cheques that pay in them; gold is not on the cash declaration form. What you declare on that form, under Communiqué 2008-32/34, is foreign currency of more than EUR 10,000 and Turkish lira of more than TL 185,000 leaving the country (the lira figure was raised from TL 25,000 by Presidential Decision 9595 of 15 March 2025). If customs asks and a passenger gives no declaration or a false one, the circular applies an administrative fine of 10% of the undeclared amount under Article 16 of Law No. 5549, and the cash is held and reported to MASAK, the Financial Crimes Investigation Board.</p>
<p>Gold is declared separately, as jewellery or goods, at the red channel.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Not declaring family gold on arrival.</strong> Above USD 15,000 you need the entry declaration, or proof you bought it in Türkiye, to take it back out.</li>
<li><strong>Losing the Turkish invoice.</strong> Without it, gold bought in the Kapalıçarşı counts as gold you brought in, and the USD 15,000 line applies.</li>
<li><strong>Using old rates.</strong> The flat tax above EUR 430 is 30% or 60% on the current Ministry of Trade page, not the 18% or 20% in older leaflets.</li>
<li><strong>Counting the gold value instead of the price.</strong> The allowance follows the invoice, workmanship included.</li>
<li><strong>Treating a bar like a bracelet.</strong> The traveller rule is for jewellery; importing unprocessed gold is reserved for licensed firms.</li>
<li><strong>Putting gold on the cash form.</strong> The EUR 10,000 and TL 185,000 thresholds are for money. Gold goes to customs as jewellery or goods.</li>
</ul>

<h2>Leaving Türkiye with gold, and where you land</h2>
<p>Leaving is where the USD 15,000 rule is checked, so keep your entry declaration and invoices together in your hand luggage. The tax-free VAT refund for visitors and how shops price bilezik and coins are covered in <a href="/guides/how-to-buy-gold-in-turkey/">how to buy gold in Turkey</a>. The allowance that decides what you pay next is the one in the country you fly to: see <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a> for a country by country table, or <a href="/guides/dubai-gold-customs-allowance/">the UAE gold customs rule</a> if you are flying on to Dubai. This page explains the published rules; it is not advice to buy or move gold. Allowances, rates and thresholds can change, so confirm with Turkish customs before you travel.</p>''',
      faqs=[("How much gold can I bring to Turkey?", "There is no gram limit. Under Article 7(5) of Decree No. 32, travellers may bring in and take out personal jewellery of precious metal or stones worth up to USD 15,000. New gold bought abroad also counts towards the customs allowance of EUR 430 a passenger (EUR 150 under 15); above that a flat tax of 30% (from the EU) or 60% (other countries) applies up to EUR 1,500."),
            ("Can I take gold out of Turkey?", "Yes. Personal jewellery worth up to USD 15,000 may be taken out freely. Jewellery worth more may be taken out only if it was declared when you entered Türkiye or you can prove you bought it in Türkiye, so keep the jeweller's invoice."),
            ("How many grams of gold is USD 15,000?", _tr_usd_dated(faq=True)),
            ("Do I declare gold on the Turkish cash declaration form?", "No. The cash form covers foreign currency over EUR 10,000 and Turkish lira over TL 185,000 leaving the country. Gold is declared to customs as jewellery or goods."),
            ("Can I bring a gold bar into Turkey?", "Decree No. 32, Article 7(2)(b), reserves the import of unprocessed gold, standard or not, to the Central Bank and licensed precious metal intermediaries. The traveller rule covers jewellery. Ask the customs office at your arrival airport before carrying a bar.")],
      tools=[("/gold-price/try/", "Gold price in Turkish lira"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home")],
      keyfigs=[("Jewellery in and out", "USD 15,000"), ("Customs allowance", "EUR 430"), ("Flat tax above it", "30% EU, 60% other")],
      date="2026-12-22",
      sources=[("Ministry of Treasury and Finance: Decree No. 32 on the protection of the value of the Turkish currency, consolidated text (Art. 3, 4, 7)", "https://ms.hmb.gov.tr/uploads/2025/07/Turk-Parasi-Kiymetini-Koruma-Hakkinda-32-Sayili-Karar-dd7747872eb324d4.pdf"),
               ("Ministry of Treasury and Finance: Communiqué No. 2008-32/34 on Decree No. 32, consolidated text to Resmi Gazete 9 July 2025 (Art. 3, 4, 6)", "https://ms.hmb.gov.tr/uploads/2025/07/Turk-Parasi-Kiymetini-Koruma-Hakkinda-32-Sayili-Karara-Iliskin-Teblig-d2e065a8155e81ed.pdf"),
               ("Ministry of Trade: Frequently asked questions, passenger transactions (22 August 2024)", "https://trade.gov.tr/customs-formalities/frequently-asked-questions/passenger-transactions"),
               ("Ministry of Trade, Directorate General of Customs Enforcement: Cash controls circular 2024/01, with forms", "https://ticaret.gov.tr/data/65966a8013b876fb4cb76a9d/Nakit%20Kontrolleri%20Genelgesi%20ve%20ekleri.pdf"),
               ("Ministry of Trade: Customs duty exemption for passengers, information sheet (older rates)", "https://ggm.ticaret.gov.tr/data/5dedfe4d13b876e93804ba65/feba516bfb13b8aed315b2f4cd6bbdc3.pdf"),
               ("Ministry of Culture and Tourism: Foreign exchange", "https://www.ktb.gov.tr/EN-120418/foreign-exchange.html"),
               ("Ministry of Culture and Tourism: Duty-free goods", "https://www.ktb.gov.tr/EN-120416/duty-free-goods.html")])
