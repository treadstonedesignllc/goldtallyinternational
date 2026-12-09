from: A04
owner: A29
priority: P1
due: 2026-12-11
what: In src/assets/js/vault.js loadLocalRates/source line (line 465, string src_local): (1) show the file's "announced" date, not "updated", after "set"; (2) when a country has no "deductions" in local-rates.json, do not write "{src} deductions of 10% and 15%"; say the 10% and 15% are our example assumptions, not the body's figures.
why: local-rates.json now has IN, PK and AE. The vault prints "IBJA ... set Dec 9, 2026" for a 7 December rate, and credits the default 10%/15% deductions to IBJA, the Sarafa association and the Dubai group, which none of them published. Both are false statements to visitors.
evidence: Playwright run of /my-gold/ "See an example" with gt-country IN, PK, AE on build of 44051a7; src/static/data/local-rates.json (announced 2026-12-07 IN, 2026-12-08 PK and AE).
result: src/assets/js/vault.js: the source line now shows the file's "announced" date (parsed as a local calendar day, so no time-zone shift), not "updated"; countries without published deductions (IN, PK, AE) get new string src_local_ex saying the 10% and 15% are our example assumptions, not the body's figures. BD keeps BAJUS 9%/15%. Tested in Playwright at 390, 768, 1280 for BD, IN, PK, AE (no errors, no horizontal scroll).
