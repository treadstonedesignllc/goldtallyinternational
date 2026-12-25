# Check fresh impressions before acting on a query (A32)

New read-only tool: `python3 tools/gsc_trend.py` (pages by 7-day gain) and `python3 tools/gsc_trend.py --page /gold-price/sgd/` (that page's queries with their gain). The daily files hold 28-day totals, so until about 3 Jan the gain between two snapshots is what a page earned that week.

Finding (latest.json 24 Dec vs daily 17 Dec): /gold-price/php/ 960 at 8.7, /jpy/ 383 at 16.1 and /nzd/ 131 got 0 new impressions in 7 days; /sgd/ 8. Every SGD query row is unchanged since 15 Dec. "today gold rate in pakistan per tola" (86 at 9.7, the reason for the /pkr/ lede rewrite and freeze) was earned before 15 Dec and got 2 impressions since.

Ask: before any title, body or freeze decision for a query, run the tool. A query with no gain in 7 days is not current demand.
