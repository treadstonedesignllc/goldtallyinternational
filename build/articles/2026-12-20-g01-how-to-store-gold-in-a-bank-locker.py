_bl_rbi21 = "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12146&Mode=0"
_bl_rbi23 = "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12443"

_bl_steps = [
    ("Apply at your bank branch", "Ask for a locker of the size you need. If none is free, the bank must give you a wait list number under the Reserve Bank of India rules."),
    ("Check what the bank may ask for", "At allotment the bank may ask for a term deposit of up to three years' rent plus the cost of breaking open the locker. It may not ask this of existing hirers or customers with a satisfactory account."),
    ("Sign the locker agreement and keep your copy", "The agreement is on stamped paper, signed by you and the bank. Read the liability and rent clauses, and ask for your copy of the signed agreement."),
    ("Make a list of the gold before it goes in", "Write down each piece with its weight, karat, hallmark or HUID number and the invoice, and photograph it. Keep the list and photos at home or in your email, not in the locker."),
    ("Add a nominee", "Name a nominee for the locker so the contents can be released without a long legal process if you die."),
    ("Check the alert after every visit", "The bank must send an SMS and email on the same day each time the locker is opened. If you get an alert for a visit you did not make, report it at once."),
    ("Pay the rent on time", "If rent is unpaid for three years in a row, the bank may break open the locker after giving notice."),
    ("Insure the contents yourself", "The bank does not insure what is in your locker and may not sell you insurance for it. Ask your own insurer whether your policy covers gold kept in a bank locker."),
]


def _bl_rows():
    rows = []
    for rent, grams in ((2000, 50), (5000, 100), (10000, 200)):
        rows.append([money(rent, "INR", 0), money(rent * 100, "INR", 0), f"{grams} g of 22K", money(melt(grams, 22, "INR"), "INR", 0)])
    return rows


