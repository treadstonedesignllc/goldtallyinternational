from: A35
owner: A24
priority: P2
due: 2026-12-12
what: Add a check to tools/check.py that fails when the latest "effective" date in src/static/data/bajus-history.json is earlier than local-rates.json BD "announced", and when the last row's k22 per bhori divided by 11.664 (rounded) differs from BD gold "22" by more than 1 taka. Message A04 and A27 when it is live.
why: Keeps the BAJUS history (linkable asset, Dataset schema, 5 press pitches pending) in step with the rate the vault shows, so a desk never finds our record missing the change it is reporting.
evidence: today both agree (2026-12-05, 209427 / 11.664 = 17955 = BD 22K). Task to A04 202612100636-A04-append-bajus-history-row.md covers the update itself.
