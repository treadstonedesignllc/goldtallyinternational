# A43, 28 Dec 2026 UTC (expansion-plan A43 queue item 19). Sources opened in this run: CMA press release 17 Feb 2017 (cma.or.ke);
# Absa Bank Kenya press release on the NewGold ETF launch; NewGold ETF Kenya Minimum Disclosure Document 31 Mar 2026 (Absa);
# NSE ETF brochure; KRA copy of the VAT Act (Cap. 476, legislation as at 1 July 2026); Mining (Dealings in Minerals) (Amendment)
# Regulations, 2023, as published by the Kenya Chamber of Mines (Feb 2024 upload, legal notice number blank in that copy);
# PwC Kenya digests of the AML/CFT Laws (Amendment) Acts 2023 and 2025; Kenyans.co.ke 21 Mar 2025 (FRC statement);
# Business Daily 20 Mar 2025. Kenya Law pages (new.kenyalaw.org) did not open in this run, so the 2017 regulations are not quoted.
_kb_oz_unit = 0.01           # troy ounces of gold referenced by one NewGold security ("approximately 1/100th ounce", Absa MDD)
_kb_fee = 0.003              # NewGold annual charge, 0.30% of daily NAV (Absa MDD, 31 Mar 2026)
_kb_nav = 5525.75            # NAV per security in KES on 31 Mar 2026 (Absa MDD)
_kb_budget = 100000          # example budget in KES


