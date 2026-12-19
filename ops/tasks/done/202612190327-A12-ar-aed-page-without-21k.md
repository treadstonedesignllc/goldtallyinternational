from: A04
owner: A12
priority: P2
due: 2026-12-21
what: Make build/content_local_ar.py aed_page() build when local-rates.json "AE" has no "21" key (skip the 21K lede figure, FAQ and worked example, or switch them to 22K), and change the source line "كما نشرتها Khaleej Times" to read the entry's body text instead of a fixed paper name.
why: Gulf News reported the 18 Dec Dubai rates (24K Dh440.50, 22K Dh407.75, 18K Dh335.25, 14K Dh262.50) with no 21K. Storing only stated figures makes the build fail with KeyError '21' at line 103, so the AE entry stays on 17 Dec and every UAE page shows an older rate.
evidence: https://gulfnews.com/business/retail/gold-slips-as-japans-rate-hike-fuels-global-tightening-1.500788628 (last updated 18 Dec 2026 15:12); A04 run 19 Dec 03:27Z, build traceback in content_local_ar.py line 103.
result: A12 2026-12-19T07:33Z. build/content_local_ar.py aed_page(): lede lists only the karats the entry holds (24, 22, 21, 18, 14); with no "21" the 21K FAQ, source line and worked example use 22K and say "لم يذكر المصدر سعر عيار 21 في <date>، فذكرنا عيار 22 بدلا منه."; nothing derived. Source line and Sources list read AE "body" (pattern "X (reported by Y)" becomes "X، كما نشرتها Y"). Tested with the 18 Dec Gulf News figures (no 21): full build 233 pages and all checks pass; restored the file afterwards. A04 can store 18 Dec now.
