"""llms.txt and llms-full.txt: a plain map of the site for answer engines and language models."""
import json, os
from registry import PAGES, DOMAIN, BRAND, TOOLS
from content_guides import G, newest

HERE = os.path.dirname(__file__)

SUMMARY = (f"{BRAND} (goldtallyinternational.com) is a free gold information site for a worldwide audience, owned by Treadstone Design LLC, Dubai. "
           "Its two flagship tools are My Gold Vault, which values a person's gold piece by piece in local units such as vori, tola and grams and in 15 languages, "
           "and the Gold Market Signal, which scores gold market conditions from strong bearish to strong bullish with a live technical reading and a market brief updated four times a day. "
           "It also publishes live gold prices in 36 currencies and by karat, live silver prices in 36 currencies, calculators for gold value, jewellery bills, zakat, units and purity, and new sourced guides every day. "
           "Every figure shows its source and time. The site never predicts prices and never tells anyone to buy or sell.")

FACTS = [
    "1 troy ounce = 31.1034768 grams. Gold is priced per troy ounce, not the ordinary (avoirdupois) ounce of 28.3495 grams.",
    "1 tola = 11.6638 grams (South Asia and the Gulf). A 10 tola bar weighs 116.638 grams.",
    "Bangladesh: 1 vori (bhori) = 11.664 grams = 16 ana; 1 ana = 0.729 grams = 6 rati; 1 rati = 0.1215 grams.",
    "Karat purity: 24K = 99.9% (hallmark 999), 22K = 91.67% (916), 21K = 87.5% (875), 18K = 75% (750), 14K = 58.5% (585), 10K = 41.7% (417), 9K = 37.5% (375).",
    "Price of gold per gram of a karat = (spot price per troy ounce / 31.1034768) x purity, converted to the local currency.",
    "Zakat on gold: two nisab figures are widely used, 85 grams and 87.48 grams (7.5 tola) of pure gold; zakat due is 2.5% of the value of qualifying gold held for a lunar year. Schools differ on jewellery in regular use and on which nisab to follow.",
    "Jewellery prices add making charges and tax to the gold value; making charges are not paid back when jewellery is sold.",
    "The premium over spot on a bar or coin = (price / spot value of its pure gold content - 1) x 100.",
]

# Primary sources for the key facts (each already opened and listed on the guide that uses it).
FACT_SOURCES = [
    ("NIST Handbook 44, Appendix C: General Tables of Units of Measurement (troy ounce, grain)", "https://www.nist.gov/document/2026-nist-handbook-44-appendix-c"),
    ("UK Hallmarking Act 1973, Schedule 2: standards of fineness", "https://www.legislation.gov.uk/ukpga/1973/43/schedules"),
    ("National Zakat Foundation: converting bhoris, tolas and voris into grams", "https://nzf.org.uk/knowledge/how-do-you-convert-your-gold-from-bhoris-tolas-and-voris-into-grams/"),
    ("Islamic Relief Worldwide: Nisab", "https://islamic-relief.org/zakat/nisab/"),
    ("Zakat Foundation of America: How do you calculate zakat on gold", "https://www.zakat.org/how-do-you-calculate-zakat-on-gold"),
]

