_tr_steps = [
    ("Decide what you want to hold", "Choose between gram altın bars, Cumhuriyet coins such as the çeyrek, 22 ayar bilezik, or gold held in a bank account."),
    ("Learn the weights", "Know how much gold each coin and bar contains, so you can turn any quote into a price per gram of pure gold."),
    ("Check the day's rate", "Look up the gram price for 24 ayar and 22 ayar gold before you visit a shop or bank."),
    ("Compare the buying and selling price", "Every shop and bank quotes two prices. The gap between them is your cost if you later sell."),
    ("Get the işçilik separately", "For bilezik and other jewellery, ask for the weight, the gram rate and the workmanship charge as separate figures."),
    ("Ask about bank charges and tax", "Bank gold accounts can carry BSMV, the banking and insurance transactions tax. Ask the bank for the current rate and fees."),
    ("Keep the receipt and bring ID", "Keep the invoice for every purchase. Expect identity checks on large transactions under Turkish anti money laundering rules."),
]

guide("how-to-buy-gold-in-turkey", "How to buy gold in Turkey: gram altın, coins, bilezik", "Buying gold in Turkey",
      "How to buy gold in Turkey: gram altın bars, çeyrek and Cumhuriyet coin weights, 22 ayar bilezik, bank gold accounts, BSMV and the ID rules for buyers.",
      "karat", 9, live("TRY", "Türkiye") + EX + f'''
<p><strong>In Turkey, people buy gold mainly as gram altın (24 ayar bars), Cumhuriyet coins such as the çeyrek, yarım and tam (all 22 ayar), and 22 ayar bilezik bracelets sold by weight plus a workmanship charge.</strong> Banks also offer gold accounts (altın hesabı) held in grams. Compare every quote on the gold it contains, check the gap between the buying and selling price, and keep the invoice.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _tr_steps)}</ol>

<h2>Gram altın: small 24 ayar bars</h2>
<p>Gram altın are small bars of 24 ayar gold, sold in sealed packs by jewellers, bullion firms and banks. Borsa Istanbul's Precious Metals Market treats gold of at least 995/1000 fineness as standard gold and lists mini bars of 1, 2.5, 5, 10, 20, 50, 100, 250 and 500 g, alongside 1 kg bars (see <a href="/guides/how-to-buy-1-kg-gold-bar/">buying a 1 kg gold bar</a>). Check that the pack shows the weight, the fineness and the refiner's name. Our guide to <a href="/guides/how-to-buy-gold-bars/">buying gold bars</a> covers the general checks.</p>

<h2>Cumhuriyet coins: weights and purity</h2>
<p>Cumhuriyet altını are made by Darphane, the Turkish State Mint, under the Ministry of Treasury and Finance. According to Darphane, all Cumhuriyet and Reşad gold coins are 22 ayar. Each denomination comes in two versions: the sikke, with Atatürk's portrait, is smaller in diameter, thicker and heavier, while the ziynet, which carries the words "Türkiye Cumhuriyeti" in calligraphy, is thinner and lighter.</p>
{tbl(["Denomination", "Sikke weight", "Ziynet weight", "Pure gold in ziynet (22 ayar)", "Ziynet gold value at our example price"], [
    ["Çeyrek (quarter)", "1.804 g", "1.754 g", f"{1.754 * 22 / 24:.3f} g", money(melt(1.754, 22), "USD")],
    ["Yarım (half)", "3.608 g", "3.508 g", f"{3.508 * 22 / 24:.3f} g", money(melt(3.508, 22), "USD")],
    ["Birlik (tam)", "7.216 g", "7.016 g", f"{7.016 * 22 / 24:.3f} g", money(melt(7.016, 22), "USD")],
    ["İki buçukluk", "18.040 g", "17.540 g", f"{17.540 * 22 / 24:.3f} g", money(melt(17.540, 22), "USD")],
    ["Beşlik", "36.080 g", "35.080 g", f"{35.080 * 22 / 24:.3f} g", money(melt(35.080, 22), "USD")],
], "Cumhuriyet gold coin weights from Darphane, with pure gold content and example value in US dollars")}
<p>Weights are from Darphane's question and answer guide on Cumhuriyet gold. In shops the birlik ziynet is usually called "tam altın", and the birlik sikke is often sold as "Ata altın". Values are in US dollars at our example price because they show the method; shops in Turkey quote in lira. Sikke edges have straight serrations, while ziynet edges are slanted, which helps you tell them apart. The 22 ayar purity is listed with the other standards on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>
<p>Darphane does not sell these coins to the public. It strikes them for anyone, person or company, who delivers certified 995 fineness standard bars from refiners on Borsa Istanbul's list and gives identity details, so buyers normally get coins from jewellers. Coins have a premium over their gold value that differs between sikke and ziynet and between buying and selling. See <a href="/guides/how-to-buy-gold-coins/">how to buy gold coins</a> and the <a href="/guides/gold-premium-over-spot/">premium over spot</a> guide for how to measure it.</p>

<h2>Bilezik and how jewellers price gold</h2>
<p>Bilezik bracelets are usually 22 ayar, about 91.6% gold. A jeweller prices one by weight at the day's 22 ayar gram rate, adds a workmanship charge (işçilik), and quotes a separate, lower price for buying it back. In the Kapalıçarşı (Grand Bazaar) in Istanbul and in jewellers' streets elsewhere, rates move through the day with the market, and shops display buying and selling prices for gram altın, each coin and 22 ayar gold.</p>
<p>A common complaint is a 22 ayar piece quoted at the 24 ayar gram rate. To check a quote, divide the total by the weight and compare the result with the day's 22 ayar rate. The difference is the workmanship charge. A 10 g bilezik contains about 9.17 g of pure gold, worth {money(melt(10, 22), "USD")} at our example price. The <a href="/tools/jewellery-price-calculator/">Jewellery Price Calculator</a> runs this sum, and our guide to <a href="/guides/gold-making-charges-explained/">making charges</a> shows how to compare them between shops. Read <a href="/guides/22k-vs-24k-gold/">22K vs 24K gold</a> for the difference in purity.</p>

<h2>Bank gold accounts (altın hesabı)</h2>
<p>Turkish banks offer gold accounts in which you buy and sell gold by the gram at the bank's quoted rates, without taking delivery. Ask whether the balance can be converted into physical bars or coins and at what cost. Compare the gap between the bank's buying and selling rate, any account or delivery fees, and whether the gold is held in your name.</p>
<p>Under Article 33 of the Expense Taxes Law (Gider Vergileri Kanunu, Law No. 6802), BSMV on foreign exchange sales is set at 0.2% (binde iki), and the President can change the rate. Presidential Decision 9595 brought gold deposit transactions without physical delivery within the definition of foreign exchange transactions from 17 March 2025, and in a decision published in the Resmi Gazete on 27 June 2026 the Council of State (Danıştay) held that a dispute over BSMV withheld on account gold belongs before the tax courts. The rate has been changed several times in the past, so ask your bank for the rate it applies today and check with a tax adviser.</p>

<h2>Borsa Istanbul Precious Metals Market</h2>
<p>Borsa Istanbul runs the wholesale market for gold in Turkey. Only authorised members trade there, entering orders for their clients, and physical metal is held in vaults chosen by the exchange. Individuals do not trade on it directly, but its standard bars and refinery list are the reference for the gold that banks and jewellers sell. Our guide to <a href="/guides/gold-etfs-explained/">gold ETFs</a> explains how exchange traded gold products work in general.</p>

<h2>Buying gold in Turkey as a visitor</h2>
<p><strong>Visitors buy gold in Turkey the same way residents do: from jewellers, quoted in lira per gram for each ayar, with the workmanship charge on top for jewellery.</strong> Before you pay, ask for the weight, the ayar and the gram rate as separate figures, divide the total by the weight, and compare the result with the day's 22 ayar or 24 ayar rate on our <a href="/gold-price/try/">gold price in Turkish lira</a> page. The difference is what the shop charges above the gold.</p>
<ul>
<li><strong>Keep the invoice.</strong> Turkey's Ministry of Foreign Affairs says customs values are determined from invoices, receipts or proof of payment, and that for valuable items you may be asked to fill in a declaration form on arrival to confirm they are still with you when you leave (<a href="https://www.mfa.gov.tr/turkiye_ye-ait-gumruk-bilgileri.en.mfa" rel="noopener" target="_blank">MFA, information on Turkish customs</a>). Declare gold you bring with you on arrival: jewellery worth more than USD 15,000 can only leave again if it was declared on entry or bought in Türkiye (see <a href="/guides/bringing-gold-to-turkey/">bringing gold to Turkey</a>).</li>
<li><strong>Ask before you count on a VAT refund.</strong> Turkey's tax-free shopping scheme refunds VAT to non-residents with a valid passport who take the goods out in their luggage within three months, at shops that take part; Wise gave a minimum purchase of 1,000 lira before VAT in August 2024. The shop, not the scheme, tells you whether a given gold item qualifies, so ask for the tax-free form at the time of purchase and confirm the current minimum.</li>
<li><strong>Check what your home country allows.</strong> The duty-free allowance that matters most is the one where you land. See <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>.</li>
</ul>

<h2>ID and payment rules</h2>
<p>Jewellers are covered by Turkey's anti money laundering rules, overseen by MASAK, the Financial Crimes Investigation Board. An amendment to the Regulation on Measures (Presidential Decision 11845), published in the Resmi Gazete on 7 October 2026 and in force that day, raised the general threshold for identity checks on a transaction from 185,000 to 370,000 lira, and the threshold for electronic transfers from 15,000 to 30,000 lira. Identity checks still apply at any amount where a transaction looks suspicious. Pay by card or bank transfer so there is a record, and keep the invoice.</p>
<p>The <a href="/gold-price/try/">gold price in Turkish lira</a> page gives today's 24K and 22K gram rates, and <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> covers basic checks at home. For personal investment decisions, speak to a licensed adviser.</p>''',
      faqs=[("Can tourists buy gold in Turkey?", "Yes. Visitors buy from jewellers on the same terms as residents, quoted in lira per gram for each ayar, plus a workmanship charge for jewellery. Ask for the weight, ayar and gram rate separately, keep the invoice, and ask the shop whether the item qualifies for a tax-free VAT refund before you pay."),
            ("How much does a çeyrek altın weigh?", "According to Darphane, a çeyrek ziynet coin weighs 1.754 g and a çeyrek sikke weighs 1.804 g. Both are 22 ayar gold, so a çeyrek ziynet contains about 1.61 g of pure gold."),
            ("What is the difference between gram altın and çeyrek altın?", "Gram altın is a small 24 ayar bar sold by weight. Çeyrek altın is a 22 ayar Cumhuriyet coin made by Darphane, weighing 1.754 g in the ziynet version, and it usually carries a different premium over its gold value."),
            ("Is there tax on buying gold from a Turkish bank?", "Gold bought in a bank account without physical delivery is treated as a foreign exchange transaction for BSMV. The Expense Taxes Law sets this tax at 0.2% and lets the President change it, so ask the bank for the current rate."),
            ("Why does a jeweller pay less for an old or cut çeyrek?", "Not because of its date: <a href='https://ms.hmb.gov.tr/uploads/sites/7/2026/08/Sorularla_Cumhuriyet_Altini-c412193a82fc0317.pdf' rel='noopener' target='_blank'>Darphane's questions and answers on Cumhuriyet gold</a> (30 July 2026) say old-dated and new-dated coins differ only in their minting date. An offer falls when the coin holds less gold: a çeyrek ziynet is struck at 1.754 g of 22 ayar gold, so a coin that has worn thin, or lost metal when a loop was cut off, weighs less. Ask the jeweller to weigh the coin in front of you and compare the offer with its weight × 22 ÷ 24 × the gram altın price. Darphane itself does not buy or sell gold, so the buyer is usually a jeweller."),
            ("Does Darphane sell gold coins to the public?", "No. Darphane strikes Cumhuriyet coins for people and companies that deliver certified standard gold bars, and the coins reach buyers mainly through jewellers.")],
      tools=[("/gold-price/try/", "Gold price in Turkish lira"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity Converter")],
      keyfigs=[("Çeyrek ziynet", "1.754 g, 22 ayar"), ("Tam (birlik ziynet)", "7.016 g, 22 ayar"), ("Standard bar fineness", "995 or more")],
      sources=[("Darphane (Turkish State Mint), Sorularla Cumhuriyet Altını, 30 July 2026", "https://ms.hmb.gov.tr/uploads/sites/7/2026/08/Sorularla_Cumhuriyet_Altini-c412193a82fc0317.pdf"),
               ("Alomaliye: Presidential Decision 9595 on Decision No. 32, Resmi Gazete 15 March 2025", "https://www.alomaliye.com/2025/03/15/cumhurbaskani-karari-9595-turk-parasi-koruma/"),
               ("Alomaliye: Danıştay decision on BSMV on account gold, Resmi Gazete 27 June 2026", "https://www.alomaliye.com/2026/06/27/danistaydan-kaydi-altinda-bsmv-karari/"),
               ("Alomaliye: MASAK identity check thresholds doubled, Resmi Gazete 7 October 2026", "https://www.alomaliye.com/2026/10/07/masakta-kimlik-tespiti-sinirlari-iki-katina-cikti/"),
               ("Republic of Türkiye Ministry of Foreign Affairs: information on Turkish customs", "https://www.mfa.gov.tr/turkiye_ye-ait-gumruk-bilgileri.en.mfa"),
               ("Wise: VAT refund in Turkey, 23 August 2024", "https://www.wise.com/gb/blog/vat-refund-turkey")],
      howto=_tr_steps, date="2026-12-08", updated="2026-12-17", cat="howto")
