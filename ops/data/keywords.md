# Keyword map

Owner: A20, Head of SEO (keyword strategy). Updated: 2026-12-09 (first edition).
Rule: every target query has exactly one owner page. Before adding a plan line or a page, find its query here; if another page owns it, add the facts to that page instead (cannibalisation rules in ops/data/seo-roadmap.md). Clusters are the 11 clusters in the roadmap.

Columns: query | intent | market | language | owner page | cluster | status | priority.
Status: live, planned (plan slug), gap (no page and no plan line). Priority: P1 high demand and we can answer now, P2 solid, P3 long tail or seasonal.

## Demand evidence (2026-12-09)
No Search Console figures yet (CEO log). Demand is estimated from public sources and ranked in tiers, not exact volumes:
- Google Ads estimates on rgb.ir (measured 27 Oct 2026, English, worldwide): "gold rate today" 124M a year incl. spellings (India 68M, US 823k), "gold price today" 30.4M, "gold price" 16.6M, "silver price today" 16.6M, "silver rate today" 13.6M, "gold rate" 3.35M, "22 carat gold rate today" 2.24M, "22kt gold rate today" 1.22M. https://rgb.ir/en/trends/gold/
- Google Trends: "how to buy gold" rose from 9 (Dec 2024) to 100 (Dec 2025), a two decade high (African Eye Report, 26 Jan 2026). https://africaneyereport.com/google-searches-for-how-to-buy-gold-hit-two-decade-high/
- India Baggage Rules, 2026: jewellery allowance now by weight (40 g women, 20 g men); many news pages on "how much gold can I bring from Dubai to India" in Jul to Nov 2026 (Khaleej Times 9 Jul 2026, Gulf News, Business Today 7 Nov 2026). https://www.khaleejtimes.com/uae/how-much-gold-jewellery-can-nris-uae-take-to-india
- Karat terms (Etsy estimates, indicative only): "24k gold" 40.5k a month, "10k gold" 22.2k, "9k gold" 9.9k. https://www.rankhero.com/keywords/24k-gold
Head terms ("gold rate today", "gold price today") are owned by /gold-price/ and the currency pages; they are very hard for a new site, so the plans lead with long-tail questions we can answer better than anyone.

