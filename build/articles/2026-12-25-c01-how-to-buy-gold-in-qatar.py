# A43, 25 Dec 2026 UTC (expansion-plan A43 queue item 16). Sources opened in this run: MoCI news 26 Oct 2025, MoCI DPMS page,
# MoCI Circular No. (3) of 2025, QNA 23 Jun 2022, Al Tamimi 28 Jul 2022, The Peninsula 27 Jul 2022 and 18 Sep 2016,
# Qatar Tribune 3 Dec, 4 Dec and 17 Sep 2026, Qatar Living 3 Dec 2026, Gulf Times 24 Nov 2026.
_qa_make = 120             # EXAMPLE making charge in QAR per gram: inside the QR 100 to 150 range Gulf Times reported on 24 Nov 2026
_qa_g22 = g(22, "QAR")

_qa_b_w = 25               # example: one 22K bangle of 25 g
_qa_b_gold = round(_qa_b_w * _qa_g22)
_qa_b_make = _qa_b_w * _qa_make
_qa_b_tot = _qa_b_gold + _qa_b_make

_qa_s_w = 120              # example: a 22K bridal set of 120 g
_qa_s_gold = round(_qa_s_w * _qa_g22)
_qa_s_make = _qa_s_w * _qa_make
_qa_s_tot = _qa_s_gold + _qa_s_make
_qa_s_line = (f"At this example price the set comes to QAR {_qa_s_tot:,}, above QAR 50,000, so the shop may not take it in cash: pay by card, "
              "bank transfer or cheque. Splitting the cash into smaller payments to stay under the line is itself penalised."
              if _qa_s_tot > 50000 else
              f"At this example price the set comes to QAR {_qa_s_tot:,}, just under QAR 50,000, so cash is still allowed; a little more weight "
              "or a higher gold price would put it over the line, and then the shop may not take cash.")
_qa_make_share = round(100 * _qa_make / (_qa_g22 + _qa_make))

_qa_steps = [
    ("Check the day's gold rate per gram", "Doha shops price gold per gram by karat, mostly 18 and 22 carat, and the rate moves every day with the world price because the riyal is pegged to the US dollar at 3.64."),
    ("Read the making charge on the tag", "Since December 2026 the Ministry of Commerce and Industry requires the making charge to be shown on the piece or at its display, and permanently on each item's tag."),
    ("Ask for the same charge as everyone else", "The declared making charge must apply to every customer. A shop may not quote you a higher charge than the tag."),
    ("Pay by card or transfer above QAR 50,000", "Cash is banned for precious metals, gemstones and jewellery when the payment is above QAR 50,000 (Law No. 4 of 2022). Expect the shop to identify you for large cash payments."),
    ("Get a dated invoice and keep it", "The invoice must show the item's type, weight, karat, price and making charge. You need it to sell the piece back, to complain, and at the airport if you leave with gold worth QAR 50,000 or more."),
]

