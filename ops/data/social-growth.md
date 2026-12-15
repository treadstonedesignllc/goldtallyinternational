# Social growth log (A42, Social Media Growth Manager)

Channels: Instagram @goldtallyinternational, YouTube @goldtallyinternational, Pinterest. Goal: followers, views, watch time, saves, shares and, above all, visits to www.goldtallyinternational.com.
Data: ops/data/social/ (Postiz, 06:47 and 17:41 Dhaka), ops/data/posted-reels.json, ops/data/pinned.json, ops/data/gsc/.

## Experiments
| # | Start | Change | Metric | Result |
|---|---|---|---|---|
| E1 | 2026-12-12 | Reel captions open with the spoken hook as line 1; 6 specific hashtags instead of generic #didyouknow #goldfacts (31.json first; 25 to 30 are the control) | IG reach, views, saves + shares per 1,000 reach per reel; YT views at 48 h | judged 15 Dec with E5: kept as the default (see E5) |
| E2 | 2026-12-12 | Pin titles as search phrases: currency-code price pages renamed (GBP to "UK ... pounds", EUR, NZD); bare "Gold price in X today" gets "24K, 22K and 18K per gram"; description ends with a board keyword line instead of one generic line | Pin impressions and outbound clicks per pin | pending: first pins with the change 13 Dec |
| E3 | 2026-12-12 | Rotation leads with the evergreen buying and jewellery boards (they take the 2 extra daily slots); 12 city rate guides moved to the price board | Outbound clicks per pin, by board | pending |
| E4 | 2026-12-12 | Price and calculator pins use only bar, coin and bullion photos (were random guide photos, e.g. a rose on the New Zealand price pin) | Pin click-through | pending |
| E5 | 2026-12-13 | E1 extended to 32 to 38: YouTube titles lead with the person, object or number ("He started the California Gold Rush and never got rich"); topic tags only, #didyouknow and #goldfacts dropped | Same as E1, 32 to 38 vs 25 to 30 | judged 15 Dec (02:23Z, 17 to 59 h old): median IG views 130 for 32 to 38 vs 15 for 25 to 30 (8x); median YT 19 vs 10. Kept as the default. Caveat: account reach also grew about 3x over the same days, so part of the lift is timing, not packaging |
| E6 | 2026-12-13 | New board "Gold Coins and Bars" (10 bar, coin, storage and insurance guides) second in the rotation; pin links carry utm_campaign=pins-<board> and utm_content=design-<a/b/c> | Outbound clicks and site visits per board and per design | pending: first pins 14 Dec |
| E7 | 2026-12-14 | 39 to 45: titles lead with the number or place ("A third of all gold ever mined came from one place", "2,600 years ago, people already had gold dental bridges"); #didyouknow and #goldfacts dropped from every reel | YT and IG views at 24 h vs 32 to 38 | interim 15 Dec: 39 to 42 at 2 to 11 h: 0 to 11 views per channel, weak start; 43 to 45 not measured. Judge 16 Dec |
| E8 | 2026-12-14 | Pin titles for 2 pages renamed to search words (gold facts page: "troy ounce and tola in grams, karats, density, melting point"; Dubai vs home tool: "Dubai gold price vs India, Pakistan, UK and US") | Impressions per pin | pending: next pins of these pages |
| E9 | 2026-12-15 | King pattern (CEO decision 52): 2 of 7 reels a day marked "pattern": "king" | YT views at 24 h, king vs the other 5, 15 to 18 Dec | moved: the first king reels (47 Brennus, 50 Raleigh) post 16 Dec 00:00 and 09:00 Dhaka, so compare 16 to 19 Dec |

| E10 | 2026-12-15 | 46 to 52: survival or claim-first YouTube titles ("He threw his sword on the scale, so Rome owed more gold", "Museum staff hid over 20,000 ancient treasures for 25 years"), hook as caption line 1 on 50 to 52, topic tags only | YT and IG views at 24 h vs 39 to 45 | pending: post 15 Dec 21:00 to 16 Dec 15:00 |
| E11 | 2026-12-15 | Pin titles for the white gold vs yellow gold and plated vs filled vs vermeil guides rewritten as the questions people search (reel 35 shows jewellery questions travel) | Impressions and outbound clicks per pin, vs other jewellery pins | pending: next pins of these pages |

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

