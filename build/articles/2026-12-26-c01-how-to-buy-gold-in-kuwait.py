# A43, 26 Dec 2026 UTC (expansion-plan A43 queue item 17). Sources opened in this run: MoCI Annual Report 2021 (official PDF),
# Arab Times 2 Nov 2025, 9 Nov 2025, 3 Dec 2026, 7 Dec 2026, 14 Dec 2026; Times Kuwait 2 Nov 2025; Wefaq Law 6 Sep 2026 and 14 Dec 2026;
# Al Jarida 1 Sep 2026; Kuwait Times (KUNA) 1 Sep 2026 and 14 Dec 2026; Gulf News 15 Dec 2026; Indians in Kuwait 4 Dec 2026; kwt.one 5 Dec 2026.
_kw_g21 = g(21, "KWD")

_kw_b_w = 20               # example: a plain 21K bracelet of 20 g
_kw_b_make = 1.5           # EXAMPLE making charge KWD per gram: inside the 650 fils to KD 1.65 range reported for simple rings and bracelets (Arab Times, 7 Dec 2026)
_kw_b_gold = round(_kw_b_w * _kw_g21, 3)
_kw_b_mk = round(_kw_b_w * _kw_b_make, 3)
_kw_b_tot = round(_kw_b_gold + _kw_b_mk, 3)

_kw_n_w = 30               # example: an ornate 21K necklace of 30 g
_kw_n_make = 5.0           # EXAMPLE making charge KWD per gram: inside the KD 3.3 to KD 6.5 range reported for ornate pieces
_kw_n_gold = round(_kw_n_w * _kw_g21, 3)
_kw_n_mk = round(_kw_n_w * _kw_n_make, 3)
_kw_n_tot = round(_kw_n_gold + _kw_n_mk, 3)
_kw_n_share = round(100 * _kw_n_mk / _kw_n_tot)
_kw_b_share = round(100 * _kw_b_mk / _kw_b_tot)
_kw_docs = ("Its total is above KD 3,000, so under the anti-money laundering rules reported for Decision No. 172 of 2026 the shop has to keep transaction documents for the sale: expect it to take your Civil ID or passport details."
            if _kw_n_tot > 3000 else
            "Its total is under KD 3,000; above that line the anti-money laundering rules reported for Decision No. 172 of 2026 require the shop to keep transaction documents for the sale.")


def _kd(x):
    return f"KD {x:,.3f}"


_kw_steps = [
    ("Check the day's rate for the karat", "Kuwaiti shops price gold per gram by karat, most often 21 and 22 carat, and must show live international gold prices on electronic screens under Ministry of Commerce and Industry instructions."),
    ("Find the ministry stamp", "Every piece offered for sale must carry the ministry's purity stamp, usually inside the piece. Unstamped gold is confiscated in inspections."),
    ("Read the making charge before the till", "The charge must be shown on the piece or its display before it is offered for sale, and the shop must explain how it was calculated. In December 2026 inspectors cited 17 shops in Souq Al-Mubarakiya for hiding or manipulating it."),
    ("Pay without cash", "Gold, precious metals and precious stones traders may not accept cash at all, whatever the amount. Pay by debit or credit card or bank transfer."),
    ("Keep the itemised invoice", "Ask for weight, karat, gold rate and making charge as separate lines. Shops must keep invoices showing the value and how it was paid, and large sales also carry identity checks."),
]

