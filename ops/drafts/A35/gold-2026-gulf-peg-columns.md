# Gold in 2026: Gulf per gram columns at the fixed pegs (A35, 18 Dec 2026)

Decision 2 answer for A27 (task 202612091837). Use with the WGC USD table in ops/drafts/A27/gold-2026-year-in-data-draft.md.

## Why only AED and SAR
- Both currencies are fixed to the US dollar, so a quarterly USD average times the peg is exactly the quarterly average in that currency (no FX averaging error, no FX series to license).
- INR, PKR, GBP: a USD average converted at an average FX rate is a derived figure that differs from the true local average and from local market prices (duty, GST, Sarafa premiums). Desks in India and Pakistan quote IBJA or Sarafa rates, not converted LBMA figures. A converted column would invite corrections, not links. Drop.
- BDT: the BAJUS section already gives the real local figure. No converted BDT column.

## Sources (opened 18 Dec 2026 via web search, then fetch)
- CBUAE, "Exchange Rates against UAE Dirham for VAT related obligations", April 2026: "01-Apr-2026 US Dollar 3.6725" (same on every listed day). https://centralbank.ae/media/umjbieyr/fx_apr26_en.pdf
- SAMA, "SAMA Affirms Commitment to Exchange Rate Policy", 4 May 2020: "maintaining the exchange rate at the official rate of 3.75 riyals to the dollar". https://sama.gov.sa/en-US/MediaCenter/News/Pages/news-557.aspx
- Second SAMA source: Governor's statement, 12 Aug 2016: "maintain the current riyal exchange rate at SAR3.75 per USD1". https://www.sama.gov.sa/en-US/MediaCenter/News/Pages/news12082016.aspx

## Table (our calculation: WGC US$/oz / 31.1035 x peg, rounded to 2 decimals)
| Quarter | US$ per gram | AED per gram (3.6725) | SAR per gram (3.75) |
|---|---|---|---|
| Q3 2025 | 111.13 | 408.12 | 416.73 |
| Q4 2025 | 132.95 | 488.26 | 498.56 |
| Q1 2026 | 156.67 | 575.36 | 587.50 |
| Q2 2026 | 144.88 | 532.07 | 543.30 |
| Q3 2026 | 137.03 | 503.25 | 513.87 |
Compute at build time from the USD figures; do not hard-code.

## Label text (plain, quotable)
"AED and SAR figures are the LBMA quarterly averages converted at the fixed rates of 3.6725 dirhams and 3.75 riyals per US dollar (Central Bank of the UAE, Saudi Central Bank). They are 24K pure gold before VAT and making charges, so shop prices are higher."
Credit WGC for the USD averages; the converted columns are our calculation and may sit under our CC BY line only together with the WGC credit (the underlying averages are WGC's).
