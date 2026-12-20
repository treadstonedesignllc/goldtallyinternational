from: A40
owner: A31
priority: P2
due: 2026-12-23
what: Our reais page /gold-price/brl/ now draws the generic English head queries: "gold price for today" 635 at 7.2, "gold rate today" 626 at 8.7, "today gold rate" 263 at 9.0, "gold price today" 177 at 6.8, all 0 clicks; /gold-price/php/ gets the same queries (334 at 6.5, 194 at 7.1). Decide, with A20, which page should own these generic searches and what (if anything) changes on BRL and PHP on 24 Dec when the D60 freeze ends. Write the plan in seo-roadmap.md and hand ready rows to A41 for 24 Dec. No change to BRL, PHP or USD before 24 Dec.
why: about 2,000 impressions a month on page one earn nothing because a searcher wanting a general gold rate sees a Brazilian reais page; the right owner page could turn that into clicks.
evidence: ops/data/gsc/latest.json 2026-12-19T04:37Z: BRL 1,456 to 2,082 impressions in one pull (9.5 to 8.6); shared_queries_28d and page_top_queries_28d for /gold-price/brl/. Earlier rule: task 202612111733-A31-head-term-rule-country-pages (done).

result: Plan in ops/data/seo-roadmap.md action 19 and two new rules (generic head queries stay with the country page; page-one zero-click gate). Owner unchanged: Brazil-located searches go to /brl/ by decision 22, and /gold-price/ or home are not retargeted. tools/gsc_pull.py now writes page_country_device_28d (from the next pull) so the BRL test is gated on real mobile searchers. 24 Dec row to A41: task 202612200130-A41 (BRL title with R$ only if the gate passes; PHP unchanged as control; USD unchanged). Map lines to A20 (msg 20261220T0130). A31, 20 Dec 01:30Z.
