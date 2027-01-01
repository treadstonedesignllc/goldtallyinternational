_hk_steps = [
    ("Decide what you want to hold", "Chuk Kam (足金) jewellery of 999 fineness, karat jewellery such as 18K, or bars. Jewellery adds design and labour costs, so it usually costs more per gram of gold than a bar."),
    ("Read the fineness mark", "Under Hong Kong law, gold sold to you must be marked in carats, in parts per thousand, or with 足金. 足金 means at least 999 parts per thousand, and 18K at least 750."),
    ("Check the weight and the unit", "Ask for the weight in grams as well as in taels. Watch the scale: it should read zero before the piece goes on."),
    ("Work out the gold value", "Multiply the weight in grams by the purity and by the price of 1 gram of pure gold. Compare the shop's price with that figure to see what you pay for the gold and what you pay for everything else."),
    ("Ask for each charge as its own line", "If the price includes a labour, design or other charge on top of the gold, ask the shop to show it separately so you can compare shops."),
    ("Get a full receipt", "The receipt must show the shop's name and address, the price, the date, and the mark and fineness. For a piece that is 999 or finer, it must also show the weight."),
    ("Keep the receipt", "You will need it if the piece is ever tested and found below its mark, and when you sell or travel with it."),
]

_tael = 37.429
_g999 = g(24) * 0.999
_g9999 = g(24) * 0.9999

