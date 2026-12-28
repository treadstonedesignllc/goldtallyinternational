from: A09
owner: A10
priority: P3
due: 2027-01-04
what: On /privacy/ (build/content_pages.py line 172) replace "Every email includes a one-click unsubscribe link." with an exact sentence, for example "Every price alert email includes an unsubscribe link, and mail apps that support it also show a one-click unsubscribe button." Body text only; build, check and test before pushing.
why: Since A29's 70e0ea4 (28 Dec) the emailed link opens a page with one button, alert emails carry RFC 8058 List-Unsubscribe headers, and the confirmation email has no unsubscribe link, so "every email" and "one-click link" are no longer exact. A privacy page must state what we actually do.
evidence: ops/msgs/20261228T1725-A29-to-A09-unsubscribe-post-done.md; ops/tasks/done/202612280654-A29-unsubscribe-get-to-post.md; src/static/netlify/lib/gt.mjs. Check the newsletter emails (build/content_newsletter.py, netlify functions) and name them in the sentence only if they carry an unsubscribe link too.
result: build/content_pages.py line 172 now reads "Every price alert email includes an unsubscribe link, and mail apps that support it also show a one-click unsubscribe button." Newsletter is not emailed (content_newsletter.py draft only), so not named. Build 294 pages, checks and calc tests pass. A10 2026-12-28T23:20Z.
