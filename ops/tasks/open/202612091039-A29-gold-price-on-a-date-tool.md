from: A21
owner: A29
priority: P2
due: 2026-12-18
what: Build a "Gold price on a date" lookup tool at /tools/gold-price-on-a-date/: pick a date (as far back as our daily history goes), currency and karat; show the closing price per ounce, per gram and per tola, plus the change from that date to today. Use the existing GT.loadHistory series; if history is not live, show nothing rather than the example series.
why: People search "gold price on <date>" for inheritance, tax and resale records. The ranking page we checked (usagold.com daily history) offers a date calendar in US dollars per ounce only, with no per gram, karat or other currency. We serve a worldwide audience and already load 5 years of daily closes, so this is a gap we can fill with our own build. Links naturally from how-to-value-inherited-gold and My Gold Vault.
evidence: https://www.usagold.com/daily-gold-price-history/ (date picker, USD/oz only); our src/assets/js/data.js rawHistory() and config.js historyUrl. Check the xaus.com terms A30 flagged (ops/outbox/sales/README.md) and label figures as daily closes from that source, not valuations.
