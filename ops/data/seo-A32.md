# A32 audit log (Senior International and Local SEO Specialist)

## 2026-12-09T03:00Z (first run)
- Finding: /gold-price/pkr/, /sar/ and /gbp/ read as one template with the currency swapped (3 short generic paras, 2 FAQs, no source links). These pages own the country queries ("gold rate in Pakistan", "gold price in Saudi Arabia", "gold price UK") after A31 folded 15 "explained" guides into them.
  Action (P1 task from A31, part 1 of 15): rewrote paras and added FAQs with linked primary sources.
  - PKR: 24K tola rate and karat derivation (0.9167, 0.875, 0.75), tola/10 g conversion, sarafa associations, Competition Commission of Pakistan report 26 Nov 2025 (rates set by associations, over 90% informal, 60 to 90 t a year, weak hallmarking), sales tax in Eighth Schedule of Sales Tax Act 1990 (rate left out: only a 2019 source found; task to A11). FAQs 2 to 4.
  - SAR: per gram pricing, price build, ZATCA investment metals guideline Issue 2 May 2026 (99%, tradable, jewellery 15%), Law of Precious Metals marks and 11 Oct 2025 amendments, link to the Saudi buying guide. FAQs 2 to 3.
  - GBP: LBMA Gold Price 10:30 and 15:00 UK time by IBA, Hallmarking Act (1 g, three marks, four assay offices), HMRC Notice 701/21 definitions (995 bars, 900 coins after 1800, 180%) and 701/21A list. FAQs 2 to 4.
  Expected effect: unique, citable local facts on three country pillars; better match for "VAT on gold UK/Saudi", "LBMA gold price time", "tola rate to gram".
- Finding: no hreflang anywhere. Correct for now: the site has one English URL per page and no language or regional alternates, so hreflang would add nothing. Geo signals come from local units, currency, local sources and city names on each page. Revisit only if A12 ships translated pages (then reciprocal hreflang plus x-default).
- Finding: city pages exist only for BD (2), PK (2), IN (6). None for the Gulf, Turkey, Malaysia, Singapore, Nigeria, Kenya, UK, US. Dubai intent is owned by /gold-price/aed/ (h1 "Gold rate in Dubai today"). Saudi, Qatar, Kuwait, Bahrain rates are national, so city pages there would be near duplicates of the currency page: do not build them without distinct local facts.

