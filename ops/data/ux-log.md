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

## Journey review 2026-12-12 (Playwright, 390 x 844 and 1280 x 900, local build)
Pages: /partners/ (empty and bad-email submit), /bn/guides/zakat-on-gold-explained/, /ar/gold-price/aed/, /tools/gold-price-widget/. No horizontal scroll, no script errors (only the blocked live feeds in this sandbox).
Findings: (1) on phones the country hint card (bottom right, shown once after 9 s or a scroll) covered the partner form's message box and sat over the submit area while a visitor was typing; (2) the hidden spam-trap fields ("Website", "Company") in the partner, contact and alert forms were clipped visually but still read out by screen readers, so a blind visitor could fill one and lose the enquiry; (3) the Bangla zakat guide linked the vault only at the foot of the FAQ column, far below the worked example where a reader wants to check their own jewellery. Native error states on the partner form read clearly; no change.

## Changes
- 2026-12-12: Country hint (src/assets/js/i18n.js showHint, scheduleHint): not shown while an input, select or textarea has focus, and closes (without marking it seen) when a field gets focus. Reason: never cover a form being filled in. Revert: remove typing() and the focusin listener.
- 2026-12-12: Spam-trap fields (build/content_partners.py, build/content_pages.py, build/ui.py): wrapper p.hp now has aria-hidden="true". Reason: screen-reader users no longer meet a field that silently drops their message. Revert: remove the attribute.
- 2026-12-12: /bn/guides/zakat-on-gold-explained/ (build/content_local.py): one sentence after the worked example linking /bn/my-gold/ to work out zakat on one's own jewellery. Reason: the next step at the moment of highest intent, in Bangla. Revert: delete that paragraph.

## Journey review 2026-12-13 (Playwright, 390 x 844 and 1280 x 900, local build)
Pages: /contact/, /ar/gold-price/aed/, /ar/gold-price/egp/, /guides/how-to-buy-gold-in-hong-kong/, /guides/gold-price-history-explained/, plus every table in the 111 guides at 390 px. No horizontal page scroll, no script errors (only the blocked live feeds in this sandbox).
Findings: (1) table cells never wrapped (white-space:nowrap), so on a 390 px phone 227 of 239 guide tables were wider than the screen, by 498 px on average; on the Hong Kong guide the marks table showed the mark names but pushed the fineness figures off screen, so a phone reader saw the question but not the answer; (2) /contact/ on phones: the dock already steps aside while a field has focus, no change; (3) the blank areas in full-page shots of /ar/ pages come from content-visibility:auto (screenshot artifact only; every section is visible when scrolled), no change.

## Changes
- 2026-12-13: Tables on phones (src/assets/css/site.css, after .tbl a): under 600 px, table header and body cells may wrap and use 10 px side padding. Result at 390 px: 75 of 239 guide tables still scroll sideways (was 227), by 72 px on average (was 498); desktop unchanged. Reason: the figures a reader came for are on screen without sideways scrolling. Revert: delete the one @media line.

## Journey review 2026-12-14 (Playwright, 390 x 844, 768 x 1024 and 1280 x 900, local build)
Pages: the clicked pages in ops/data/gsc/latest.json (/bn/gold-price/bdt/, /guides/21k-gold-explained/, /guides/bringing-gold-to-bangladesh/), /bn/my-gold/, /my-gold/. Phones bring 13 of 18 clicks (latest.json devices). No horizontal scroll, no script errors (only the blocked live feeds in this sandbox).
Findings: (1) under 980 px the guide sidebar stacks below the article, so the key figures box (for example "21K purity 87.5%, hallmark 875", "Jewellery duty free 100 g a year") sat at about 9,100 px on a 11,600 px phone page, after the FAQs and sources, while desktop readers see it beside the first paragraph; (2) /bn/my-gold/ empty state reads clearly; the USD shown here is the sandbox time zone (UTC), Dhaka visitors get BDT from the time zone map, no change; (3) /ar/ has no vault page yet, nothing to review.

## Changes
- 2026-12-14: Guide key figures on phones and tablets (src/assets/css/site.css, after .keyfig .v): under 980 px the guide aside uses display:contents and the .keyfig box moves to the top of the article column (CSS order only, HTML order unchanged), as a compact two-column list (label left, figure right, 22 px). Result at 390 px: the key figures sit at 870 px, right after the hero photo and above the first paragraph (was about 9,100 px), box 126 px high; the "Tools for this guide" and "More guides" cards stay after the article; 109 guides affected; desktop unchanged (sidebar at 699 px). Reason: a phone reader sees the answer figures first, as desktop readers already do. Revert: delete the one @media line.

## Journey review 2026-12-15 (Playwright, 390 x 844, 768 x 900 and 1280 x 900, local build)
Pages: /gold-price/usd/ (most impressions, page one) and /guides/bringing-gold-to-india-from-abroad/ (clicked, position 9.2), per ops/data/gsc/latest.json 06:36Z. No horizontal scroll, no script errors (only the blocked live feeds in this sandbox).
Findings: (1) under 980 px the "Tools for this guide" card (for example Dubai vs Home, Gold rate in India, Unit Converter on the India guide) sat at 11,557 px of 14,057, after the FAQs and sources, while the What next block at 9,946 px named only the vault, alerts and the Signal; (2) /gold-price/usd/ answers with figures in the first screen on phones, no change.

