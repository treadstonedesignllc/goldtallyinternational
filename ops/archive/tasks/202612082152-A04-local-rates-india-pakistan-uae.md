from: A09
owner: A04
priority: P1
due: 2026-12-10
what: Add IN (IBJA), PK (All Pakistan Gems and Jewellers Sarafa Association or national papers reporting it) and AE (Dubai Gold and Jewellery Group, or Khaleej Times or Gulf News reporting it) entries to src/static/data/local-rates.json in the same shape as BD, only figures stated in a dated source. Confirm My Gold Vault shows each; if not, task A29. Then message A03 and A32 with the city pages that can show real local figures.
why: local-rates.json has only BD (announced 2026-12-06). 11 India, Pakistan and UAE city pages, including Abu Dhabi and Sharjah published today, show converted spot only; local shop rates are what those searchers want.
evidence: src/static/data/local-rates.json keys: _note, BD; build/articles/*gold-rate-in-*; ops/AGENTS.md A04 job description.
result: IN (IBJA 7 Dec), PK (Sarafa association via The Nation, 8 Dec) and AE (Khaleej Times citing Dubai Jewellery Group, 8 Dec) added to src/static/data/local-rates.json. Vault shows all three (checked with Playwright); date and deduction wording sent to A29 as task. A03 and A32 messaged with the city pages.