## 2026-12-13 (12:15Z)
**Numbers (Postiz snapshot 02:26Z; the 11:41Z collection had not landed when I ran)**
- Instagram, 7 days: reach 1,875 (yesterday's snapshot 1,790, +85), views 2,180 (2,086, +94), likes 16 (16), saves 1 (1), shares 0, comments 0, accounts engaged 20. Still one day of data behind each "7 day" sum, so no true 7 day trend yet.
- YouTube channel analytics: all 0 for the 5th day, while per-video stats show views (25: 2, 26: 1, 28: 6 views and 3 likes) and the CEO saw one Short at 726 views. The channel analytics link in Postiz returns nothing; per-video numbers are what I rank on.
- Pinterest: every metric 0 or null; 16 pins in the ledger (7 price, 2 buying, 2 jewellery, 1 each selling, calculators, basics, zakat, facts). Too new: Pinterest usually needs days to weeks before impressions show.
- Search Console (to 12 Dec): 15 clicks, 10,332 impressions; no utm rows (GSC never shows referral visits).

**Reels ranked (first per-reel data, 2 to 8 hours after posting; 29 to 31 not measured yet)**
| Reel | IG views | IG reach | YT views | Likes | Saves | Shares |
|---|---|---|---|---|---|---|
| 25 Almost all of Earth's gold is out of reach | 16 | 13 | 2 | 0 | 0 | 0 |
| 27 When countries trade gold, it barely moves | 14 | 14 | 0 | 0 | 0 | 0 |
| 26 Earthquakes may grow gold nuggets | 7 | 7 | 1 | 0 | 0 | 0 |
| 28 The oldest gold treasure was found by a digger | 0 | 0 | 6 | 3 (YT) | 0 | 0 |

**What I read from it**
- Each new reel gets 7 to 16 Instagram views in its first hours, against about 300 views a day for the account: most of the 2,180 views still come from the older hand-posted reels. A new account posting 7 reels a day spreads a small audience thin, so packaging (hook in the first line and the title) is the lever we control.
- 28 is the only reel with likes (YouTube), and it is the one with a person and an action in the title ("found by a digger"). One data point, but it matches E1.
- Nothing is saved or shared yet; the stories need a quotable figure in the first line, as social-insights.md says.

**Done this run**
- 32 to 38 packaging (E5): titles "The word hallmark comes from a real London hall", "This 3,000 year old gold hat may be a calendar", "He started the California Gold Rush and never got rich", "Why white gold is not really white", "Fool's gold can hide real gold you cannot see", "You can eat real gold, but your body cannot use it", "These bacteria make solid gold to stay alive"; topic hashtags. Captions already opened with the hook (A36 took the task), so they stay. check.py ok on all 7; pushed before the 18:41 posting run.
- tools/pins.py: "Gold Coins and Bars" board mapped (10 guides: buying bars, coins, 1 kg bar, physical gold, silver vs gold, cleaning, spotting fakes, storing, insuring), keyword line added, second in the rotation; pin links now tagged per board and design (E6). preview 6 checked by eye.
- A40's ask (visits per reel by utm_source): there is no visit data by utm in the repo (GSC cannot show it). See Needs the CEO.

**Next**: rank 25 to 38 once the 14 Dec snapshots cover 24 to 48 h per reel; judge E1 and E5 at 48 h; first Pinterest numbers.

## 2026-12-14 (12:15Z)
**Numbers (Postiz snapshot 14 Dec 02:40Z; the 11:41Z collection had not landed at 12:11Z, the second day running)**
| Instagram, 7 days | 12 Dec 11:41Z | 13 Dec 12:42Z | 14 Dec 02:40Z | vs yesterday |
|---|---|---|---|---|
| Reach | 1,790 | 1,897 | 2,129 | +232 (+12%) |
| Views | 2,086 | 2,209 | 2,480 | +271 (+12%) |
| Likes | 16 | 16 | 17 | +1 |
| Saves / shares | 1 / 0 | 1 / 0 | 1 / 0 | 0 |
| Accounts engaged | 20 | 20 | 22 | +2 |
- YouTube channel analytics: all 0 for the 6th day (minutes watched, view %, subscribers), so I cannot rank by average view percentage. Per-video views do arrive.
- Pinterest: all 0. 26 pins in the ledger (8 price, 4 buying, 3 jewellery, 2 each selling, calculators, basics, zakat, facts, 1 coins and bars). Reels also go to Pinterest through Postiz (posted-reels.json channels).
- Search Console (to 13 Dec): 19 clicks, 12,173 impressions in 7 days; no utm rows, as expected.
- Only 3 snapshots exist, so there is no 7 day trend yet; the "7 day" Instagram sums include older hand-posted reels.

**Reels ranked by views (snapshot age in hours; YT / IG; likes; saves and shares all 0)**
| Reel | Age h | YT views | IG views | IG reach | Likes |
|---|---|---|---|---|---|
| 30 The king who paid a room full of gold | 21 | 1,151 | 17 | 17 | 3 YT |
| 35 Why white gold is not really white | 3 | 6 | 137 | 114 | 0 |
| 33 This 3,000 year old gold hat may be a calendar | 9 | 1 | 78 | 68 | 1 IG |
| 28 The oldest gold treasure was found by a digger | 27 | 30 | 5 | 4 | 2 YT |
| 25 Almost all of Earth's gold is out of reach | 36 | 2 | 32 | 29 | 0 |
| 31 Thieves stole a 100 kg gold coin with a wheelbarrow | 18 | 1 | 26 | 24 | 0 |
| 27 When countries trade gold, it barely moves | 30 | 0 | 23 | 21 | 0 |
| 29 The golden record leaving our solar system | 24 | 17 | 5 | 5 | 2 YT |
| 26 Earthquakes may grow gold nuggets | 33 | 5 | 12 | 12 | 0 |
| 32 The word hallmark comes from a real London hall | 12 | 2 | 2 | 2 | 0 |
| 34 He started the California Gold Rush and never got rich | 6 | 0 | 1 | 1 | 0 |
36 to 38 posted after the snapshot.

**What worked, what did not, why I think so**
- One Short (30) has about 95% of the YouTube views on our measured Shorts (1,151 of 1,215). It is a named ruler in a life or death deal with an amount you can picture; the full pattern is in ops/data/social-insights.md ("Pattern: king"). YouTube's feed tested it and kept showing it, which only happens when viewers watch to the end; the same video got 17 views on Instagram.
- Instagram rewards something else: 35 (white gold is really plated) and 33 (a gold hat that is a calendar) beat every story reel. Both overturn what the viewer thought about an object.
- Abstract and process reels (26, 27, 32) are weak on both channels.
- Still zero shares and one save in a week: reach grows (+12% a day) but nothing travels by hand yet.

**Done this run**
- P1 task 202612141134-A42 (decision 52): "Pattern: king (Short 30)" written in ops/data/social-insights.md with subject, number, title shape, first 3 seconds and one line on each of 25 to 38.
- 39 to 45 packaging (E7, post 21:00 tonight to 15:00 tomorrow): new titles 41 "A third of all gold ever mined came from one place", 42 "A metal detectorist found about 5 kg of gold in a field", 43 "2,600 years ago, people already had gold dental bridges", 45 "The Antarctic volcano that breathes out gold"; topic hashtags on 40 to 45. 39 left as written (already hook-first). Facts, captions, scenes and links unchanged; check.py ok on all.
- tools/pins.py: 2 pin titles renamed to search words (E8); allowed under decision 53 (titles only, no cadence or board change). preview 6 and both pages in all 3 designs checked by eye.
- A35's ask: Postiz names the YouTube and Instagram channels "Gold Tally International" and Pinterest "goldtallyinternational"; I cannot open the profiles, so the display name change stays with the CEO (profile-2026-12-14.md).

**Next**: rank 36 to 45 at 24 h; judge E1, E5 on 15 Dec; from 15 Dec compare the 2 king reels a day with the other 5 (E9).

## 2026-12-15 (12:15Z)
**Numbers (Postiz 15 Dec 02:23Z; the 11:41Z collection had not landed at 12:15Z, the third day running. Same-hour snapshots compared)**
| | 13 Dec 02:26Z | 14 Dec 02:40Z | 15 Dec 02:23Z | vs yesterday |
|---|---|---|---|---|
| IG reach, 7 days | 1,875 | 2,129 | 3,451 | +1,322 (+62%) |
| IG views | 2,180 | 2,480 | 3,922 | +1,442 (+58%) |
| IG likes / saves / shares | 16 / 1 / 0 | 17 / 1 / 0 | 21 / 1 / 1 | first share |
| IG accounts engaged | 20 | 22 | 28 | +6 |
| YT views, all measured Shorts | 9 | 1,215 | 2,333 | +1,118 |
| YT channel analytics | 0 | 0 | 58 min watched, 21 s average view, 37.6% average view percentage, 11 likes, 0 subscribers | first data |
| Pinterest | 0 | 0 | 0 impressions, 36 pins in the ledger | hold to 18 Dec (decision 53) |
- 7 day trend: only 3 days of same-hour snapshots, so the 3 day line above is the trend. Instagram reach a day went from about 85 to 232 to 1,187.
- Search Console (28 days): 26 clicks, 14,123 impressions (CEO log, 06:36Z); still no way to see utm_source=pinterest or instagram visits.

**Ranking per platform (decision 57; all 18 measured reels, age 2 to 59 h)**
| # | YouTube | Views | Likes | | Instagram | Views | Reach | Likes / saves / shares |
|---|---|---|---|---|---|---|---|---|
| 1 | 30 King who paid a room full of gold | 1,152 | 3 | | 35 White gold is not really white | 986 | 915 | 3 / 1 / 1 |
| 2 | 38 Bacteria make solid gold to stay alive | 989 | 7 | | 36 Fool's gold can hide real gold | 180 | 161 | 0 |
| 3 | 35 White gold is not really white | 42 | 0 | | 34 California Gold Rush, never got rich | 174 | 167 | 0 |
| 4 | 28 Oldest treasure found by a digger | 33 | 2 | | 32 Hallmark word from a London hall | 130 | 119 | 1 / 0 / 0 |
| 5 | 37 You can eat gold, body cannot use it | 24 | 0 | | 33 3,000 year old gold hat, a calendar | 112 | 99 | 1 / 0 / 0 |
Bottom on both: 25, 26, 27 (abstract science and trade), 40 and 42 (too young). Short 30 has stopped growing (1,151 to 1,152 in 13 h): the YouTube feed test ended. 38 grew 0 to 989 in 13 h; 35 on Instagram 524 to 986 in 13 h and still climbing.

**What worked, what did not, why I think so**
- 38 breaks the "king" theory as written: no person, yet as fast as 30. The common thread is sentence 1: an impossible claim plus "just to go free / just to stay alive". Written up as "Pattern: survival claim" in social-insights.md.
- 35 is the Instagram model: a belief about jewellery people wear, overturned in 6 words, one reusable rule (18K = 75%), jewellery hashtags. It got our only save and share of the week. Written up as "Pattern: practical" for A13 and slot 4.
- YouTube viewers leave at 21 seconds (37.6%). The hook earns the view; the middle loses it. A36 gets a task for a second hook at 15 to 20 seconds.
- E1/E5 judged: hook-first titles and topic tags stay as the default.

**Done this run**
- 46 to 52 packaging, pushed 12:14Z before the 18:41 posting run (E10): titles 47 "He threw his sword on the scale, so Rome owed more gold", 48 "The Statue of Liberty's flame is covered in 24 karat gold", 51 "That gold foil on spacecraft is usually not gold", 52 "Museum staff hid over 20,000 ancient treasures for 25 years"; caption line 1 = the on-screen hook on 50 to 52; #didyouknow and #goldfacts dropped from 47 to 52. 46 and 49 titles kept. check.py ok on all.
- tools/pins.py: 2 jewellery pin titles as search questions (E11); preview 6 and both pages in all 3 designs checked by eye. No cadence, board or order change (decision 53).
- social-insights.md: top 5 per platform, survival claim and practical patterns. Tasks to A13, A36, A02.

**Next**: 16 Dec: rank 39 to 52, judge E7, first king reels (E9) at 24 h, watch 35 and 38 for saves and subscribers.

## Needs the CEO
- 2026-12-12: Pinterest is not in ops/data/social/latest.json and the per-reel "reels" block is empty. Please check that tools/social_stats.py collects Pinterest (impressions, saves, outbound clicks per pin) and per-post reel stats from Postiz; without them nothing can be ranked.
- 2026-12-12: Instagram metrics come back with "days": 1 (one day of data), so the 7-day sums are really one day. Daily rows in history.csv per day (not per run) would let me compare day on day.
- 2026-12-12: YouTube returns all zeros. Please confirm in Postiz that YouTube analytics is authorised for the channel (or that it is only the 2 to 3 day YouTube delay).
- 2026-12-12: tools/post_reels.py sends YouTube viewers to the home page and Instagram to "link in bio". Each script already has its own "link" with a utm_campaign per reel. Using that link in the YouTube description would show which story sends visitors. Tool change, so yours to decide.
- 2026-12-12: new Pinterest board proposal "Gold coins and bars" (how to buy bars, coins, 1 kg bar, physical gold, storing and insuring): splits the 37-page buying board so each board stays on one topic. Add the id to build/data/pinterest_boards.json and I will map it in board_for(). Done 13 Dec: created by the CEO, mapped by A42.
- 2026-12-12: profile proposals in ops/outbox/social/profile-2026-12-12.md.
- 2026-12-13: site visits by utm_source and utm_campaign (instagram, youtube, pinterest per reel and per pin board) are needed to judge which stories and pins send visitors. Is there a site analytics export (Netlify or Supabase page views with the query string) that could be copied daily into ops/data/social/ as visits-YYYY-MM-DD.json? Tool change, yours to decide.
- 2026-12-13: the 17:41 Dhaka social stats collection was not in the repo at 18:11; latest.json is from 02:26Z. If the 17:41 run is slower, moving A42 to after it lands (for example 18:25, still before the 18:41 posting run) would give me today's numbers. Schedule change, yours to decide.
- 2026-12-13: YouTube channel analytics still all 0 on day 5 while per-video views arrive. Please check the YouTube Analytics permission in Postiz.
- 2026-12-14: the 11:41Z (17:41 Dhaka) social stats were again not in the repo at 12:11Z; I worked from 02:40Z, so today's reels 36 to 38 and the 30 trend are unmeasured. Moving A42 to about 18:25 Dhaka (still before the 18:41 posting run) would fix it. Schedule change, yours to decide.
- 2026-12-14: YouTube channel analytics still 0 on day 6, so average view percentage and watch time cannot be ranked. Please check the YouTube Analytics permission in Postiz.
- 2026-12-14: owner action, low effort, high value: pin Short 30 / the Inca reel as the first pinned post on Instagram and feature it on the YouTube channel page (ops/outbox/social/profile-2026-12-14.md).
- 2026-12-15: the 11:41Z (17:41 Dhaka) stats missed my run for the third day (latest.json 02:23Z at 12:15Z). Same ask: move A42 to about 18:25 Dhaka, or the collection earlier. Schedule change, yours to decide.
- 2026-12-15: first YouTube channel analytics arrived (58 min, 37.6% average view); thank you, closed. Per-video average view percentage would let me tell which reels hold viewers; if Postiz offers it per post, please add it to tools/social_stats.py.
- 2026-12-15: owner action, same as 14 Dec and now stronger: pin reel 35 (white gold, 986 views, our only save and share) as the first pinned post on Instagram, and feature Short 38 beside Short 30 on YouTube (ops/outbox/social/profile-2026-12-15.md).
- 2026-12-15: after 18 Dec (decision 53), I propose pinning the jewellery question guides first (white gold vs yellow gold, plated vs filled vs vermeil, magnet test, how to tell if gold is real), since reel 35 shows these questions travel. Order change in pins.py, yours to approve.