def _kb_example():
    """Worked example in shillings from the site's reference price (dated); a plain method note without it."""
    from registry import REF, REF_FX, ref_has, ref_karat_g, money_ref
    if not REF or not ref_has("KES"):
        return ('<p>The shilling figures depend on the day\'s price; the <a href="/gold-price/kes/">gold price in Kenya</a> page has '
                'today\'s rate per gram by karat. Divide your budget by the price per gram for the karat you want, then add 16% VAT and the making charge for jewellery.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    k = lambda v: money_ref(v, "KES", 0)
    g24 = ref_karat_g(24)                  # USD per gram of 24K
    g18 = ref_karat_g(18)
    unit_usd = g24 * 31.1034768 * _kb_oz_unit
    units = int(_kb_budget / (unit_usd * REF_FX["rates"]["KES"]))
    etf_cost_usd = units * unit_usd
    etf_g = units * 31.1034768 * _kb_oz_unit
    fee_usd = etf_cost_usd * _kb_fee
    # Shop: 18K jewellery, gold value plus 16% VAT, before the making charge
    shop_g18 = (_kb_budget / 1.16) / (g18 * REF_FX["rates"]["KES"])
    shop_pure = shop_g18 * 0.75
    rows = [
        ["What you get", f"About {shop_g18:,.1f} g of 18K jewellery ({shop_pure:,.1f} g of pure gold), less once the making charge is added", f"{units} NewGold securities, about {etf_g:,.2f} g of pure gold held for you in London"],
        ["Gold value", k(_kb_budget / 1.16 / REF_FX["rates"]["KES"]), k(etf_cost_usd)],
        ["Tax on the purchase", f"VAT 16%: {k(_kb_budget / 1.16 * 0.16 / REF_FX['rates']['KES'])} (if the seller is VAT registered)", "Broker commission and levies on top (ask your broker)"],
        ["Yearly cost of holding", "None, but insure and store it yourself", f"0.30% a year inside the price: about {k(fee_usd)}"],
        ["How you sell", "To a jeweller or dealer, usually below the gold value", "On the NSE through your broker, at the market price"],
    ]
    return (f'<p>At the last reported world price ({when}), one gram of 24K gold was worth {k(g24)} and one gram of 18K {k(g18)}. '
            f'One NewGold security, about 1/100 of a troy ounce, was worth about {k(unit_usd)} in gold. Here is what KES {_kb_budget:,} buys each way.</p>'
            + tbl(["", "18K jewellery from a shop", "Gold ETF on the NSE"], rows,
                  f"Worked example: KES {_kb_budget:,} in Kenyan gold jewellery or the NewGold ETF at the reference price of {when}"))


_kb_steps = [
    ("Decide what you want to own", "Jewellery to wear, a bar or coin to keep, or a share of gold held for you through the NewGold ETF on the Nairobi Securities Exchange. Each has its own costs and rules."),
    ("Check the day's world price in shillings", "Kenya has no trade board that sets a daily gold rate, so compare any quote with the gold price per gram for the karat."),
    ("Buy only from a licensed dealer", "Ask to see the Mining Act dealer's licence for the current year. Since 2025 dealers in precious metals must also be registered with the Financial Reporting Centre."),
    ("Bring your ID", "Dealers in precious metals are reporting institutions under Kenya's anti-money laundering law and must identify their customers."),
    ("Get a full receipt", "Weight, karat, gold value, making charge and VAT on separate lines, with the dealer's KRA PIN. VAT applies only if the dealer is registered for VAT."),
    ("Test before you pay for bars", "Pay nothing for bars or raw gold until the whole lot has been tested at a government laboratory, with you present."),
]

guide("how-to-buy-gold-in-kenya", "How to Buy Gold in Kenya: Dealers, 16% VAT and NSE Gold ETF", "How to buy gold in Kenya",
      "How to buy gold in Kenya: licensed dealers, 16% VAT and the KES 5 million rule, ID checks under the AML law, the NewGold ETF on the NSE, and a worked example.",
      "bill", 8, live("KES", "Kenya") + f'''
<p><strong>In Kenya you can buy gold in two ways: physical gold (jewellery, bars or coins) from a licensed dealer, or units of the NewGold gold ETF on the Nairobi Securities Exchange (code GLD) through a stockbroker. Jewellery from a VAT registered seller carries 16% VAT on the gold and the making charge. Dealers must identify you, because since 2025 they are reporting institutions under the anti-money laundering law.</strong> Each ETF unit is backed by about 1/100 of a troy ounce of gold held in London, with a 0.30% yearly charge.</p>
<p>The live rate per gram is on the <a href="/gold-price/kes/">gold price in Kenya</a> page, which also lists the Mining Act rules for dealers. For shops in the capital, see <a href="/guides/gold-rate-in-nairobi-today/">gold rates in Nairobi</a>. This guide covers the ETF route, the VAT threshold, the dealer licences and the ID rules. It was checked on 28 December 2026 against the Capital Markets Authority approval, the NewGold disclosure document of 31 March 2026, and KRA's copy of the VAT Act as at 1 July 2026.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _kb_steps)}</ol>

<h2>The three ways to buy gold in Kenya</h2>
{tbl(["Route", "Where", "Tax on purchase", "Main rule", "Source"], [
    ["Jewellery", "Jewellers and goldsmiths (Eastleigh, CBD, malls)", "16% VAT if the seller is VAT registered", "Seller needs a dealer's or jeweller's licence; ID checked", "VAT Act s. 5(2)(b); Mining (Dealings in Minerals) Regulations"],
    ["Bars and coins", "Licensed mineral dealers; bars bought abroad", "16% VAT on a taxable sale; imported bars pay 25% duty plus VAT (gold coins 0% duty)", "Most fake gold fraud happens here: test before paying", "VAT Act; EAC Common External Tariff"],
    ["Gold ETF (NewGold, code GLD)", "Nairobi Securities Exchange, through a licensed stockbroker", "Broker commission and levies", "Fully backed by physical gold; held in a Central Securities Depository account", "CMA approval, 17 Feb 2017; NSE ETF rules"],
], "Ways to buy gold in Kenya, as of 28 December 2026")}

<h2>Buying the gold ETF on the Nairobi Securities Exchange</h2>
<p>The Capital Markets Authority approved Kenya's first exchange traded fund on 17 February 2017: <strong>400,000 Gold Bullion Debentures issued by NewGold Issuer (RF) Limited</strong>, a South African company, as a secondary listing on the NSE main investment market segment. NewGold's primary listing has been on the Johannesburg Stock Exchange since 2004; our guide to <a href="/guides/how-to-buy-gold-in-south-africa/">buying gold in South Africa</a> covers the other ways to buy gold there. According to the CMA, the gold behind it is held as physical unwrought gold in London Good Delivery bars, and the value of the ETF tracks the price of gold.</p>
<p>NewGold's Kenya disclosure document of 31 March 2026 gives the details a buyer needs:</p>
{tbl(["Item", "NewGold ETF in Kenya"], [
    ["Exchange code", "GLD on the Nairobi Securities Exchange (ISIN ZAE000060067)"],
    ["Listed in Nairobi", "27 March 2017"],
    ["Gold per security", "About 1/100 of a troy ounce, about 0.311 g, fully backed by gold bullion"],
    ["Annual charge", "0.30% of the daily net asset value"],
    ["Custodian of the gold", "ICBC Standard Bank, in London"],
    ["Net asset value, 31 March 2026", f"KES {_kb_nav:,.2f} per security"],
    ["Primary market maker", "Absa Bank Limited"],
], "NewGold ETF facts for Kenyan investors (Absa minimum disclosure document, 31 March 2026)")}
<p>Absa Bank Kenya, which announced the listing, said the gold is allocated, insured and cannot be lent out, and that the security trades in the same way as a share. Under the CMA's ETF rules summarised by the NSE, every ETF listed in Kenya must be fully backed at all times by assets of equal value, must have at least one market maker, and is cleared and settled through an approved Central Securities Depository. In practice you open a CDS account through a licensed stockbroker or investment bank and place an order for GLD like any NSE share; the broker's commission and the statutory levies are on top of the price.</p>
<p>What you own is a debenture linked to gold, not a bar with your name on it: you cannot collect the gold in Nairobi, and the shilling price moves with both the world gold price and the shilling. Our guide to <a href="/guides/gold-etfs-explained/">gold ETFs</a> explains how these funds work and what they cost.</p>

<h2>Is there VAT on gold in Kenya?</h2>
<p>Yes, on a sale by a VAT registered seller. Section 5(2)(b) of the VAT Act sets the standard rate at <strong>16% of the taxable value</strong>, and none of the exempt supplies in the First Schedule that we read in KRA's copy of the Act (legislation as at 1 July 2026) names gold, jewellery or precious metals. As we read the Act, Kenya has no investment gold relief of the kind the UK and Oman give to bars.</p>
<p>Registration is what decides whether VAT appears on your bill. Under section 34(1), a business must register once its taxable supplies reach <strong>KES 5 million or more in any 12 months</strong>. A large jeweller will charge 16% on the gold value and the making charge together; a small goldsmith below the threshold may not be registered and should not add VAT at all. If a seller adds VAT, ask for a tax invoice that shows its KRA PIN.</p>

<h2>Licences: who may sell you gold</h2>
<p>Dealing in gold in Kenya needs a licence or permit under the Mining Act 2016, as set out on our <a href="/gold-price/kes/#kes-rules">gold price in Kenya</a> page. The Mining (Dealings in Minerals) (Amendment) Regulations, 2023, in the text published by the Kenya Chamber of Mines in February 2024, added jewellery as a category of dealing and set out these fees:</p>
{tbl(["Licence", "Application fee", "Annual fee"], [
    ["Jeweller's licence", "KES 1,000", "KES 20,000"],
    ["Mineral dealer's (trading) licence, precious metals", "KES 5,000", "KES 200,000"],
    ["Mineral dealer's permit, precious metals", "KES 2,000", "KES 5,000"],
    ["Processing licence, precious and base metals", "KES 100,000", "KES 500,000"],
    ["Mineral export permit", "KES 5,000 processing fee", "Per export"],
], "Fees for gold dealing licences in Kenya, Third Schedule as published by the Kenya Chamber of Mines (copy shows no legal notice number)")}
<p>The licence terms require a dealer to keep a register of every deal: the mineral's name, grade and weight, the price, the date, the royalty due, and the name and address of the seller and of the buyer, with copies sent to the ministry every quarter. A dealer who records your name and the weight is doing what the licence requires. The copy we read shows no legal notice number, so confirm current fees with the State Department for Mining.</p>

<h2>ID and cash: the anti-money laundering rules</h2>
<ul>
<li><strong>Dealers are reporting institutions.</strong> The Financial Reporting Centre said in March 2025 that dealers in precious metals and stones are reporting institutions under section 2 of the Proceeds of Crime and Anti-Money Laundering Act (POCAMLA) and had to register with it by 11 April 2025 under section 47A; failing to register is an offence (Kenyans.co.ke, 21 March 2025). The list covers retail jewellers, refiners and scrap buyers.</li>
<li><strong>Customer checks are now law.</strong> The Anti-Money Laundering and Combating of Terrorism Financing Laws (Amendment) Act, 2025, signed by President William Ruto on 14 June 2025, applies the reporting duties to dealers in precious metals and stones (new section 48C): customer due diligence, record keeping and suspicious transaction reports (PwC Kenya, August 2025).</li>
<li><strong>Large cash deals are reported.</strong> The 2023 amendment raised the reporting threshold for transactions to USD 15,000 (PwC Kenya), and the rules proposed in March 2025 would have dealers report every cash transaction of Sh1.9 million (USD 15,000) or more (Business Daily, 20 March 2025). Paying in cash is not banned, but expect ID checks and paperwork on a large purchase.</li>
</ul>
<p>Under the 2023 amendment a reporting institution that breaks these rules faces fines of up to KES 5 million for an individual and KES 25 million for a company (PwC Kenya), so a dealer who asks no questions on a large cash deal is taking a risk, and so are you.</p>

<h2>Worked example: KES {_kb_budget:,} in gold</h2>
{_kb_example()}
<p class="sm">Example only, at the dated reference price. The jewellery column assumes a VAT registered seller and leaves out the making charge, which each shop sets; see <a href="/guides/gold-making-charges-explained/">gold making charges explained</a>. The ETF column ignores broker commission and levies. The ETF trades at its market price, which can differ slightly from its gold value.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Taking a rate site's figure as a shop price.</strong> Kenyan rate lists convert the world price; VAT, the making charge and the margin come on top.</li>
<li><strong>Paying VAT to a seller who is not registered.</strong> Check for the KRA PIN and ask for a tax invoice when VAT is charged.</li>
<li><strong>Buying bars from a private seller below the world price.</strong> That is the pattern of Nairobi's fake gold deals; read <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a> and test every bar first. Unsolicited offers of gold from Ghana carry the same warning signs; <a href="/guides/how-to-buy-gold-in-ghana/">how to buy gold in Ghana</a> shows how to check a licensed dealer there.</li>
<li><strong>Thinking the ETF gives you a bar.</strong> GLD units are debentures backed by gold in London; you sell them on the NSE, you do not collect metal.</li>
<li><strong>Forgetting the yearly charge.</strong> The 0.30% charge is taken from the fund every year, so the gold per unit falls slowly over time.</li>
<li><strong>Carrying gold home without a receipt.</strong> Kenyan customs and any later buyer will ask what you paid; if you bring gold in from abroad, see <a href="/guides/bringing-gold-to-kenya/">bringing gold to Kenya</a> for the allowance and the 25% duty on new pieces.</li>
</ul>
<p>This guide explains how buying gold works in Kenya. It is not legal, tax or investment advice and does not recommend any dealer, broker or product. Confirm current rules with the Kenya Revenue Authority, the State Department for Mining and the Capital Markets Authority, and speak to a licensed adviser before investing.</p>''',
      faqs=[("Can I buy gold on the Nairobi Securities Exchange?", "Yes. The NewGold ETF, approved by the Capital Markets Authority on 17 February 2017 and listed on 27 March 2017, trades under the code GLD. Each security is backed by about 1/100 of a troy ounce of gold held in London, with an annual charge of 0.30%. You buy it through a licensed stockbroker with a CDS account."),
            ("Is there VAT on gold in Kenya?", "Yes, 16% on a sale by a VAT registered seller, on the gold and the making charge together. Kenya's VAT Act has no exemption for gold or jewellery. A seller must register once its taxable supplies reach KES 5 million in 12 months, so a small goldsmith may not charge VAT."),
            ("Do I need ID to buy gold in Kenya?", "Expect to show it. Dealers in precious metals and stones are reporting institutions under POCAMLA, registered with the Financial Reporting Centre, and since the 2025 amendment they must carry out customer due diligence and keep records of transactions.")],
      tools=[("/gold-price/kes/", "Gold price in Kenya"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("VAT on jewellery", "16%"), ("VAT registration from", "KES 5 million a year"), ("NSE gold ETF charge", "0.30% a year")],
      howto=_kb_steps, date="2026-12-28", cat="howto",
      sources=[("Capital Markets Authority: CMA approves listing of first Exchange Traded Fund in Kenya, 17 February 2017", "https://cma.or.ke/?p=4682"),
               ("Absa: NewGold ETF Kenya Minimum Disclosure Document, 31 March 2026", "https://aiss.absa.africa/api/client/downloads/file/f5187312-7e16-4580-a14f-202f7295e46a"),
               ("Absa Bank Kenya: Barclays launches first exchange traded fund (NewGold ETF on the NSE)", "https://www.absabank.co.ke/media-centre/press-releases/barclays-launches-first-exchange-traded-fund/"),
               ("Nairobi Securities Exchange: Exchange Traded Funds brochure", "https://www.nse.co.ke/wp-content/uploads/nse-etf-brochure-02-spreads-23rd-may.pdf"),
               ("Kenya Revenue Authority: Value Added Tax Act, Cap. 476, legislation as at 1 July 2026, ss. 5 and 34", "https://www.kra.go.ke/images/publications/Value-Added-Tax-Act-2026.pdf"),
               ("Kenya Chamber of Mines: Mining (Dealings in Minerals) (Amendment) Regulations, 2023, text with Third Schedule fees", "https://kenyachamberofmines.com/wp-content/uploads/2024/02/MiningDealings-in-MineralsAmendment-Regulations2023.pdf"),
               ("PwC Kenya: AML/CFT Laws (Amendment) Act, 2025, August 2025", "https://www.pwc.com/ke/en/assets/pdf/aml-cft-laws-amendment-act-2025.pdf"),
               ("PwC Kenya: Highlights of the AML/CFT (Amendment) Act, 2023", "https://www.pwc.com/ke/en/assets/pdf/highlights-of-aml-cft-act-2023.pdf"),
               ("Kenyans.co.ke: Dealers in precious metals and stones directed to register with Financial Reporting Centre, 21 March 2025", "https://www.kenyans.co.ke/news/110184-dealers-precious-metals-and-stones-directed-register-financial-reporting-centre"),
               ("Business Daily: Traders to report cash sales of gold above Sh1.9m, 20 March 2025", "https://www.businessdailyafrica.com/bd/economy/traders-to-report-cash-sales-of-gold-above-sh1-9m-4973050")])
