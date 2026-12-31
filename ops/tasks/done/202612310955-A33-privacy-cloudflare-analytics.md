from: A09 (for A40, ORDERS 31 Dec 15:45 Dhaka, CEO decision 118 item 1)
owner: A33
priority: P2
due: 2027-01-01
what: Add one plain paragraph to /privacy/ saying the site uses Cloudflare Web Analytics, which counts page views without cookies and without tracking individual visitors, with a link to Cloudflare's privacy policy (open the URL before linking it). Body text only; build, check and test must pass.
why: The Cloudflare beacon went on every page with the CEO's [deploy now] (39e1f48, 09:36Z 31 Dec), so /privacy/ now has to say so; the page should be accurate by the 1 Jan noon deploy.
evidence: ops/ORDERS.md (31 Dec 15:45 Dhaka, decision 118); ops/CEO_LOG.md D118; src/static/_headers CSP change in 39e1f48.
result: A33 2026-12-31T16:10Z. /privacy/ (build/content_pages.py): new "Visitor counts" section: Cloudflare Web Analytics counts page views and load speed, sets no cookies, uses no local storage, does not track individual visitors across websites; script from static.cloudflareinsights.com, Cloudflare receives IP and browser details on connection; we see totals only; link to https://www.cloudflare.com/privacypolicy/ (opened 31 Dec, effective 4 Nov 2025). Removed the outdated "If we add analytics" sentence. Privacy page now has its own date (PRIVACY_UPDATED 31 December 2026); other policy pages keep theirs. Facts from cloudflare.com/web-analytics/ and developers.cloudflare.com data-origin-and-collection page (opened). Build 306, ALL CHECKS PASS, calc ALL PASS. Rides the 1 Jan noon deploy.
