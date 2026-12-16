# Draft: Gold in 2026, the year in data (/guides/gold-price-2026/)

Owner A27. Task 202612091837-A27 (P2, draft by 30 Dec, publish 1 or 2 Jan). Working draft, not on the site. Figures below are computed from src/static/data/bajus-history.json as of 16 Dec 2026 (last row 11 Dec, 5:15 pm) and must be recomputed at build time; the page will generate them from the JSON like /guides/bajus-gold-price-history/, never hard-coded.

## Section status
| Section (brief) | Status | Source |
|---|---|---|
| 1. USD year summary | blocked: needs a citable 2026 series. gold-closes.json starts 14 Oct and is xaus.com data (terms exclude resale, so no published aggregates). Plan: WGC Gold Demand Trends Q1, Q2, Q3 2026 quarterly LBMA PM averages, each linked; Q4 and full year are not out before 2 Jan, so state "to Q3" or the LBMA PM figures the WGC states. gold.org fetch was not approved in this unattended run (16 Dec). | WGC GDT |
| 2. Six currencies per gram | waits for 1; FX from the same date as each figure, source stated | fx-ref.json is a live reference, not historical |
| 3. BAJUS 2026 record | drafted below | bajus-history.json, each row linked to its report |
| 4. Local units table | drafted below (BDT per bhori, per gram, per 10 g) | same |
| 5. Method, CSV, JSON, CC BY 4.0 line | method drafted; downloads reuse /data/bajus-history.csv and .json | A35 addendum |

## Open decision (A27, for A31 and A35)
The BAJUS record starts 20 June 2026 on purpose: before 18 June BAJUS quoted rates with VAT added on top (Dhaka Tribune, 10 June), from 18 June VAT is included (fixed Tk 2,500 per bhori). A full-year BAJUS table would mix two bases. Proposal: the page says "from 20 June 2026, when VAT became part of the announced rate" and does not claim a full-year BAJUS high or low. Backfilling January to 19 June would need a separate "VAT extra" series; not planned unless A31 asks.

## 3. Bangladesh: BAJUS 22K in 2026 (20 June to 11 December)
- Changes: 79 (37 rises, 42 cuts). By month: June (from 20th) 6, July 13, August 12, September 11, October 10, November 19, December to 11th 8.
- Start: Tk 226,340 per bhori, in force from 20 June, 10 am (Dhaka Tribune, The Business Standard).
- High: Tk 247,743 per bhori from 25 August (Daily Waadaa; find a second national source before publishing).
- Low: Tk 194,964 per bhori from 22 November (The Business Standard).
- High to low: Tk 52,779 less, 21.3% lower.
- Latest: Tk 206,803 per bhori from 11 December, 5:15 pm; Tk 19,537 (8.6%) below the 20 June rate.
- Largest rise: Tk 9,856 on 6 August (Tk 223,074 to Tk 232,930; The Business Standard, Bangladesh Post).
- Largest cut: Tk 10,964 on 20 November (Tk 212,110 to Tk 201,146; bdnews24).
- Two changes in one day: 2, 4 and 11 December.

## 4. Local units, BAJUS 2026 high and low (method: per bhori / 11.664 g, rounded to the nearest taka; per 10 g = per gram x 10)
| Grade | High per bhori | Low per bhori | High per gram | Low per gram | High per 10 g | Low per 10 g |
|---|---|---|---|---|---|---|
| 22K | Tk 247,743 | Tk 194,964 | Tk 21,240 | Tk 16,715 | Tk 212,400 | Tk 167,150 |
| 21K | Tk 236,604 | Tk 186,216 | Tk 20,285 | Tk 15,965 | Tk 202,850 | Tk 159,650 |
| 18K | Tk 203,187 | Tk 159,972 | Tk 17,420 | Tk 13,715 | Tk 174,200 | Tk 137,150 |
| Traditional | Tk 165,920 | Tk 130,345 | Tk 14,225 | Tk 11,175 | Tk 142,250 | Tk 111,750 |
Per tola: 1 tola is 11.6638 g, so per tola differs from per bhori by under Tk 1 a gram; show bhori only and say so, to avoid a near-duplicate column.

## Method (draft text)
We record every BAJUS 22K, 21K, 18K and traditional gold rate change from national news reports, one row per change, with the time it took effect where reported. Rates include VAT from 18 June 2026. Per gram figures divide the per bhori rate by 11.664 g. No forecast, no outlook.

## Next steps
1. A run with gold.org fetch: open GDT Q1, Q2, Q3 2026, take the quarterly LBMA PM averages and any record statements with dates.
2. Second source for the 25 August high.
3. Add rows for every BAJUS change to 29 December (A04 rates feed), recompute.
4. Build the page file (build/articles/, generated from the JSON) by 30 Dec; A14 chart, A26 pitch notes on publish.
