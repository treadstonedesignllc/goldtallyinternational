# A43, 27 Dec 2026 UTC (expansion-plan A43 queue item 18). Sources opened in this run: qanoon.om texts of Royal Decree 109/2000
# (Precious Metals Control Law, Gazette 683) and Ministerial Decision 425/2023 (Gazette 1506); MoCIIP news 15 Nov 2025 (tejarah.gov.om);
# VAT Law RD 121/2020 and VAT Executive Regulations (Tax Authority Decision 53/2021, Art. 88), unofficial English texts;
# Times of Oman 31 Jan 2022, 29 Apr 2023, 15 Aug 2023, 10 Aug 2026; Oman Observer 5 Feb 2022, 15 Aug 2023, 11 Jun 2026.
_ob_peg = 0.3845           # rials per US dollar, the fixed peg (see /gold-price/omr/)


def _ob_g(k):
    """Example gold value per gram in rials, from the site's example spot price and the dollar peg."""
    return SPOT / OZT * {24: 1.0, 22: 0.9167, 21: 0.875, 18: 0.75}[k] * _ob_peg


def _ob(v):
    return f"OMR {v:,.3f}"


_ob_make = 2.5             # EXAMPLE making charge in OMR per gram: the Oman Observer's 11 Jun 2026 example (RO 25 on a 10 g necklace)

_ob_b_w = 20               # example: a plain 21K bracelet of 20 g
_ob_b_gold = round(_ob_b_w * _ob_g(21), 3)
_ob_b_mk = round(_ob_b_w * _ob_make, 3)
_ob_b_sub = round(_ob_b_gold + _ob_b_mk, 3)
_ob_b_vat = round(_ob_b_sub * 0.05, 3)
_ob_b_tot = round(_ob_b_sub + _ob_b_vat, 3)

_ob_s_w = 120              # example: a 22K bridal set of 120 g
_ob_s_gold = round(_ob_s_w * _ob_g(22), 3)
_ob_s_mk = round(_ob_s_w * _ob_make, 3)
_ob_s_sub = round(_ob_s_gold + _ob_s_mk, 3)
_ob_s_vat = round(_ob_s_sub * 0.05, 3)
_ob_s_tot = round(_ob_s_sub + _ob_s_vat, 3)

_ob_s_pay = ("Card, cheque or transfer (OMR 5,000 or more)" if _ob_s_tot >= 5000 else "Cash allowed (under OMR 5,000)")
_ob_s_line = (f"The bridal set comes to {_ob(_ob_s_tot)}, which is OMR 5,000 or more, so under Ministerial Decision No. 425/2023 the shop must take it by an electronic payment method, a cheque or a bank transfer, not in cash."
              if _ob_s_tot >= 5000 else
              f"The bridal set comes to {_ob(_ob_s_tot)}, under OMR 5,000, so cash is still allowed; a little more weight or a higher gold price would cross the line, and then the shop must take an electronic payment, a cheque or a transfer.")
_ob_bar_g = 5000 / (_ob_g(24) * 1.0)   # grams of 24K gold worth OMR 5,000 at the example price, before any premium

_ob_steps = [
    ("Check the day's rate for the karat", "Omani shops price jewellery per gram by karat, mostly 21 and 22 carat. Traders quote the gram price without workmanship first, so compare that figure with the live rate for the same karat."),
    ("Look for the stamp", "The Precious Metals Control Law bars shops from selling gold that does not carry the Omani stamp or a recognised Arab or foreign one. The legal gold standards are 24K (999), 22K (916), 21K (875) and 18K (750)."),
    ("Get the making charge as a separate figure", "No rule fixes the charge, and shops set their own. Ask for it before the piece is weighed for the bill, and compare it across two or three shops."),
    ("Bring your ID", "The Ministry of Commerce, Industry and Investment Promotion has told jewellers to see the customer's personal ID for every purchase or sale of gold, under the anti-money laundering law."),
    ("Pay by card or transfer from OMR 5,000", "A deal of OMR 5,000 or more with a gold dealer must be paid electronically, by cheque or by bank transfer (Ministerial Decision No. 425/2023)."),
    ("Keep the official invoice", "Ask for weight, karat, gold rate, making charge and 5% VAT on separate lines. The ministry tells buyers to get an official invoice, and you need it to sell, to complain or at the airport."),
]