guide("how-to-store-gold-in-a-bank-locker", "Bank Locker for Gold: RBI Rules and What the Bank Pays", "Gold in a bank locker",
      "Bank locker gold in India: what the bank pays if gold is stolen (100 times the rent), what it never pays for, deposits, nominees, alerts and records to keep.",
      "sell", 8, EX + f'''
<p><strong>A bank locker keeps gold away from home, but in India the bank pays at most 100 times the yearly locker rent if the contents are lost through theft, fire, building collapse or staff fraud, and nothing for floods, earthquakes or your own negligence.</strong> The bank does not insure the gold and is not allowed to sell you insurance for it, so a locker holding gold worth more than 100 times its rent is only partly protected. These are the Reserve Bank of India (RBI) rules for lockers, in force since 1 January 2022.</p>

<h2>What does the bank pay if gold in a locker is lost?</h2>
<p>Under paragraph 7.2 of the RBI's revised locker instructions of 18 August 2021, a bank's liability for loss of locker contents through fire, theft, burglary, dacoity, robbery or building collapse caused by its own shortcomings or negligence, or through fraud by its employees, is 100 times the current annual rent of the locker. Paragraph 7.1 says the bank is not liable for loss from natural calamities or acts of God, such as earthquake, flood, lightning or thunderstorm, or from the sole fault or negligence of the customer.</p>
<p>The table compares that cap with the value of the gold a locker might hold. The rents are examples, not any bank's fees, and the gold values use the example price in the box above.</p>
{tbl(["Annual rent (example)", "Most the bank pays (100 times rent)", "Gold in the locker (example)", "Gold value (example)"], _bl_rows(), "Bank locker liability compared with example gold values")}
<p>To find the value of your own gold, enter its weight and karat in the <a href="/tools/gold-value-calculator/">gold value calculator</a> or read today's <a href="/gold-price/inr/">gold rate in India</a>. If the value is far above 100 times your rent, the difference is not covered by the bank.</p>

<h2>The RBI locker rules at a glance</h2>
{tbl(["Rule", "What it says", "RBI paragraph"], [
    ["Liability for loss", "Up to 100 times the annual rent, for fire, theft, burglary, robbery, building collapse or staff fraud", "7.2"],
    ["No liability", "Natural calamities and acts of God, or the customer's own fault or negligence", "7.1"],
    ["Insurance", "The bank does not insure locker contents and must not offer any insurance product for them", "8.2"],
    ["Deposit at allotment", "A term deposit of up to three years' rent plus the cost of breaking open the locker", "2.2.1"],
    ["Waiting list", "If no locker is free, the applicant gets a wait list number", "2"],
    ["Alerts", "SMS and email to the hirer on the same day the locker is opened", "4.1.3"],
    ["CCTV", "Strong room entry and exit may be recorded; footage kept for at least 180 days", "3.1.2"],
    ["Death of the hirer", "Contents released to the nominee or survivors within 15 days of a complete claim", "5.2.4"],
    ["Unpaid rent", "After three years of unpaid rent, the bank may break open the locker after notice", "6.3.1"],
    ["Forbidden items", "Nothing illegal or hazardous may be kept in a locker", "1.3"],
], "Main RBI rules for bank lockers (circular of 18 August 2021, in force 1 January 2022)")}

<h2>Is gold in a bank locker insured?</h2>
<p>Not by the bank. The bank holds an insurance policy for its own losses, but paragraph 8.2 of the RBI instructions says it is not liable to insure the contents of a locker and must not offer locker hirers any insurance for those contents, directly or indirectly. If you want the gold covered beyond the bank's liability, ask your own insurer whether your home or jewellery policy covers items kept in a bank locker, and for how much. Our guide to <a href="/guides/how-to-insure-gold/">insuring gold</a> explains jewellery limits and how to list pieces on a policy.</p>

<h2>Records to keep for gold in a locker</h2>
<p>The bank does not record what you put in your locker, so your own records are the evidence of what it held if you ever need to make a claim. Keep a dated list of every piece with its weight, karat, hallmark and HUID number where it has one, the purchase invoices, and clear photographs. Keep these outside the locker, for example at home and in your email. Our guide to <a href="/guides/check-bis-hallmark-huid/">checking a BIS hallmark and HUID</a> shows how to read the marks, and the <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page gives the purity of each karat.</p>

<h2>How to rent a locker and keep gold in it</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _bl_steps)}</ol>

<h2>The locker agreement</h2>
<p>Every hirer signs a locker agreement on stamped paper with the bank. The RBI required banks to renew agreements with existing hirers under the 2021 rules, and in January 2023 it extended the deadline to 31 December 2023 and told banks to give each customer a copy of the signed agreement. If you hold an older locker and have not signed a revised agreement, ask your branch. The bank's liability rules in Part VII of the 2021 instructions apply whatever older agreement you signed.</p>

<h2>What happens to a locker when the hirer dies?</h2>
<p>If a nominee is registered, the bank releases the contents to the nominee or the surviving joint hirers once it has proof of death and their identity. The RBI rules say this must happen within 15 days of the bank receiving the claim. The nominee receives the contents as a trustee for the legal heirs, so the gold still passes under the will or the law of succession. For how heirs value and share gold, see <a href="/guides/how-to-value-inherited-gold/">how to value inherited gold</a>, and <a href="/guides/selling-gold-in-india/">selling gold in India</a> if they decide to sell it.</p>

<h2>Bank locker or another place?</h2>
<p>A locker suits gold you wear only on special occasions. Jewellery you wear often is easier to keep in a fixed safe at home, and bullion, such as bars or <a href="/guides/how-to-buy-krugerrands/">Krugerrand coins</a>, can be held in a professional vault, where some storage fees include insurance. With a bullion certificate the issuer keeps the metal for you; <a href="/guides/how-to-sell-a-gold-certificate/">how to sell a gold certificate</a> explains how you cash one in. No law caps the gold an Indian family keeps at home; the 500 g, 250 g and 100 g figures are search limits, set out in our guide on <a href="/guides/how-much-gold-can-you-keep-at-home-in-india/">how much gold you can keep at home in India</a>. Our guide on <a href="/guides/how-to-store-gold-safely/">where to store gold safely</a> compares a home safe, a bank safe deposit box and a vault, with the rules in other countries.</p>''',
      faqs=[("Is gold in a bank locker insured?", "No, not by the bank. Under RBI rules the bank does not insure locker contents and may not sell you insurance for them. The bank's liability is limited to 100 times the annual rent for theft, fire, building collapse or staff fraud. Ask your own insurer about cover for gold in a locker."),
            ("How much does a bank pay if gold is stolen from a locker in India?", "Up to 100 times the current annual locker rent, when the loss comes from fire, theft, burglary, robbery or building collapse caused by the bank's negligence, or from fraud by its staff. A locker rented for 5,000 rupees a year (an example rent) carries a liability of up to 500,000 rupees."),
            ("Does the bank pay if a locker is damaged by flood or earthquake?", "No. The RBI rules say the bank is not liable for loss from natural calamities or acts of God such as earthquake, flood, lightning or thunderstorm, as long as it took reasonable care of its locker systems."),
            ("Can a bank ask for a fixed deposit to give me a locker?", "Yes, at allotment the bank may ask for a term deposit covering up to three years' rent and the cost of breaking open the locker. It may not demand this from existing hirers or from customers who already have a satisfactory account."),
            ("What happens to a bank locker if the holder dies?", "The bank releases the contents to the registered nominee or surviving joint hirers within 15 days of receiving a complete claim with proof of death and identity. The nominee holds the contents for the legal heirs.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/inr/", "Gold rate in India today"), ("/my-gold/", "My Gold")],
      keyfigs=[("Bank liability", "100 x yearly rent"), ("Deposit cap", "3 years' rent + break-open cost"), ("Nominee claim", "15 days")],
      howto=_bl_steps, date="2026-12-20", cat="howto",
      sources=[("Reserve Bank of India: Safe Deposit Locker/Safe Custody Article Facility provided by banks, revised instructions (18 August 2021)", _bl_rbi21),
               ("Reserve Bank of India: Safe Deposit Locker/Safe Custody Article Facility provided by banks (circular of 23 January 2023)", _bl_rbi23)])