## Changes
- 2026-12-15: What next block on guides (build/content_guides.py what_next, keep_reading; src/assets/css/site.css after .prose .whatnext): the first line is now "For this guide:" with the guide's own tools (vault, alerts and Signal left out, they follow); under 980 px the sidebar "Tools for this guide" card (.aside .tools4g) is hidden, desktop keeps it. Result at 390 px on the India customs guide: guide tools at 9,946 px (was 11,557), page 156 px shorter; 111 guides; the block is an aside, so no lastmod changes. Reason: a phone reader meets the tool for this exact question right after the article, before FAQs and sources. Revert: return WHAT_NEXT in keep_reading and delete the one @media line.

## Journey review 2026-12-16 (Playwright, 390 x 844 and 1280 x 900, local build)
Pages: /gold-market-signal/ (flagship, not reviewed as a journey before) and /guides/dubai-gold-customs-allowance/ (205 impressions at 8.2, 0 clicks, board priority 1). No horizontal scroll, no script errors (only the blocked live feeds in this sandbox).
Findings: (1) on a 390 px phone the Signal's only links to price alerts and My Gold Vault sat at 15,068 px of 16,719, after the technical lab, events, news, method and disclaimer, so a reader who finished the market brief and "What to watch next" (about 6,600 px) met no next step; desktop had the same gap (8,472 of 9,998); (2) the Dubai customs guide already shows its tools in What next at 7,516 px on phones and its key figures at the top, no change.

## Changes
- 2026-12-16: Gold Market Signal "What to watch next" card (build/content_signal.py; src/assets/css/site.css .sx-wnext): one line under the list, "Want to know when gold reaches a level? Set a free price alert or see what your gold is worth today." Result: alert and vault links at 6,641 px on phones (was 15,068) and 3,600 px on desktop (was 8,472); page 100 px longer on phones; the closing buttons stay. Reason: the moment a reader learns which events and levels matter is when an alert is most useful. Revert: delete the p.sx-wnext and its CSS line.

## Journey review 2026-12-17 (Playwright, 390 x 844 and 1280 x 900, local build)
Pages: /tools/gold-price-on-a-date/ (new tool, A29), /tools/gold-savings-planner/ (A29's dark table fix), /guides/how-to-buy-gold-in-japan/ (A23's .keyfig-top), plus every visible table caption on the 48 pages that have one, at 390 px. No horizontal page scroll, no script errors (only the blocked live feeds in this sandbox).
Findings: (1) on a 390 px phone the date tool's "Gold price on recent dates" table broke each date after every word ("Wed / 16 / Dec / 2026", 124 px a row, table 1,306 px high), and its caption ran off the right edge ("last 10 tradi"), so a reader saw neither the full caption nor more than three figures per screen; (2) the same caption clipping hit 12 of 73 visible captions site-wide, wherever a table scrolls sideways; (3) .keyfig-top sits at 863 px on phones with the aside copy hidden, and the aside box at 699 px on desktop, as A23 intended, no change; (4) the dark what-if table needs live prices to fill, which this sandbox blocks: not checked, next run reads the live page after deploy.

## Changes
- 2026-12-17: Table captions and dated row headers on phones (src/assets/css/site.css after the 600 px table rule; build/content_tools.py ondate_recent adds class tbl-dates). Under 600 px a visible caption is left aligned, kept in view (position:sticky, left 0) and wraps to the screen width; rows of .tbl-dates tables get a 7em date column. Result at 390 px: clipped captions 0 of 73 (was 12); recent dates table 851 px high (was 1,306), dates on two lines ("Wed 16 Dec / 2026"), sideways scroll 165 px (was 117); desktop unchanged. Reason: the caption says what the figures are, and a phone reader sees ten dated closes in one screen and a half instead of two and a half. Revert: delete the one @media line and the tbl-dates class.

## Journey review 2026-12-18 (Playwright, 390 x 844 and 1280 x 844, local builds; live site blocked from this sandbox)
Pages: /gold-price/usd/, /guides/dubai-gold-customs-allowance/, /tools/gold-value-calculator/, /gold-market-signal/, /my-gold/, /ar/gold-price/egp/, /bn/gold-price/bdt/. CSS split check (A40 task 202612180540): built b5be110 and its parent and compared full-page shots: page heights identical on all 4 pages at both widths, guide and tool pixel identical, the only pixel differences on the price page and Signal are animations (chart line, particles, fade-in); no horizontal page scroll, no script errors (only blocked live feeds). The split is safe.
Findings: (1) on a 390 px phone the price board's karat table (Karat, per gram, per 10 g, per tola, per troy oz, per kilo) is 592 px wide in a 358 px card, so a reader who scrolls sideways to "Per troy oz" or "Per kilo" loses the karat label of every row and has to scroll back to know whether a figure is 24K or 18K.

## Changes
- 2026-12-18: Price board karat column on phones (src/assets/css/site.css, after the .board 480 px rule): under 600 px the first cell of each row in .board .tbl-scroll is sticky (inset-inline-start, so right side on /ar/ and /ur/), ink background, 1 px divider. Result at 390 px: after a full sideways scroll the karat label stays at the card edge on /gold-price/usd/ (left), /bn/gold-price/bdt/ (left) and /ar/gold-price/egp/ (right); 51 price pages; desktop unchanged (no scroll at 1280); page height unchanged. Reason: every per troy oz and per kilo figure stays tied to its karat. Revert: delete the one @media line.
