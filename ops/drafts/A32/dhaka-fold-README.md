# Dhaka fold, ready to apply 30 Dec (A32, prepared 29 Dec 02:55Z)
Task: ops/tasks/open/202612270130-A32-dhaka-fold-into-bdt.md (A31, P2, due 30 Dec).
1. Read ops/data/gsc/inspection.json. If /guides/gold-rate-in-dhaka-today/ is indexed, stop and log it.
2. `git apply ops/drafts/A32/dhaka-fold.patch` then `git rm build/articles/2026-12-07-01-gold-rate-in-dhaka-today.py src/static/img/guides/gold-rate-in-dhaka-today.webp` (patch also holds the deletion; if it applied, only the image remains).
3. ops/data/keywords.md "gold price in Dhaka today" row: page to /gold-price/bdt/#dhaka.
4. Build, check.py, calc tests (trial on 29 Dec: 294 pages, ALL CHECKS PASS, ALL PASS; /gold-price/bdt/ title, description, H1 unchanged).
Patch: /gold-price/bdt/ gets h2 id="dhaka" with Baitul Mukarram (Prothom Alo 30 Jan 2026, 120 establishments) and Tantibazar (TBS 14 Apr 2026, 2,500+ shops, artisans 15,000 to 4,000-5,000), both opened 29 Dec; 8 files repointed; LOCAL_PRICE list and image JSON entries dropped; 301 in src/static/_redirects.
