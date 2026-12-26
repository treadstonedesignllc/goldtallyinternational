_br_steps = [
    ("Decide which kind of gold you want", "Brazilian law treats gold in two ways. Gold bought through an institution authorised by the Banco Central do Brasil, for the financial market, is a financial asset (ouro ativo financeiro). Jewellery and other gold goods bought in a shop are merchandise. The rules, taxes and paperwork differ."),
    ("Investment gold goes through an authorised institution", "Lei 7.766/1989 makes gold a financial asset only when it is traded with institutions of the Sistema Financeiro Nacional in the form the Banco Central authorises. Ask the seller to confirm that it is authorised to operate with gold."),
    ("Check the IOF line", "Gold as a financial asset pays only IOF, which the law sets at 1%, charged once, on the first acquisition by an authorised institution. It is not a tax added on every later sale."),
    ("Ask for the NF-e Ouro", "Since the Receita Federal created the electronic invoice for gold as a financial asset, authorised institutions must issue it for operations such as the first purchase of gold, purchases and sales involving financial institutions and custody transfers. Keep the access key: it is what lets you look the note up."),
    ("For jewellery, ask for the gold content in writing", "Ask for the weight in grams and the fineness, for example 750 for 18K, on the receipt. The fineness and weight tell you how much pure gold you own."),
    ("Compare the price with the gold value", "Multiply the weight in grams by the fineness and by the day's price of 1 gram of pure gold in reais. The difference between that figure and the price asked is what you pay for the work, the margin and taxes."),
    ("Keep every receipt", "You need them to prove what you paid if you sell later, because a gain on gold that is not a financial asset is calculated under the income tax rules of Lei 7.713/1988."),
]

_br_ex_buy = 10000
_br_iof = _br_ex_buy * 0.01

_br_wt = [("2 g ring", 2), ("5 g chain", 5), ("10 g bracelet", 10), ("1 troy ounce", OZT), ("250 g bar", 250)]
_br_rows = [[n, f"{w:,.3f} g".replace(".000 g", " g"), f"{w * 0.75:,.3f} g", f"{w * 0.999:,.3f} g"] for n, w in _br_wt]