guide("how-to-buy-gold-in-qatar", "How to Buy Gold in Qatar: Making Charges, Invoices, Cash", "How to buy gold in Qatar",
      "How to buy gold in Qatar: no VAT, the making charge tag rule of December 2026, what the invoice must show, the QAR 50,000 cash ban and a worked bill.",
      "bill", 8, live("QAR", "Qatar") + f'''
<p><strong>In Qatar you pay the day's gold rate per gram for the karat, plus a making charge, and no VAT. Since a Ministry of Commerce and Industry (MoCI) notice of 3 December 2026, every gold shop must show the making charge on each item's tag, charge it equally to every customer and give a dated invoice listing the item's type, weight, karat, price and making charge, with fines of up to QAR 1 million for shops that break the rule.</strong> Cash cannot be used for jewellery, gold or gemstones when the payment is above QAR 50,000 (Law No. 4 of 2022), so a large purchase is paid by card, transfer or cheque.</p>
<p>The live rate for each karat is on the <a href="/gold-price/qar/">gold price in Qatar</a> page, which also describes the two gold souqs in Doha. This guide covers what goes on the bill, what the law lets a shop charge, how to pay, and what to keep. The rules below were checked on 25 December 2026 against the ministry's own pages and dated reports of its notices.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _qa_steps)}</ol>

<h2>The rules a Qatari gold shop must follow</h2>
{tbl(["Rule", "What it means for you", "Source"], [
    ["Making charge shown on the piece or its display, and permanently on the item's tag", "You can see the charge before you ask; a missing tag is a violation", "MoCI notice, 3 December 2026 (Qatar Tribune, Qatar Living)"],
    ["Same declared making charge for every customer", "Haggling down is allowed; being charged more than the tag is not", "Consumer Protection Law No. 8 of 2008, Art. 8, as applied in the 3 December 2026 notice"],
    ["Dated invoice with type, weight, karat, price and making charge", "Everything you need to check the bill and resell later", "MoCI notice, 3 December 2026"],
    ["Fines for breaking the making charge and invoice rules", "Up to QAR 1 million, under Art. 18 of the same law", "Qatar Tribune and Qatar Living, 3 December 2026"],
    ["No hiding stock or refusing to sell to push prices, and no price above the advertised one", "A shop that says it has no gold while it holds stock can be reported", "Law No. 8 of 2008, Art. 10; MoCI, 26 October 2025"],
    ["No cash above QAR 50,000 for precious metals, gemstones and jewellery", "Card, bank transfer or cheque for large purchases", "Law No. 4 of 2022; Council of Ministers Decision No. 10 of 2022"],
    ["No VAT or sales tax", "The bill has no tax line", "PwC Worldwide Tax Summaries, reviewed 17 September 2026, as cited on our Qatar price page"],
], "Rules for buying gold in Qatar, as of 25 December 2026")}
<p>The ministry said its inspection campaigns would start two weeks after the 3 December 2026 notice. It had already acted under Article 10 the year before: on 26 October 2025 it reported that an inspection of about 94 gold shops found nine that were hiding gold from display and holding back sales to influence prices, and that legal measures had been started against them. Complaints go to the MoCI call centre on 16001.</p>

<h2>How high can the making charge be?</h2>
<p>There is no legal ceiling. On 24 November 2026 the Gulf Times reported making charges in Doha of QR 100 to QR 120 a gram, reaching QR 150 a gram at some shops, and quoted lawyer Maryam Fadl: such charges "are not, in themselves, a legal violation" as long as they are disclosed and the shop does not charge more than it declared. The same report notes that making charges are generally not paid back when jewellery is resold, so they are a cost you do not recover. At the example rate on this page a charge of QR {_qa_make} a gram is about {_qa_make_share}% of what you pay for a gram of 22 carat jewellery. Our guide to <a href="/guides/gold-making-charges-explained/">gold making charges</a> explains how to compare shops on this line.</p>
<p>The invoice format is older than the 2026 notice. In June 2016 the then Ministry of Economy and Commerce issued a decision regulating gold sales, and from 19 September 2016 shops had to use a new invoice showing the making charges, the unit price without them, the quantity of pure gold and the price of gold per gram on the day, plus the buyer's ID or passport number and the value of any stones (The Peninsula, 18 September 2016). The Gulf Times (24 November 2026) cites Circular No. 4 of 2016 on the sale of gold, jewellery and precious metals as the rule that the making charge must be listed separately.</p>

<h2>Worked example: two bills in Doha</h2>
{EX}
{tbl(["Line on the invoice", "One 22K bangle, 25 g", "22K bridal set, 120 g"], [
    ["Gold at the example 22K rate per gram", f"QAR {_qa_b_gold:,}", f"QAR {_qa_s_gold:,}"],
    [f"Making charge, QR {_qa_make} a gram (example)", f"QAR {_qa_b_make:,}", f"QAR {_qa_s_make:,}"],
    ["VAT", "None", "None"],
    ["Total", f"QAR {_qa_b_tot:,}", f"QAR {_qa_s_tot:,}"],
], "Worked example: bills for 22 carat gold jewellery in Qatar at an example price and making charge")}
<p>The bangle can be paid in cash. {_qa_s_line} Check any bill the same way: weight times the day's rate for the karat, plus weight times the making charge on the tag. The <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> does the arithmetic.</p>

<h2>Paying: the QAR 50,000 cash ban</h2>
<p>Law No. 4 of 2022 regulating the use of cash in transactions was issued by the Amir on 23 June 2022 (QNA) and published in Official Gazette No. 7 on 3 July 2022, with six months for businesses to comply (Al Tamimi, 28 July 2022). Council of Ministers Decision No. 10 of 2022 lists the trades where cash may not be used for payments above QAR 50,000. They include "all precious metals, gemstones and jewellery", next to property, vehicles, boats and livestock (Qatar Central Bank, reported by The Peninsula on 27 July 2022). Splitting a payment into smaller cash amounts to avoid the limit can bring a penalty of up to 60% of the cash paid, according to Al Tamimi.</p>
<p>Gold shops are also supervised for money laundering. The ministry's page for dealers in precious metals or stones says they must carry out customer checks "whenever they participate in cash transactions equal to or exceeding" QAR 50,000. MoCI Circular No. (3) of 2025 applies the same line to gold shop gift vouchers: no cash above QAR 50,000, sanctions screening of every buyer, and identity checks on cash purchases of QAR 50,000 or more. So bring your Qatar ID or passport for a large purchase, and expect questions about the source of the money.</p>

<h2>Hallmarks and purity</h2>
<p>Gold is still governed by Law No. 4 of 1978 on the control, inspection and hallmarking of precious metals. On 17 September 2026 the Cabinet approved a draft law on precious metals and gemstones to replace it, prepared by the ministry with the Qatar General Organisation for Standards and Metrology, whose supervisory role it strengthens, and sent it to the Shura Council (QNA via Qatar Tribune). It was not in force when this guide was written. Until it is, check that the karat is stamped on the piece and written on the invoice, and read <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> before buying from anyone without a shop.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Taking the per gram rate as the price.</strong> The board rate is the gold only. The making charge, often QR 100 or more a gram, is added on top.</li>
<li><strong>Accepting a quote that differs from the tag.</strong> The declared making charge applies to every customer. Point to the tag and, if needed, call 16001.</li>
<li><strong>Leaving without a full invoice.</strong> A slip with only a total does not meet the rule. You need type, weight, karat, price, making charge and the date.</li>
<li><strong>Carrying a bag of cash for a wedding set.</strong> Above QAR 50,000 the shop is not allowed to take cash, and splitting the payment is penalised.</li>
<li><strong>Expecting the making charge back when you sell.</strong> Shops buying back jewellery pay for the gold, not the workmanship, so a high charge is money spent.</li>
<li><strong>Forgetting the airport.</strong> Gold, precious stones and cash worth QAR 50,000 or more must be declared when you leave or enter Qatar. See <a href="/guides/leaving-qatar-with-gold/">leaving Qatar with gold</a>.</li>
</ul>
<p>This guide explains how buying gold works in Qatar. It is not legal, tax or investment advice and does not recommend any shop or product. Rules change, so confirm them with the Ministry of Commerce and Industry before a large purchase.</p>''',
      faqs=[("Is there VAT on gold in Qatar?", "No. Qatar has no VAT or sales tax, according to PwC Worldwide Tax Summaries (reviewed 17 September 2026). A shop bill is the gold value plus the making charge."),
            ("Is there a limit on making charges in Qatar?", "No numerical limit. Since a Ministry of Commerce and Industry notice of 3 December 2026 the charge must be on each item's tag and the same for every customer; shops that break the rule face fines of up to QAR 1 million. Doha charges of QR 100 to 150 a gram were reported in November 2026."),
            ("Can I pay cash for gold in Qatar?", "Yes, up to QAR 50,000. Above that, Law No. 4 of 2022 and Council of Ministers Decision No. 10 of 2022 ban cash for precious metals, gemstones and jewellery, so pay by card, bank transfer or cheque."),
            ("What must a gold invoice in Qatar show?", "The date, the item's type, weight, karat, price and making charge, under the Ministry of Commerce and Industry notice of 3 December 2026.")],
      tools=[("/gold-price/qar/", "Gold price in Qatar"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("VAT", "None"), ("Cash limit", "QAR 50,000"), ("Shop fines", "Up to QAR 1 million")],
      howto=_qa_steps, date="2026-12-25", cat="howto",
      sources=[("Ministry of Commerce and Industry, Qatar: MoCI detects nine gold shops concealing products and withholding sales to influence pricing, 26 October 2025", "https://www.moci.gov.qa/en/moci-news/single-news/?id=340"),
               ("Ministry of Commerce and Industry, Qatar: Dealers in Precious Metals or Stones (DPMS), AML/CFT supervised entities", "https://www.moci.gov.qa/en/about-the-ministry/anti-money-laundering-and-terrorism-financing/supervised-entities/dealers-in-precious-metals-or-stones-dpms/"),
               ("Ministry of Commerce and Industry, Qatar: Circular No. (3) of 2025 on gift voucher purchases from dealers in precious metals or precious stones", "https://www.moci.gov.qa/wp-content/uploads/2026/05/Circular-No-3-of-2025.pdf"),
               ("Qatar Tribune: MoCI warns gold merchants of QR1 mn fine for misrepresenting making charges, 3 December 2026", "https://www.qatar-tribune.com/article/267834/latest-news/moci-warns-gold-merchants-of-qr1-mn-fine-for-misrepresenting-making-charges"),
               ("Qatar Living: MoCI announces upcoming gold shop inspections, with fines of up to QAR 1 million, 3 December 2026", "https://www.qatarliving.com/en/article/moci-announces-upcoming-gold-shop-inspections-with-fines-of-up-to-qar-1-million"),
               ("Qatar Tribune: Gold shops face fines up to QR1 mn for manipulating making charges, 4 December 2026", "https://www.qatar-tribune.com/article/267891/front/gold-shops-face-fines-up-to-qr1-mn-for-manipulating-making-charges"),
               ("Gulf Times: High making charges deny buyers profits when gold rates drop, 24 November 2026", "https://www.gulf-times.com/article/738903/business/high-making-charges-deny-buyers-profits-when-gold-rates-drop"),
               ("Qatar News Agency: HH the Amir issues law regulating use of cash in transactions, 23 June 2022", "https://www.qna.org.qa/en/News-Area/News/2022-06/23/0028-hh-the-amir-issues-law-regulating-use-of-cash-in-transactions"),
               ("Al Tamimi and Co: Regulating the use of cash in transactions in Qatar, 28 July 2022", "https://www.tamimi.com/news/regulating-the-use-of-cash-in-transactions-in-qatar-2"),
               ("The Peninsula: Use of cash prohibited in certain transactions: Qatar Central Bank, 27 July 2022", "https://thepeninsulaqatar.com/article/27/07/2022/use-of-cash-prohibited-in-certain-transactions-qatar-central-bank"),
               ("The Peninsula: New sales invoice for gold likely from tomorrow, 18 September 2016", "https://thepeninsulaqatar.com/article/18/09/2016/New-sales-invoice-for-gold-likely-from-tomorrow"),
               ("Qatar Tribune (QNA): Cabinet okays draft law on precious metals, gemstones, 17 September 2026", "https://www.qatar-tribune.com/article/254293/front/cabinet-okays-draft-law-on-precious-metals-gemstones")])
