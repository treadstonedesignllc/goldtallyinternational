# Viral scoreboard (A48)

Source: ops/data/social/YYYY-MM-DD.json and the git history of ops/data/social/latest.json (Postiz, pulled by social-stats.yml; the 00:47Z cron actually lands at about 01:32Z to 01:40Z, the 10:11Z cron at about 10:35Z to 10:45Z). A slot 8 reel posts at 19:30 Dhaka (13:30Z), so the readings land at about **12 h** (01:35Z next day), **21 h** (10:40Z next day) and **69 h** (10:40Z three days later). Columns say the real age of each reading.

YT, IG and TikTok are views; Pinterest is impressions. "Normal median" is the median of the normal reels posted the same Dhaka calendar day, each interpolated to the same age as the viral reading (straight line between the two pulls around that age). YouTube average view percentage: our data has it for the whole channel only, per day, never per reel.

## Viral reels (slot 8, "pattern": "viral")

| Date | NN | Title | Hook (frame 1) | Format | Words / length | Age | YT | IG | TikTok | Pinterest | Normal median YT / IG (same day, same age) | x normal YT / IG | YT avg view % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-19 | 76 | Tut's mask or his coffin: which has more gold? | "Mask or coffin: which has more gold?" (both objects on screen) | Guess first, famous name, impossible number | 107 / 37.6 s | **12.0 h** (20 Dec 01:32Z) | **63** | **155** | 0 | 0 | 4.2 / 96 | **15x / 1.6x** | channel only (see note) |
| 2026-12-19 | 76 | | | | | **21.1 h** (20 Dec 10:37Z) | **63** (flat since 12 h) | **163** | 0 | 0 | 6.5 / 137 | **9.7x / 1.2x** | channel only |
| 2026-12-19 | 76 | | | | | 69 h (pull of 22 Dec about 10:40Z, read 23 Dec 07:23) | pending | pending | pending | pending | pending | pending | |
| 2026-12-20 | 84 | You or your phone: who has more gold? | "You or your phone: more gold?" (human outline and phone on plinths) | Guess first, object the viewer owns (phone) plus the human body, impossible ratio (over 100x) | 99 / 40.7 s, reveal at word 48 (48%) | 12 h (pull of 21 Dec about 01:35Z) | pending: the 21 Dec morning pull had not run by 01:51Z (last run 20 Dec 10:35Z) | pending | pending | pending | pending | pending | |
| 2026-12-20 | 84 | | | | | 21 h (pull of 21 Dec about 10:40Z, read 22 Dec 07:23) | pending | pending | pending | pending | pending | pending | |
| 2026-12-20 | 84 | | | | | 69 h (pull of 23 Dec about 10:40Z, read 24 Dec 07:23) | pending | pending | pending | pending | pending | pending | |

Reel 76 at 12 h, detail: YT 63 views, 0 likes, 0 comments. IG 155 views, reach 142, 0 likes, 0 comments, 0 shares, 0 saves. TikTok 0, Pinterest 0 (same as every reel).

