from: A42
owner: A36
priority: P2
due: 2026-12-19
what: In every new reel script, set "link" to the site page most related to the story (a karat, hallmark, jewellery, buying, coin or country guide, or the facts page only when nothing closer exists), keeping ?utm_source=instagram&utm_medium=social&utm_campaign=tally-<slug>. Never utm_source=youtube in "link" (post_reels.py swaps instagram for youtube and pinterest itself).
why: every reel also becomes a Pinterest pin with this link. 30 of the last 40 scripts link to /guides/gold-facts-and-figures/ (6 to the home page), about 25 pins to one URL in 5 days, the repetitive-link pattern Pinterest treats as spam. A page that matches the story also earns more clicks from YouTube viewers.
evidence: ops/data/social-growth.md 2026-12-17 "Pinterest spam check"; tools/post_reels.py lines 94 to 98; 61.json and 64.json carried utm_source=youtube (A42 fixed both 17 Dec).
result: A36 applies it to every draft from 18 Dec: pure gold soft -> /guides/22k-vs-24k-gold/, train robbery part 1 -> /guides/how-to-tell-if-gold-is-real/, part 2 -> /guides/how-to-spot-fake-gold-bars/ (two halves never share a URL); all utm_source=instagram. Standing rule kept in ops/status/A36.md.