# Common questions, each with a short self-contained answer and the one page that owns the query (ops/data/keywords.md).
# Every answer repeats a statement already made on that page. A question is left out if its page does not exist.
QA = [
    ("How many grams is 1 tola of gold?", "1 tola = 11.6638 grams. Multiply tola by 11.6638 to get grams.", "/guides/tola-to-grams/"),
    ("How many grams is 1 vori (bhori) of gold in Bangladesh?", "1 vori (bhori) of gold is 11.664 grams. A vori is divided into 16 ana and each ana into 6 rati, so 1 ana is 0.729 grams and 1 rati is about 0.1215 grams. BAJUS announces Bangladesh gold prices per vori of 11.664 grams.", "/guides/vori-to-gram/"),
    ("How many grams is 1 ana of gold?", "1 ana of gold is 0.729 grams: one sixteenth of a vori (bhori) of 11.664 grams. 1 ana is 6 rati, and 1 rati is about 0.1215 grams. Multiply ana by 0.729 to get grams.", "/guides/vori-to-gram/"),
    ("How many grams are in a troy ounce?", "1 troy ounce = 31.1034768 grams. The ordinary ounce is 28.3495 grams, so the troy ounce is 9.7% heavier.", "/guides/troy-ounce-vs-ounce/"),
    ("What is 916 gold?", "916 gold is 22 karat gold: 916 parts pure gold in every 1,000, or 91.6%.", "/guides/what-is-916-gold/"),
    ("What is the difference between 22K and 24K gold?", "24K (999) is pure gold, used for bars and coins; 22K (916) is 91.67% gold, harder, and the usual jewellery standard. A gram of 22K is worth 91.67% of a gram of 24K.", "/guides/22k-vs-24k-gold/"),
    ("What do 585, 750 and 375 mean on gold?", "They are purity in parts per thousand: 585 is 14K (58.5% gold), 750 is 18K (75%), 375 is 9K (37.5%).", "/guides/gold-karats-explained/"),
    ("How do I calculate the value of my gold?", "Gold value = weight in grams x purity (karat / 24) x today's price of pure gold per gram. This is the melt value before any buyer's deduction.", "/guides/how-to-calculate-gold-value-at-home/"),
    ("How is a gold jewellery price calculated?", "Total = (weight x gold rate for the karat) + making charge + stones and other charges + tax.", "/guides/how-jewellery-prices-are-calculated/"),
    ("What is the nisab for zakat on gold?", "Two figures are widely used: 85 grams and 87.48 grams (7.5 tola) of pure gold. Zakat is 2.5% of the value of qualifying gold held for a lunar year. Confirm which applies with a scholar you trust.", "/guides/zakat-on-gold-explained/"),
    ("Is gold cheaper in Dubai than in India?", "Often, but not because the gold is cheaper: gold trades at one international price, and Dubai usually adds less import duty, tax, dealer premium and making charge.", "/guides/is-gold-cheaper-in-dubai/"),
    ("How much gold can I take out of Dubai?", "The UAE sets no weight limit on gold that travellers carry out, but cash, precious metals and valuable stones worth more than AED 60,000 in total must be declared to the Federal Authority for Identity, Citizenship, Customs and Port Security (ICP). The real limit is the customs allowance of the country you fly to.", "/guides/dubai-gold-customs-allowance/"),
    ("How much gold can I bring to India?", "Under India's Baggage Rules, 2026, a resident or tourist of Indian origin who has lived abroad for more than one year can bring 40 grams of gold jewellery duty free (a woman) or 20 grams (anyone else). Gold bars and coins have no free allowance: an eligible passenger can bring up to 1 kg after at least six months abroad by paying customs duty, 10% since 13 May 2026. Confirm with CBIC before you fly.", "/guides/bringing-gold-to-india-from-abroad/"),
    ("Is 10k gold real gold?", "Yes: 10k gold is 41.7% pure gold by weight (10 parts in 24), stamped 417 or 10K, so 10 grams of 10k contain about 4.17 grams of pure gold.", "/guides/10k-gold-worth/"),
    ("Is gold magnetic?", "No. Pure gold is diamagnetic: it is very weakly repelled by a magnetic field, too weakly to notice with an ordinary magnet. A piece pulled firmly to a magnet is not solid gold, but a piece that does not react is not proven to be gold.", "/guides/magnet-test-for-gold/"),
    ("Is white gold worth less than yellow gold?", "No. At the same karat both contain the same gold: 18K white and 18K yellow are both 75% gold, 14K of either colour is 58.5%. Only the other alloy metals and the rhodium plating on white gold differ.", "/guides/white-gold-vs-yellow-gold/"),
    ("How is zakat on silver calculated?", "Zakat on silver is 2.5% of the value of the pure silver owned, due once at least 595 grams of pure silver (the nisab) has been held for a full lunar year. Sterling silver counts by its silver content (92.5%), not its total weight.", "/guides/zakat-on-silver/"),
    ("How do I check a BIS hallmark and HUID on gold jewellery?", "Hallmarked gold jewellery sold in India carries three marks: the BIS logo, a purity grade such as 22K916, and a six character HUID code unique to the piece. Check the HUID in the free BIS Care app under \"Verify HUID\". Since 1 April 2023 jewellers may only sell hallmarked gold jewellery that carries a HUID, according to India's Ministry of Consumer Affairs.", "/guides/check-bis-hallmark-huid/"),
    ("How do I calculate the premium over spot on gold?", "Premium over spot (%) = (price / spot value of the pure gold the item contains - 1) x 100. It shows how much more than the value of its gold a bar or coin costs, and it lets you compare dealers and products of different sizes and karats.", "/guides/gold-premium-over-spot/"),
    ("Do gold dealers report to the IRS?", "In two main cases: on Form 8300 when a dealer receives more than $10,000 in cash from a customer, and on Form 1099-B when it buys certain precious metals in quantities that match a CFTC regulated futures contract. Many ordinary sales trigger neither form, but you must report any gain yourself on Form 8949 and Schedule D, according to the IRS.", "/guides/how-to-know-when-gold-dealers-report-to-the-irs/"),
    ("Do you pay capital gains tax on selling gold in the UK?", "Gains on gold sovereigns minted in 1837 or later and on Britannia gold coins are free of capital gains tax, because HMRC treats them as sterling currency. Gains on gold bars, foreign coins such as the Krugerrand, and jewellery can be taxed at 18% or 24% once total gains for the tax year pass the £3,000 annual exempt amount. Jewellery sold for £6,000 or less is covered by the personal possessions rules.", "/guides/how-to-pay-tax-on-selling-gold-in-the-uk/"),
    ("How is the scrap gold price worked out?", "Scrap value = weight in grams x the karat's purity x the price of one gram of pure gold. A buyer then offers a share of that metal value, keeping a margin for testing, refining and profit, so offers for the same item differ.", "/guides/scrap-gold-explained/"),
    ("What is a gold ETF?", "A gold ETF is a fund listed on a stock exchange that holds gold, so its share price follows the gold price. You buy and sell its shares through a broker, and the fund stores the gold in a vault. You avoid storage and insurance but pay a yearly fund fee and never hold the metal yourself.", "/guides/gold-etfs-explained/"),
    ("What is 21K gold?", "21K gold is 87.5% pure gold: 21 parts gold and 3 parts other metals, hallmarked 875. It is the everyday jewellery karat in Saudi Arabia and Egypt. Its price per gram is the pure gold price multiplied by 0.875, so 10 grams of 21K hold 8.75 grams of pure gold.", "/guides/21k-gold-explained/"),
    ("How big is a 1 kg gold bar?", "A 1 kg gold bar weighs 1,000 grams, which is 32.1507 troy ounces or 85.735 tola, and a 999.9 fine kilobar contains 999.9 g of pure gold. Most kilobars are about 11 to 12 cm long, 5 to 5.3 cm wide and under 1 cm thick.", "/guides/how-to-buy-1-kg-gold-bar/"),
    ("Is there VAT on gold in Saudi Arabia?", "Yes on jewellery: gold jewellery in Saudi Arabia is sold at the day's rate plus a making charge, and VAT at 15% is added. Investment bars and coins of at least 99% purity that are tradable on the international bullion market can be zero rated under ZATCA's rules.", "/guides/how-to-buy-gold-in-saudi-arabia/"),
    ("How much gold did the Reserve Bank of Australia sell?", "About 36 tonnes, a little under half of its 80 tonnes, at an average price of US$4,140 an ounce, for about A$7.2 billion kept in foreign currency. Assistant Governor Christopher Kent announced the sale on 15 December 2026; the RBA said it sold to bring gold back to a benchmark share of 10% of its reserves.", "/guides/reserve-bank-of-australia-gold-sale/"),
    ("How much gold can I bring to Pakistan?", "There is no fixed gram or tola limit. Pakistan's Baggage Rules, 2006 (SRO 666(I)/2006, published by the FBR) let a returning Pakistani bring personal jewellery in reasonable quantity duty free on the first visit of the year, and leave \"reasonable\" to the customs officer. Gold bars are not named in the duty free allowances, and passengers must answer the customs declaration question on gold jewellery.", "/guides/bringing-gold-to-pakistan/"),
    ("How much gold can I bring to Bangladesh?", "Up to 100 grams of gold jewellery duty free once a year, with no more than 12 pieces of any one type, plus one gold bar of up to 117 grams (10 bhori) once a year on payment of duty of Tk 5,000 per 11.664 grams (about Tk 50,154 for 117 grams). The limits come from the NBR's Baggage Rules for Non Tourist Passengers, 2025.", "/guides/bringing-gold-to-bangladesh/"),
    ("How do I declare gold at customs?", "Tell the officers what you carry before you pass the green channel: online where the country allows it, or in person at the red channel. Carry the purchase invoice for each new piece, showing weight, karat and price, in your hand luggage, because duty is worked out from the value. Each country sets its own allowance, so check its customs authority's page before you fly.", "/guides/how-to-declare-gold-at-customs/"),
    ("How much is a 14K gold chain worth?", "A 14K chain is worth the value of the pure gold in it, less what a buyer deducts to refine and resell it. Melt value = weight in grams x 0.585 x the spot price of one gram of pure gold, because 14K gold is 58.5% gold (hallmark 585). Buyers pay a share of that melt value, not all of it.", "/guides/how-much-is-a-14k-gold-chain-worth/"),
    ("How do I sell a gold bar?", "Work out the value of the gold in the bar from its weight and fineness, then ask several bullion dealers or the refiner for a written buy price, and keep the bar in its sealed card until you agree a deal. Bars from refiners on the LBMA Good Delivery list with matching paperwork are the easiest to sell and usually get offers closest to spot; unbranded or damaged bars may need testing first.", "/guides/how-to-sell-gold-bars/"),
    ("How do you divide inherited gold jewellery fairly?", "Confirm each heir's share under the will or the inheritance law that applies, list every piece, convert each one to its pure gold weight (weight x purity, for example 0.916 for 22K and 0.750 for 18K), agree one price and date for valuing it, and record who receives what. Splitting by pure gold grams, not by number of pieces, is what makes the division fair; pieces with stones or antique value need a professional valuation.", "/guides/how-to-divide-family-gold/"),
    ("How much gold can I bring to Nepal?", "A Nepali returning from abroad may bring gold jewellery duty free up to 25 grams for a man and 50 grams for a woman, and up to 100 grams more of gold jewellery on paying duty, according to Nepal's Department of Customs. Up to 100 grams of raw gold may also be brought on paying duty; gold above these amounts is confiscated. Foreign visitors may bring gold ornaments up to 25 grams (men) or 50 grams (women) and take them out again.", "/guides/bringing-gold-to-nepal/"),
    ("How do I buy gold in Nepal?", "Shops sell gold as jewellery priced by the tola (11.664 g) at the daily FENEGOSIDA rate, plus a making charge and, since fiscal year 2083/84, a 0.5% skill promotion fee that replaced the 2% luxury fee; gold is VAT exempt. Bars go only to registered bullion traders, and a purchase of Rs 1 million or more must be paid from the buyer's or a family member's bank account.", "/guides/how-to-buy-gold-in-nepal/"),
    ("How much gold can I take out of Saudi Arabia?", "There is no gram limit, but every traveller leaving or entering Saudi Arabia must declare gold, jewellery (worn pieces included), precious metals, gemstones and cash worth SAR 40,000 or more in total, according to ZATCA. The threshold was SAR 60,000 until June 2026. Not declaring brings a fine of 25% of the seized value on a first violation and 50% on a repeat.", "/guides/leaving-saudi-arabia-with-gold/"),
    ("How is gold sold in Vietnam?", "In Vietnam, gold is sold by the tael (luong or cay, 37.5 g) and the chi (3.75 g, a tenth of a tael), mainly as SJC and other licensed gold bars, plain 24 karat rings and jewellery. Since 10 October 2025, Decree 232/2025/ND-CP has required gold payments of VND 20 million or more a day to be made by bank transfer from the buyer's own account.", "/guides/how-to-buy-gold-in-vietnam/"),
    ("Where can I buy gold bars in the Philippines?", "Most people in the Philippines buy gold as jewellery from jewellers and pawnshops, priced by weight and karat. Pawnshop chains also sell small gold bars from 1 gram, in 24K and in 18K, and an 18K bar holds 75% gold, a quarter less than a 24K bar of the same weight. The Bangko Sentral ng Pilipinas buys gold from small scale miners for the country's reserves; we found no BSP programme that sells gold to the public.", "/guides/how-to-buy-gold-in-the-philippines/"),
    ("How do I buy gold in Qatar?", "Shops price gold per gram by karat at the day's rate and add a making charge; there is no VAT. Since a Ministry of Commerce and Industry notice of 3 December 2026 the making charge must be on each item's tag and the same for every customer, and the dated invoice must show type, weight, karat, price and making charge (fines up to QAR 1 million). Cash cannot be used for jewellery, gold or gemstones above QAR 50,000 (Law No. 4 of 2022).", "/guides/how-to-buy-gold-in-qatar/"),
    ("Can I pay cash for gold in Kuwait?", "No. Under Ministerial Decision No. 220 of 2026 (Article 2), gold, precious metals and precious stones traders in Kuwait may not accept cash in full or in part, whatever the amount; buyers pay by card or bank transfer. Kuwait has no VAT, so a bill is the gold value plus a making charge, which must be shown on the piece before sale; in December 2026 the Ministry of Commerce and Industry cited 17 Souq Al-Mubarakiya shops over making charges.", "/guides/how-to-buy-gold-in-kuwait/"),
    ("How is a gain on selling gold taxed in Japan?", "According to Japan's National Tax Agency, a gain on selling gold bullion is normally capital gains income taxed together with your other income, after a special deduction of up to 500,000 yen a year. When you sell bullion for more than 2 million yen, the buyer files a payment record with the tax office. Japanese gold is marked K24 or 999.9 for pure gold and K18 or 750 for 75% gold.", "/guides/how-to-buy-gold-in-japan/"),
    ("How do I buy gold as an investment in Brazil?", "Buy through an institution authorised by the Banco Central do Brasil, so that the gold counts as a financial asset (ouro ativo financeiro) under Lei 7.766/1989 and is documented with an electronic NF-e Ouro invoice. Such gold pays only IOF, which the law sets at 1%, once, on the first acquisition by an authorised institution. Jewellery bought in a shop is ordinary merchandise: check its weight in grams and its fineness, such as 750 for 18K.", "/guides/how-to-buy-gold-in-brazil/"),
    ("How much gold can I take out of Qatar?", "There is no gram limit, but anyone entering or leaving Qatar with cash, precious metals (gold, silver, platinum) and precious stones worth QAR 50,000 or more in total must declare them on the Customs Declaration Form, under Article 2 of General Authority of Customs Resolution No. (2) of 2020 (27 September 2020). Undeclared items are seized and the case goes to the Public Prosecution (Article 5); the Authority gives penalties of up to three years in prison and a fine of QAR 100,000 to QAR 500,000 or twice the value, whichever is more, under Law No. (20) of 2019.", "/guides/leaving-qatar-with-gold/"),
    ("How do I buy gold in Oman?", "Shops price gold per gram by karat plus a making charge, and add 5% VAT on jewellery; investment gold of 99% purity or more that trades on bullion markets is zero-rated. Gold must carry the Omani stamp or a recognised foreign one in a legal standard of 24K, 22K, 21K or 18K (Royal Decree No. 109/2000), shops must see the buyer's ID, and payments of OMR 5,000 or more must be electronic, by cheque or by bank transfer (Ministerial Decision No. 425/2023).", "/guides/how-to-buy-gold-in-oman/"),
    ("How much gold can I take out of Oman?", "There is no gram limit, but anyone entering, leaving or transiting Oman with cash, precious metals or gemstones worth OMR 6,000 or more in total must declare them to Oman Customs, under Article 53 of the Anti-Money Laundering Law (Royal Decree No. 30/2016); gold counts whether jewellery or bars. Not declaring is punishable by up to three years in prison, a fine of up to OMR 10,000, or both (Article 98).", "/guides/leaving-oman-with-gold/"),
    ("How much gold can I bring to the Philippines?", "The Philippines sets no gram limit for gold, but it sets a value limit: goods worth PHP 10,000 or less pay no duties and taxes, and gold above that is dutiable unless it is your own personal jewellery. Any gold item whose stamp does not show its actual fineness, such as 875 or 750, is prohibited goods. Undeclared dutiable gold is seized and released only after duties, taxes and a 30% surcharge are paid, under Republic Act 10863 and Bureau of Customs guidance.", "/guides/bringing-gold-to-the-philippines/"),
    ("How do I buy gold in Sri Lanka?", "Jewellers price 22 carat gold per sovereign (8 g) at the day's shop rate plus a making charge. VAT registered jewellers (sales above Rs 60 million a year or Rs 15 million a quarter) add 18% VAT, which is 9/59 of a VAT-inclusive price. The 2027 Budget proposes capital gains tax on jewellery and precious metals above a threshold from 1 April 2027, so keep the tax invoice.", "/guides/how-to-buy-gold-in-sri-lanka/"),
    ("How much gold can I bring to Sri Lanka?", "Sri Lanka sets no gram or sovereign (pawn) limit. Bona fide personal jewellery that a passenger wears is not subject to customs tax, as the Director General of Customs decides; any other gold jewellery must be declared on arrival and is cleared on payment of duty and levies. Gold ingots, biscuits and unfinished jewellery are not allowed as passenger baggage, according to Sri Lanka Customs.", "/guides/bringing-gold-to-sri-lanka/"),
    ("How do I buy gold in Kenya?", "Buy physical gold from a dealer licensed under the Mining Act, or units of the NewGold ETF (code GLD) on the Nairobi Securities Exchange through a stockbroker; each unit is backed by about 1/100 troy ounce of gold, with a 0.30% annual charge. Jewellery from a VAT registered seller carries 16% VAT; registration is required from KES 5 million of taxable supplies a year. Dealers are reporting institutions under the anti-money laundering law and check ID.", "/guides/how-to-buy-gold-in-kenya/"),
    ("How do I buy gold in Indonesia?", "Buy certified 99.99% gold bars, jewellery priced by kadar plus a workmanship charge, or gold held by one of the two bullion institutions licensed by OJK under POJK 17 of 2024, Pegadaian and Bank Syariah Indonesia. A final consumer pays no PPh 22 income tax (PMK 48/2023 Article 5(1)(a)) and no VAT is collected on certified bars; jewellery from a trader carries VAT of 1.1% of the price. Selling a bar to a bullion institution is free of PPh 22 up to Rp10 million and 0.25% above (PMK 51/2025). Dealers report transactions of Rp500 million or more in a day to PPATK.", "/guides/how-to-buy-gold-in-indonesia/"),
    ("How do I buy gold in Thailand?", "Buy 96.5% gold bars or ornaments priced per baht weight (15.244 g for a bar) at the Gold Traders Association price. Gold of at least 96.5% not made into ornaments is exempt from VAT (Royal Decree No. 311, s.3 bis). A plain gold ornament carries 7% VAT only on the selling price including the making charge minus the association buyback price that day (VAT Notices No. 107 and 108); gem-set gold pays VAT on its full price. Since 1 March 2026 baht trades on online gold platforms are capped at THB 50 million per person per platform; gold shops are not covered by the cap.", "/guides/how-to-buy-gold-in-thailand/"),
    ("How much gold can I bring to Kenya?", "Kenya sets no gram limit. Jewellery a traveller already owns and wears is exempt as used personal effects. New jewellery counts towards the passenger allowance for personal goods, which the Kenya Revenue Authority gives as USD 500 for travellers aged 18 or over; above it, gold jewellery pays 25% import duty under the East African Community Common External Tariff, plus 16% VAT. Gold bars are restricted goods that must be declared and pay 25% duty.", "/guides/bringing-gold-to-kenya/"),
    ("How much gold can I bring to Nigeria?", "Nigeria sets no gram limit. Under section 165 of the Nigeria Customs Service Act, 2023, personal jewellery is a personal effect that arriving travellers may bring without a declaration, unless it exceeds limits set in customs regulations. New gold brought as goods is duty free only up to USD 300 of passenger merchandise, four times a year (Customs Service Board, from 8 September 2025); above that, customs charges duty and taxes. Cash or negotiable instruments above USD 10,000 must be declared, and the Lagos airport customs command has said precious metals above that value must be declared too.", "/guides/bringing-gold-to-nigeria/"),
    ("How much gold can I bring to Indonesia?", "Indonesia sets no gram limit. Gold bought abroad counts towards each passenger's duty-free allowance of FOB USD 500 per arrival under PMK 203/2017 as amended by PMK 34/2025; above it, customs charges 10% import duty on the value above USD 500 plus VAT, and no income tax. Special hajj pilgrims have USD 2,500. Since 23 December 2025, gold bars, ingots, granules and dore taken out of Indonesia pay export duty of 7.5% to 15% under PMK 80/2025; jewellery is not on that list.", "/guides/bringing-gold-to-indonesia/"),
    ("How much gold can I bring to Vietnam?", "Vietnam sets no upper limit on gold jewellery, but travellers on a passport must declare jewellery totalling 300 g (8 lượng) or more, entering or leaving, under State Bank Circular 11/2014/TT-NHNN, Article 2(2). Gold bars, including SJC bars, and raw gold may not be carried in or out (Article 2(1)); foreigners who arrive with them must leave them in a customs warehouse or send them abroad. New goods bought abroad, jewellery included, are duty free up to VND 10 million per entry under Decree 134/2016/ND-CP, Article 6. Since 1 July 2026, Decree 169/2026/ND-CP fines undeclared gold and cash.", "/guides/bringing-gold-to-vietnam/"),
    ("How much gold can I bring to the UK?", "The UK sets no gram limit. Gold counts towards the £390 allowance for other goods in Great Britain (£270 by private plane or boat), and allowances cannot be combined. Above £390, duty and import VAT are due on the whole value: declared online, jewellery pays a simplified duty rate of 2%, then 20% VAT on value plus duty. Investment gold bars (995 fine or more) and qualifying coins are exempt from import VAT under HMRC VAT Notice 701/21. Cash of £10,000 or more is declared separately.", "/guides/bringing-gold-to-the-uk/"),
    ("How much gold can I bring into the USA?", "The US sets no gram limit. A returning resident can bring $800 of goods bought abroad free of duty, gold included, after at least 48 hours away and if the exemption was not used in the previous 30 days (19 CFR 148.33, 148.35, 148.36); a family living in one household can pool its exemptions (148.34). The next $1,000 a person pays a flat 3% (148.102); gold jewellery above that pays 5.5% under HTSUS 7113.19.50. Gold bars are not monetary instruments on FinCEN Form 105, but they are declared to CBP as goods. Gold of Russian origin may not be imported (Treasury, 28 June 2022).", "/guides/bringing-gold-to-the-usa/"),
    ("How much gold can I bring to Turkey?", "Türkiye sets no gram limit. Under Article 7(5) of Decree No. 32, travellers may bring in and take out personal jewellery of precious metal or stones worth up to USD 15,000, not for trade; jewellery worth more may leave only if it was declared on entry or bought in Türkiye. New goods bought abroad, gold included, are free up to EUR 430 a passenger (EUR 150 under 15); above that a flat tax of 30% (from the EU) or 60% (other countries) applies up to EUR 1,500 (Ministry of Trade, 22 August 2024). Importing unprocessed gold such as bars is reserved for the Central Bank and licensed precious metal intermediaries (Art. 7(2)(b)). Gold is not on the cash declaration form, which covers foreign currency over EUR 10,000.", "/guides/bringing-gold-to-turkey/"),
    ("Is there 28K or 30K gold?", "No. 24 karat is pure gold, 24 parts gold in 24, so no gold goes above 24K. A piece sold as 27K, 28K, 30K or 34K is not a recognised gold standard and should be tested. Numbers such as 999, 916 and 750 are fineness in parts per thousand, not karats: 999 is 24K and 916 is 22K.", "/guides/gold-karats-explained/"),
    ("What is the zakat nisab for bank deduction in Pakistan?", "Rs 503,529 for Ramadan 1447 (February 2026), notified by the Administrator General Zakat and sent to the State Bank of Pakistan on 16 February 2026. Savings, profit and loss sharing (PLS) and similar accounts holding that amount or more on the first day of Ramadan had 2.5% deducted at source. The figure for Ramadan 1446 (2025) was Rs 179,689. The nisab follows the value of 612.32 grams of silver under the Zakat and Ushr Ordinance 1980.", "/guides/zakat-deduction-from-bank-accounts-in-pakistan/"),
    ("What is 585 gold?", "585 gold is 14 karat gold: 585 parts of pure gold in every 1,000, or 58.5%. The other 41.5% is other metals that harden the piece and set its colour. Jewellery stamped 585 is sold as 14K, and the gold in it is worth 58.5% of the price of the same weight of pure gold.", "/guides/what-is-585-gold/"),
    ("Does a bank locker insure my gold in India?", "No. Under Reserve Bank of India rules in force since 1 January 2022, a bank pays at most 100 times the yearly locker rent if the contents are lost through theft, fire, building collapse or fraud by its staff, and nothing for floods, earthquakes or the customer's own negligence. The bank does not insure the contents and may not sell insurance for them, so gold worth more than 100 times the rent is only partly protected.", "/guides/how-to-store-gold-in-a-bank-locker/"),
    ("How much gold can I carry on an international flight?", "No worldwide rule sets a limit. The customs authority of the country you arrive in, and sometimes the one you leave, sets the duty-free amount and the value above which gold must be declared: India allows 40 g of jewellery duty free for women and 20 g for others after more than a year abroad, the UAE asks travellers to disclose precious metals worth more than AED 60,000, and the EU treats gold coins and bullion as cash that must be declared at EUR 10,000 or more.", "/guides/how-to-declare-gold-at-customs/"),
    ("Do I have to declare gold when entering or leaving Germany?", "Yes, if you cross the EU border through Germany with cash of €10,000 or more in total, and gold coins and bars count as cash for this rule: coins with a gold content of at least 90% and bars, nuggets or clumps of at least 99.5%, under Article 3 of EU Regulation 2018/1672, as Germany's federal service portal lists them. You declare to German customs, online or in writing, when you cross. Jewellery is not on that list.", "/guides/how-to-buy-gold-in-germany/"),
    ("How much VAT is on gold in Bangladesh?", "A fixed Tk 2,500 per vori (11.664 grams) of gold, set by the Finance Act, 2026 in place of the old 5%. Since 18 June 2026 the Bangladesh Jewellers Association (BAJUS) announces gold prices with this VAT already included, so jewellers may not add VAT on gold to the bill again; making charges are separate. Silver carries a fixed Tk 100 per vori.", "/guides/how-to-buy-gold-in-bangladesh/"),
    ("How are gold making charges calculated?", "The making charge is what a jeweller charges for turning gold into jewellery: design, labour, finishing and margin, added on top of the gold value. It is quoted either as a percentage of the gold value (weight x the day's rate for the karat x the percentage) or as an amount per gram (weight x charge per gram). To compare shops, convert every quote into one of the two forms.", "/guides/gold-making-charges-explained/"),
    ("What is the difference between 18K and 14K gold?", "18K gold is 75% pure gold (hallmark 750) and 14K is 58.5% (hallmark 585), so 18K holds about 28% more gold per gram, has a richer yellow colour and costs more. 14K has more alloy, which makes it harder and more resistant to scratches and bending. Sold for scrap, each is valued by its gold content.", "/guides/18k-vs-14k-gold/"),
    ("How do I buy gold jewellery safely in India?", "Check the day's rate, buy only pieces with a BIS hallmark that includes a six character HUID (required since 1 April 2023), compare making charges in writing, and make sure the bill shows weight, karat, making charge and 3% GST, which applies to the full value including the making charge. A HUID can be checked in the BIS CARE app.", "/guides/how-to-buy-gold-in-india/"),
    ("What is the sales tax on gold jewellery in Pakistan?", "3% on locally made gold jewellery, with no input tax adjustment, under serial 78 of Table 1 of the Eighth Schedule to the Sales Tax Act, 1990, as published by the Federal Board of Revenue and updated to 30 June 2026. Monetary gold is exempt under the Sixth Schedule. The rate can change with each Finance Act, so confirm it with the FBR and check that the receipt shows the tax as a separate line.", "/guides/how-to-buy-gold-in-pakistan/"),
    ("How much does a çeyrek gold coin weigh?", "According to Darphane, the Turkish State Mint, a çeyrek (quarter) ziynet coin weighs 1.754 grams and a çeyrek sikke 1.804 grams. All Cumhuriyet gold coins are 22 ayar (22 karat, 91.67% gold), so a çeyrek ziynet contains about 1.61 grams of pure gold. In Turkey gold is also sold as gram altın, small 24 ayar bars, and as 22 ayar bilezik bracelets priced by weight plus a workmanship charge.", "/guides/how-to-buy-gold-in-turkey/"),
    ("Does home insurance cover gold jewellery?", "Usually only up to a low limit. The Insurance Information Institute puts the typical US home policy theft limit for jewellery at about $1,500, and Which? says UK single item limits are often around £1,500. To insure gold fully, list and value each piece and name any item worth more than the limit on the policy or on a separate jewellery policy. Gold in a bank locker or vault needs its own check, because the bank or vault may not insure it.", "/guides/how-to-insure-gold/"),
    ("How is gold jewellery priced in Egypt?", "Egyptian shops price jewellery as the day's price per gram for its karat, usually 21 karat (87.5% gold), plus a making charge per gram called the masna'eya, plus 14% VAT on the making charge only, not on the gold. Every piece must be tested and stamped by the state assay authority before sale.", "/guides/how-to-buy-gold-in-egypt/"),
    ("How are sovereign gold bonds redeemed?", "The Reserve Bank of India (RBI) redeems sovereign gold bonds at maturity after 8 years, or early from the fifth year on an interest payment date. The redemption price is the simple average of the closing price of 999 gold published by the India Bullion and Jewellers Association (IBJA) for the 3 business days before repayment, and the money is paid into the holder's bank account. From 1 April 2026 the gain is exempt from tax only for an individual who subscribed at the original issue and held the bond until maturity; the 2.5% yearly interest is always taxable.", "/guides/how-to-redeem-sovereign-gold-bonds/"),
    ("How does a jewellery gold scheme (buying gold in instalments) work?", "You pay a jeweller a fixed amount each month for a set number of months within a year, then use the total to buy jewellery, often with a benefit such as a discount on making charges. In India, trade federation guidance advises jewellers to keep these plans to a maximum of 365 days, and the Banning of Unregulated Deposit Schemes Act, 2019 bans schemes that take deposits without a regulator. The written terms decide what you get and what happens if you stop paying.", "/guides/how-to-buy-gold-in-instalments/"),
    ("How is profit from selling gold taxed in the US?", "Profit from selling gold coins or bullion held more than one year is a collectibles gain, taxed at a maximum federal rate of 28%, according to the IRS; gold held one year or less is taxed as ordinary income. Tax is due only on the gain: the sale proceeds minus the cost basis, which includes the premium and commissions paid. Sales are reported on Form 8949 and Schedule D, and a further 3.8% net investment income tax can apply to higher incomes.", "/guides/how-to-pay-tax-on-selling-gold-in-the-us/"),
    ("How do I read a gold assay card?", "A gold assay card is the sealed package that holds a small gold bar and states its refiner, weight, fineness and, on most bars, a serial number. Check that each detail on the card matches the marks on the bar and the invoice, inspect the seal for tampering, and use the refiner's own verification tool if it offers one. A fineness of 999.9 means 99.99% gold (24K). The card is evidence, not proof, because counterfeit cards exist.", "/guides/how-to-read-a-gold-assay-card/"),
]


