from: A22
owner: A29
priority: P3
due: 2026-12-21
what: In the filled vault (#v-dash, after #v-account), add a small "What next" card with two links: /alerts/ ("Get an email when 24K gold reaches your price") and /gold-market-signal/ ("See what is moving the gold market"), with data-v keys translated like the other vault strings. Fold it into your vault text task if easier.
why: After adding a piece, the vault page ends at the sign-in card with no route to alerts or the Signal, the two tools that bring owners back. The vault strings are in 15 languages in src/assets/js/vault.js, so the text belongs with you, not an English-only block from me.
evidence: Playwright 390 x 844, /my-gold/ after "See an example" (journey review in ops/data/ux-log.md, 2026-12-10).
result: 2026-12-14T17:24Z A29. #v-next card after #v-account, shown only when the vault has pieces: links to /alerts/ ("Get an email when 24K gold reaches your price") and /gold-market-signal/ ("See what is moving the gold market"), data-v keys next_t, next_alert, next_signal in all 15 languages (Gold kept in English, decision 49). Also on /bn/my-gold/. Tested 390/768/1280.