guide("how-to-buy-gold-in-brazil", "How to buy gold in Brazil: financial asset, IOF and receipts", "Buy gold in Brazil",
      "How to buy gold in Brazil: ouro ativo financeiro versus jewellery, the 1% IOF on the first acquisition, the NF-e Ouro invoice, B3 rules and what to check.",
      "mark", 8, EX + f'''
<p><strong>To buy gold in Brazil as an investment, buy through an institution authorised by the Banco Central do Brasil, so that the gold counts as a financial asset (ouro ativo financeiro) under Lei 7.766/1989 and is documented with an electronic NF-e Ouro invoice. Such gold pays only IOF, which the law sets at 1%, once, on the first acquisition by an authorised institution.</strong> Jewellery bought in a shop is ordinary merchandise: check its weight in grams and its fineness, such as 750 for 18K, and keep the receipt. For today's rate in reais per gram, see the <a href="/gold-price/brl/">gold price in Brazil</a>.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _br_steps)}</ol>

<h2>Financial asset or merchandise: what is the difference?</h2>
<p>Article 1 of Lei 7.766/1989 says gold of any purity, raw or refined, is a financial asset or exchange instrument when it is destined for the financial market or exchange policy and traded with institutions of the national financial system in the form and conditions the Banco Central authorises. Gold outside that system, such as jewellery sold by a shop, does not get that treatment.</p>
{tbl(["", "Gold as a financial asset (ouro ativo financeiro)", "Jewellery and other gold goods"], [
    ["Who sells it", "Institutions of the Sistema Financeiro Nacional authorised by the Banco Central", "Jewellers and shops"],
    ["Tax named in Lei 7.766/1989", "Only IOF, at 1%, charged once on the first acquisition by an authorised institution", "Not covered by the IOF rule"],
    ["Invoice", "NF-e Ouro, issued by the authorised institution", "The shop's own invoice"],
    ["Gain when you sell", "Follow the Receita Federal rules for financial assets", "Calculated under article 3 of Lei 7.713/1988 (article 13 of Lei 7.766/1989)"],
    ["What sets the price", "The gold price in reais plus the institution's spread", "Gold value plus labour, design, margin and tax"],
], "Gold as a financial asset versus jewellery in Brazil")}
<p>Tax rates and rules can change. Confirm the current IOF and income tax treatment with the Receita Federal or a tax adviser before you buy.</p>

<h2>How the 1% IOF works: a worked example</h2>
<p>Article 4 of Lei 7.766/1989 says gold as a financial asset is subject only to IOF from extraction onward, at a rate of 1%. Article 8 places the charge on the first acquisition of the gold by an authorised institution, and article 10 makes that institution the taxpayer. This example uses round figures to show the arithmetic only; it is not a quote.</p>
{tbl(["Item", "Example amount"], [
    ["Value of gold at its first acquisition by an authorised institution", f"R$ {_br_ex_buy:,.0f}"],
    ["IOF at 1%", f"R$ {_br_iof:,.0f}"],
    ["IOF charged again when the gold is later sold between investors", "None under the law: the charge falls on the first acquisition"],
], "Example of the 1% IOF on gold as a financial asset in Brazil, round figures")}
<p>Whether and how an institution passes this cost into the price it quotes you is up to the institution, so ask for every charge as its own line.</p>

<h2>The NF-e Ouro: your proof of purchase</h2>
<p>The NF-e Ouro Ativo Financeiro is a fully digital tax document for operations with gold classed as a financial asset, and it replaced the old paper model. The federal government's service page says issuing it is mandatory for institutions of the national financial system authorised by the Banco Central to operate with gold. It covers the first purchase of gold, imports and exports, purchases and sales involving financial institutions, custody transfers and shipments for refining or fractioning. The Receita Federal runs a lookup for these notes, which asks for the note's access key and a valid digital certificate or a gov.br account at the gold (ouro) level, so keep that key with your records.</p>

<h2>Where the gold came from: rules on origin</h2>
<p>On 21 March 2025 Brazil's Supreme Federal Court (STF) ruled 11 to 0 against article 39 of Lei 12.844/2013, the rule that presumed the seller of mined gold was acting legally and the buyer in good faith, according to Agência Brasil. Since that ruling, the distribution firms (DTVMs) that buy gold from mines must check that the gold was produced legally themselves. On 22 April 2026 the Chamber of Deputies approved bill PL 3025/23, a new legal framework for the gold market with electronic invoices, physical marking and traceability run by the Casa da Moeda, and sent it to the Senate. It is not law until the Senate passes it and it is signed, so confirm its status before relying on it. For a buyer, the practical step is the same either way: buy from an authorised institution or an established jeweller, and keep the invoice that shows where the gold came from.</p>

<h2>Can you still buy gold on B3?</h2>
<p>Not physical gold. B3, the Brazilian exchange, cancelled its gold forward, futures and options contracts linked to ouro ativo financeiro from 24 November 2023, and the last day of trading in spot ouro ativo financeiro was 28 March 2024, according to B3 circular 030/2024-PRE. B3 now lists a gold future with financial settlement (ticker GLD): one ounce of 995 gold, quoted in US dollars per ounce and settled in money against the LBMA Gold Price PM. It pays a price difference and delivers no gold, so it is a derivative, not a way to own a bar.</p>

<h2>How much pure gold is in what you buy?</h2>
<p>18K jewellery is marked 750, which means 75% gold. The 250 g bars once traded on B3 were 999 fine (99.9% gold). The table shows the pure gold in common weights. Multiply the pure gold weight by the price of 1 gram of 24K gold on the <a href="/gold-price/brl/">gold price in Brazil</a> page to get the gold value in reais, or use the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>
{tbl(["Item", "Weight", "Pure gold at 750 (18K)", "Pure gold at 999"], _br_rows, "Pure gold content of common weights at 18K (750) and 999 fineness")}
<p>A 10 g 18K bracelet holds 7.5 g of pure gold. At our example price of {money(g(24), "USD")} per gram of pure gold, that gold is worth {money(7.5 * g(24), "USD")}. The difference between the gold value and the shop price is the making charge, margin and tax; our guide to <a href="/guides/gold-making-charges-explained/">gold making charges</a> explains how to compare them.</p>

<h2>Checks before you pay</h2>
<ul>
<li><strong>Who you buy from:</strong> for investment gold, confirm the institution is authorised by the Banco Central to operate with gold.</li>
<li><strong>Fineness and weight:</strong> written on the receipt, in grams. Our guide on <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> explains what each test can and cannot show.</li>
<li><strong>The spread:</strong> ask both the buying and the selling price on the same day. The gap is your cost of a round trip.</li>
<li><strong>Custody:</strong> if the institution holds the gold for you, ask where it is held and how you can take delivery. Our guide on <a href="/guides/how-to-store-gold-safely/">storing gold safely</a> compares the options.</li>
</ul>
<p>This guide explains how buying works. It does not recommend a product, provider or amount; for a personal investment decision, speak to a licensed adviser. To record what you own by weight and purity, use <a href="/my-gold/">My Gold Vault</a>.</p>''',
      faqs=[("What is ouro ativo financeiro?", "It is gold treated as a financial asset under Lei 7.766/1989: gold of any purity traded for the financial market through institutions of the Sistema Financeiro Nacional, in the form the Banco Central do Brasil authorises."),
            ("What tax do you pay on investment gold in Brazil?", "Gold as a financial asset is subject only to IOF, which Lei 7.766/1989 sets at 1%, charged once on the first acquisition by an authorised institution. Confirm the current rate and any tax on gains with the Receita Federal."),
            ("Can I buy physical gold on B3?", "No. B3 ended trading of spot ouro ativo financeiro on 28 March 2024. It now lists a gold future (GLD) of one ounce, quoted in US dollars and settled in money, which delivers no gold."),
            ("What is the NF-e Ouro?", "The electronic invoice for operations with gold as a financial asset. Institutions authorised by the Banco Central to operate with gold must issue it, and the Receita Federal offers a lookup that uses the note's access key."),
            ("How much pure gold is in 18K jewellery in Brazil?", "18K gold is marked 750, meaning 75% gold. A 10 g 18K piece contains 7.5 g of pure gold.")],
      tools=[("/gold-price/brl/", "Gold price in Brazil"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/my-gold/", "My Gold Vault")],
      keyfigs=[("IOF on gold as a financial asset", "1%, once"), ("18K mark", "750"), ("B3 physical gold trading ended", "28 March 2024")],
      howto=_br_steps, date="2026-12-14", updated="2026-12-26", cat="howto",
      sources=[("Presidência da República: Lei nº 7.766, de 11 de maio de 1989 (gold as a financial asset, IOF at 1%)", "https://www.planalto.gov.br/ccivil_03/leis/l7766.htm"),
               ("B3: Ofício Circular 030/2024-PRE, discontinuation of ouro ativo financeiro contracts (7 March 2024)", "https://www.b3.com.br/data/files/C4/10/0D/7A/3191E810D3F44BD8DC0D8AA8/OC%20030-2024-PRE%20Descontinuacao%20dos%20Contratos%20de%20Ouro%20Ativo%20Financeiro%20na%20B3%20%E2%80%93%20Prorrogacao%20do%20Periodo%20de%20Negociacao%20(PT).pdf"),
               ("B3: Ofício Circular 169/2023-PRE, discontinuation of gold contracts (24 October 2023)", "https://b3.com.br/data/files/C7/94/58/93/86751910812F0F09AC094EA8/OC%20169-2023%20PRE%20Descontinuacao%20dos%20Contratos%20de%20Ouro%20Ativo%20Financeiro%20na%20B3%20_PT_.pdf"),
               ("B3: Futuro de Ouro com Liquidação Financeira, product sheet", "https://www.b3.com.br/pt_br/produtos-e-servicos/negociacao/commodities/ficha-do-produto-8AA8D0CC982C97FE01982D320A3A5A93.htm"),
               ("Governo Federal (gov.br): Consultar NF-e Ouro Ativo Financeiro", "https://www.gov.br/pt-br/servicos/consultar-nf-e-ouro-ativo-financeiro"),
               ("Agência Brasil: Supremo confirma fim da boa-fé no comércio de ouro (21 March 2025)", "https://agenciabrasil.ebc.com.br/justica/noticia/2025-03/por-unanimidade-supremo-confirma-fim-da-boa-fe-no-comercio-de-ouro/"),
               ("Agência Câmara: Câmara aprova novo marco legal para mercado de ouro, PL 3025/23 (22 April 2026)", "https://www.camara.leg.br/noticias/1265175-camara-aprova-novo-marco-legal-para-mercado-de-ouro-no-brasil")])
