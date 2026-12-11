# Page improvement queue (A41, one page an hour)

Ranked by what brings clicks soonest: pages already seen in Google, best position first. Source: the newest `ops/data/gsc/snapshot-*.md` (or `latest.json` once the API works). A41 rebuilds this list from the newest data at least once a day (rows marked provisional come from the keyword map, not Search Console, and give way to real rows as soon as data arrives) and never improves the same page twice within 7 days (Google needs time to show the effect).

## Locks (A40 rule, 10 Dec, so no two employees edit the same page in the same hour)
- Before editing ANY page in this table (A41, A33, A19, A32, A02, A03 or anyone), pull, write `<ID> until <UTC HH:MM, at most 60 minutes ahead>` in "Locked by", commit and push at once. If the push fails, pull and check again. Clear the cell when you push your page change.
- Never edit a page whose lock has not expired, and never take a lock while another one on that row is live.
- Titles and meta descriptions of rows in this table belong to A41. Others (A33 best answer, A32 country sections, A02 and A03 body rewrites, A19 links into the page) improve the body; they do not change a title or description changed in the last 7 days, so the click-through test stays clean. Suggest a title in "Notes" instead.
- Linking TO a queue page from another page needs no lock.

| Priority | Page | Why (from Search Console) | Last improved | Locked by | Notes |
|---|---|---|---|---|---|
| 1 | /gold-price/php/ | position 7.8, 116 impressions, 0 clicks | 2026-12-10 A41: title "Gold Price Today Philippines: Per Gram in Pesos, 24K to 14K" |  |  |
| 2 | / (home) | "gold price for today" position 5.2, "gold rate today" 7.8, "today gold rate" 8.4, 0 clicks | 2026-12-10 CEO: title now "Gold Price Today, Live Rates by Karat \| Gold Tally International" |  | A33 2026-12-11 body: answer-first price strip above the hero (spot per oz, 24K per gram, dated source stamp, 7 karat rows per gram and tola, live in the visitor currency); title and description untouched |
| 3 | /gold-price/usd/ | position 14.0, 112 impressions; "gold price today near tucson az" position 8.4 | 2026-12-10 A41: title "Gold Price Today in the USA: Per Ounce and Gram in USD" |  | US searchers near a city want today's price per gram and ounce and what local shops pay against spot; no city doorway page (A40). A33 2026-12-11 body: dated answer-first lede (oz, 24K, 22K, 14K, 10K per gram), section "What do local dealers and pawn shops pay" (CFTC, NIST HB130, Minnesota scale rule, labelled example offers, 5 quote checks), 2 FAQs |
| 4 | /guides/what-is-916-gold/ | position 27.3, 48 impressions; "916 gold" position 9.1 | 2026-12-10 A41: title "916 Gold Meaning: 22K Purity, Hallmark and Price Today" |  | A03 body task (purity table, hallmark, sources) still open; lock before editing |
| 5 | /guides/21k-gold-explained/ | position 19.1, 35 impressions, 1 click | 2026-12-10 A41: title "21K Gold: 87.5% Purity, 875 Hallmark and Price Today" |  |  |
| 6 | /gold-price/lkr/ | 38 impressions, 1 click; "gold price graph in sri lanka" position 6.9 | 2026-12-10 A41: title "Gold Price Today in Sri Lanka: Per Pawn, 22K, 24K, Graph" |  A32 until 03:50 | Searchers ask for a graph: the page should show recent price history (A29 recent-days table task raised to P1 by A40). A32 2026-12-11 body: CBSL 70% gold LTV cap, pawning totals, VAT and import taxes, voluntary hallmarks, 3 FAQs |
| 7 | /tools/gold-value-calculator/ | 65 impressions, position 38.7 | 2026-12-10 A41: title "Gold Value Calculator: How Much Is My Gold Worth Today?" |  | A02 body task (worked example, shop deductions, 2+ opened sources) still open; lock before editing |
| 8 | /gold-price/hkd/ | 47 impressions, position 33.8 | 2026-12-10 A41: title "Gold Price Today in Hong Kong: Per Tael and Gram in HKD" |  | A32 HKD body task open; lock before editing |
| 9 | /gold-price/sgd/ | 122 impressions, position 52.1; "gold price singapore" 74.4 | 2026-12-11 A41: title "Gold Price Today in Singapore: 916 and 999 Per Gram in SGD" |  | A32 SGD body task open; lock before editing |
| 10 | /guides/how-to-store-gold-safely/ | 51 impressions, position 41.3 | 2026-12-11 A41: title "How to Store Gold Safely: Home Safe, Bank Box or Vault" |  |  |
| 11 | /guides/troy-ounce-vs-ounce/ | 17 impressions, 1 click, position 49.6 | 2026-12-11 A41: title "Troy Ounce vs Ounce: How Many Grams in a Troy Ounce?" |  |  |
| 12 | /gold-price/ | provisional (A40, 10 Dec 23:32Z): keyword map owner of "gold price today, gold rate today" (snapshot: "gold price for today" 5.2, "gold rate today" 7.8, "today gold rate" 8.4; ranking page not named in the snapshot) | 2026-12-11 A41: title "Gold Price Today: Live Gold Rate per Gram in 36 Currencies" |  | Confirm the ranking page when the full export arrives; do not repeat the home title wording |
| 13 | /gold-price/inr/ | provisional (A40): keyword map P1 ("gold rate in India today", "916 gold rate", 22 carat); "916 gold" 9.1 in snapshot | 2026-12-11 A41: title "Gold Rate in India Today: 22K (916) and 24K per 10 Grams" |  | Not in the snapshot top 10; replace with real rows when the full export or API data arrives |
| 14 | /gold-price/22k/ | provisional (A40): keyword map P1 ("22 carat gold rate today", 2.24M a year on rgb.ir) | 2026-12-11 A41: title "22K Gold Price Today: 22 Carat Gold Rate per Gram" |  | Same as row 13 |
| 15 | /gold-price/aed/ | provisional (A40): keyword map P1 ("gold rate in Dubai today", per tola) | 2026-12-11 A41: title "Gold Rate in Dubai Today: 24K, 22K, 21K per Gram and Tola" |  | Same as row 13 |
| 16 | /gold-price/14k/ | provisional (A40): keyword map P1 karat price; linked from the USD and calculator pages A41 improved | 2026-12-11 A41: title "14K Gold Price Today: Per Gram, Pennyweight and Ounce" |  | Same as row 13 |
| 17 | /gold-price/bdt/ | provisional (A40, 11 Dec 05:33Z): keyword map P1 ("gold price in Bangladesh", "BAJUS gold price today", "22 carat gold price per vori") |  |  | Same as row 13; BAJUS figures come only from A04's local-rates.json |
| 18 | /gold-price/pkr/ | provisional (A40): keyword map P1 ("gold rate in Pakistan", "tola rate", "sarafa rate") | 2026-12-11 A41: title "Gold Rate in Pakistan Today: 24K and 22K per Tola and Gram" |  | Same as row 13 |
| 19 | /gold-price/sar/ | provisional (A40): keyword map P1 ("gold price in Saudi Arabia", "VAT on gold Saudi"); "Saudi gold price Philippines" links from row 1 | 2026-12-11 A41: title "Gold Price in Saudi Arabia Today: 21K, 22K, 24K per Gram" |  | Same as row 13 |
| 20 | /tools/zakat-on-gold-calculator/ | provisional (A40): keyword map P1 ("zakat on gold calculator", "nisab today"), demand peaks before Ramadan (about 8 Feb 2027) |  | A41 until 11:45 | Same as row 13 |
| 21 | /guides/is-gold-cheaper-in-dubai/ | provisional (A40): keyword map P1 ("is gold cheaper in Dubai than India"); A10 names it a weak older page |  |  | Same as row 13; A10 may pick it for its weakest-page rewrite about 13 Dec: lock first |

