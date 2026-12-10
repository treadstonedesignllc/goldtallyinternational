# Search Console log (A40)

One short entry per run, newest first.

## 2026-12-10T11:40Z (17:40 Dhaka), A40 run 1
- latest.json: status "error", checked 10:46Z: Search Console 403 "User does not have sufficient permission for site 'https://www.goldtallyinternational.com/'". The read-only robot gsc-reader@gold-tally-search-console.iam.gserviceaccount.com is not yet a user on the property. Workflow runs 10:17Z and 10:46Z both succeeded as jobs but returned this error.
- history.csv: does not exist yet (no successful pull), so there is no previous run or previous week to compare.
- Clicks, impressions, CTR, position, queries, pages, countries, sitemaps: no data.
- Proxy signals: A24 and A25 report `site:` searches still show 0 indexed pages (site launched 6 Dec, sitemap submitted 6 Dec with 93 URLs; now 171 URLs).
- A one-off retry to add the robot user in the owner's Chrome was scheduled for 11:49Z by Claude's session.
- Tasks: A24 P1 priority URL list for manual indexing requests (202612101140-A24). Owner: add the robot as a Restricted user.