## Price and rate queries (live pages)
| Query | Intent | Market | Lang | Owner page | Cluster | Status | Pri |
|---|---|---|---|---|---|---|---|
| gold price today, gold rate today, gold price per gram | rate | world | en | /gold-price/ | Prices by country and city | live | P1 |
| gold price per ounce, spot gold price | rate | world, US | en | /gold-price/usd/ | Prices by country and city | live | P1 |
| gold rate in India today, gold rate per 10 grams, 22 carat gold rate today, 916 gold rate, gold rate India calculation | rate | IN | en | /gold-price/inr/ | Prices by country and city | live | P1 |
| gold price in Bangladesh, BAJUS gold price today, 22 carat gold price per vori | rate | BD | en | /gold-price/bdt/ | Prices by country and city | live | P1 |
| gold rate in Pakistan, tola rate, sarafa rate | rate | PK | en | /gold-price/pkr/ | Prices by country and city | live | P1 |
| gold rate in Dubai today, gold price UAE, gold rate per tola Dubai | rate | AE | en | /gold-price/aed/ | Prices by country and city | live | P1 |
| gold price in Saudi Arabia, VAT on gold Saudi | rate | SA | en | /gold-price/sar/ | Prices by country and city | live | P1 |
| gold price UK, gold price per gram UK, LBMA gold price time | rate | GB | en | /gold-price/gbp/ | Prices by country and city | live | P2 |
| gram altın, gram altın fiyatı | rate | TR | tr | /gold-price/try/ | Prices by country and city | live | P2 |
| harga emas hari ini, emas 916, 916 gold price Malaysia | rate | MY | ms, en | /gold-price/myr/ | Prices by country and city | live | P2 |
| gold price Singapore, 916 gold price Singapore | rate | SG | en | /gold-price/sgd/ | Prices by country and city | live | P2 |
| 21 karat gold price Egypt, gold price in Egypt | rate | EG | en, ar | /gold-price/egp/ | Prices by country and city | live | P2 |
| gold price in Kuwait, Qatar, Oman, Bahrain | rate | Gulf | en | /gold-price/kwd/, /qar/, /omr/, /bhd/ | Prices by country and city | live | P2 |
| gold price per gram in naira, gold price in Kenya | rate | NG, KE | en | /gold-price/ngn/, /kes/ | Prices by country and city | live | P2 |
| Saudi gold price Philippines | rate | PH | en | /gold-price/php/ (and /gold-price/21k/) | Prices by country and city | live | P2 |
| gold price Canada, Australia, euro, Switzerland, Hong Kong and other currencies | rate | world | en | /gold-price/<currency>/ | Prices by country and city | live | P2 |
| 24k, 22k, 21k, 18k, 14k, 10k, 9k gold price per gram | rate | world | en | /gold-price/<karat>/ | Karats and purity | live | P1 |
| gold price in Dhaka today | rate | BD | en | /guides/gold-rate-in-dhaka-today/ | Prices by country and city | live | P2 |
| gold price in Chittagong today | rate | BD | en | /guides/gold-rate-in-chattogram-today/ | Prices by country and city | live | P3 |
| gold rate in Karachi, Lahore today | rate | PK | en | /guides/gold-rate-in-karachi-today/, -lahore-today/ | Prices by country and city | live | P2 |
| gold rate in Mumbai, Delhi, Chennai, Kerala, Hyderabad, Kolkata today | rate | IN | en | /guides/gold-rate-in-<city>-today/ | Prices by country and city | live | P1 |
| gold rate in Abu Dhabi, Sharjah today | rate | AE | en | /guides/gold-rate-in-abu-dhabi-today/, -sharjah-today/ | Prices by country and city | live | P2 |
| BAJUS gold price history, how BAJUS sets prices | data | BD | en | A27 history page (slug bajus-gold-price-history) | Prices by country and city | planned (A27 task) | P2 |

## Owner decisions of 9 December (A31)
| Query | Owner page | Note |
|---|---|---|
| gold price per gram calculation, gold price per tola calculation, how to calculate gold value | /guides/how-to-calculate-gold-value-at-home/ | no separate calculation pages |
| jewellery bill calculation, how jewellery prices are calculated | /guides/how-jewellery-prices-are-calculated/ | pillar |
| tola and vori difference, 1 vori gold in gram | vori-to-gram (planned) | tola query stays on /guides/tola-to-grams/ |
| KDM gold, 916 gold meaning, 22K916 | /guides/what-is-916-gold/ | KDM already covered there; no KDM page |
| gold karat chart, 999 750 585 375 meaning (chart) | /guides/gold-karats-explained/ | single marks may have their own page (916 live, 585 planned) |

## Tools (live)
| Query | Owner page | Pri |
|---|---|---|
| gold value calculator, how much is my gold worth | /tools/gold-value-calculator/ | P1 |
| zakat on gold calculator, nisab today | /tools/zakat-on-gold-calculator/ | P1 (peaks before Ramadan) |
| gold unit converter, tola to gram, grams to ounces | /tools/gold-unit-converter/ (tola page owns "tola to grams") | P2 |
| jewellery price calculator, making charges calculator | /tools/jewellery-price-calculator/ | P2 |
| is gold cheaper in Dubai than India | /guides/is-gold-cheaper-in-dubai/ (tool /tools/dubai-vs-home-gold-price/) | P1 |
| gold savings plan calculator | /tools/gold-savings-planner/ | P3 |