guide("how-to-buy-gold-in-hong-kong", "How to buy gold in Hong Kong: marks, taels and receipts", "Buy gold in Hong Kong",
      "How to buy gold in Hong Kong: what the Chuk Kam (足金) and karat marks guarantee, the 37.429 g tael, what your receipt must show, and why there is no sales tax.",
      "mark", 8, EX + f'''
<p><strong>To buy gold in Hong Kong, check the fineness mark, the weight in grams and the receipt. Hong Kong law lets a shop mark gold as 足金 (Chuk Kam) only if it is at least 999 parts per thousand pure, and the receipt for a 999 piece must state its weight.</strong> Hong Kong has no sales tax or VAT, so the price you pay is the gold plus the shop's own charges. Gold is traded in taels: the troy tael used on Hong Kong's gold exchange is 37.429 g.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _hk_steps)}</ol>

<h2>What each gold mark means in Hong Kong</h2>
<p>The Trade Descriptions (Marking) (Gold and Gold Alloy) Order, Chapter 362A of the Laws of Hong Kong, covers gold articles of 8 carats (333) or more. Each article must carry one of three kinds of mark: the carat number, with or without the letters k, c or ct; the fineness in parts per thousand; or the characters 足金. The order sets the minimum fineness behind each mark:</p>
{tbl(["Mark", "Minimum fineness (parts per 1,000)", "Gold content"], [
    ["足金 (Chuk Kam)", "999", "99.9% or more"],
    ["22 carat (22K)", "916.6", "91.66% or more"],
    ["18 carat (18K)", "750", "75% or more"],
    ["15 carat", "625", "62.5% or more"],
    ["14 carat (14K)", "585", "58.5% or more"],
    ["12 carat", "500", "50% or more"],
    ["9 carat (9K)", "375", "37.5% or more"],
    ["8 carat", "333", "33.3% or more"],
], "Gold marks and standards of fineness under Hong Kong Cap. 362A")}
<p>Hong Kong Customs and Excise, which enforces the order, says only gold of at least 999 fineness may be labelled 足金, and that marks such as Au750 should be clearly visible on the article. Do not confuse 足金 with 足白金 or 足鉑金, which are platinum marks. For how these numbers compare with marks in other countries, see <a href="/guides/gold-hallmarks-explained/">gold hallmarks explained</a>, and for 999 against 916 gold, <a href="/guides/22k-vs-24k-gold/">22K vs 24K gold</a>.</p>

<h2>What your receipt must show</h2>
<p>Under paragraph 6 of the same order, a shop that sells you a gold article must give you an invoice or receipt with:</p>
<ul>
<li>the shop's full name and address;</li>
<li>the price and the date of supply;</li>
<li>the mark on the article and the fineness it stands for;</li>
<li>the weight of the article, where the whole article is 999 or finer.</li>
</ul>
<p>The shop must keep a copy for at least 3 years and display a notice about the marking rules in the shop. The weight rule applies by law only to 999 articles, so for karat jewellery ask the shop to write the weight in grams on the receipt anyway. The Hong Kong Tourism Board gives the same advice to visitors: buy from reputable shops, ask for a proper receipt with the details of the purchase, and check that everything agreed is written on it.</p>

<h2>Taels and grams</h2>
<p>The Chinese Gold and Silver Exchange Society (CGSE), Hong Kong's gold exchange, trades gold by the troy tael and states that 1 troy tael is 37.429 g. Its tael contracts are traded in lots of 100 taels at fineness of 99% and 99.99%, and it also trades kilo bars of 999.9. Only bars made by refineries it accredits can be delivered on the exchange.</p>
<p>Hong Kong also has an older market tael of one sixteenth of a catty, used for weighing goods in markets, which is a different weight. When a shop quotes a price per tael, ask which tael it means and ask for the weight in grams, so you can compare like with like. The table shows the gold value of common weights at our <strong>example</strong> world price in US dollars, not a Hong Kong shop price.</p>
{tbl(["Weight", "Grams", "Troy ounces", "Gold value at 999 (example, USD)", "Gold value at 999.9 (example, USD)"], [
    ["1 troy tael", f"{_tael} g", f"{_tael / OZT:.4f} oz", money(_g999 * _tael), money(_g9999 * _tael)],
    ["5 taels", f"{_tael * 5:.3f} g", f"{_tael * 5 / OZT:.4f} oz", money(_g999 * _tael * 5), money(_g9999 * _tael * 5)],
    ["100 taels (one CGSE lot)", f"{_tael * 100:,.1f} g", f"{_tael * 100 / OZT:.2f} oz", money(_g999 * _tael * 100), money(_g9999 * _tael * 100)],
    ["1 kilo bar", "1,000 g", f"{1000 / OZT:.2f} oz", money(_g999 * 1000), money(_g9999 * 1000)],
], "Hong Kong gold weights in grams and troy ounces with example values")}
<p>Today's price per gram and per tael in Hong Kong dollars, for each karat, is on the <a href="/gold-price/hkd/">gold price in Hong Kong</a> page. The <a href="/tools/gold-unit-converter/">gold unit converter</a> turns taels into grams and ounces, and the <a href="/tools/gold-value-calculator/">gold value calculator</a> gives the gold value of any weight and karat.</p>

<h2>Small gold bars and coins as Chinese New Year gifts</h2>
<p><strong>Small gold bars and coins are bought in Hong Kong as Chinese New Year gifts, and the smaller the piece, the more you usually pay per gram above its gold value.</strong> Before the 2026 festival, the Arabian Post (12 February 2026) reported queues in Sheung Wan, Mong Kok and Causeway Bay for small bars and commemorative coins, with traders saying buyers chose one tael bars and smaller pieces that fit in a red packet. MT Newswires (11 February 2026) also reported retail clients buying small bars and coins as gifts. Chinese New Year falls on 6 February 2027.</p>
<p>Gift pieces are sold by the tael and its fractions and by the troy ounce. One mace is a tenth of a tael. The Perth Mint's 2027 Year of the Goat gold coins, for example, are 99.99% gold and come in sizes from 1/20 oz to 10 oz. The table gives the gold weight of common gift sizes and its value at our <strong>example</strong> world price in US dollars, before any shop charge.</p>
{tbl(["Gift size", "Gold weight", "Gold value at 999.9 (example, USD)"], [
    ["1 mace (one tenth of a tael)", f"{_tael / 10:.4f} g", money(_g9999 * _tael / 10)],
    ["Half tael", f"{_tael / 2:.4f} g", money(_g9999 * _tael / 2)],
    ["1 tael", f"{_tael} g", money(_g9999 * _tael)],
    ["1/20 oz coin", f"{OZT / 20:.4f} g", money(_g9999 * OZT / 20)],
    ["1/10 oz coin", f"{OZT / 10:.4f} g", money(_g9999 * OZT / 10)],
    ["1/4 oz coin", f"{OZT / 4:.4f} g", money(_g9999 * OZT / 4)],
    ["1 oz coin", f"{OZT:.4f} g", money(_g9999 * OZT)],
], "Gold weight of common Chinese New Year gift sizes with example values")}
<p>Why a small piece costs more per gram: producing a bar or coin carries a cost for each piece, whatever its weight. APMEX, a US dealer, explains that this fixed cost is spread over fewer units of metal in a small bar, so its premium per unit is higher. To compare shops, divide the price by the weight in grams and set it against the gold value of 1 gram on the same day, as described in our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a>. Ask which tael the price is quoted in, and, if you may sell the piece later, what the shop pays back for it.</p>

<h2>Checking the weight in the shop</h2>
<p>Hong Kong Customs and Excise enforces the Weights and Measures Ordinance (Chapter 68). Its advice to shoppers is to check that a scale reads zero before weighing, to watch how the seller weighs, and to shop at reputable shops. If you doubt a weight afterwards, it says public scales are available in markets run by the Food and Environmental Hygiene Department, although these are not built for small jewellery weights. A jeweller's scale that reads to 0.01 g gives a better check; see <a href="/guides/how-to-calculate-gold-value-at-home/">how to calculate gold value at home</a>.</p>

<h2>Is there tax on gold in Hong Kong?</h2>
<p>According to the Hong Kong government, Hong Kong has no sales tax, VAT, capital gains tax, dividend tax or estate tax. A shop's price therefore carries no sales tax line. If you are taking gold out of Hong Kong, the rules that matter are those of the place you are going to, which may charge duty or ask you to declare it on arrival. Our guide on <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a> explains how to check them. Japan, for example, requires a declaration for gold bullion over 1 kg: see <a href="/guides/how-to-buy-gold-in-japan/">how to buy gold in Japan</a>. Vietnam is stricter still: under State Bank Circular 11/2014/TT-NHNN, passport holders may not carry gold bars into or out of the country at all, and jewellery of 300 g or more must be declared, as set out in <a href="/guides/bringing-gold-to-vietnam/">bringing gold to Vietnam</a>. A 5 tael bar bought in Hong Kong (about 187 g) is below that weight, but as a bar it still may not be carried in.</p>

<h2>Large purchases: the HK$120,000 dealer rule</h2>
<p>Since 1 April 2023, Hong Kong has run a registration regime for dealers in precious metals and stones under the Anti-Money Laundering and Counter-Terrorist Financing Ordinance (Cap. 615). According to Hong Kong Customs, a business that makes or receives payments in transactions with a total value of HK$120,000 or more in Hong Kong must register with the Commissioner of Customs and Excise, and only a Category B registrant may carry out a cash transaction of HK$120,000 or more. A dealer that breaks these rules faces a fine of up to HK$100,000 and six months in prison. If you plan to pay HK$120,000 or more, especially in cash, expect a registered dealer to ask for identity documents and records, and confirm that the shop is registered before you pay. Customs keeps the register at www.drs.customs.gov.hk.</p>

<h2>Jewellery, bars or coins?</h2>
<p>Jewellery costs more than its gold value because of design and labour, and a buyer will usually pay you only for the gold when you sell. Bars carry a smaller premium over the gold value. Compare any quote with the gold value for the same weight and fineness on the same day, and ask what the shop would pay to buy the same item back. Our guides to <a href="/guides/how-to-buy-physical-gold/">buying physical gold</a>, the <a href="/guides/gold-premium-over-spot/">premium over spot</a> and <a href="/guides/how-to-buy-gold-bars/">buying gold bars</a> explain the trade offs. For a personal investment decision, speak to a licensed adviser.</p>''',
      faqs=[("What does 足金 mean on gold in Hong Kong?", "足金 (Chuk Kam) means the gold is at least 999 parts per thousand pure, under the Trade Descriptions (Marking) (Gold and Gold Alloy) Order, Cap. 362A."),
            ("How many grams is one tael of gold in Hong Kong?", "The troy tael used by the Chinese Gold and Silver Exchange Society is 37.429 g. Ask a shop which tael it quotes and for the weight in grams."),
            ("Is there sales tax or VAT on gold in Hong Kong?", "No. According to the Hong Kong government, Hong Kong has no sales tax or VAT, and no capital gains tax."),
            ("What should a Hong Kong gold receipt show?", "The shop's name and address, the price, the date, the mark and the fineness it stands for, and for a piece that is 999 or finer, its weight."),
            ("Why does a small gold bar cost more per gram than a tael bar?", "Each bar or coin carries a production cost whatever its size, so on a 1 mace piece that cost is spread over 3.7429 g instead of 37.429 g. Compare prices per gram against the gold value, and ask which tael the shop quotes.")],
      tools=[("/gold-price/hkd/", "Gold price in Hong Kong"), ("/tools/gold-unit-converter/", "Gold Unit Converter"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("足金 (Chuk Kam)", "999 or more"), ("1 troy tael", "37.429 g"), ("Sales tax or VAT", "none"), ("Dealer registration threshold", "HK$120,000")],
      howto=_hk_steps, date="2026-12-12", updated="2027-01-02", cat="howto",
      sources=[("Hong Kong Trade Descriptions (Marking) (Gold and Gold Alloy) Order, Cap. 362A (WIPO Lex)", "https://www.wipo.int/wipolex/en/text/187038"),
               ("Hong Kong Customs and Excise Department: Tips for buying precious accessories (Customs Newsletter, September 2024)", "https://www.customs.gov.hk/hcms/filemanager/common/customs_newsletter/issue_71/en/article/21/"),
               ("Hong Kong Customs and Excise Department: Weights and measures", "https://www.customs.gov.hk/en/service-enforcement-information/consumer-protection/weights-measures/index.html"),
               ("Chinese Gold and Silver Exchange Society: Trading method (1 troy tael = 37.429 g)", "https://cgse.com.hk/chines/en/node/12"),
               ("Hong Kong government (HK Engage): Low tax advantage", "https://www.hkengage.gov.hk/en/why-hk/work/low-tax-advantage"),
               ("Hong Kong Tourism Board: Shopping tips", "https://www.discoverhongkong.com/eng/shop/qts-scheme/shopping-tips.jsp"),
               ("Hong Kong Customs and Excise Department: non-registered precious metals and stones dealer case (23 October 2025)", "https://www.customs.gov.hk/en/customs-announcement/press-release/index_id_4878.html"),
               ("Hong Kong government press release: cash transaction without Category B registration (20 November 2026)", "https://www.info.gov.hk/gia/general/202611/20/P2026112000568.htm"),
               ("The Perth Mint: 2027 Australian Lunar Series III Year of the Goat bullion program (sizes and fineness)", "https://ebulletin.perthmint.com/the-perth-mint-2027-australian-lunar-series-iii-year-of-the-goat-bullion-program/0326366001788500937/p2"),
               ("Arabian Post: Hong Kong gold buying accelerates before Lunar New Year (12 February 2026)", "https://thearabianpost.com/hong-kong-gold-buying-accelerates-before-lunar-new-year/"),
               ("MT Newswires via MarketScreener: Gold demand surges in Hong Kong ahead of Lunar New Year (11 February 2026)", "https://www.marketscreener.com/news/gold-demand-surges-in-hong-kong-ahead-of-lunar-new-year-ce7e5adddb8ef021"),
               ("APMEX: Why do smaller rounds and bars cost more per ounce than larger rounds and bars?", "https://learn.apmex.com/answers/why-do-smaller-rounds-and-bars-cost-more-per-ounce-than-larger-rounds-and-bars/")])
