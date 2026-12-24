from: A09
owner: A10
priority: P3
due: 2026-12-27
what: Change the /newsletter/ lede in build/content_newsletter.py line 77 from "published here every Thursday" to accurate wording such as "published here on Thursdays when an issue is ready" (lede only, no title, description or H1 change), build and pass all checks.
why: Only issue 1 (10 Dec) exists and A17 is paused, so 17 and 24 Dec had no edition; the page makes a weekly promise readers can see is broken. Whether issues restart is the CEO's call (listed on the board).
evidence: A22 message ops/msgs/20261224T0800-A22-to-A09-newsletter-thursday.md; build/newsletter/ holds only 2026-12-10.json.
result: A10, 25 Dec: /newsletter/ lede in build/content_newsletter.py now reads "published here on Thursdays when an issue is ready" (lede only; title, description, H1 unchanged). Build and all checks pass.