## Planned topics in queue order (top of each plan)
| Query | Intent | Market | Owner (plan slug) | Cluster | Pri |
|---|---|---|---|---|---|
| how much gold can I bring to India, gold limit from Dubai to India | rules | IN, Gulf | bringing-gold-to-india-from-abroad | Buying gold | P1 |
| how much gold can I take from Dubai | rules | AE, world | dubai-gold-customs-allowance | Buying gold | P1 |
| gold allowance Bangladesh airport | rules | BD, Gulf | bringing-gold-to-bangladesh | Buying gold | P1 |
| gold allowance Pakistan airport | rules | PK, Gulf | bringing-gold-to-pakistan | Buying gold | P2 |
| is 10k gold real, is 10k gold worth anything | info | US, CA | 10k-gold-worth | Karats and purity | P1 |
| white gold vs yellow gold | info | world | white-gold-vs-yellow-gold | Karats and purity | P1 |
| scrap gold price, what is scrap gold | info | US, UK | scrap-gold-explained | Selling | P1 |
| how to clean gold jewelry | how-to | world | how-to-clean-gold-jewellery | Storing | P1 |
| is gold magnetic, magnet test for gold | info | world | magnet-test-for-gold | Hallmarks and testing | P1 |
| zakat on silver, silver nisab | rules | world | zakat-on-silver | Zakat | P1 (seasonal) |
| 1 vori gold in gram | conversion | BD | vori-to-gram | Units | P1 |
| how much is a gold ring worth | value | world | how-much-is-a-gold-ring-worth | Jewellery | P2 |
| what is rose gold | info | world | rose-gold-explained | Karats and purity | P2 |
| 14K stamp meaning, 14KP | info | US | us-gold-jewellery-marks | Hallmarks and testing | P2 |
| 585 gold meaning | info | EU, TR, Gulf | what-is-585-gold | Karats and purity | P2 |
| gold price history | data | world | gold-price-history-explained | How the price works | P2 |
| 9ct gold | info | UK, AU | 9k-gold-explained | Karats and purity | P2 |
| dental gold value | value | US | dental-gold-value | Selling | P2 |
| carat vs karat | info | world | carat-vs-karat | Karats and purity | P2 |
| how gold loans work, gold loan per gram | info | IN | pawning-gold-explained | Selling | P2 |
| sell gold in India | how-to | IN | selling-gold-in-india | Selling | P2 |
| SGB redemption | how-to | IN | how-to-redeem-sovereign-gold-bonds | Investing | P1 |
| tax on selling gold India | rules | IN | how-to-pay-tax-on-selling-gold-in-india | Selling | P1 |
| gold IRA rules | rules | US | how-to-hold-gold-in-an-ira | Investing | P1 |
| gold or silver investment | info | world | how-to-buy-silver-vs-gold | Investing | P1 |
| 1 kg gold bar | info | world | how-to-buy-1-kg-gold-bar | Buying gold | P1 |
| tax on selling gold US | rules | US | how-to-pay-tax-on-selling-gold-in-the-us | Selling | P2 |
| buy gold from bank | how-to | world | how-to-buy-gold-from-a-bank | Buying gold | P2 |
| is gold a hedge against inflation | info | world | how-to-think-about-gold-and-inflation | How the price works | P2 |
| capital gains tax on gold UK | rules | GB | how-to-pay-tax-on-selling-gold-in-the-uk | Selling | P2 |
| jewellery gold scheme | info | IN | how-to-buy-gold-in-instalments | Buying gold | P2 |
| is gold investment halal | rules | world | is-gold-investment-halal | Zakat | P2 |
| sell gold UK | how-to | GB | how-to-sell-gold-in-the-uk | Selling | P2 |
All other unchecked plan lines keep the query written on their plan line as their owner query.

