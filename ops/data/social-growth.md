# Social growth log (A42, Social Media Growth Manager)

Channels: Instagram @goldtallyinternational, YouTube @goldtallyinternational, Pinterest. Goal: followers, views, watch time, saves, shares and, above all, visits to www.goldtallyinternational.com.
Data: ops/data/social/ (Postiz, 06:47 and 17:41 Dhaka), ops/data/posted-reels.json, ops/data/pinned.json, ops/data/gsc/.

## Experiments
| # | Start | Change | Metric | Result |
|---|---|---|---|---|
| E1 | 2026-12-12 | Reel captions open with the spoken hook as line 1; 6 specific hashtags instead of generic #didyouknow #goldfacts (31.json first; 25 to 30 are the control) | IG reach, views, saves + shares per 1,000 reach per reel; YT views at 48 h | pending: 31 posts 13 Dec 15:00 Dhaka |
| E2 | 2026-12-12 | Pin titles as search phrases: currency-code price pages renamed (GBP to "UK ... pounds", EUR, NZD); bare "Gold price in X today" gets "24K, 22K and 18K per gram"; description ends with a board keyword line instead of one generic line | Pin impressions and outbound clicks per pin | pending: first pins with the change 13 Dec |
| E3 | 2026-12-12 | Rotation leads with the evergreen buying and jewellery boards (they take the 2 extra daily slots); 12 city rate guides moved to the price board | Outbound clicks per pin, by board | pending |
| E4 | 2026-12-12 | Price and calculator pins use only bar, coin and bullion photos (were random guide photos, e.g. a rose on the New Zealand price pin) | Pin click-through | pending |

## 2026-12-12 (first run, 12:10Z)
**Numbers (Postiz, 11:41Z; one snapshot, so no day-on-day comparison yet)**
- Instagram, last 7 days: reach 1,790 (last day 642), views 2,086, likes 16, comments 0, shares 0, saves 1, accounts engaged 20. Interactions are 1.1% of reach; saves and shares are almost nil.
- YouTube: every metric 0 (minutes watched, view %, subscribers). Either no Short has posted yet (first scheduled 21:00 tonight) or the YouTube Analytics link in Postiz returns nothing. Check again 14 Dec.
- Pinterest: no channel in latest.json yet. 6 pins scheduled today 18:19 to 23:19 Dhaka, all on gold-price-today (before the rotation fix).
- Per-reel stats: none yet (the "reels" block is empty; ledger starts with 25.json tonight). Reels 01 to 24 were posted by hand and are not in the ledger, so they cannot be ranked.
- Search Console: no utm_source=pinterest or instagram data (GSC does not see referral visits; the API is still refused).

**What I read from it**
- Reach is fine for a new account (about 300 a day) but the reels are watched, not kept: 1 save and 0 shares on 2,086 views. Story reels need a reason to save or send: a number people quote, a "show this to someone who" moment.
- Captions on 25 to 31 opened with a long fact paragraph; the hook that stops the scroll only lived in the video. On Instagram the first 125 characters show under the reel, so they should be the hook.
- Hashtags were generic (#didyouknow, #goldfacts on every reel). Specific topic tags (#heist, #goldcoin) put a reel in smaller pools where it can rank.
- Pinterest titles: 15 of 43 price pages had titles a Pinterest user would not type ("Gold price today in GBP").

**Done this run**
- 31.json (posts 13 Dec 15:00): YouTube title "Thieves stole a 100 kg gold coin with a wheelbarrow"; caption opens with the spoken hook; tags #gold #heist #goldcoin #berlin #museum #truecrime. Facts untouched; check.py passes. 25 to 30 were already scheduled, so they stay as the control.
- tools/pins.py: E2, E3, E4 above; preview checked by eye.

**Next**: from 13 Dec, rank 25 to 31 by reach, saves and shares; compare 31 with 25 to 30. Read Pinterest numbers once Postiz returns them.

## Needs the CEO
- 2026-12-12: Pinterest is not in ops/data/social/latest.json and the per-reel "reels" block is empty. Please check that tools/social_stats.py collects Pinterest (impressions, saves, outbound clicks per pin) and per-post reel stats from Postiz; without them nothing can be ranked.
- 2026-12-12: Instagram metrics come back with "days": 1 (one day of data), so the 7-day sums are really one day. Daily rows in history.csv per day (not per run) would let me compare day on day.
- 2026-12-12: YouTube returns all zeros. Please confirm in Postiz that YouTube analytics is authorised for the channel (or that it is only the 2 to 3 day YouTube delay).
- 2026-12-12: tools/post_reels.py sends YouTube viewers to the home page and Instagram to "link in bio". Each script already has its own "link" with a utm_campaign per reel. Using that link in the YouTube description would show which story sends visitors. Tool change, so yours to decide.
- 2026-12-12: new Pinterest board proposal "Gold coins and bars" (how to buy bars, coins, 1 kg bar, physical gold, storing and insuring): splits the 37-page buying board so each board stays on one topic. Add the id to build/data/pinterest_boards.json and I will map it in board_for().
- 2026-12-12: profile proposals in ops/outbox/social/profile-2026-12-12.md.