guide("how-to-buy-gold-in-oman", "How to Buy Gold in Oman: Stamps, 5% VAT and the OMR 5,000 Rule", "How to buy gold in Oman",
      "How to buy gold in Oman: the legal karats and stamp, 5% VAT on jewellery but not on 99% bars, ID checks, card payment from OMR 5,000, and a worked bill.",
      "bill", 8, live("OMR", "Oman") + f'''
<p><strong>In Oman you pay the day's gold rate per gram for the karat, plus a making charge, plus 5% VAT on jewellery. Bars of 99% purity or more that trade on world bullion markets are taxed at 0%.</strong> The shop must sell only stamped gold in one of four legal gold standards (24K, 22K, 21K or 18K). It should see your ID. Any deal of OMR 5,000 or more must be paid by card, cheque or bank transfer, not cash.</p>
<p>The live rate for each karat in rials is on the <a href="/gold-price/omr/">gold price in Oman</a> page, which also covers how Muttrah Souq traders quote it. This guide sets out the law behind the stamp, the tax on each kind of gold, the payment and ID rules, and a worked bill. It was checked on 27 December 2026 against the texts of Royal Decree No. 109/2000, Ministerial Decision No. 425/2023 and the VAT Law and its Executive Regulations.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _ob_steps)}</ol>

<h2>The rules an Omani gold shop must follow</h2>
{tbl(["Rule", "What it means for you", "Source"], [
    ["Only stamped and numbered gold may be sold, displayed or held for sale", "Do not buy a piece without a stamp", "Royal Decree No. 109/2000 (Precious Metals Control Law), Art. 3"],
    ["Legal gold standards: 24K 999, 22K 916, 21K 875, 18K 750", "These are the karats an Omani stamp can show", "Royal Decree No. 109/2000, Art. 2"],
    ["Below-standard gold carries its content in thousandths and the metal's name", "A 14K piece should read 585, not just 14K", "Royal Decree No. 109/2000, Art. 4"],
    ["Plated pieces stamped as plated (مطلي or the English word)", "Plated is not solid gold, whatever the colour", "Royal Decree No. 109/2000, Art. 5"],
    ["Gemstones sold with a card: name, weight, colour, grade, defects, treatments", "Ask for the card when a piece has stones", "Royal Decree No. 109/2000, Art. 7"],
    ["Payments of OMR 5,000 or more by electronic means, cheque or bank transfer", "No cash for a large purchase", "Ministerial Decision No. 425/2023, Art. 1 (in force 14 August 2023)"],
    ["Customer ID shown for every purchase or sale of gold", "Carry your ID when you shop", "MoCIIP statement, 31 January 2022, under the anti-money laundering law"],
    ["Selling gold needs a licence, including on social media", "Buy from a licensed shop, not an unlicensed online seller", "MoCIIP, 29 April 2023, citing Royal Decree No. 109/2000"],
    ["VAT 5% on jewellery; 0% on investment gold of 99% or more", "Expect a VAT line on a jewellery bill", "VAT Law, Royal Decree No. 121/2020, Art. 51(3); Executive Regulations, Art. 88"],
], "Rules for buying gold in Oman, as of 27 December 2026")}

<h2>The stamp: what the law requires</h2>
<p>Oman's gold control rests on the Precious Metals Control Law, issued by Royal Decree No. 109/2000 on 15 November 2000 (Official Gazette No. 683), with executive regulations issued by Ministerial Resolution No. 123/2003. Article 3 says worked, semi-worked or unworked precious metal may not be sold, displayed for sale or held for sale unless it is numbered and stamped with Oman's official stamp or a recognised Arab or foreign stamp. Bars and coins also carry a stamp naming the metal and a date letter.</p>
<p>The stamping is done by the Directorate General of Standards and Metrology at the Ministry of Commerce, Industry and Investment Promotion, after laboratory analysis. On 15 November 2025 its director general, Emad bin Khamis Al-Shukaili, said the laboratory analyses elements, determines carats, tests alloys, runs periodic and random inspections of shops and workshops, and stamps samples in about three working days with 20 trained technicians; the ministry's headline put the precious metals it had verified that year at more than 1.5 tonnes. Article 10 of the law lets anyone ask the stamping section to test a sample and issue a certificate, which is the official way to check a piece you doubt.</p>
<p>The penalties fall on traders and craftsmen. Dealing in unstamped or unnumbered gold carries 3 months to 1 year in prison or a fine of OMR 1,000 to 1,500, or both (Article 16). Altering a stamped piece so it no longer matches its stamp carries 6 months to 2 years or OMR 1,500 to 3,000 (Article 15), and forging a stamp up to 3 months or OMR 500 (Article 14). Because 21K is 87.5% gold and 22K 91.7%, a stamp of 875 or 916 tells you how much of the weight you pay for is gold; our guides to <a href="/guides/21k-gold-explained/">21K gold</a> and <a href="/guides/gold-hallmarks-explained/">gold hallmarks</a> explain the numbers.</p>

<h2>Is there VAT on gold in Oman?</h2>
<p>Yes, on jewellery. Oman's VAT Law, Royal Decree No. 121/2020, has applied since 16 April 2021 at a standard rate of 5%. Article 51(3) of the law zero-rates "the supply of investment gold, silver, and platinum", and Article 88 of the Executive Regulations (Tax Authority Decision No. 53/2021) defines that as metal "of not less than (99%) purity" that "is tradable in the global bullion markets". Jewellery at 24K, 22K or 21K is not investment gold, so the 5% is charged on the gold and the making charge together.</p>
{tbl(["What you buy", "VAT", "Why"], [
    ["21K or 22K jewellery", "5% on gold plus making charge", "Not investment gold: below 99% and not a bullion market product"],
    ["24K jewellery", "5%", "A piece of jewellery is not tradable in the global bullion markets, even at 999"],
    ["Bar or bullion coin, 99% or more, of a kind traded on bullion markets", "0%", "VAT Law Art. 51(3); Executive Regulations Art. 88"],
], "VAT on gold in Oman by type of purchase, as of 27 December 2026")}
<p>In the unofficial English translation, Article 88 also refers to the zero rate on the first supply after extraction. Before you buy a bar, ask the dealer whether it will be billed at 0% or 5%, and check the invoice. The Arabic text of the regulations prevails over any translation.</p>

<h2>Paying and ID: the OMR 5,000 rule</h2>
<p><strong>Ministerial Decision No. 425/2023</strong>, signed by Minister Qais bin Mohammed Al Yousef on 6 August 2023 and published in Official Gazette No. 1506 on 13 August 2023, requires companies and establishments that buy and sell precious metals and gemstones to use electronic payment, cheques or bank transfers for any commercial transaction of OMR 5,000 or more, or its equivalent in another currency (Article 1). It took effect on 14 August 2023. Article 2 lets the ministry warn a shop, fine it, or suspend its activity for up to three months; the published text says a fine of not less than OMR 500, and the ministry repeated the rule to traders on 10 August 2026 (Times of Oman). The sector was rated high risk in Oman's National Risk Assessment because of its heavy use of cash (Oman Observer, 15 August 2023).</p>
<p>Below OMR 5,000 you may still pay cash. At the example price used on this page, OMR 5,000 buys about {_ob_bar_g:,.0f} g of 24K gold before any premium, VAT or making charge, so a large bridal set or a bar of more than about that weight crosses the line, as the worked example below shows. The ID rule has no threshold: in January and February 2022 the ministry told all jewellers to make sure customers show personal identity "when making any transaction for buying or selling gold, jewellery, precious metals and valuable stones", as part of its anti-money laundering supervision (Times of Oman; Oman Observer).</p>

<h2>Worked example: two bills in Muscat</h2>
{EX}
{tbl(["Line on the invoice", "Plain 21K bracelet, 20 g", "22K bridal set, 120 g"], [
    ["Gold at the example rate per gram", _ob(_ob_b_gold), _ob(_ob_s_gold)],
    ["Making charge per gram (example)", _ob(_ob_make), _ob(_ob_make)],
    ["Making charge", _ob(_ob_b_mk), _ob(_ob_s_mk)],
    ["Subtotal", _ob(_ob_b_sub), _ob(_ob_s_sub)],
    ["VAT at 5%", _ob(_ob_b_vat), _ob(_ob_s_vat)],
    ["Total", _ob(_ob_b_tot), _ob(_ob_s_tot)],
    ["How to pay", "Cash, card or transfer", _ob_s_pay],
], "Worked example: bills for 21 and 22 carat gold jewellery in Oman at an example price and making charge")}
<p>The example making charge of OMR 2.500 a gram is the one the Oman Observer used on 11 June 2026 (RO 25 on a 10 g necklace); real charges vary from shop to shop and are often negotiable. {_ob_s_line} Check any bill the same way: weight times the day's rate for the karat, plus the making charge, plus 5% of the two. The <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> does the arithmetic, and our guide to <a href="/guides/gold-making-charges-explained/">gold making charges</a> shows how to compare them.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Taking the gram price as the bill.</strong> Muttrah traders quote gold "without workmanship". The making charge and 5% VAT come on top.</li>
<li><strong>Buying without a stamp.</strong> A shop may not sell unstamped gold at all, so a missing stamp is a reason to walk away, or to have the piece tested by the ministry's stamping section first.</li>
<li><strong>Trusting a karat number alone on lower karats.</strong> Gold below the legal standards must show its content in thousandths, such as 585, and plated gold must be marked as plated.</li>
<li><strong>Arriving with cash for a big purchase.</strong> From OMR 5,000 the shop must take card, cheque or transfer, so check your card limit before you go.</li>
<li><strong>Buying from an unlicensed seller on social media.</strong> The ministry says selling precious metals online without a licence breaks the Precious Metals Control Law; you also lose the stamp and the official invoice.</li>
<li><strong>Expecting the same rules as next door.</strong> Kuwait bans cash at gold shops entirely and has no VAT (<a href="/guides/how-to-buy-gold-in-kuwait/">how to buy gold in Kuwait</a>); Qatar has no VAT and bars cash above QAR 50,000 (<a href="/guides/how-to-buy-gold-in-qatar/">how to buy gold in Qatar</a>).</li>
<li><strong>Forgetting the airport.</strong> There is no gram limit, but gold, gemstones and cash worth OMR 6,000 or more together must be declared to Oman Customs when you leave. See <a href="/guides/leaving-oman-with-gold/">leaving Oman with gold</a>.</li>
</ul>
<p>This guide explains how buying gold works in Oman. It is not legal, tax or investment advice and does not recommend any shop or product. Confirm current rules with the Ministry of Commerce, Industry and Investment Promotion and the Tax Authority before a large purchase.</p>''',
      faqs=[("Is there VAT on gold in Oman?", "Yes on jewellery: 5% on the gold value and the making charge together, under the VAT Law (Royal Decree No. 121/2020). Investment gold of at least 99% purity that is tradable on global bullion markets is zero-rated under Article 51(3) of the law and Article 88 of its Executive Regulations."),
            ("Can I pay cash for gold in Oman?", "Yes, below OMR 5,000. Under Ministerial Decision No. 425/2023, gold and precious metals dealers must take any transaction of OMR 5,000 or more by electronic payment, cheque or bank transfer."),
            ("Do I need ID to buy gold in Oman?", "Yes. The Ministry of Commerce, Industry and Investment Promotion has told jewellers to see the customer's personal ID for every purchase or sale of gold, precious metals and stones, under the anti-money laundering law. Carry your ID when you buy or sell."),
            ("What karats of gold are legal in Oman?", "The Precious Metals Control Law (Royal Decree No. 109/2000, Article 2) sets four gold standards: 24K (999), 22K (916), 21K (875) and 18K (750). Gold below these standards must be marked with its content in thousandths.")],
      tools=[("/gold-price/omr/", "Gold price in Oman"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("VAT on jewellery", "5%"), ("No cash from", "OMR 5,000"), ("Legal gold karats", "24, 22, 21, 18")],
      howto=_ob_steps, date="2026-12-27", cat="howto",
      sources=[("Royal Decree No. 109/2000 issuing the Precious Metals Control Law, Official Gazette No. 683 (qanoon.om text)", "https://qanoon.om/p/2000/rd2000109/"),
               ("Ministry of Commerce, Industry and Investment Promotion: Ministerial Decision No. 425/2023 regulating cash transactions of dealers in precious metals and gemstones, Official Gazette No. 1506 (qanoon.om text)", "https://qanoon.om/p/2023/mociip20230425/"),
               ("Ministry of Commerce, Industry and Investment Promotion: Over 1.5 tonnes of precious metals verified as Oman tightens market oversight, 15 November 2025", "https://tejarah.gov.om/en/media/news/iu0813g3xwdye9hi54yj6g1n"),
               ("Value Added Tax Law, Royal Decree No. 121/2020 (unofficial English translation)", "https://mzv.gov.cz/public/63/9e/8d/4173230_2535174_VAT_Law_un_official_English_Published.pdf"),
               ("Value Added Tax Executive Regulations, Tax Authority Decision No. 53/2021, Article 88 (unofficial English translation)", "https://mzv.gov.cz/public/aa/7/49/4259098_2607346_VAT_Regulation_unofficial_english_version.pdf"),
               ("Times of Oman: Omani ministry reminds precious metals traders of payment rules, 10 August 2026", "https://timesofoman.com/article/175459-omani-ministry-reminds-precious-metals-traders-of-payment-rules"),
               ("Oman Observer: Hidden trade: new curbs on proceeds from sales of bullion, precious stones, 15 August 2023", "https://www.omanobserver.om/article/1141476/business/economy/hidden-trade-new-curbs-on-proceeds-from-sales-of-bullion-precious-stones"),
               ("Times of Oman: Personal ID mandatory for purchase of gold, precious metals and stones: MOCIIP, 31 January 2022", "https://timesofoman.com/article/112673-personal-id-mandatory-for-purchase-of-gold-precious-metals-and-stones-mociip"),
               ("Oman Observer: ID card must for all gold buys, 5 February 2022", "https://www.omanobserver.om/article/1113769/oman/id-card-must-for-all-gold-buys"),
               ("Times of Oman: Unlicensed sale of precious stones, metals on social media prohibited in Oman, 29 April 2023", "https://timesofoman.com/article/130114-unlicensed-sale-of-precious-stones-metals-on-social-media-prohibited-in-oman"),
               ("Oman Observer: Buying gold? Here's how to make sure you're not overpaying, 11 June 2026", "https://www.omanobserver.om/article/1191074/business/buying-gold-heres-how-to-make-sure-youre-not-overpaying")])