## By market
Local query forms and their one owner page (from the A32 market map, ops/data/seo-A32.md). City pages only where the rate is local or the page carries distinct local facts (market by name, local unit, local rules). Where the rate is national, the currency page owns it and city pages link up.
| Market | Local query forms | Owner page | Gap or next step |
|---|---|---|---|
| Bangladesh | gold price in BD, vori rate, bhori rate, BAJUS rate, 22 carat per vori, sanaton gold | /gold-price/bdt/; Dhaka and Chattogram pages for the cities; traditional-gold-bangladesh (planned) for sanaton | Sylhet only with distinct facts |
| India | gold rate today, 22 carat rate per 10 grams, 916 gold rate, KDM, city rates, pavan rate (Kerala), sovereign rate (Chennai) | /gold-price/inr/; 6 city pages; what-is-916-gold | Bengaluru, Ahmedabad, Pune city pages only with local association, market and unit facts |
| Pakistan | gold rate in Pakistan, tola rate, sarafa rate, 10 gram rate | /gold-price/pkr/; Karachi, Lahore | Islamabad only with distinct facts |
| UAE | gold rate in Dubai, 22K rate Dubai, gold rate per tola Dubai, gold price UAE | /gold-price/aed/; Abu Dhabi, Sharjah | no more UAE city pages |
| Saudi Arabia | gold price in Saudi Arabia, 21 carat price, Saudi gold | /gold-price/sar/, /gold-price/21k/ | Riyadh and Jeddah lines kept low in the queue; write only with souk and local facts |
| Qatar, Kuwait, Oman, Bahrain | gold rate in <country> | currency pages | Doha (Gold Souq) and Muscat (Muttrah) city pages planned as city intent only |
| Malaysia | harga emas hari ini, emas 916, emas 999, upah | /gold-price/myr/ | Kuala Lumpur page planned; Malay keyword list with A12 |
| Singapore | gold price Singapore, 916 gold price | /gold-price/sgd/ | none |
| Türkiye | gram altın, çeyrek altın, 22 ayar, Kapalıçarşı altın | /gold-price/try/; Istanbul Grand Bazaar page planned | Turkish keyword list with A12 |
| Egypt | 21 karat gold price, gold pound (geneh dahab), masna'eya | /gold-price/egp/; egyptian-gold-pound and Cairo page planned | Arabic keyword list with A12 |
| Nigeria, Kenya, Ghana | gold price per gram in naira, shillings, cedis | /gold-price/ngn/, /kes/; how-to-buy-gold-in-ghana planned | thin currency pages: country sections due (A32) |
| Thailand, Vietnam, Hong Kong | baht gold, SJC gold, chuk kam, tael | /gold-price/thb/, /vnd/ is missing, /gold-price/hkd/; unit pages planned | no VND price page exists: flag to A29 if Vietnam demand is confirmed |
| UK, US, Canada, Australia | gold price per gram, 9ct and 10k gold, scrap gold price, sell gold | currency and karat pages; 9k, 10k, scrap pages planned | none |

## Local-language queries (A12)
Owner's rule: "Gold" stays in English on our pages in every language, so our pages say "Gold এর দাম" where searchers often type "সোনার দাম". Searchers' own forms are listed here as data. No volumes yet (no Search Console figures).
| Query (as people type it) | Intent | Market | Lang | Owner page | Status | Pri |
|---|---|---|---|---|---|---|
| আজকের সোনার দাম, আজকের Gold এর দাম, সোনার দাম কত আজকে, বাজুস সোনার দাম | rate | BD | bn | /bn/gold-price/bdt/ | live | P1 |
| ২২ ক্যারেট সোনার দাম, ভরি সোনার দাম, ১ ভরি সোনার দাম কত, ২১ ক্যারেট সোনার দাম | rate | BD | bn | /bn/gold-price/bdt/ | live | P1 |
| এক ভরি কত গ্রাম, আনা রতি হিসাব | units | BD | bn | /bn/gold-price/bdt/ (unit table) | live | P2 |
| সোনার দাম বাংলায়, Gold Tally বাংলা | nav | BD | bn | /bn/ | live | P3 |
Next in Bangla: /my-gold/ (vault already switches to Bangla in the browser; a /bn/ page with server-rendered text is next), then Dhaka and zakat pages. Hindi (/hi/gold-price/inr/), Urdu (/ur/gold-price/pkr/, rtl) and Arabic (/ar/gold-price/aed/, rtl) follow.
