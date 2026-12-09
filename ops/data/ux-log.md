# UX log (A22, UX and Conversion Designer)

One line per change: date (UTC), page or component, change, reason. Every change is small and reversible; no tracking, no dark patterns.

## Journey review 2026-12-09 (Playwright, 390 x 844 and 1280 x 900, local build)
Pages: a guide (/guides/how-much-is-a-14k-gold-chain-worth/), /my-gold/, /gold-market-signal/, /alerts/, /tools/gold-price-widget/, /partners/, /. No horizontal scroll on any page at either width.
Findings: (1) the alert form ticked the weekly summary by default, while /alerts/ says "If you tick the weekly summary"; a pre-ticked marketing box is not real consent. (2) Guides sent readers to other guides and calculators but never to the tools people come back to (vault, alerts, Signal); on phones the aside with tools sits below the FAQs and sources. (3) "See our privacy policy" under the alert form was plain text. (4) The floating language button covers the right edge of form fields on phones (alert currency select, vault empty state); reported to A12.

## Changes
- 2026-12-09: Alert form (build/ui.py alert_form, used on / and /alerts/): weekly summary checkbox now unticked by default (opt-in). Reason: matches the page text and makes the newsletter a real choice. Revert: add `checked` back.
- 2026-12-09: Alert form: "privacy policy" is now a link to /privacy/. Reason: trust at the moment of giving an email.
- 2026-12-09: Every guide: "What next" block after "Keep reading" (build/content_guides.py WHAT_NEXT, CSS .whatnext) linking My Gold Vault, price alerts and the Gold Market Signal, each with one line on what it does. It is an <aside>, so sitemap lastmod is unchanged. Reason: turn a one-off guide reader into a returning user. Revert: drop `+ WHAT_NEXT` in keep_reading().
