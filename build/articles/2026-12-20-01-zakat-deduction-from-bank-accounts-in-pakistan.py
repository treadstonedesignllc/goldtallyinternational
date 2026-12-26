_pk_nisab = {"1447": 503529, "1446": 179689}
_ord_ag, _ord_au = 612.32, 87.48
_pk_fx = g(24, "PKR") / g(24)
_pk_ag_g = SILVER / OZT * _pk_fx
_pk_au_g = g(24, "PKR")
_pk_silver_nisab = _ord_ag * _pk_ag_g
_pk_gold_nisab = _ord_au * _pk_au_g
_pk_jew_g = 10 * TOLA
_pk_jew_pure = _pk_jew_g * 0.9167
_pk_jew_val = _pk_jew_pure * _pk_au_g
_pk_cash = 300000
_pk_total = _pk_jew_val + _pk_cash
_pk_big = 600000


def _rs(v):
    return money(v, "PKR", 0)


guide("zakat-deduction-from-bank-accounts-in-pakistan", "Zakat Nisab in Pakistan: Bank Deduction Limit and 2.5%",
      "Zakat nisab Pakistan",
      "Pakistan's zakat nisab for bank deduction was Rs 503,529 in Ramadan 1447 (2026). Which accounts lose 2.5%, the 1446 figure, CZ-50 and the gold nisab.",
      "zakat", 8, EX + f'''
<p><strong>Pakistan's official zakat nisab for deduction at source in Ramadan 1447 (February 2026) was Rs 503,529: savings, profit and loss sharing (PLS) and similar bank accounts holding that amount or more on the first day of Ramadan had zakat deducted by the bank.</strong> The Administrator General Zakat notified the figure, and the Ministry of Poverty Alleviation and Social Safety sent it to the State Bank of Pakistan on 16 February 2026. A year earlier, for Ramadan 1446 (March 2025), the figure was Rs 179,689.</p>
<p>The figure for Ramadan 1448 (early 2027) had not been notified when this page was written. It is usually notified a few days before the first of Ramadan, and this page will carry it once the Ministry publishes it. This official cash limit is not the same thing as the personal nisab you use to work out zakat on your own gold, which is explained further down.</p>

<h2>Zakat nisab in Pakistan by year</h2>
{tbl(["Ramadan", "Nisab for bank deduction", "Notified", "Deduction date given in the notification"], [
    ["1447 AH (2026)", _rs(_pk_nisab["1447"]), "16 February 2026", "19 or 20 February 2026, subject to the moon"],
    ["1446 AH (2025)", _rs(_pk_nisab["1446"]), "26 February 2025", "1 or 2 March 2025, subject to the moon"],
], "Pakistan's official zakat nisab for deduction from bank accounts")}
<p>The jump of {_rs(_pk_nisab["1447"] - _pk_nisab["1446"])} in one year follows the price of silver. The Zakat and Ushr Ordinance 1980 defines the nisab as 612.32 grams of silver, or cash, gold or trade goods of that value, as notified by the Administrator General for each zakat year. Dividing the notified figures by 612.32 gives about Rs {_pk_nisab["1447"] / _ord_ag:,.0f} a gram of silver for 1447 and Rs {_pk_nisab["1446"] / _ord_ag:,.0f} a gram for 1446. That is our arithmetic: the notifications state only the rupee amount, not the silver price used. 612.32 grams is 52.5 tola (one tola is 11.6638 grams, see <a href="/guides/tola-to-grams/">tola to grams</a>).</p>

<h2>Which bank accounts have zakat deducted?</h2>
<p>The 2026 notification covers "Saving Bank Accounts, Profit and Loss Sharing Accounts and other similar accounts" with a credit balance of the nisab or more. The State Bank's circular letter of 17 February 2026 lists them under asset code 101. If the balance on the first day of Ramadan is below the nisab, nothing is deducted.</p>
{tbl(["Point", "Rule", "Where it is set"], [
    ["Accounts", "Savings, PLS and similar accounts (asset code 101)", "Ministry notification, 16 Feb 2026; SBP circular letter 3 of 2026"],
    ["Threshold", "Balance of the notified nisab or more", "Ordinance First Schedule, footnote; notification"],
    ["Rate", "2.5% of the amount in the account at the start of the valuation date", "Ordinance First Schedule, serial 1"],
    ["Valuation date", "First day of the zakat year, which is 1 Ramadan", "Ordinance section 2; notification"],
    ["Who deducts", "The bank keeping the account", "Ordinance First Schedule, serial 1"],
    ["Where the money goes", "Central Zakat Account CZ-08 at the State Bank of Pakistan", "Ministry notification"],
], "How zakat is deducted at source from bank accounts in Pakistan")}
<p>The 2.5% is charged on the whole balance, not only on the part above the nisab. The First Schedule of the Ordinance sets the rate as 2.5% of the amount standing to the credit of the account at the start of the valuation date. The Ministry's instructions to banks ask them to report the exemptions they grant, naming non-Muslims, non-Pakistanis and people who are not sahib-e-nisab under their fiqh.</p>

<h2>How the deduction works on two example accounts</h2>
<p>These use the 1447 nisab of {_rs(_pk_nisab["1447"])}. Balances are <strong>examples</strong>.</p>
{tbl(["Account on 1 Ramadan", "At or above the nisab?", "Deducted by the bank"], [
    [f"Savings account, {_rs(_pk_cash)}", "No", "Nothing"],
    [f"Savings account, {_rs(_pk_big)}", "Yes", f"{_rs(_pk_big)} x 2.5% = {_rs(_pk_big * 0.025)}"],
], "Example zakat deductions at source")}
<p>An account just below the limit pays nothing, while one just above it pays 2.5% of everything in it. The Ordinance applies the charge to Muslim citizens of Pakistan; refunds are provided for a person who proves to the authorities that they are not a Muslim.</p>

<h2>Bank nisab and gold nisab: not the same test</h2>
<p>The bank figure decides only whether one account is deducted at source. Zakat as a religious duty is worked out on all your zakatable wealth together: gold, silver, cash at home, every bank account and trade goods. The Ordinance itself gives a separate gold figure: a person whose zakatable assets are only gold uses 87.48 grams of gold (7.5 tola). Many zakat bodies outside Pakistan use 85 grams of pure gold; our guide to <a href="/guides/zakat-on-gold-explained/">zakat on gold</a> sets out both and where the schools differ.</p>
{tbl(["Test", "Figure", "Example value", "What it decides"], [
    ["Official bank nisab, 1447", "Notified rupee amount", _rs(_pk_nisab["1447"]), "Whether one savings or PLS account is deducted"],
    ["Silver nisab (Ordinance)", "612.32 g of silver (52.5 tola)", _rs(_pk_silver_nisab), "Whether cash and mixed wealth reach the nisab"],
    ["Gold nisab (Ordinance)", "87.48 g of gold (7.5 tola)", _rs(_pk_gold_nisab), "Whether gold held on its own reaches the nisab"],
], "Official bank nisab compared with the personal silver and gold nisab")}
<p>Example values use an example silver price of {_rs(_pk_ag_g)} a gram and an example 24K gold price of {_rs(_pk_au_g)} a gram (about {_rs(_pk_au_g * TOLA)} a tola). Your own values change with the day's rate: see the <a href="/gold-price/pkr/">gold price in Pakistan</a> and the <a href="/silver-price/pkr/">silver price in Pakistan</a>, both per tola and per gram.</p>

<h2>Worked example: a gold holder in Pakistan</h2>
<p>All prices are <strong>examples</strong>. A woman owns 10 tola of 22K jewellery that she keeps rather than wears (scholars differ on worn jewellery) and has {_rs(_pk_cash)} in a savings account. She has held this for a lunar year.</p>
{tbl(["Step", "Working", "Result"], [
    ["Jewellery weight", "10 tola x 11.6638 g", f"{_pk_jew_g:,.1f} g"],
    ["Pure gold", f"{_pk_jew_g:,.1f} g x 0.9167", f"{_pk_jew_pure:,.1f} g"],
    ["Value of pure gold", f"{_pk_jew_pure:,.1f} g x {_rs(_pk_au_g)}", _rs(_pk_jew_val)],
    ["Add savings", f"{_rs(_pk_jew_val)} + {_rs(_pk_cash)}", _rs(_pk_total)],
    ["Above the silver nisab?", f"{_rs(_pk_total)} against {_rs(_pk_silver_nisab)}", "Yes"],
    ["Zakat due at 2.5%", f"{_rs(_pk_total)} x 0.025", _rs(_pk_total * 0.025)],
    ["Deducted by the bank", f"{_rs(_pk_cash)} is below {_rs(_pk_nisab['1447'])}", "Nothing"],
], "Example zakat on gold and savings in Pakistan")}
<p>The bank takes nothing here, yet she still owes zakat on her gold and savings, which she pays herself. If a bank has deducted zakat from your own account, ask a scholar whether and how that deduction counts against what you owe. The <a href="/tools/zakat-on-gold-calculator/">zakat on gold calculator</a> does these steps with the gold or silver nisab, and the <a href="/guides/how-to-pay-zakat-on-gold-step-by-step/">step by step guide to paying zakat</a> covers choosing a zakat date. Silver held as well is weighed by its pure content, as in <a href="/guides/zakat-on-silver/">zakat on silver</a>.</p>

<h2>How do I stop zakat deduction from my account?</h2>
<p>Section 1(3) of the Ordinance lets a Muslim who follows a recognised fiqh under which zakat is not owed in this manner file a sworn declaration saying so, at least 30 days before the valuation date. Banks know it as form CZ-50. The State Bank's consumer protection circular 3 of 2013 tells banks to acknowledge every CZ-50 they receive with the branch stamp, date and signature on a photocopy, so keep that copy. Ask your bank which version of the form it accepts and by what date, because the valuation date moves with the moon. A declaration is a religious statement on oath: confirm with a scholar you trust that it applies to you.</p>
<p>For rates and buying practice in Pakistan, see <a href="/guides/how-to-buy-gold-in-pakistan/">how to buy gold in Pakistan</a>.</p>''',
      faqs=[("What is the zakat nisab in Pakistan for 2026?", "Rs 503,529 for Ramadan 1447 (February 2026), notified by the Administrator General Zakat on 16 February 2026. Savings and PLS accounts with that balance or more on 1 Ramadan were deducted at source."),
            ("What was the zakat nisab in Pakistan in 2025?", "Rs 179,689 for Ramadan 1446 (March 2025), in the Ministry of Poverty Alleviation and Social Safety letter of 26 February 2025."),
            ("Is zakat deducted on the whole balance or only above the nisab?", "On the whole balance. The Zakat and Ushr Ordinance 1980 sets the rate at 2.5% of the amount standing to the credit of the account at the start of the valuation date, once the balance reaches the notified nisab."),
            ("When will the zakat nisab for 1448 (2027) be announced?", "It is notified each year a few days before 1 Ramadan: on 16 February 2026 for 1447 and on 26 February 2025 for 1446. Check the Ministry of Poverty Alleviation and Social Safety or the State Bank of Pakistan."),
            ("Is the bank zakat nisab the same as the gold nisab?", "No. The bank figure only decides deduction from one account. Your own zakat is worked out on all your wealth, using the silver nisab (612.32 g) or, for gold alone, the gold nisab (87.48 g or 85 g, by school).")],
      tools=[("/tools/zakat-on-gold-calculator/", "Zakat on Gold Calculator"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("Nisab 1447 (2026)", "Rs 503,529"), ("Nisab 1446 (2025)", "Rs 179,689"), ("Rate", "2.5%")],
      date="2026-12-20",
      sources=[("Ministry of Poverty Alleviation and Social Safety: Nisab of Zakat for Ramadan 1447, letter of 16 February 2026 (hosted by the State Bank of Pakistan)", "https://www.sbp.org.pk/assets/documents/circulars/CL3-Notification_(2).pdf"),
               ("State Bank of Pakistan: BPRD Circular Letter No. 3 of 2026, deduction of zakat at source (asset code 101)", "https://www.sbp.org.pk/bprd/2026/CL3-Notification.pdf"),
               ("Ministry of Poverty Alleviation and Social Safety: Nisab of Zakat for Ramadan 1446, letter of 26 February 2025 (hosted by the State Bank of Pakistan)", "https://www.sbp.org.pk/bprd/2025/CL4-AnnexA.pdf"),
               ("State Bank of Pakistan: CPD Circular No. 3 of 2013, submission of Zakat Declaration Form CZ-50", "https://www.sbp.org.pk/circulars/cpd-circular-no-03-of-2013"),
               ("Ministry of Poverty Alleviation and Social Safety: Instructions for filling the CZ-08 forms", "https://www.pass.gov.pk/Detail/YTY4OWIxMDItNGE4My00NWIzLWI5NmEtNWZkZjQwNGY3Nzkw"),
               ("Zakat and Ushr Ordinance 1980 (XVIII of 1980), text as compiled by Khalid Zafar and Associates", "https://khalidzafar.com/wp-content/files_mf/1527165452ZakatandUshrOrdinance1980.pdf")])