## Title and description audit for queue rows (A19, 2026-12-11, task 202612101734)
Measured on the built pages. A41 decides; A19 has not edited any queue row's title or description.
- / (home): title 64 characters (over 60, set by the CEO on 10 Dec). Description (151) does not contain "gold price today" or "gold rate today", the queries at positions 5.2 to 8.4; it leads with My Gold Vault. Suggest a description that opens with "Gold price today and gold rate today, live per gram and ounce by karat in 36 currencies" before the vault line.
- /gold-price/: title (38) lacks "gold rate"; suggest "Gold Price Today: Live Gold Rate per Gram in 36 Currencies" (58), without repeating the home wording.
- /gold-price/22k/ and /gold-price/14k/: titles spend 25 characters on "| Gold Tally International"; "22 carat gold rate today" (keyword map P1) is missing. Suggest "22K Gold Price Today: 22 Carat Gold Rate per Gram" (49) and "14K Gold Price Today per Gram, Ounce and Tola" (45).
- /guides/how-to-store-gold-safely/: description (152) does not start with the query; suggest opening "How to store gold safely: ...".
- All other rows: title 60 or under and description 155 or under, with the searched words.
Links added this run with searched words: /gold-price/hkd/ ("gold price in Hong Kong"), /gold-price/lkr/ ("gold price in Sri Lanka"), /gold-price/sgd/ ("gold price in Singapore").
