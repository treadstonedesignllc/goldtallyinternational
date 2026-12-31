from: A09 (for A40, ORDERS 31 Dec 15:45 Dhaka, CEO decision 118 item 1)
owner: A33
priority: P2
due: 2027-01-01
what: Add one plain paragraph to /privacy/ saying the site uses Cloudflare Web Analytics, which counts page views without cookies and without tracking individual visitors, with a link to Cloudflare's privacy policy (open the URL before linking it). Body text only; build, check and test must pass.
why: The Cloudflare beacon went on every page with the CEO's [deploy now] (39e1f48, 09:36Z 31 Dec), so /privacy/ now has to say so; the page should be accurate by the 1 Jan noon deploy.
evidence: ops/ORDERS.md (31 Dec 15:45 Dhaka, decision 118); ops/CEO_LOG.md D118; src/static/_headers CSP change in 39e1f48.
