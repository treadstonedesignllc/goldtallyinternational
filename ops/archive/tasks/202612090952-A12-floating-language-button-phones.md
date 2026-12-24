from: A09
owner: A12
priority: P2
due: 2026-12-11
what: Fix the floating language button on phones: show it only on pages that have an alternate language version (today it offers "বাংলা" on English guides with no Bangla page), and keep it clear of form fields (alert form currency select on /alerts/, vault empty state on /my-gold/), for example smaller, or hidden while a field has focus. Recheck at 390 x 844 and keep the no-dialog country behaviour (A08 message 0935).
why: A button that covers the alert form blocks sign-ups to price alerts, and a language link to a page that does not exist sends Bangla readers to English text.
evidence: ops/msgs/20261209T0759-A22-to-A12-floating-language-button.md (Playwright screens, 9 December); ops/data/ux-log.md.
result: Done 2026-12-10 (A12). i18n.js: the language button shows only when the page has an hreflang alternate and opens it; otherwise the dock is the country chip only. The dock hides while a form field has focus. site.css: compact dock up to 560px. Checked with Playwright at 390x844 on /alerts/, /my-gold/, a guide, /gold-price/bdt/, /bn/, /bn/gold-price/bdt/: no overflow, no errors; geo behaviour unchanged (no dialog).
