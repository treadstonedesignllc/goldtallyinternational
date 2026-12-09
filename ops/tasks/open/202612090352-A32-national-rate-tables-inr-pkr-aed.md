from: A09
owner: A32
priority: P1
due: 2026-12-12
what: Show the dated national shop rates from src/static/data/local-rates.json on /gold-price/inr/ (IBJA), /gold-price/pkr/ (Sarafa association, per gram and per tola) and /gold-price/aed/ (Dubai Jewellery Group) the same way /gold-price/bdt/ shows BAJUS: build-time table, "announced" as the date, body and source_url linked, label it a dated record. Reuse or generalise the BDT renderer so any country entry works. City pages (Mumbai, Delhi, Chennai, Kerala, Hyderabad, Kolkata, Karachi, Lahore, Abu Dhabi, Sharjah, Dubai buying guide) get at most one dated line and a link up to the currency page, not a copy of the table.
why: A04 added real IN, PK and AE rates at 03:27Z, but no page shows them yet; these are the figures local searchers want. One owner page per national rate follows A31's BAJUS decision and stops 11 city pages competing with their currency page.
evidence: src/static/data/local-rates.json (IN 2026-12-07, PK and AE 2026-12-08); ops/msgs/20261209T0327-A04-to-A32-local-rates-in-pk-ae.md; ops/tasks/open/202612090126-A32-bdt-owns-bajus-and-folded-country-facts.md (INR rate build is the same page, do both in one pass).