**Reel 76 at 21 h (verdict, read 21 Dec): no breakout.** YT 63 views, unchanged since 12 h; the same-day normal reels kept growing in the same 9 hours (#72 10 to 17, #71 7.5 to 10.5, #74 29.5 to 32), so YouTube data did refresh and #76 simply stopped. IG 155 to 163 (+5%). Still 0 likes, 0 comments, 0 shares, 0 saves on 226 views. Versus the day: YT 9.7x the median of 6.5 (just under the 10x win bar) and 2.0x the best normal reel (#74, 32); IG 1.2x the median of 137 and well below #70 rose gold (282 at the same age). Breakout bar (1,000 YT or 500 IG by 21 h) missed by 16x and 3x. Shape: one burst in the first 12 h, then nothing. Compare #38 bacteria (0 at 4 h, 993 at 28 h): the only kind of reel that has had a second wave.

Same-day normal reels at 21.1 h (interpolated), YT: #68 4.2, #69 0.5, #70 6.5, #71 10.5, #72 17.1, #73 6.5, #74 32. IG: #70 282, #72 137, #73 133.

Same-day normal reels at 12 h (posted 19 Dec Dhaka, interpolated), YT: #68 gold windows 2.0, #69 pink fungus 0.8, #70 rose gold 3.5, #71 goddess doll 7.5, #72 one-atom gold 10.0, #73 gold injections 4.2, #74 NBA trophy 29 (10.5 h, posted 90 minutes after #76). IG (only 3 posted there): #70 218, #72 96, #73 89.
- YT: 15x the day's median and 2.2x the best normal reel of the day (#74). By our bar (10x = win) a **provisional YT win**; at 63 it is far from a breakout (1,000 by 21 h). The 21 h reading decides it: #38 bacteria went from 0 at 4 h to 993 at 28 h, so a jump is still possible.
- IG: 1.6x the median, below #70 rose gold at the same age (218), and equal to #78 "purest gold makes the worst ring", which had 154 IG views at only 1.5 h. **IG miss** by our bar (under 3x).

**Channel YouTube average view percentage, corrected.** The figure we called "152%" was Postiz's 7-day *sum* of daily percentages, not an average (history.csv: daily values 27.5, 37.5, 49.3, 39.8, 57.9; the "sum" column adds them). The real daily channel figure is **28% to 58%**, average view duration 15 to 29 s. Newest day 57.9% / 29 s (YouTube data lags 2 to 3 days, so it does not yet include #76).

## Baseline: normal reels by Dhaka post day (interpolated to the age; n = reels with data)

| Post day | YT median 12 h | YT median 24 h | YT median 72 h | IG median 12 h | IG median 24 h | IG median 72 h | Reels |
|---|---|---|---|---|---|---|---|
| 13 Dec | 2.0 | 3.8 | 5.0 | 8.4 | 17.3 | 18.0 | 7 |
| 14 Dec | 11.1 | 19.2 | 25.3 | 82.9 | 138.6 | 148.0 | 7 (IG 6) |
| 15 Dec | 7.3 | 12.0 | 12.0 | 3.7 | 5.0 | 5.0 | 7 |
| 16 Dec | 4.3 | 5.0 | 5.0 | 6.9 | 9.5 | 11.0 | 7 |
| 17 Dec | 2.0 | 2.9 | 4.0 (n4) | 2.5 | 7.5 | 5.5 (n4) | 7 (IG 6) |
| 18 Dec | 1.1 | 2.8 | not yet | 11.4 (n3) | 15.0 (n3) | not yet | 7 (IG 3) |
| 19 Dec | 4.2 | 7.2 (n6) | not yet | 96.2 (n3) | 138.2 (n3) | not yet | 7 normal (IG 3) + viral #76 |
| 20 Dec | not yet (n2 at 12 h: #75 11, #77 5) | not yet | not yet | not yet (#78 188 at 10.6 h) | not yet | not yet | 7 normal (IG 4) + viral #84 |

(Method changed on 20 Dec from raw nearest readings to interpolation, so 13 to 17 Dec differ slightly from the 19 Dec table.)

- All normal reels so far, YT: breakouts over 1,000 are 2 (#30 king's room of gold 1,152; #38 gold-making bacteria 1,095). Next best: 60.
- IG over 100 views: #35 white gold 986, #70 rose gold 313, #36 fool's gold 180, #56 gold filled 177, #34 Gold Rush founder 174, #78 purest gold ring 154 (at 1.5 h), #72 one-atom gold 137, #32 hallmark 131, #73 gold injections 125, #39 gold stool 122, #33 gold hat 112.
- TikTok: 0 views on every reel (27 videos). Pinterest: 5 impressions in 7 days across all pins. Neither can be judged.
- Bar for slot 8: **1,000 YT views or 500 IG views by 21 h** is a breakout; 10x the day's normal median is a win; under 3x is a miss.