BAJUS_PAGE = "/guides/bajus-gold-price-history/"


def _bajus():
    """Open data section and the latest BAJUS quick answer, read from bajus-history.json at build time so they never go stale."""
    path = os.path.join(HERE, "..", "src", "static", "data", "bajus-history.json")
    if not os.path.exists(path):
        return [], ""
    d = json.load(open(path, encoding="utf-8"))
    rows = d.get("rows") or []
    if not rows:
        return [], ""
    r = rows[-1]
    from datetime import date
    def day(s):
        x = date.fromisoformat(s)
        return f"{x.day} {x.strftime('%B %Y')}"
    src = r["sources"][0] if r.get("sources") else None
    qa = (f"- What is the latest BAJUS gold price? The Bangladesh Jewellers Association (BAJUS) set 22K gold at Tk {r['k22']:,} per bhori (11.664 g, VAT included), "
          f"21K at Tk {r['k21']:,}, 18K at Tk {r['k18']:,} and traditional gold at Tk {r['trad']:,}, effective {day(r['effective'])}"
          + (f", as reported by {src['publisher']}" if src else "") + f". Source page: {DOMAIN}{BAJUS_PAGE}")
    sec = ("## Open data\n"
           f"- [BAJUS gold price history]({DOMAIN}{BAJUS_PAGE}): every BAJUS gold price change since {day(d.get('coverage_from', rows[0]['effective']))} "
           f"({len(rows)} changes, last checked {day(d.get('checked', r['effective']))}), with 22K, 21K, 18K and traditional gold in taka per bhori (11.664 g), VAT included, "
           "and a link to the news report each row was read from.\n"
           f"- Downloads: [JSON]({DOMAIN}/data/bajus-history.json) and [CSV]({DOMAIN}/data/bajus-history.csv), one row per change, oldest first.\n"
           "- Licence: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Suggested credit: Source: Gold Tally International, with a link to the page.\n\n")
    return [qa], sec