guide("how-to-buy-gold-in-kuwait", "How to Buy Gold in Kuwait: Cash Ban, Stamps, Making Charges", "How to buy gold in Kuwait",
      "How to buy gold in Kuwait: no VAT, the full cash ban for gold shops, making charges by type of piece, the ministry stamp, ID checks and a worked 21K bill.",
      "bill", 8, live("KWD", "Kuwait") + f'''
<p><strong>In Kuwait you pay the day's gold rate per gram for the karat plus a making charge, with no VAT, and you cannot pay in cash: Ministry of Commerce and Industry (MoCI) rules bar gold, precious metals and precious stones traders from accepting cash in full or in part, whatever the amount, so you pay by card or bank transfer.</strong> Every piece must carry the ministry's purity stamp, and since early December 2026 inspectors have been citing shops that do not show the making charge before the sale.</p>
<p>The live rate for each karat, in dinars to the nearest 10 fils, is on the <a href="/gold-price/kwd/">gold price in Kuwait</a> page, which also covers Souq Al-Mubarakiya. This guide covers how to pay, what a shop must show you, what making charges look like by type of piece, and what the stamp means. The rules were checked on 26 December 2026 against the ministry's annual report and dated reports of its decisions.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _kw_steps)}</ol>

<h2>The rules a Kuwaiti gold shop must follow</h2>
{tbl(["Rule", "What it means for you", "Source"], [
    ["No cash, in full or in part, for gold, precious metals and precious stones", "Card or bank transfer only, even for a small ring", "Ministerial Decision No. 220 of 2026, Art. 2 (Arab Times, Gulf News, 14 and 15 December 2026)"],
    ["Linked invoices count as one transaction", "Splitting a purchase into several bills does not make cash allowed", "Decision No. 220 of 2026, Arts. 1 and 3"],
    ["Invoices record the value, the payment method and the payment reference", "Your invoice is also the shop's proof that it took no cash", "Decision No. 220 of 2026, Art. 7"],
    ["Customer and beneficial owner checks before a transaction; transaction documents for deals above KD 3,000", "Bring your Civil ID or passport for a large purchase", "Ministerial Decision No. 172 of 2026 (Al Jarida, Kuwait Times, Wefaq Law)"],
    ["Making charge and trade details shown on the piece before it is offered for sale", "You should not first hear the charge at the till", "MoCI Consumer Protection inspections, 3 and 4 December 2026"],
    ["Live international gold prices on electronic screens", "Compare the screen with the per gram rate on the bill", "MoCI instructions, reported by Arab Times, 7 December 2026"],
    ["Ministry purity stamp on every piece for sale", "Do not buy unstamped gold", "Resolution No. 114 of 2021; Decree No. 23 of 1980 on precious metals and stones"],
    ["No VAT", "The bill has no tax line", "Arab Times, 11 April 2025, as cited on our Kuwait price page"],
], "Rules for buying gold in Kuwait, as of 26 December 2026")}

<h2>Paying: why cash is out for gold</h2>
<p>The ban has been built up in three steps. <strong>Ministerial Resolution No. 182 of 2025</strong>, reported on 2 November 2025, told every company supervised by the ministry in gold, precious stones and precious metals to stop using cash in contracts and transactions and to take only non-cash payment methods approved by the Central Bank of Kuwait, on pain of closure and referral to investigators (Arab Times; Times Kuwait, citing Al-Rai). <strong>Ministerial Decision No. 172 of 2026</strong>, issued by Commerce Minister Osama Boodai on 31 August 2026 and published in Kuwait Al-Youm on 6 September 2026, replaced the 2016 anti-money laundering rules for the gold trade; Article 12 bans cash in the sale or purchase of gold and precious metals (Wefaq Law, 6 September 2026).</p>
<p><strong>Ministerial Decision No. 220 of 2026</strong>, dated 9 December 2026 and announced by the ministry on 14 December 2026, brought every cash rule into one text. Its Article 2 bars gold and precious metals traders from accepting or collecting cash "either in full or in part", with no ceiling, while other trades get limits such as KD 200 for supermarkets and KD 10 for pharmacies (Arab Times). Its Article 9 repeals Resolution 182 of 2025. The 30 day grace period in Article 10 is for newly covered trades such as electronics shops and garages; it does not apply to bans already in force, so it does not apply to gold. Article 5 lists the accepted methods: bank transfer, debit and credit cards, card terminals and other methods approved by the Central Bank of Kuwait, paid from the customer's account. A shop that breaks the rule can be closed by order of the minister (Article 8).</p>
<p>Gold shops are also watched for money laundering. In the ministry's 2021 annual report its anti-money laundering office recorded 1,386 checks in the jewellery sector, with 449 violations. Under Decision 172 a dealer must verify every customer and beneficial owner, apply stronger checks to politically exposed persons, keep records for five years and report suspicious deals to the Kuwait Financial Intelligence Unit within two business days, without telling the customer (Wefaq Law). Questions about where the money came from are part of the process, not an accusation.</p>

<h2>How much is the making charge in Kuwait?</h2>
<p>No law fixes a ceiling. What the law requires is disclosure. On 3 and 4 December 2026 the ministry said a Capital Governorate inspection team led by Faisal Al-Ansari had cited 17 gold shops in Souq Al-Mubarakiya for manipulating making charges and showing pieces without clear trade information, and referred them to the Commercial Prosecution. The campaign followed complaints of charges reportedly above KD 15 a gram (Arab Times; Indians in Kuwait; kwt.one, citing the ministry's statement to KUNA). Market workers then gave Al-Rai these typical ranges per gram, reported by the Arab Times on 7 December 2026:</p>
{tbl(["Type of piece", "Making charge per gram (market estimate)"], [
    ["Bullion and investment coins", "0 to 250 fils"],
    ["Simple rings and bracelets", "650 fils to KD 1.65"],
    ["Ordinary chains and necklaces", "KD 1 to KD 2"],
    ["Medium designs", "KD 1.65 to KD 3.7"],
    ["Ornate or complex pieces", "KD 3.3 to KD 6.5"],
    ["Imported or well-known brands", "KD 6.5 to KD 16.5, some items up to KD 35"],
], "Making charges per gram in Kuwait by type of piece, market estimates reported 7 December 2026")}
<p>The same report says shops that do not clearly show the making charge, or cannot explain how it was worked out for a piece, face immediate violations. A brand piece can carry a making charge larger than the gold in it, so compare the charge, not only the rate. Our guide to <a href="/guides/gold-making-charges-explained/">gold making charges</a> explains how to compare shops on this line.</p>

<h2>Worked example: two bills in Kuwait City</h2>
{EX}
{tbl(["Line on the invoice", "Plain 21K bracelet, 20 g", "Ornate 21K necklace, 30 g"], [
    ["Gold at the example 21K rate per gram", _kd(_kw_b_gold), _kd(_kw_n_gold)],
    ["Making charge per gram (example)", f"KD {_kw_b_make:.3f}", f"KD {_kw_n_make:.3f}"],
    ["Making charge", _kd(_kw_b_mk), _kd(_kw_n_mk)],
    ["VAT", "None", "None"],
    ["Total", _kd(_kw_b_tot), _kd(_kw_n_tot)],
    ["How to pay", "Card or transfer (no cash)", "Card or transfer (no cash)"],
], "Worked example: bills for 21 carat gold jewellery in Kuwait at an example price and making charge")}
<p>The making charge is about {_kw_b_share}% of the bracelet's bill and about {_kw_n_share}% of the necklace's. {_kw_docs} Check any bill the same way: weight times the day's rate for the karat, plus weight times the making charge per gram. The <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> does the arithmetic.</p>

<h2>The ministry stamp</h2>
<p>Kuwait's control of gold rests on Decree No. 23 of 1980 on the supervision and control of precious metals and stones, which the ministry lists among the laws its consumer protection work applies. The ministry's precious metals department tests gold and stamps the purity on it, and the current stamp design dates from Resolution No. 114 of 2021. Volumes are large: in its 2021 annual report the ministry recorded gold stamping fees of KD 1,729,755.600, up about 161% from KD 662,128.650 in 2020, and by weight it stamped about 2.8 times as much 21 carat gold as 22 carat. That is why most Kuwaiti jewellery is 21 carat, 87.5% gold, while 22 carat is 91.7%. Check that the stamp and the karat on the invoice agree, and read <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> before buying from anyone without a shop.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Bringing cash.</strong> A gold shop may not take cash for any part of the price, so arrive with a card that has the limit for the purchase, or arrange a transfer.</li>
<li><strong>Taking the screen rate as the price.</strong> The screen shows the gold only. The making charge, from a few hundred fils to many dinars a gram, is added on top.</li>
<li><strong>Hearing the making charge only at the till.</strong> The charge should be on the piece or its display. If it is not, or the shop cannot explain it, complain to the Ministry of Commerce and Industry.</li>
<li><strong>Buying a brand piece and expecting its value back.</strong> Shops buying back jewellery pay for the gold, so a making charge of KD 6.5 or more a gram is money you do not recover.</li>
<li><strong>Splitting a big purchase into small bills.</strong> Linked invoices count as one transaction, and splitting does not avoid identity checks either.</li>
<li><strong>Comparing 21K and 22K rates as if they were the same gold.</strong> 21 carat holds 87.5% gold, 22 carat 91.7%; compare per gram of pure gold, as in our <a href="/guides/how-to-buy-gold-in-qatar/">Qatar buying guide</a>, where 22 carat is the usual karat.</li>
</ul>
<p>This guide explains how buying gold works in Kuwait. It is not legal, tax or investment advice and does not recommend any shop or product. Rules change often in Kuwait, so confirm them with the Ministry of Commerce and Industry before a large purchase.</p>''',
      faqs=[("Can I pay cash for gold in Kuwait?", "No. Under Ministerial Decision No. 220 of 2026, Article 2, gold, precious metals and precious stones traders may not accept cash in full or in part, whatever the amount. Pay by debit or credit card or bank transfer. The ban on cash in gold sales was already in force under Decision No. 172 of 2026 and, before that, Resolution No. 182 of 2025."),
            ("Is there a limit on making charges in Kuwait?", "No numerical limit, but the charge must be shown on the piece before it is offered for sale. In December 2026 the Ministry of Commerce and Industry cited 17 Souq Al-Mubarakiya shops for manipulating making charges. Market estimates run from 650 fils a gram for simple pieces to KD 16.5 or more for brands."),
            ("Is there VAT on gold in Kuwait?", "No. Kuwait has no VAT, so a gold bill is the gold value plus the making charge."),
            ("Do I need ID to buy gold in Kuwait?", "For a large purchase, yes. Decision No. 172 of 2026 requires gold dealers to verify customers before a transaction and to keep transaction documents for deals above KD 3,000, so bring your Civil ID or passport.")],
      tools=[("/gold-price/kwd/", "Gold price in Kuwait"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("VAT", "None"), ("Cash at gold shops", "Not accepted"), ("Dealer documents", "Deals above KD 3,000")],
      howto=_kw_steps, date="2026-12-26", cat="howto",
      sources=[("Ministry of Commerce and Industry, Kuwait: Annual Report 2021 (Planning and Research Department)", "https://mocidata.s3.amazonaws.com/media/filer_public/7c/4a/7c4a603c-9d19-4218-a271-b6748e0711a7/2021_ltqryr_lsnwy_english.pdf"),
               ("Arab Times: KD 10 is all you can pay in cash, here are Kuwait's new business rules (Ministerial Decision No. 220 of 2026), 14 December 2026", "https://www.arabtimesonline.com/news/kd-10-is-all-you-can-pay-in-cash-here-are-kuwaits-new-business-rules/"),
               ("Gulf News: Kuwait bans cash payments for online purchases and eight business activities, 15 December 2026", "https://gulfnews.com/world/gulf/kuwait/kuwait-bans-cash-payments-for-online-purchases-eight-business-activities-1.500784043"),
               ("Kuwait Times: Cash payment ban on online orders, limits for other businesses, 14 December 2026", "https://kuwaittimes.com/article/55565/kuwait/other-news/cash-payment-ban-on-online-orders-limits-for-other-businesses/"),
               ("Wefaq Law: Kuwait cash payment ban 2026, what Ministerial Decision 220 means, 14 December 2026", "https://www.wefaqlaw.com/en/blog/kuwait-cash-payment-ban-2026-what-ministerial-decision-220-means-for-shops-online-sellers-contractors-and-property-managers"),
               ("Wefaq Law: Kuwait bans cash and tightens anti-money laundering rules for gold dealers and real estate brokers (Decisions 172 and 173 of 2026), 6 September 2026", "https://www.wefaqlaw.com/en/news/kuwait-bans-cash-and-tightens-anti-money-laundering-rules-for-gold-dealers-and-real-estate-brokers"),
               ("Al Jarida: Commerce minister issues two decisions on anti-money laundering in the gold and real estate sectors, 1 September 2026", "https://www.aljarida.com/article/143118"),
               ("Kuwait Times (KUNA): New rules for gold, real estate sectors, 1 September 2026", "https://kuwaittimes.com/article/49051/kuwait/other-news/new-rules-for-gold-real-estate-sectors/"),
               ("Arab Times: No more buying gold or jewelry in cash in Kuwait (Resolution No. 182 of 2025), 2 November 2025", "https://www.arabtimesonline.com/news/no-more-buying-gold-or-jewelry-in-cash-in-kuwait/"),
               ("Times Kuwait: Commerce Ministry bans cash transactions in gold and precious metals trade, 2 November 2025", "https://timeskuwait.com/commerce-ministry-bans-cash-transactions-in-gold-and-precious-metals-trade/"),
               ("Arab Times: 17 gold shops in Kuwait found manipulating workmanship fees, 3 December 2026", "https://www.arabtimesonline.com/news/17-gold-shop-in-kuwait-found-manipulating-workmanship-fees/"),
               ("Indians in Kuwait: 17 gold shops issued violations over excessive making charges, 4 December 2026", "https://www.indiansinkuwait.com/news/17-Gold-Shops-Issued-Violations-Over-Excessive-Making-Charges-Exceeding-KD-15-Per-Gram"),
               ("kwt.one: Kuwait fines 17 Mubarakiya gold shops over hidden making charges, 5 December 2026", "https://kwt.one/en/gold-making-charges/"),
               ("Arab Times: Same gold price, different bill: making charges reach KD35 in Kuwait, 7 December 2026", "https://www.arabtimesonline.com/news/same-gold-price-different-bill-making-charges-reach-kd35-in-kuwait/")])
