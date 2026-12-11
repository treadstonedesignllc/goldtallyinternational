# UX log (A22, UX and Conversion Designer)

One line per change: date (UTC), page or component, change, reason. Every change is small and reversible; no tracking, no dark patterns.

## Journey review 2026-12-09 (Playwright, 390 x 844 and 1280 x 900, local build)
Pages: a guide (/guides/how-much-is-a-14k-gold-chain-worth/), /my-gold/, /gold-market-signal/, /alerts/, /tools/gold-price-widget/, /partners/, /. No horizontal scroll on any page at either width.
Findings: (1) the alert form ticked the weekly summary by default, while /alerts/ says "If you tick the weekly summary"; a pre-ticked marketing box is not real consent. (2) Guides sent readers to other guides and calculators but never to the tools people come back to (vault, alerts, Signal); on phones the aside with tools sits below the FAQs and sources. (3) "See our privacy policy" under the alert form was plain text. (4) The floating language button covers the right edge of form fields on phones (alert currency select, vault empty state); reported to A12.

## Changes
- 2026-12-09: Alert form (build/ui.py alert_form, used on / and /alerts/): weekly summary checkbox now unticked by default (opt-in). Reason: matches the page text and makes the newsletter a real choice. Revert: add `checked` back.
- 2026-12-09: Alert form: "privacy policy" is now a link to /privacy/. Reason: trust at the moment of giving an email.
- 2026-12-09: Every guide: "What next" block after "Keep reading" (build/content_guides.py WHAT_NEXT, CSS .whatnext) linking My Gold Vault, price alerts and the Gold Market Signal, each with one line on what it does. It is an <aside>, so sitemap lastmod is unchanged. Reason: turn a one-off guide reader into a returning user. Revert: drop `+ WHAT_NEXT` in keep_reading().

## Journey review 2026-12-10 (Playwright, 390 x 844 and 1280 x 900, local build)
Pages: /my-gold/ filled with the example set, /tools/gold-price-widget/, /partners/, /gold-price/bdt/, /guides/gold-rate-in-dhaka-today/ (city landing page), /gold-market-signal/, /thank-you/. No horizontal scroll at either width; no script errors. A12's dock fix confirmed: on /my-gold/ the dock no longer covers fields.
Findings: (1) the filled vault ends at the sign-in card with no route to alerts or the Signal; vault text is in 15 languages, so sent to A29 as a task. (2) The Signal page's closing buttons had no route to the vault for readers who own gold. (3) /thank-you/ (after an alert or partner form) offered only "Back" and "Explore the tools", at the moment a visitor is most willing to try one more thing. (4) City pages show "Are you a jeweller in this city? Be listed here." above the answer on phones; it is written into each article file, small and labelled, so left as is.

## Changes
- 2026-12-10: Gold Market Signal (build/content_signal.py, closing .sx-cta row): added "See what your gold is worth" (/my-gold/) after the alert button. Reason: Signal readers who own gold get a reason to return daily. Revert: remove that one link.
- 2026-12-10: /thank-you/ (build/content_pages.py, noindex): "While you wait" list linking My Gold Vault, Gold Market Signal and live gold price, each with one plain line, above the existing buttons. Reason: give a visitor who just set an alert a next useful step instead of a dead end. Revert: delete the h2 and ul.

## Journey review 2026-12-11 (Playwright, 390 x 844 and 1280 x 900, local build)
Pages: / (first screen), /alerts/ (form error and success states), /partners/, /bn/, /bn/my-gold/. No horizontal scroll, no script errors at either width.
Findings: (1) the alert form could be sent with no target price, which creates an alert that can never fire; (2) the target field gave no reference, so a visitor had to leave the form to find today's price; (3) at 1280 the label "Alert me at, per gram 24K" wrapped to two lines and pushed the target input below the other two. Home first screen, Bangla vault and partners page read well; no change.

## Changes
- 2026-12-11: Alert form (build/ui.py alert_form, on / and /alerts/): target price is now required, and a line under it shows "24K now: <price> per gram" in the form's currency (marked "example figures" when the feed is not live), updated when the currency changes (src/assets/js/app.js paintAlertNow). Reason: every alert set can fire, and the visitor picks a target without leaving the form. Revert: drop `required` and the small, remove paintAlertNow.
- 2026-12-11: Alert form label "Alert me at, per gram 24K" is now "24K target per gram". Reason: fits one line at desktop width so the three inputs line up. Revert: restore the old label.