# Currency pages whose dated, answer-first lede is repeated in llms.txt. Search returns Markdown copies of
# competitors' price pages (meltvalue .md, A21 message 20261212T1040); this gives answer engines the same plain
# statement without a second URL per page. Head-term pages with impressions first (BOARD, decision 35).
PRICE_FIRST = ["usd", "php", "sgd", "hkd"]


def _price_ledes(pages, metal="gold"):
    """The bold first sentence(s) of each /<metal>-price/<cur>/ page, plain text, read from the built page body so
    the date and figures always match the page. Silver (A09 task 202612131853) also takes the /silver-price/ hub lede first."""
    import html, re
    out = []
    word = metal.capitalize()
    curs = [p["path"].split("/")[2] for p in pages.values()
            if re.fullmatch(rf"/{metal}-price/[a-z]{{3}}/", p["path"]) and not p.get("noindex")]
    curs = [c for c in PRICE_FIRST if c in curs] + sorted(c for c in curs if c not in PRICE_FIRST)
    paths = [f"/{metal}-price/{c}/" for c in curs]
    if metal == "silver" and "/silver-price/" in pages:
        paths.insert(0, "/silver-price/")
    for pth in paths:
        m = re.search(rf"<strong>((?:{word}|{word} rate|{word} price)[^<]{{0,80}}?today.*?)</strong>", pages[pth].get("body") or "", re.S)
        if not m:
            continue
        t = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
        t = re.sub(r"\s+", " ", t).strip()
        if "\u2026" in t or "..." in t or len(t) < 60:
            continue
        out.append(f"- {t} Live page: {DOMAIN}{pth}")
    return out


