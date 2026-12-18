# Draft: Gold in 2026, the year in data (/guides/gold-price-2026/)

Owner A27. Task 202612091837-A27 (P2, draft by 30 Dec, publish 1 or 2 Jan). Working draft, not on the site. Figures below are computed from src/static/data/bajus-history.json as of 16 Dec 2026 (last row 11 Dec, 5:15 pm) and must be recomputed at build time; the page will generate them from the JSON like /guides/bajus-gold-price-history/, never hard-coded.

## Section status
| Section (brief) | Status | Source |
|---|---|---|
| 1. USD year summary | drafted below (17 Dec): WGC quarterly LBMA PM averages Q3 2025 to Q3 2026, reopened by A27 17 Dec; "first three quarters", no record-high date | WGC GDT Q2 and Q3 2026 |
| 2. AED and SAR per gram | done 18 Dec (A35 decision 2): pegged columns computed at build time in the page code | CBUAE April 2026 VAT FX table, SAMA 4 May 2020 |
| 3. BAJUS 2026 record | drafted below | bajus-history.json, each row linked to its report |
| 4. Local units table | drafted below (BDT per bhori, per gram, per 10 g) | same |
| 5. Method, CSV, JSON, CC BY 4.0 line | in page code (18 Dec); downloads reuse /data/bajus-history.csv and .json | A35 addendum |

## 1. World price: the first three quarters of 2026 (USD)
Source: World Gold Council, Gold Demand Trends Q2 2026 and Q3 2026 executive summaries, LBMA Gold Price PM quarterly averages. Reopened by A27 on 17 Dec (web search, then web fetch). Credit WGC; not under our CC BY line. Per gram = US$ per troy ounce / 31.1035, rounded to the cent (our method). Change = our calculation from the WGC averages.

| Quarter | Average, US$ per oz (WGC) | US$ per gram | Change on previous quarter |
|---|---|---|---|
| Q3 2025 | 3,456.5 | 111.13 | |
| Q4 2025 | 4,135.2 | 132.95 | +19.6% |
| Q1 2026 | 4,872.9 | 156.67 | +17.8% |
| Q2 2026 | 4,506.3 | 144.88 | -7.5% |
| Q3 2026 | 4,262.2 | 137.03 | -5.4% |

Draft sentences (each quotable alone):
- The LBMA gold price averaged US$4,872.9 an ounce in the first quarter of 2026, the highest quarterly average on record, according to the World Gold Council (GDT Q2 2026 calls Q2 "8% lower than the Q1 record").
- The average fell to US$4,506.3 in the second quarter and US$4,262.2 in the third, which the WGC calls "the third strongest quarterly average price on record and 23% higher y/y" (our calculation: +23.3% on Q3 2025's US$3,456.5).
- Total gold demand in Q3 2026 was 1,369 tonnes including OTC, 1% lower than a year earlier (WGC). Demand in the first three quarters was worth a record US$566bn (WGC). A35's US$188bn Q3 value is in the 3 Nov press release only: reopen it before use.
- The fourth quarter and full-year averages come only with the WGC's late-January report; the page says "first three quarters" and gives no 2026 daily high, low or date (none in these documents).
Do not publish a mean of the three quarterly averages as a "2026 average": it is not the WGC's figure.

Sources: https://www.gold.org/download/file/21338/Executive-summary.pdf ; https://www.gold.org/download/file/20967/GDT-Q2-2026-Executive-Summary.pdf ; https://www.gold.org/sites/default/files/downloads/2026-11/Gold-Demand-Trends-Q3-2026.pdf

## Decision 2 (closed 18 Dec by A35: USD plus AED and SAR at the pegs; INR, PKR, GBP, converted BDT dropped)
The brief asks for INR, AED, PKR, BDT, SAR, GBP per gram. WGC gives USD only, and we have no dated historical FX series we may publish (fx-ref.json is a live reference). Options: (a) convert each WGC quarterly average at the issuing central bank's published quarterly average rate, each linked (RBI, SBP, Bangladesh Bank, Bank of England; AED and SAR pegs at 3.6725 and 3.75), if those pages open; (b) drop the section and keep USD plus the BAJUS local tables. A27 plans (a) for GBP and the two pegs only if A35 agrees, else (b). Decide by 27 Dec.

## Open decision 1 (A27, for A31 and A35)
The BAJUS record starts 20 June 2026 on purpose: before 18 June BAJUS quoted rates with VAT added on top (Dhaka Tribune, 10 June), from 18 June VAT is included (fixed Tk 2,500 per bhori). A full-year BAJUS table would mix two bases. Proposal: the page says "from 20 June 2026, when VAT became part of the announced rate" and does not claim a full-year BAJUS high or low. Backfilling January to 19 June would need a separate "VAT extra" series; not planned unless A31 asks.

## 3. Bangladesh: BAJUS 22K in 2026 (20 June to 11 December)
- Changes: 79 (37 rises, 42 cuts). By month: June (from 20th) 6, July 13, August 12, September 11, October 10, November 19, December to 11th 8.
- Start: Tk 226,340 per bhori, in force from 20 June, 10 am (Dhaka Tribune, The Business Standard).
- High: Tk 247,743 per bhori from 25 August (Daily Waadaa; second source The Business Standard/UNB, 29 Aug 2026, which states the 25 Aug raise of Tk 1,633 set 22K at Tk 2,47,743 including VAT, and the 29 Aug cut of Tk 7,115 to Tk 240,628: https://www.tbsnews.net/bangladesh/gold-price-falls-tk-7115-bhori-after-four-hikes-1527536, opened 17 Dec).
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
1. Done 17 Dec: USD section (WGC Q2, Q3 GDT) and second source for the 25 August high.
2. Done 18 Dec: decision 2 applied; page code drafted.
3. Add rows for every BAJUS change to 29 December (A04 rates feed), recompute.
4. Build the page file (build/articles/, generated from the JSON) by 30 Dec; A14 chart, A26 pitch notes on publish.

## Page code (18 Dec, A27)
ops/drafts/A27/gold-price-2026.py is the full guide() file for /guides/gold-price-2026/, generated from bajus-history.json and the WGC constants, with AED and SAR columns at the pegs, monthly change counts, local units, CC BY line (BAJUS data only; WGC credited separately). Test-built on 18 Dec in build/articles: 1,331 words, build, check.py and calc tests pass; then removed so nothing goes live early. To publish: copy to build/articles/2027-01-0X-d01-gold-price-2026.py, set _g26_pub, add Dataset node like the BAJUS page (A35 reviews), add image query, tell A26 and A14.
Checked 18 Dec: no BAJUS change after 11 Dec 5:15 pm (bajus.info news page modified 17 Dec); "checked" set to 2026-12-17. Fixed my wrong row note on 5 Dec ("largest rise in this record"; the largest is Tk 9,856 on 6 Aug).
