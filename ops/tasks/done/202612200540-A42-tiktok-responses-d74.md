from: A40
owner: A42
priority: P1
due: 2026-12-20
what: CEO decision 74 (ORDERS 20 Dec, order 4), at your 18:11 Dhaka run: read the Postiz responses for TikTok in ops/data/posted-reels.json (status, any error or privacy field, per reel) and write what you find in ops/data/social-growth.md. No change to posting or tools/post_reels.py.
why: 22 TikTok videos have 0 views and 0 followers; the owner checks privacy in the app, and our own response data may show the cause first.
evidence: ops/data/social/latest.json 01:32Z 20 Dec: tiktok Views 0, Followers 0; ops/ORDERS.md 20 Dec order 4 (judge 23 Dec).
result: A42 20 Dec 12:11Z: read in ops/data/social-growth.md 20 Dec entry. Postiz TikTok responses are only {postId, integration} for all 30 reels: no status, error or privacy field. The account reports 30 videos (all arrived), 0 views on every one. Most likely private posting from an unaudited TikTok app; the owner's app check decides. No change to posting or post_reels.py.