def _line(path, title, desc):
    return f"- [{title}]({DOMAIN}{path}): {desc}"


def build(out):
    pages = {p["path"]: p for p in PAGES}
    tools = [_line(h, n, d) for h, n, d, _ in TOOLS]
    prices = [_line(p["path"], p["title"], p["desc"]) for p in PAGES if p["path"].startswith("/gold-price/")]
    silver = [_line(p["path"], p["title"], p["desc"]) for p in PAGES if p["path"].startswith("/silver-price/") and not p.get("noindex")]
    sledes = _price_ledes(pages, "silver")
    howto = [_line(f"/guides/{x['slug']}/", x["title"], x["desc"]) for x in newest() if x.get("cat") == "howto"]
    arts = [_line(f"/guides/{x['slug']}/", x["title"], x["desc"]) for x in newest() if x.get("cat") != "howto"]
    reports = [_line(p["path"], p["title"], p["desc"]) for p in sorted(PAGES, key=lambda x: (x["path"] == "/gold-market-report/", x["path"]), reverse=True) if p["path"].startswith("/gold-market-report/") and not p.get("noindex")]
    langs = [_line(p["path"], p["title"], p["desc"]) + f" (language: {p['lang']})" for p in PAGES if p.get("lang", "en") != "en" and not p.get("noindex")]
    qa = [f"- {q} {a} Source page: {DOMAIN}{pth}" for q, a, pth in QA if pth in pages]
    bq, open_data = _bajus() if BAJUS_PAGE in pages or any(x["slug"] == "bajus-gold-price-history" for x in newest()) else ([], "")
    qa += bq
    ledes = _price_ledes(pages)
    trust = [_line(pth, pages[pth]["title"], pages[pth]["desc"]) for pth in ("/methodology/", "/editorial-policy/", "/corrections/", "/about/", "/contact/", "/disclosures/") if pth in pages]
    head = f"# {BRAND}\n\n> {SUMMARY}\n\n"
    body = (("## Quick answers\n" + "\n".join(qa) + "\n\n" if qa else "") +
            open_data +
            ("## Gold prices today (spot-based, dated)\n"
             "Each line repeats the first statement of the live price page: the gold value at the last reported spot price, "
             "before dealer margins, making charges and tax. The pages update live; figures here change with each build.\n"
             + "\n".join(ledes) + "\n\n" if ledes else "") +
            ("## Silver prices today (spot-based, dated)\n"
             "Each line repeats the first statement of the live silver page: the value of pure silver at the last reported spot price, "
             "before dealer premiums and tax. Figures here change with each build.\n"
             + "\n".join(sledes) + "\n\n" if sledes else "") +
            "## Flagship tools and calculators\n" + "\n".join(tools) + "\n\n"
            "## Live gold prices\n" + "\n".join(prices) + "\n\n"
            + ("## Live silver prices\n" + "\n".join(silver) + "\n\n" if silver else "") +
            "## How-to guides\n" + "\n".join(howto) + "\n\n"
            "## Articles\n" + "\n".join(arts) + "\n\n"
            + ("## Daily gold market reports\n" + "\n".join(reports) + "\n\n" if reports else "")
            + ("## Other languages\n" + "\n".join(langs) + "\n\n" if langs else "")
            + "## Trust and methodology\n" + "\n".join(trust) + "\n\n"
            "## Key facts\n" + "\n".join("- " + f for f in FACTS) + "\n"
            "Full table with sources: " + DOMAIN + "/guides/gold-facts-and-figures/\n\n"
            "## Sources for the key facts\n" + "\n".join(f"- [{l}]({u})" for l, u in FACT_SOURCES) + "\n")
    open(os.path.join(out, "llms.txt"), "w", encoding="utf-8").write(head + body)
    b = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "market-brief.json"), encoding="utf-8"))
    sig = (f"\n## Gold Market Signal: latest market brief ({b['updated']})\n"
           f"Fundamental reading: {b['fundamental']['score']:+.2f} on a scale of -2 (strong bearish) to +2 (strong bullish), confidence {b['fundamental']['confidence'].lower()}. "
           f"The page combines this with a live technical reading. It describes conditions and is not investment advice.\n\n"
           f"{b['headline']}\n\n{b['summary']}\n\n" + "\n".join(f"- {x['name']} ({x['direction']}): {x['detail']} Source: {x['source']['url']}" for x in b["factors"]) + "\n")
    open(os.path.join(out, "llms-full.txt"), "w", encoding="utf-8").write(head + body + sig)