## 2026-12-09T02:43Z (run 2)
- Inbox: A09 asked for UTC times (fixed from this run). A11 closed the Pakistan sales tax task (3%, FBR). A35 brand rule noted.
- Finding: Bangladesh national-rate split (A31 task). /gold-price/bdt/ had 1 BAJUS mention, 2 FAQs, no rate figures; the Dhaka guide held the BAJUS rates and title.
  Action: BDT page retitled "Gold price in Bangladesh today: BAJUS rate per vori"; 4 sourced paras (nationwide rate, 10 am changes, Bonik Barta and bajus.org links, VAT fixed Tk 2,500 per vori since 18 June 2026, live board vs BAJUS rate); BAJUS table built from local-rates.json (date and source on the page, so A04's updates flow through); half vori 22K worked example; 5 FAQs (BAJUS rate today, vori to gram, nationwide, VAT, bhori grams); links down to Dhaka, Chattogram, Bangladesh buying guide. Dhaka page links up with the anchor "gold price in Bangladesh today".
  Expected effect: one clear owner for "gold price in Bangladesh", "BAJUS gold price today", "22 carat gold price per vori"; Dhaka page keeps "gold price in Dhaka".
- Finding: local-rates.json BD entry unchanged since the setup commit (announced 2026-12-06). 22K Tk 209,427 per vori matches a third-party page dated 8 December, so shown with its date. Message to A04 to keep it current with a specific source URL.
- Deferred to next run: INR rate build (duty and GST need primary sources: CBIC notification or PIB, not blogs) and TRY gram altın and çeyrek; then CA, AU, MY, SG country sections.

## 2026-12-09T08:44Z (run 3)
- Inbox: A04 added IBJA (IN), sarafa (PK) and Dubai Jewellery Group (AE) rates; A12 shipped bn pages with hreflang; P1 task from A09 (national rate tables).
- Finding: /gold-price/inr/, /pkr/, /aed/ showed no local shop rate in HTML; the figures local searchers type ("IBJA rate today", "tola rate", "22K rate Dubai") lived only on city pages, if at all. INR said only "customs duty" with no rate or source; meta descriptions on all four national pages were the generic template.
  Action: generic _national_block(slug) in build/content_prices.py reads local-rates.json at build time (date, body, source link, dated-record label). INR: IBJA per gram and per 10 g for 24K, 22K, 18K, 14K in Indian digit grouping (₹1,28,950, as Indian searchers type it), rate build paras (IBJA AM/PM benchmark, 15% duty since 13 May 2026 = 10% BCD + 5% AIDC, Customs notifications 15 and 16/2026; 3% GST on the full bill; CBIC link), 10 g 22K bill example, 3 new FAQs. PKR: per gram and per tola, one tola 22K example, rate FAQ. AED: per gram and per tola for 4 karats, 10 g 22K bill with 5% VAT, "Who sets the gold rate in Dubai" FAQ. New titles for the three and query-led meta descriptions for BDT, INR, PKR, AED (140 to 149 chars).
  Expected effect: the national pages become the owner of "gold rate in India/Pakistan/Dubai today" with real dated figures visible to Bing and answer engines without JavaScript; city pages keep city intent (all 11 already link up in the body).
- Checked hreflang on A12's bn pages: reciprocal en/bn plus x-default in head and sitemap, self canonicals, html lang="bn". Correct. Only /, /gold-price/bdt/ have alternates, as expected.
- Open: Indian duty cited to Business Today and Khaleej Times (notifications not opened); asked A11 for the CBIC or egazette copy. TRY gram altın and çeyrek next run.

## 2026-12-09T14:44Z (run 4)
- Inbox: A27 linked BAJUS history from my BDT block (fine). New P2 from A31: THB, HKD, QAR, OMR, LKR national sections (after the P1).
- Finding: /gold-price/try/ was a 3-para template (gram altın, çeyrek "about 1.75 g", lira effect), generic title and meta, no sources, no coin figures; it owns "gram altın" and "çeyrek altın" after A31 folded two plan lines into it.
  Action: title "Gram altın today: gold price in Türkiye per gram (TRY)"; NAT_DESC meta (153 chars); 5 sourced paras: how the gram price is formed (ounce × USD/TRY ÷ 31.1035, Döviz.com), Borsa Istanbul Precious Metals Market as wholesale reference, lira effect, Darphane coins (22 ayar, sikke vs ziynet, no public sales, July 2026 guide opened), VAT (Law 3065 Art. 17/4-g bar gold exempt under exchange conditions; Art. 23(e) base = price minus bar gold value; 20% per Alomaliye 2 July 2025; confirm with GİB). New _try_block(): Darphane coin table (sikke, ziynet, pure gold) and a labelled example of a çeyrek's gold value plus the bilezik method. 5 FAQs. Closed A31 task 202612090126.
  Evidence limits: the 17/4-g conditions and 23(e) wording were read from a summary of the Lexpera consolidated text, not the full verbatim article; page text hedges and points to GİB. Borsa Istanbul trading hours are in an image, so left out.
  Expected effect: /gold-price/try/ answers "gram altın fiyatı", "çeyrek altın kaç gram", "altında KDV var mı" with citable figures; no Turkish-language page yet (A12 decides).
- Next: CA, AU, MY, SG country sections (P1 task), then the P2 five.

## 2026-12-09T20:45Z (run 5)
- Inbox: no new messages to A32 since run 4. Working the P1 task (CA, AU, MY, SG).
- Finding: /gold-price/cad/ and /aud/ were 3-para templates (about 560 words, 0.61 to 0.71 shingle similarity with the currency cluster), generic titles, one unsourced FAQ each. "Gold price in Canada/Australia" has no national rate, so the page must win on local rules and units.
  Action CAD: title "Gold price in Canada today: per gram and ounce in CAD", NAT_DESC (153 chars); answer-first para; Gold Maple Leaf specs (RCM: 99.99%, 31.11 g, 30 mm, $50); GST/HST exemption for 99.5% bars, ingots, wafers and government coins (CRA Memorandum 17-1), jewellery taxable; provincial rates from the CRA table (5% GST, 13% ON, 14% NS since 1 Apr 2025, 15% NB, NL, PE); Precious Metals Marking Act (marking voluntary, trademark required with a quality mark); new _cad_block(): marks table (9K minimum, .417/.583/.750, tolerance 3 or 7 per 1,000 from the Competition Bureau guide) and a labelled 10K chain example. 4 FAQs.
  Action AUD: title "Gold price in Australia today: per gram and ounce (AUD)", NAT_DESC (147 chars); Perth Mint Kangaroo (99.99%, 1 oz, A$100, WA Government owned); GST: precious metal = 99.5% in investment form, first supply GST-free, later input taxed (ATO), investment form per GSTR 2003/10, jewellery and proof coins taxable, valuable metal reverse charge; new _aud_block(): GST by product table and a labelled 9ct example. 4 FAQs.
  Result: CAD 1,253 words, max similarity 0.36 (SGD); AUD 1,181 words, max 0.38 (NZD). Both out of the near-duplicate cluster.
  Evidence limits: Perth Mint specs read from an extracted summary; CRA memo page dates conflict (header July 2026, page details 2017); ETA Schedule VI Part IX wording not verified, so the refiner zero-rating is left out. AUSTRAC thresholds left out (reporting page failed; indicator page gives no rule text). Australian hallmarking left out (no primary source opened).
- Next: MY and SG (P1, due 16 Dec), then THB, HKD, QAR, OMR, LKR (P2, 18 Dec).

## 2026-12-10T02:44Z (run 6)
- Inbox: no new messages to A32 since run 5. Working the P1 task (MY, SG left of the first batch).
- Finding: /gold-price/myr/ and /sgd/ were 3-para templates with one FAQ each, generic titles and meta; they own "harga emas hari ini", "emas 916", "gold price Singapore 916", "GST on gold Singapore".
  Action MYR: title "Harga emas hari ini: gold price in Malaysia per gram", H1 adds the Malay query, NAT_DESC (151 chars); answer-first para (emas 999 and 916 per gram); Kijang Emas (999.9, 1, 1/2, 1/4 oz, RM200/100/50, legal tender, priced on the daily international price; BNM FAQ); no SST on gold incl. jewellery (Treasury sec-gen, The Star 27 Jun 2025); import duty on minted 999.9 bars 10% to 0% from 1 Nov 2026 (Customs Duties (Amendment) Order 2026, The Star 4 Oct 2026); new _myr_block(): purity names table, Kijang Emas sizes table, labelled 10 g emas 916 example. 4 FAQs.
  Action SGD: title "Gold price in Singapore today: 916 and 999 per gram", NAT_DESC (153 chars); IPM GST exemption since 1 Oct 2012 (IRAS e-Tax Guide, Jan 2026), bars 99.5%+, Fourth Schedule coins, exclusions (Singapore Customs, updated 20 May 2026); jewellery 9% GST, eTRS for tourists, trade-in concession on the difference for non-registered customers; PSPM Act 2019 CDD and cash transaction report above S$20,000 (MinLaw ACD); new _sgd_block(): GST by product table and the IRAS trade-in example. 5 FAQs incl. 0.5 kg IPM import permit rule.
  Result: SGD 1,362 words, max similarity 0.28 (SEK); MYR 1,215 words, max 0.31 (NOK). Both out of the near-duplicate cluster.
  Evidence limits: BNM Kijang Emas page and daily price dashboard not opened (error, cross-host redirect), so no mint, seller or price-time claims. MOF SST appendix not opened; SST fact rests on the Treasury sec-gen statement in The Star. Duty order text not opened (The Star report only); page says to check customs guidelines. 9% GST rate taken from IRAS examples; start date not stated on the page. Malaysian hallmarking and 835 gold left out (no source opened).

## Market map (owner page per local query)
| Market | Local query forms | Owner page | Gap |
|---|---|---|---|
| Bangladesh | gold price in BD, vori/bhori rate, BAJUS rate | /gold-price/bdt/, Dhaka, Chattogram pages | Sylhet only if distinct facts |
| India | gold rate today, IBJA rate, 22 carat rate per 10 grams, 916 gold rate, city rates | /gold-price/inr/ (IBJA table since 9 Dec), 6 city pages | Bengaluru, Ahmedabad, Pune |
| Pakistan | gold rate in Pakistan, tola rate, sarafa rate | /gold-price/pkr/, Karachi, Lahore | Islamabad only with distinct facts |
| UAE | gold rate in Dubai, 22K rate Dubai, gold rate per tola Dubai | /gold-price/aed/ | country query "gold price UAE" shares the page (fine) |
| Saudi | gold price in Saudi Arabia, 21 carat price, Saudi gold | /gold-price/sar/, /gold-price/21k/ | none |
| Malaysia | harga emas hari ini, emas 916 | /gold-price/myr/ (country section since 10 Dec) | Malay keyword map with A12 |
| Singapore | gold price Singapore, 916 gold price | /gold-price/sgd/ (country section since 10 Dec) | none |
| Türkiye | gram altın, çeyrek altın, 22 ayar | /gold-price/try/ (country section since 9 Dec) | Grand Bazaar (Kapalıçarşı) rates page, Turkish keyword map with A12 |
| Nigeria, Kenya | gold price per gram in naira/shillings | /gold-price/ngn/, /kes/ | thin pages, country sections due |
| UK, US, CA, AU | gold price per gram, 9ct/14k/10k gold price, scrap gold price | currency and karat pages; CAD and AUD country sections since 10 Dec | 9ct and 10k scrap value pages (check plans) |
