_steps = [
    ("Work out which kind of certificate you hold", "A bullion certificate names a mint, bank or dealer, a metal, a weight and an account or certificate number. An old banknote headed \"Gold Certificate\" with a dollar face value is a United States paper note from before 1934 and is sold as a collectible."),
    ("Find the storage type and the seller you deal with", "Check whether the metal is allocated (specific bars held for you) or unallocated, and which distributor or bank branch handles your account. With the Perth Mint Certificate Program, sales go through the approved distributor that sold you the certificate."),
    ("Ask for the buy back price and every fee", "Ask for the price per ounce or kilobar, the sale fee, the distributor's commission, any storage fees still owed and when you will be paid."),
    ("Sign and return the certificate", "Follow the issuer's sale instructions. The Perth Mint's product statement says the certificate must be signed and returned to the distributor, and that email copies are accepted."),
    ("Check the payment and keep the records", "Confirm the money arrives in the bank account registered to the certificate, and keep the certificate copy, the sale note and the original purchase invoice for tax."),
]

_oz = 10
_val = _oz * SPOT
_sell_fee = _oz * 2.00

guide("how-to-sell-a-gold-certificate", "How to Sell a Gold Certificate: Bullion and Old Paper Notes", "Selling a gold certificate",
      "How to sell a gold certificate: bullion certificates from mints and banks, the fees, documents and payment times, and how old US paper notes are sold.",
      "karat", 7, EX + f'''
<p><strong>A bullion gold certificate is sold back through the issuer or the dealer that sold it to you: you sign and return the certificate, the metal is sold at the buy back price, and the money goes to the bank account registered to the certificate.</strong> With the Perth Mint Certificate Program, for example, the product statement dated January 2026 gives two day settlement of sale proceeds and a sale fee of $2.00 per ounce of gold, plus your distributor's own charges. An old United States banknote headed "Gold Certificate" is different: it cannot be exchanged for gold and is sold as a collectible.</p>

<h2>What is a gold certificate?</h2>
<p>The name covers two different things, and the way you sell depends on which one you have.</p>
{tbl(["Type", "What it is", "How it is sold", "What sets the price"], [
    ["Bullion certificate (mint or bank)", "A document in your name that records metal a mint or bank stores for you, such as the Perth Mint Certificate Program or UOB gold certificates in Singapore", "Back to the issuer, through its distributor or branch", "The issuer's buy back price for the metal, less fees"],
    ["Old US paper gold certificate", "A banknote issued by the United States Treasury from 1865 to 1933, with a dollar face value", "To a currency dealer, auction house or collector", "Collector demand, rarity and condition, not the gold price"],
], "Two kinds of gold certificate and how each is sold")}
<p>A bullion certificate is not the same as an exchange traded fund share. An ETF is a listed security sold through a stockbroker; our guide to <a href="/guides/gold-etfs-explained/">gold ETFs</a> explains how those work. A certificate is a record of metal held in a programme, and only the issuer or its appointed sellers deal in it.</p>

<h2>How the Perth Mint Certificate Program works</h2>
<p>The Perth Mint Certificate Program (PMCP) is issued by Gold Corporation, trading as The Perth Mint, which its product statement describes as a statutory authority of the Government of Western Australia. The statement calls the PMCP the only government guaranteed certificate program in the world. Investors buy and sell through approved distributors, not directly from the mint.</p>
<p>The programme offers three ways to hold metal:</p>
<ul>
<li><strong>Allocated:</strong> the mint stores specific bars for you as bailee. Storage fees apply.</li>
<li><strong>Pool allocated</strong> (silver): you own metal in common with other clients, and the mint may not use it.</li>
<li><strong>Unallocated:</strong> no storage fee, but the mint may use the metal in its operations.</li>
</ul>
<p>The account opening minimum is $10,000 and the minimum for any buy or sell is $5,000, according to the January 2026 product statement.</p>

<h2>What fees do you pay to sell?</h2>
<p>The table lists the charges in the Perth Mint's January 2026 product statement. It quotes the certificate fee in US dollars for international clients and Australian dollars for Australian and New Zealand clients. Transaction fees vary by distributor, so the statement tells holders to ask their distributor.</p>
{tbl(["Charge", "Gold", "Silver", "Platinum"], [
    ["Client sell fee, per ounce", "$2.00", "$0.10", "$7.00"],
    ["Client buy fee, per ounce", "$3.00", "$0.10", "$7.00"],
    ["Allocated storage, per year", "1.00%", "1.90%", "Ask the distributor"],
    ["Pool allocated storage, per year", "Not listed", "0.95%", "Not listed"],
    ["Unallocated storage", "No fee", "No fee", "No fee"],
    ["Certificate fee, per certificate", "$50.00", "$50.00", "$50.00"],
], "Perth Mint Certificate Program fees (product statement, January 2026)")}
<p>Storage fees are invoiced six monthly in arrears, on 30 June and 31 December, so a holder who sells allocated metal may still owe storage for the months since the last invoice. The distributor also charges its own commission. Ask for the total before you sign.</p>

<h2>Worked example: selling 10 ounces of allocated gold</h2>
<p>At our <strong>example</strong> gold price of {money(SPOT)} an ounce, 10 ounces are worth about {money(_val, dp=0)}. The Perth Mint sell fee of $2.00 an ounce takes {money(_sell_fee, dp=0)}. The distributor's commission and any storage owed since the last invoice come off as well, and the actual price is the buy back quote on the day you sell, not the spot price. See the live <a href="/gold-price/usd/">gold price in US dollars</a> or the <a href="/gold-price/aud/">gold price in Australian dollars</a> for today's value, and work out the value of any weight with the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>

<h2>How to sell a bullion certificate, step by step</h2>
<p>The Perth Mint statement says selling procedures may vary between distributors. The steps below follow its stated rules: you contact your distributor, sign and return the certificate (email copies are accepted), and the sale proceeds settle in two days. Payments from sales go only to the single bank account registered in the same name as the PMCP account.</p>
<p>If you would rather hold the metal, the statement says allocated bars can be collected or delivered under the mint's freight and delivery guide, and unallocated or pool allocated metal can first be converted to allocated bars by paying the current fabrication charges. Our guide on <a href="/guides/how-to-sell-gold-bars/">how to sell gold bars</a> then covers selling the physical bars.</p>

<h2>Bank gold certificates: the UOB example</h2>
<p>Some banks issue their own certificates. United Overseas Bank (UOB) in Singapore sells gold certificates in kilobars, up to 30 kilobars on one certificate, with no expiry date, and says they can be exchanged for cash or physical gold. Its published charges are a S$5 certificate fee on purchase and an annual administration fee of S$72 per kilobar, which is subject to GST. A UOB Gold Savings Account is a separate product: its balances cannot be converted into physical gold or into certificates.</p>
<p>For any bank certificate, ask the bank which branch or desk handles sales, what price it uses, and whether joint holders can sell alone. UOB states that either holder may sell a certificate held in an "and/or" account. The <a href="/gold-price/sgd/">gold price in Singapore dollars</a> shows the metal value per gram and ounce.</p>

<h2>What if the certificate is lost?</h2>
<p>Tell the issuer straight away. For a Perth Mint certificate, contact your distributor, which handles certificates for the mint. UOB asks holders to inform the bank in writing; it may issue a new certificate against a signed indemnity and its costs, and may ask for a newspaper notice at the holder's expense. Keep a copy of every certificate and the account number with your other records.</p>

<h2>How old US paper gold certificates are sold</h2>
<p>The United States Treasury issued paper gold certificates from 1865 to 1933. Private holding was banned in 1933 and allowed again from 24 April 1964 so collectors could own them. They can no longer be exchanged for gold. From 1934 gold certificates were issued only to the Federal Reserve Banks, first as large Series 1934 notes that never circulated and now in book entry form, as an accounting record between the Treasury and the Federal Reserve, so no new paper notes exist for the public.</p>
<p>An old note is valued as a collectible. Its price depends on the series, rarity and condition, not on the gold price, so a jeweller or bullion buyer is the wrong place to start. A specialist currency dealer or an auction house can value it. Do not clean, flatten or repair the note.</p>

<h2>Records and tax</h2>
<p>Keep the purchase invoice, every certificate, the storage invoices and the sale note. A gain on a sale may be taxable where you live, and the rules differ by country and by product. Our guides on tax when selling gold in the <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">UK</a>, the <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">US</a> and <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">India</a> set out the rules with sources; confirm the current rules with your tax authority or a licensed adviser. You can record the weight and purchase price of each holding in <a href="/my-gold/">My Gold Vault</a> to see its value at today's price. For general safety checks before any sale, see <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a>.</p>''',
      faqs=[("Can you still cash in an old gold certificate?", "An old US paper gold certificate cannot be exchanged for gold. The Treasury stopped issuing paper gold certificates to the public after 1933, and the notes are now sold to currency dealers, auction houses or collectors, who price them on rarity and condition."),
            ("How long does it take to get paid for a Perth Mint certificate?", "The Perth Mint's January 2026 product statement gives two day settlement of sale proceeds. The money goes to the single bank account registered in the same name as the certificate account."),
            ("What does it cost to sell a Perth Mint gold certificate?", "The January 2026 product statement lists a client sell fee of $2.00 per ounce of gold. Your distributor adds its own commission, and any storage fees owed since the last six monthly invoice are also due."),
            ("Can I swap a gold certificate for physical gold?", "Often yes. Perth Mint allocated bars can be collected or delivered, and unallocated metal can be converted to bars by paying fabrication charges. UOB says its gold certificates can be exchanged for cash or physical gold.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/my-gold/", "My Gold Vault"), ("/gold-price/usd/", "Gold price in US dollars")],
      keyfigs=[("Perth Mint gold sell fee", "$2.00 an ounce"), ("Perth Mint settlement", "Two days"), ("US paper gold certificates issued", "1865 to 1933")],
      howto=_steps, date="2026-12-28", cat="howto",
      sources=[("The Perth Mint: Certificate Program product information statement (January 2026)", "https://www.perthmint.com/globalassets/assets/documents/depository/tcs/certificate-program-product-information-statement-1-26.pdf"),
               ("The Perth Mint: Certificate Program", "https://www.perthmint.com/invest/perth-mint-certificate-program/"),
               ("UOB: Gold and silver investment overview", "https://uob.com.sg/personal/invest/goldsilver/overview.page"),
               ("US Treasury: Treasury nonoperating cash items (gold certificates)", "https://tfx.treasury.gov/treasury-nonoperating-cash-items"),
               ("Wikipedia: Gold certificate (United States)", "https://en.wikipedia.org/wiki/Gold_certificate_(United_States)")])
