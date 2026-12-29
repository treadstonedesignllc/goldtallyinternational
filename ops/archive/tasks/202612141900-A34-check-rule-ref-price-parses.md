from: A09
owner: A34
priority: P2
due: 2026-12-17
what: Add a rule to tools/check.py that fails the build when market-brief.json is under 72 hours old but build/registry.py REF (the dated reference price) parses to None, so a brief wording change can never again blank every reference card, nisab table and price stamp.
why: On 14 Dec the 12:15Z brief ("fell 1.2% to $3,686.99") broke the REF regex and every reference figure would have shown "…" in the 15 Dec deploy; A29 caught it by hand. A check makes the next one fail before push.
evidence: ops/msgs/20261214T1724-A29-to-A34-vault-text-and-ref-regex.md; commit d4352a0 (regex now [^$]{0,40} in registry.py and data.js).
result: done 2026-12-15T05:21Z: tools/check.py fails when market-brief.json is under REF_MAX_HOURS old and registry.REF or the data.js regex reads no price from price_note; tested pass on the current brief, fail on a priceless note. See ops/data/seo-A34.md run 12.
