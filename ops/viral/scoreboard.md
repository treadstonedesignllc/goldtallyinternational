# Viral scoreboard (A48)

Last update: 29 Dec 2026 about 08:50 Dhaka (A48), pulls to 28 Dec 10:55Z. **The 29 Dec morning pull (cron 00:47Z) had not started by 02:46Z**, two hours later than ever before (no social-stats run since 10:55Z 28 Dec; other workflows ran, e.g. FX 02:05Z). So this run has no 12 h reading for #151, no 36 h for #142, no 60 h for #136 and no 24 h for story #144; they come from the 29 Dec pulls and are read on 30 Dec.

**New data from the 28 Dec 10:55Z pull: Instagram now reports per reel "Average Seconds Watched", "Minutes Watched" and "Skip Rate"** (absent from every earlier pull). Skip rate is the share of plays swiped away at the start: the first-second test we never had. See "Instagram skip rate" below the viral table.

Source: ops/data/social/YYYY-MM-DD.json and the git history of ops/data/social/latest.json (Postiz, pulled by social-stats.yml; the 00:47Z cron actually lands at about 01:32Z to 01:40Z, the 10:11Z cron at about 10:35Z to 10:45Z). A slot 8 reel posts at 19:30 Dhaka (13:30Z), so the readings land at about **12 h** (01:35Z next day), **21 h** (10:40Z next day) and **69 h** (10:40Z three days later). Columns say the real age of each reading.

YT, IG and TikTok are views; Pinterest is impressions. "Normal median" is the median of the normal reels posted the same Dhaka calendar day, each interpolated to the same age as the viral reading (straight line between the two pulls around that age). YouTube average view percentage: our data has it for the whole channel only, per day, never per reel.

## Viral reels (slot 8, "pattern": "viral")

| Date | NN | Title | Hook (frame 1) | Format | Words / length | Age | YT | IG | TikTok | Pinterest | Normal median YT / IG (same day, same age) | x normal YT / IG | YT avg view % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-19 | 76 | Tut's mask or his coffin: which has more gold? | "Mask or coffin: which has more gold?" (both objects on screen) | Guess first, famous name, impossible number | 107 / 37.6 s | **12.0 h** (20 Dec 01:32Z) | **63** | **155** | 0 | 0 | 4.2 / 96 | **15x / 1.6x** | channel only (see note) |
| 2026-12-19 | 76 | | | | | **21.1 h** (20 Dec 10:37Z) | **63** (flat since 12 h) | **163** | 0 | 0 | 6.5 / 137 | **9.7x / 1.2x** | channel only |
| 2026-12-19 | 76 | | | | | 36.6 h (21 Dec 02:03Z) | **44** (YouTube took back 19 views) | 166 | 0 | 0 | 12.7 / 141 | 3.5x / 1.2x | channel only |
| 2026-12-19 | 76 | | | | | 45.4 h (21 Dec 10:54Z) | **44** | **166** | 0 | 0 | 17.0 / 141 | **2.6x / 1.2x** | channel only |
| 2026-12-19 | 76 | | | | | 60.3 h (22 Dec 01:48Z) | 45 | 166 (flat since 36 h) | 0 | 0 | 19.0 / 142 | 2.4x / 1.2x | channel only |
| 2026-12-19 | 76 | | | | | **69.3 h** (22 Dec 10:49Z; final) | **45** | **166** (flat since 36 h; 84 h: same) | 0 | 0 | 19.5 / 142 | **2.3x / 1.2x** | channel only |
| 2026-12-20 | 84 | You or your phone: who has more gold? | "You or your phone: more gold?" (human outline and phone on plinths) | Guess first, object the viewer owns (phone) plus the human body, impossible ratio (over 100x), on-screen comment ask | 99 / 40.7 s, reveal at word 48 (48%) | **12.6 h** (21 Dec 02:03Z) | **25** | **105** | 0 | 0 | 5.1 / 59 | **4.9x / 1.8x** | channel only |
| 2026-12-20 | 84 | | | | | **21.4 h** (21 Dec 10:54Z) | **31** | **105** (flat since 12.6 h) | 0 | 0 | 8.2 / 81 | **3.8x / 1.3x** | channel only |
| 2026-12-20 | 84 | | | | | 36.3 h (22 Dec 01:48Z) | 36 | **105** (flat since 12.6 h) | 0 | 0 | 9.0 / 84 | 4.0x / 1.3x | channel only |
| 2026-12-20 | 84 | | | | | 45.3 h (22 Dec 10:49Z) | 41 | 105 | 0 | 0 | 11.1 / 84 | 3.7x / 1.3x | channel only |
| 2026-12-20 | 84 | | | | | 60.3 h (23 Dec 01:46Z) | 41 (flat) | **105** (flat since 12.6 h) | 0 | 0 | 12.2 / 84 | 3.4x / 1.25x | channel only |
| 2026-12-20 | 84 | | | | | **69.3 h** (23 Dec 10:50Z; final) | **41** (flat since 45 h) | **105** (flat since 12.6 h; 84 h: 106) | 0 | 0 | 9.9 / 84.0 | **4.1x / 1.25x** | channel only |
| 2026-12-21 | 92 | His late wife's ring vanished for 8 years | "This wedding ring vanished for eight years" (statement, ring in mud) | **Feel first** (first test), real named people, owned object (white gold wedding band), statement hook, viewer-choice ask ("Would you have kept looking?") | 94 / 36.4 s, reveal at word 70 (74%) | **12.0 h** (22 Dec 01:48Z; posted 19:49 Dhaka = 13:49Z) | **53** | **138** | 0 | 0 | 2.0 / 34 | **26x / 4.0x** | channel only |
| 2026-12-21 | 92 | | | | | **21.0 h** (22 Dec 10:49Z) | **54** (+1 since 12 h) | **139** (+1) | 0 | 0 | 4.0 / 43.5 | **13.5x / 3.2x** | channel only |
| 2026-12-21 | 92 | | | | | 36.0 h (23 Dec 01:46Z) | 54 (flat) | 139 (flat) | 0 | 0 | 4.5 / 47 | 12x / 3.0x | channel only |
| 2026-12-21 | 92 | | | | | 45.0 h (23 Dec 10:50Z) | 54 | 139 | 0 | 0 | 4.5 / 47.0 | 12x / 3.0x | channel only |
| 2026-12-21 | 92 | | | | | 60.0 h (24 Dec 01:47Z) | 55 | 140 | 0 | 0 | 4.9 / 47.5 | 11x / 2.9x | channel only |
| 2026-12-21 | 92 | | | | | **69.1 h** (24 Dec 10:54Z; final) | **56** | **140** (reach 131) | 0 | 0 | 5.0 / 48.0 | **11x / 2.9x** | channel only |
| 2026-12-22 | 100 | Her gold engagement ring cost her a finger | "Her gold engagement ring cost her a finger" (statement, Geiger counter on a ring) | Real named person (Elizabeth Riley, 1947 ring), owned object, injury plus radiation plus cancer, statement hook, reveal early, caption question "Would you test an old family ring?" | 88 / **38.8 s** (planned 31 to 36), reveal at word 24 (27%) | **12.0 h** (23 Dec 01:46Z; posted 19:48 Dhaka = 13:48Z) | **4** | **12** (reach 13) | 0 | 0 | 3.2 / 126 (IG n2: #94 227, #96 25) | **1.3x / 0.10x** | channel only |
| 2026-12-22 | 100 | | | | | **21.0 h** (23 Dec 10:50Z) | **8** | **17** (reach 17) | 0 | 0 | 5.8 / 157 (IG n2) | **1.4x / 0.11x** | channel only |
| 2026-12-22 | 100 | | | | | 36.0 h (24 Dec 01:47Z) | 11 | 20 | 0 | 0 | 13.8 / 179 (IG n2) | 0.8x / 0.11x | channel only |
| 2026-12-22 | 100 | | | | | 45.1 h (24 Dec 10:54Z) | 13 | 20 | 0 | 0 | 12.9 / 181 (IG n2) | 1.0x / 0.11x | channel only |
| 2026-12-22 | 100 | | | | | 60.0 h (25 Dec 01:46Z) | 13 | 20 (flat since 36 h) | 0 | 0 | 19.6 / 182 (IG n2) | 0.66x / 0.11x | channel only |
| 2026-12-22 | 100 | | | | | **69.0 h** (25 Dec 10:45Z; final) | **13** (flat since 45 h) | **20** (flat since 36 h; 84 h: same) | 0 | 0 | 16.0 / 181.5 (IG n2) | **0.81x / 0.11x** | channel only |
| 2026-12-23 | 109 | Your hallmarked gold bangle can hide steel | "Your hallmarked gold can hide steel" (statement, x-ray bangle shows the spring) | **Practical "your gold" truth** (first in slot 8), owned object, a check the viewer can do ("+ SPRING" beside the hallmark), no person, no body harm, useful last line, caption question "Have you ever found a + SPRING mark on yours?" | 100 / **33.3 s** (shortest slot 8 so far), reveal at word 64 (64%) | **12.0 h** (24 Dec 01:47Z; posted 19:48 Dhaka = 13:48Z) | **11** | **145** (reach 125) | 0 | 0 | 7.7 / 29.0 (IG n3: #103 92.5, #105 14.5, #106 29.0) | **1.4x / 5.0x** | channel only |
| 2026-12-23 | 109 | | | | | **21.1 h** (24 Dec 10:54Z) | **18** | **256** (reach 223; +77% since 12 h) | 0 | 0 | 10.6 / 45.6 (IG n3) | **1.7x / 5.6x** | channel only |
| 2026-12-23 | 109 | | | | | 36.0 h (25 Dec 01:46Z) | 22 | **293** (reach 258) | 0 | 0 | 21.9 / 54.0 (IG n3) | 1.0x / 5.4x | channel 55.4% on the newest day (most likely 23 Dec) |
| 2026-12-23 | 109 | | | | | 45.0 h (25 Dec 10:45Z) | 24 | 294 (flat since 36 h) | 0 | 0 | 18.0 / 54.0 (IG n3) | 1.3x / 5.4x | channel only |
| 2026-12-23 | 109 | | | | | 59.9 h (26 Dec 01:43Z) | 27 | 294 (reach 258) | 0 | 0 | 18.0 / 54.0 (IG n3) | 1.5x / 5.4x | channel only |
| 2026-12-23 | 109 | | | | | **69.5 h** (26 Dec 11:15Z; final) | **29** | **294** (flat since 36 h; reach 258, 0 likes, 0 saves) | 0 | 0 | 18.0 / 54.0 (YT n7, IG n3) | **1.6x / 5.4x** | channel only |
| 2026-12-24 | 118 | Your gold's 925 stamp means silver | "Your gold's 925 stamp means silver" (statement, magnifier on a 925 chain tag that flips to silver) | **Practical "your gold" truth** (second in slot 8), owned object, a check on the viewer's own piece (the stamp), no person, no harm, two true numbers (925, 2.5 microns), caption question "Check yours: 925, or a gold number?" | 100 / **37.5 s** (planned 33; voice 2.7 words a second with holds), reveal at word 63 (63%), loop ending on the frame 1 magnifier | **12.0 h** (25 Dec 01:46Z; posted 19:47 Dhaka = 13:47Z, Christmas Eve) | **12** | **225** (reach 200, 3 likes) | 0 | 0 | 0.9 / 14.2 (IG n3: #112 474.6, #114 14.2, #115 1.4) | **13x / 16x** | channel only |
| 2026-12-24 | 118 | | | | | **21.0 h** (25 Dec 10:45Z) | **21** | **408** (reach 360; +81% since 12 h) | 0 | 0 | 9.5 / 22.3 (IG n3) | **2.2x / 18x** | channel only |
| 2026-12-24 | 118 | | | | | 35.9 h (26 Dec 01:43Z) | **44** | **587** (reach 534, 8 likes, 1 save; +161% since 12 h) | 0 | 0 | 13.0 / 24.0 (IG n3) | **3.4x / 24x** | channel 40.4% on the newest day (date uncertain, see note) |
| 2026-12-24 | 118 | | | | | 45.5 h (26 Dec 11:15Z) | 54 | 589 (flat since 36 h) | 0 | 0 | 14.6 / 24.0 (YT n7, IG n3) | 3.7x / 25x | channel only |
| 2026-12-24 | 118 | | | | | **59.9 h** (27 Dec 01:42Z) | **85** (+31 in 14 h: a YouTube second wave) | **589** (reach 536, 8 likes, 1 save) | 0 | 0 | 15.5 / 24.0 (YT n6, IG n3) | **5.5x / 25x** | channel only |
| 2026-12-24 | 118 | | | | | **68.8 h** (27 Dec 10:38Z; final) | **87** | **589** (flat since 36 h; reach 536) | 0 | 0 | 17.0 / 24.0 (YT n7 incl. #116 942, IG n3) | **5.1x / 25x** | channel only |
| 2026-12-24 | 118 | | | | | 84.1 h (28 Dec 01:52Z, after final) | 98 (still climbing) | 589 | 0 | 0 | | | channel only |
| 2026-12-25 | 127 | Your gold passed the magnet test? So did tungsten | "Your magnet test can't prove gold" (magnet over a gold chain, green PASSED stamp cracks red on "18,000") | **Practical "your gold" truth** (third in slot 8) with a money figure in sentence one (playbook 25 Dec, instruction 1), but the figure belongs to a dealer's bar, not the viewer's piece; **question opening** ("Your gold passed the magnet test?"); twist line before the sign-off ("The magnet never lied. It just never said real."); caption question "Have you ever tested your gold with a magnet?" | **115 / 42.7 s** (longest slot 8 since #84; plan was 95 to 105 words), twist at word 104 | **12.1 h** (26 Dec 01:43Z; posted 19:40 Dhaka = 13:40Z, Christmas Day) | **18** | **161** (reach 156, 2 likes) | 0 | 0 | 4.7 / 197.9 (IG n3: #121 414.7, #123 197.9, #124 78.5) | **3.8x / 0.81x** | channel only |
| 2026-12-25 | 127 | | | | | **21.6 h** (26 Dec 11:15Z) | **26** | **219** (reach 203; +36% since 12 h) | 0 | 0 | 8.6 / 242.5 (YT n7, IG n3) | **3.0x / 0.90x** | channel only |
| 2026-12-25 | 127 | | | | | 36.0 h (27 Dec 01:42Z) | **32** (1 like) | **241** (reach 221, 2 likes, 0 saves; +50% since 12 h) | 0 | 0 | 11.6 / 280.3 (YT n6, IG n3) | **2.8x / 0.86x** | channel only |
| 2026-12-25 | 127 | | | | | 45.0 h (27 Dec 10:38Z) | 41 | 241 (flat since 36 h) | 0 | 0 | 13.6 / 284.0 (YT n6, IG n3) | 3.0x / 0.85x | channel only |
| 2026-12-25 | 127 | | | | | **60.2 h** (28 Dec 01:52Z) | **49** (1 like) | **241** (reach 222, 2 likes, 0 saves) | 0 | 0 | 15.9 / 284.0 (YT n6, IG n3) | **3.1x / 0.85x** | channel only |
| 2026-12-25 | 127 | | | | | **69.3 h** (28 Dec 10:55Z; final) | **49** (flat since 60 h; 1 like) | **241** (flat since 36 h; reach 222, 2 likes, 0 saves; IG avg 29 s watched, skip rate 37.6%) | 0 | 0 | 17.0 / 284.0 (YT n6, IG n3: #121 1,334, #123 284, #124 111) | **2.9x / 0.85x** | channel only |
| 2026-12-26 | 136 | This ring is stamped 18K. It isn't 18K gold | "Stamped 18K. Not 18K gold." (loupe on a ring band stamped 18K, GP hidden in shadow; NOT 18K GOLD pill on "isn't") | **Practical "your gold" truth** (fourth in slot 8): a stamp on the viewer's piece that means less than they think (18K GP = plated); **statement opening** (playbook 26 Dec, instruction 2), no person, no harm, no money figure, one number (0.175 microns), twist line ("the stamp never lied... It's just the skin"), check line ("next time you see 18K, keep reading"), caption ends with a save line plus a question | **97 / 37.2 s**, twist at word 82 (85%), loop to frame 1 | **12.2 h** (27 Dec 01:42Z; posted 19:30 Dhaka = 13:30Z, Boxing Day) | **19** (0 likes) | **206** (reach 186, 0 likes, 0 saves, 0 shares) | 0 | 0 | 3.5 / 172.1 (YT n6; IG n3: #130 335.6, #132 172.1, #133 36.6) | **5.4x / 1.2x** | channel only |
| 2026-12-26 | 136 | | | | | **21.1 h** (27 Dec 10:38Z) | **41** | **232** (+13% since 12 h) | 0 | 0 | 5.0 / 183.6 (YT n6, IG n3) | **8.2x / 1.26x** | channel only |
| 2026-12-26 | 136 | | | | | **36.4 h** (28 Dec 01:52Z) | **79** (0 likes; +316% since 12 h) | **242** (reach 222, 0 likes, 0 saves; +17% since 12 h) | 0 | 0 | 6.9 / 193.0 (YT n6, IG n3: #130 344, #132 193, #133 141.4) | **11.4x / 1.25x** | channel 32.9% on the newest day (date uncertain) |
| 2026-12-26 | 136 | | | | | **45.4 h** (28 Dec 10:55Z) | **89** (0 likes; +10 in 9 h) | **242** (flat since 36 h; reach 223, 0 likes, 0 saves; IG avg 12 s, skip rate 36.8%) | 0 | 0 | 7.5 / 194.2 (YT n6: #126 3.0, #128 4.0, #130 12.1, #131 6.0, #132 37.3, #133 9.0; IG n3: #130 344, #132 194.2, #133 142) | **11.9x / 1.25x** | channel only |
| 2026-12-26 | 136 | | | | | 60 h (29 Dec morning pull, late; read 30 Dec) | pending | pending | pending | pending | pending | pending | |
| 2026-12-26 | 136 | | | | | 69 h (pull of 29 Dec about 10:40Z, read 30 Dec 07:23; final) | pending | pending | pending | pending | pending | pending | |
| 2026-12-27 | 142 | This gold was hallmarked 22K. It was about 20K | "Hallmarked 22K. Really about 20K." (magnifier on a 916 / 22K bangle hallmark, red crack and ABOUT 20K on "20!") | **Practical "proof on your gold can lie"** (fifth in slot 8): an Indian investigation's ornament, not the viewer's piece; **two clashing numbers in frame 1 and sentence one** (playbook 27 Dec, instructions 1 and 2); statement opening; a metal most viewers never heard of (rhenium); XRF tester fooled; caption ends with a save line plus a question | **103 / 38.3 s** (plan 102 words), reveal at word 67 (66%), loop to frame 1 | **12.3 h** (28 Dec 01:52Z; posted 19:36 Dhaka = 13:36Z, Sunday) | **27** (0 likes) | **138** (reach 125, 0 likes, 0 saves, 0 shares) | 0 | 0 | 0.7 / 22.4 (YT n3: #135 0.5, #137 5.1, #139 0.7; IG n1: #139 only) | **39x / 6.2x** (thin median, see note) | channel only |
| 2026-12-27 | 142 | | | | | **21.3 h** (28 Dec 10:55Z) | **47** (0 likes; +74% since 12 h) | **167** (reach 149, 0 likes, 0 saves; +21% since 12 h; IG avg 11 s, **skip rate 44.4%, the worst of the practical slot 8 reels**) | 0 | 0 | 1.9 / 34.8 (YT n3: #135 1.9, #137 8.0, #139 1.0; IG n1: #139) | 25x / 4.8x (thin median, see note) | channel only |
| 2026-12-27 | 142 | | | | | 36 h (29 Dec morning pull, late; read 30 Dec) | pending | pending | pending | pending | pending | pending | |
| 2026-12-27 | 142 | | | | | 69 h (pull of 30 Dec about 10:40Z, read 31 Dec 07:23; final) | pending | pending | pending | pending | pending | pending | |
| 2026-12-28 | 151 | A $20 gold coin sold for $18.9 million | "$20 gold coin. Sold for $18.9 million." (generic 1933 $20 coin with a price counter racing to $18,872,250) | **First treasure or money story in slot 8 since #92** (playbook 28 Dec, instructions 1 to 3): a named, searchable object (1933 Double Eagle), two clashing money figures in frame 1 and sentence one, statement opening, a theft and a jury twist, loop line "Ten locked away. This one?"; caption ends with a save line plus a question | 105 planned / **39.8 s** render (first render 49.8 s had 10 s of dead air, re-voiced), reveal at word 60 (57%) | 12 h (29 Dec morning pull, late; posted 19:53 Dhaka = 13:53Z; read 30 Dec) | pending | pending | pending | pending | pending | pending | |

### Instagram skip rate and seconds watched (first seen in the 28 Dec 10:55Z pull; lifetime figures per reel)

| Reel | Slot / kind | IG views | Skip rate | Avg seconds watched | Render length |
|---|---|---|---|---|---|
| #109 hallmarked bangle hides steel | 8 practical | 294 | **33.3%** | 26 | 33.3 s |
| #92 late wife's ring | 8 feel first | 140 | 35.9% | 11 | 36.4 s |
| #136 stamped 18K, isn't 18K | 8 practical | 242 | 36.8% | 12 | 37.2 s |
| #127 magnet test | 8 practical | 241 | 37.6% | 29 | 42.7 s |
| #118 925 stamp | 8 practical | 589 | 37.7% | 12 | 37.5 s |
| #142 hallmarked 22K, about 20K | 8 practical | 167 | **44.4%** | 11 | 38.3 s |
| #84 you or your phone | 8 guess first | 106 | 47.5% | 10 | 40.7 s |
| #76 Tut's mask or coffin | 8 guess first | 168 | 48.7% | 11 | 37.6 s |
| #100 ring cost her a finger | 8 body harm | 21 | **65.0%** | 3 | 38.8 s |
| #145 Chuk Kam means 999 | 4 practical | **1,359** | 40.0% | 19 | |
| #121 18K pendant 10K inside | 4 practical | 1,334 | 36.6% | 17 | |
| #112 black mark | 4 practical | 555 | 31.7% | 9 | |
| #138 Fenn treasure | 9 story | 21 | 65.0% | 6 | 56.5 s |
| #129 fish receipt | 9 story | 116 | 50.0% | 8 | about 94 s |

Across all 65 reels with 10 or more Instagram views, the median skip rate falls as views rise: **500+ views 37.7% (n5), 200 to 499 38.2% (n8), 100 to 199 42.4% (n20), 30 to 99 48.4% (n11), 10 to 29 50.0% (n21)**. Correlation, not proof of cause, but it fits how Instagram ranks reels. Average seconds watched does not track views (#127 29 s at 241, #118 12 s at 589), so we read skip rate, not seconds.

**29 Dec 07:23 run (pull 28 Dec 10:55Z only; the 29 Dec morning pull had not run by 02:46Z).**

**Biggest news is not in slot 8: #145 "Your Hong Kong gold says Chuk Kam. That means 999" (slot 4, 28 Dec 06:00 Dhaka) reached IG 1,359 at 10.9 h (reach 1,227, 18 likes, 2 saves, 2 shares), our best Instagram reel ever**, past #121's 1,334 in under half the time. Same family as #118 and #121: "Your", a mark printed on the viewer's own gold, a number the viewer knows (999), stated flat. So the "your proof" family is not tired; #142 failed for its own reasons. #147 "This tiny dog on your gold watch means it was checked" (slot 4, 12:00 Dhaka) had IG 148 at 4.9 h.

**Reel 142 at 21.3 h: Instagram grew a little, YouTube kept climbing.** IG 138 to 167 (+21%; #118 +81% and #136 +13% in the same window); skip rate 44.4%, the highest of the five practical slot 8 reels (the other four 33.3% to 37.7%), so more viewers left in the first second. YT 27 to 47 (+74%), the best practical slot 8 YouTube at 21 h (#136 41, #118 21, #127 26). Medians stay too thin for ratios. Total 214.

**Reel 136 at 45.4 h:** YT 89 (11.9x the median of 7.5), IG 242 flat since 36 h. Total 331, now second best slot 8 reel by total after #118. YouTube growth slowed (+10 in 9 h after +38 in 15 h).

**Reel 127 final (69.3 h): IG miss, YT between.** YT 49 (2.9x the median of 17.0), IG 241 (0.85x of 284.0). Total 290. Flat on both since 60 h. The question opening and 115 words: still the weakest practical slot 8 reel on Instagram.

**Story #144 at 18.4 h:** YT 7 (2.3x the median of 3.0, n4), IG 11 (reach 9; 0.38x of #139's 29.0, n1). 24 h reading on 30 Dec (needs the 29 Dec morning pull).

Same-day normal reels for #142 (27 Dec) at 21.3 h, YT: #135 1.9, #137 8.0, #139 1.0 (#140 4.7 at 19.9 h). IG: #139 34.8 only. 28 Dec normal reels so far (10:55Z): #141 YT 11 at 16.9 h, #143 YT 1 at 13.9 h, #145 IG 1,359 / YT 7 at 10.9 h, #146 YT 0 at 7.9 h, #147 IG 148 / YT 1 at 4.9 h, #148 IG 15 / YT 0 at 1.9 h. #149 (21:00 Dhaka) not yet in any pull.

**28 Dec 07:23 run (pulls 27 Dec 10:38Z and 28 Dec 01:52Z).**

**Reel 142 at 12.3 h: the weakest practical slot 8 start on Instagram, the best practical slot 8 start on YouTube.** YT 27 (0 likes), IG 138 (reach 125, 0 likes, 0 comments, 0 saves, 0 shares), TikTok 0, Pinterest 0. Versus its day: 39x / 6.2x, but the 27 Dec medians are the thinnest we have had (YT n3 at this age: #135 0.5, #137 5.1, #139 0.7; IG n1: #139 Ireland's crown jewels 22.4), because the 26 Dec billing block moved the 27 Dec slots: no normal reel posted between 03:00 and 15:00 Dhaka on 27 Dec. Treat the ratios as meaningless. Against the other slot 8 reels at 12 h: IG **0.61x #118** (225), 0.67x #136 (206), 0.86x #127 (161), 0.95x #109 (145); YT **2.25x #118** (12), 1.4x #136 (19), 1.5x #127 (18). Against the next practical slot 4 reel: **#145 "Your Hong Kong gold says Chuk Kam. That means 999" (28 Dec 06:00 Dhaka) had IG 245 at 1.9 h**, already 1.8x #142 at 12 h. #142 followed the 27 Dec instructions (two clashing numbers in frame 1 and sentence one, statement, 103 words, searchable title) and still started lower than #118 and #136, so "two numbers beat one" does not hold on its own (n = 1 each way). Most likely differences: the piece was an investigation's ornament, not one the viewer owns; rhenium is a word few viewers know; and it was the fourth "your proof lies" reel in slot 8 in five days. A Sunday evening after the holiday week. Day two decides.

**Reel 136 at 21.1 h and 36.4 h: Instagram stopped early, YouTube took off.** IG 206, 232, 242 (+17% from 12 to 36 h against +161% for #118, +102% for #109, +50% for #127): 1.26x and 1.25x the day's median, a miss. The letters-only twist (GP) did not get the day-two Instagram growth. **YT 19, 41, 79: 11.4x the median of 6.9, the best slot 8 YouTube number at 36 h** (#118 44, #127 32, #109 22 at the same age) and the first practical slot 8 reel over 10x on YouTube. Total 321 at 36 h.

**Reel 127 at 45 h and 60.2 h:** YT 41, 49 (3.0x, 3.1x); IG 241, 241, flat since 36 h (0.85x). Total 290. Final tomorrow.

**Reel 118 final (68.8 h): the best slot 8 reel on both platforms.** YT 87 (5.1x the median of 17.0, n7 including #116 942), IG 589 (25x of 24.0), flat on Instagram since 36 h. Total 676. After the final it kept climbing on YouTube: 98 at 84 h.

**YouTube on the practical slot 8 reels now grows for three days:** #118 12, 21, 44, 54, 85, 87, 98; #136 19, 41, 79; #127 18, 26, 32, 41, 49. Instagram is done by 36 h on all of them. #116 Saliera 945 at 83 h (+5 since 59 h; it will not reach 1,000 soon). #122 touchstone 87 at 71 h.

**Channel YouTube average view percentage: the 28 Dec 01:52Z pull added 32.9% / 16 s, 46 minutes watched** (7-day sum 211.46 to 201.06, so about 43.3 left the window). The second highest watch time we have, after 63 minutes the day before; both days sit near 32%, the lowest values in our data. Date uncertain; channel figure only. Newest five: 40.3, 55.4, 40.4, 32.2, 32.9.

Same-day normal reels for #142 (posted 27 Dec Dhaka) at 12.3 h, YT: #135 Fields medal 0.5, #137 Nero's palace 5.1, #139 Ireland's crown jewels 0.7 (#140 Manching coins 3 at 10.9 h). IG: #139 22.4 only. Same-day normal reels for #136 at 36.4 h, YT: #126 3.0, #128 3.9, #130 10.3, #131 6.0, #132 32.6, #133 7.8. IG: #130 344, #132 193, #133 141.4.

**27 Dec 07:23 run (pulls 26 Dec 11:15Z and 27 Dec 01:42Z).**

**Reel 136 at 12 h: second best slot 8 Instagram start, best practical slot 8 YouTube start; a miss on the Instagram ratio because 26 Dec had a strong practical slot 4 reel.** YT 19 (0 likes), IG 206 (reach 186, 0 likes, 0 comments, 0 saves, 0 shares), TikTok 0, Pinterest 0. Versus its day: YT 5.4x the median of 3.5 (n6; best normal #132 Italian star mark 14.7); IG **1.2x** the median of 172.1 (n3) and **0.61x #130 "A gold tooth crown can be only 40% gold"** (slot 4, 335.6 at the same age). Versus the other slot 8 reels at 12 h: IG 0.92x #118 (225), **1.28x #127 (161)**, 1.42x #109 (145); YT 1.6x #118 (12), 1.06x #127 (18), 1.7x #109 (11). It followed all three 26 Dec instructions (practical stamp, statement opening, 97 words, save line). Against #127, the reel it most resembles, it did 1.28x on Instagram on a day whose median was 0.87x as high: the statement opening and shorter script are the only big differences (n = 1 each way). The verdict is day two: #118 grew +161% from 12 to 36 h, #109 +102%, #127 +50%. Boxing Day evening; still a holiday week.

**Reel 127 at 21.6 h and 36 h: miss on Instagram, grew least of the practical slot 8 reels.** IG 161, 219, 241 (reach 156, 203, 221; 2 likes): 0.81x, 0.90x, 0.86x the day's median; +50% from 12 to 36 h against +161% for #118 and +102% for #109. YT 18, 26, 32 (3.8x, 3.0x, 2.8x). Total 273 at 36 h. The question opening, borrowed dealer figure and 115 words did not catch up on day two.

**Reel 118 at 45.5 h and 59.9 h: Instagram stopped at 589, YouTube took off.** IG 587, 589, 589 (flat since 36 h; 25x the median). **YT 44, 54, 85**: +31 in the last 14 h, 5.5x the median of 15.5, now the best YouTube number of any slot 8 reel (old best #76 63, taken back to 45). Total 674. Final at 69 h tomorrow.

**Reel 109 final (69.5 h): IG between miss and win, YT miss.** YT 29 (1.6x the median of 18.0), IG 294 (5.4x of 54.0), flat on Instagram since 36 h. Total 323, third best slot 8 reel.

**#116 Saliera theft: YouTube gave the views back and more.** 777 (10.8 h), 777, **603** (34.7 h), **884** (44.2 h), **940** (58.7 h). The 22% take-back was a temporary dip in the count, not a final judgement. #76 never recovered (45 final), #105 Troy part 1 only partly (95, 49, 58 at 92 h). Lesson: a YouTube count can drop and come back; judge YouTube at 60 h or later, not 36 h.

**Practical reels grow late on YouTube:** #118 85 at 60 h (12 at 12 h), #122 touchstone (normal, slot 5, YouTube only) 23.6 at 12 h, 53, 62, **81** at 46.7 h, still climbing; #86 UK 1 gram 108 at 146 h. Instagram is the opposite: almost every reel is flat after 36 h (#121 1,334 flat since 35 h, #118 589 since 36 h, #130 335 to 344 from 11 to 26 h).

**Channel YouTube average view percentage: the 27 Dec 01:42Z pull added 32.2% / 16 s, 63 minutes watched** (the 7-day sum fell from 220.95 to 211.46, so 41.7 left the window). 63 minutes is the most watch time in any day we have, which fits the day #116 passed 800 views, so most likely 24 or 25 Dec; date uncertain, channel figure only. A view percentage this low on our biggest day says the extra viewers of #116 (a 50.8 s reel) left early. Newest five: 43.3, 40.3, 55.4, 40.4, 32.2.

Same-day normal reels for #136 (posted 26 Dec Dhaka) at 12.2 h, YT: #126 Czechoslovakia's gold 1.0, #128 gold boat 2.6, #130 tooth crown 4.3, #131 Bronze Age cup 5.3, #132 Italian star mark 14.7, #133 tea room 2.1 (#134 Louvre crown 2 at 10.7 h). IG: #130 335.6, #132 172.1, #133 36.6. TikTok: #130 0. Slots 4, 5 and 6 of 26 Dec were lost to the GitHub billing block, so the 26 Dec reels were mostly 25 Dec deliveries.

Same-day normal reels for #127 at 36.0 h, YT: #117 2.0, #119 0.0, #121 25.2, #122 66.9, #123 13.8, #124 9.3 (#125 38 at 34.7 h). IG: #121 1,334, #123 280.3, #124 111.0.

**26 Dec 07:23 run (pulls 25 Dec 10:45Z and 26 Dec 01:43Z).**

**Reel 127 at 12 h: a miss on Instagram against a very strong day, the best practical slot 8 start on YouTube.** YT 18 (0 likes), IG 161 (reach 156, 2 likes, 0 comments, 0 saves, 0 shares), TikTok 0, Pinterest 0. Versus its day: YT 3.8x the median of 4.7 (n7; best normal #122 touchstone 23.6); IG **0.81x** the median of 197.9 (n3) and **0.39x #121 "This 18K gold pendant was 10K inside"** (slot 4, 414.7 at 12 h). Versus the other slot 8 reels at 12 h: IG 0.72x #118 (225), 1.1x #109 (145), 1.04x #76 (155), 1.17x #92 (138); YT 1.5x #118 (12), 1.6x #109 (11), but 0.29x #76 (63) and 0.34x #92 (53). It followed instruction 1 (practical plus a money figure) and 3 (twist line, check line), but broke 2: it opened on a question, ran 115 words and 42.7 s against a 95 to 105 word plan, and its money figure was a dealer's 10-ounce bar, not a piece the viewer wears. YouTube is provisional until 36 h. Christmas Day evening; the 25 Dec IG median is the highest since 19 Dec, so the ratio is harsh.

**Reel 118 at 21 h and 36 h: the strongest slot 8 reel so far, and the first to pass 500 Instagram views.** IG 225, 408, 587 at 12, 21 and 36 h (reach 200, 360, 534; 8 likes, 1 save): 16x, 18x, 24x the day's median, and still +44% on day two. It missed the breakout bar (500 IG by 21 h) by 92 views and crossed 500 at about 31 h. It overtook #112 "That black mark under your gold isn't dirt" (slot 4, same day, 553 at 35 h and flat at 555 by 50 h), so a slot 8 practical reel can match a slot 4 one when the subject is as strong. YT 12, 21, 44 (1.1x, 2.2x, 3.4x the median): the **first slot 8 practical reel above 3x on YouTube at 36 h**, though 44 views is small. Total 631.

**#121 (normal, slot 4, 25 Dec 06:00 Dhaka): IG 1,279 at 25.7 h (reach 1,162, 12 likes), the best Instagram reel we have ever posted** (previous best #35 white gold 987 after 12 days). 155, 336, 1,279 at 1.8, 10.8, 25.7 h: it accelerated on day two. Hook: "This pendant went to a lab as solid 18 karat gold. Inside, it was 10 karat!" A flat statement, two karat numbers in the first two sentences, a test (XRF) that gets fooled, no "Your", 143 words. Caption ends "Save this for the next time someone tests your gold." (1 save). YT 17. The Instagram account's 7-day views jumped from 3,749 to **5,720** in one pull, mostly #121, #118 and #127.

**#116 Saliera theft: YouTube took back 174 views (777 at 19.8 h to 603 at 34.7 h, -22%).** The third take-back after #76 (63 to 44) and #105 (95 to 49), and the largest. Still our third best YouTube reel, but the rule holds: judge YouTube at 36 h.

**Reel 109 at 45 h and 60 h:** YT 24, 27 (1.3x, 1.5x); IG 294, 294 (5.4x), flat since 36 h. Final at 69 h tomorrow.

**Reel 100 final (69 h): miss.** YT 13 (0.81x the median of 16.0), IG 20 (0.11x of 181.5). Flat since 45 h. Total 33, the worst slot 8 reel by 4x.

**Channel YouTube average view percentage: the 26 Dec 01:43Z pull added 40.4% / 18 s, 17 minutes watched.** Postiz labels the newest day only by position; 17 minutes is far too little for a day that held #116's 777 views, so the date is uncertain (most likely 24 Dec by the usual 2 day lag, which would mean the #116 burst was mostly not counted as watch time). Channel figure only. Newest five: 41.7, 43.3, 40.3, 55.4, 40.4.

Same-day normal reels for #127 (posted 25 Dec Dhaka) at 12.0 h, YT: #117 golden owl 2.0, #119 golden hare 0.0, #121 18K pendant 5.1, #122 touchstone 23.6, #123 Krugerrand 4.4, #124 Nazi gold train 4.7, #125 biggest gold mass 9.0 (at 10.7 h). IG: #121 414.7, #123 197.9, #124 78.5. TikTok: #121 0.

Same-day normal reels for #118 at 21.0 h, YT: #108 1.3, #110 5.3, #112 9.5, #113 20.6, #114 11.1, #115 1.5, #116 762.5. IG: #112 520.6, #114 22.3, #115 2.9. At 35.9 h, YT median 13.0, IG median 24.0 (#112 553, #114 24, #115 4).

**Reel 118 at 12 h (read 25 Dec 07:23): the best Instagram start of any slot 8 reel, a provisional win on both ratios; YouTube still small in absolute terms.** YT 12 (0 likes, 0 comments), IG 225 (reach 200, 3 likes, 0 comments, 0 shares, 0 saves), TikTok 0, Pinterest 0. Versus its day: IG 16x the median of 14.2 (n3) but **0.47x #112 "That black mark under your gold isn't dirt"** (slot 4, 06:00 Dhaka, 474.6 at the same age); YT 13x a very low median of 0.9 (n6). Versus the other viral reels at 12 h: IG 1.55x #109 (145), 1.45x #76 (155), 1.6x #92 (138), 2.1x #84 (105), 19x #100 (12); YT 1.1x #109 (11), 0.2x #76 (63). The breakout bar (500 IG by 21 h) needs 2.2x more by tonight's pull. Caveats: it posted on Christmas Eve, and we have no other holiday to compare; the day's IG median rests on 3 reels, two of them weak Crown Jewels halves. First IG likes on a practical slot 8 reel; still 0 comments on all six viral reels (about 1,140 views in total).

**Reel 109 day two: the first slot 8 reel that kept growing after 12 h.** IG 145, 256, 293 at 12, 21 and 36 h (+102% from 12 to 36 h; reach 125, 223, 258), 5.0x, 5.6x, 5.4x the day's median. Every earlier slot 8 reel grew 0% to 7% on Instagram in the same window. YT 11, 18, 22 (1.4x, 1.7x, 1.0x the median): a YouTube miss. Still 0 likes, 0 comments, 0 saves, 0 shares on 315 views. The 24 Dec rule ("if #109 grows from 12 h to 21 h and the repeat beats 3x its day, practical becomes the slot 8 default") is met on Instagram: #109 +77%, #118 16x.

**YouTube breakout candidate, not in slot 8: #116 "A thief stole a gold masterpiece, then buried it in a forest" (normal, slot 1, 21:00 Dhaka 24 Dec): YT 777 at 10.8 h** (3 likes, 0 comments). The day's other normal reels had 0.5 to 8.5 at 12 h. A crime story with a named treasure (Cellini's Saliera), a true money number in the first sentence ("worth sixty million dollars"), a statement opening, a twist two lines before the sign-off ("The alarms worked. Nobody listened."), 152 words, 50.8 s. The same core as the two old breakouts (#30 king's room of gold 1,152, #38 bacteria 1,095): a big true number stated flatly. YouTube took back views from #76 and #105 after their first bursts, so it is provisional until 36 h (26 Dec 01:45Z pull). Not posted to Instagram.

**Reel 92 final (69.1 h): miss.** YT 56 (11x a weak median of 5.0; 0.57x #86 UK 1 gram, 99), IG 140 (2.9x of 48.0). Flat since 12 h on both. Total 196.

**Reel 100 at 45 and 60 h:** YT 13, 13; IG 20, 20; 0.66x / 0.11x the median at 60 h. Final at 69 h tomorrow.

**Channel YouTube average view percentage: the 25 Dec 01:46Z pull added 55.4% / 24 s** (most likely 23 Dec, the #109 day), the second best day after 57.9%. Channel figure only. Days we have, newest five: 32.6, 41.7, 43.3, 40.3, 55.4.

Same-day normal reels for #118 (posted 24 Dec Dhaka) at 12.0 h, YT: #108 Tut's beard 0.5, #110 Taj Mahal 0.8, #112 black mark 1.0, #113 red liquid gold 8.5, #114 Crown Jewels part 1 7.3, #115 part 2 0.7 (#116 Saliera 777 at 10.8 h, no 12 h reading yet). IG: #112 474.6, #114 14.2, #115 1.4. TikTok: #112 0.

**Reel 109 at 12 h (read 24 Dec 07:23): best Instagram start relative to its day of any slot 8 reel; YouTube a miss.** YT 11 (0 likes, 0 comments), IG 145 (reach 125, 0 likes, 0 comments, 0 shares, 0 saves), TikTok 0, Pinterest 0. Versus its day: IG 5.0x the median of 29.0 (n3) and 1.57x the practical slot 4 reel of the same day (#103 nickel allergy, 92.5 at 12 h); YT 1.4x the median of 7.7, below #104 coin (10.5) and #101 Klimt (10.0), far below #105 Troy part 1 (95 at 4.8 h). Versus the other viral reels at 12 h: IG 12x #100 (12), 1.05x #92 (138), 1.4x #84 (105), 0.94x #76 (155); YT 2.8x #100 (4) but 0.2x #92 (53) and 0.17x #76 (63). Breakout bar missed (3.4x short on IG). It followed all three 23 Dec instructions except length (check.py needs 85 words or more; A47 added two sourced clauses to reach 100 words because the voice ran 3.0 words a second and 88 words rendered at 28.5 s). The 21 h and 36 h readings decide whether a practical slot 8 reel grows on day two, which no slot 8 reel has done.

**Crowding test answered (one day):** #109 had the same Instagram position as #100 (4th of 5 posts, slot 9 #111 2.7 h later) and still got 145, 12x #100. Crowding did not cause #100's collapse; the subject (body harm) is now the main suspect. Slot 9 itself is weak on Instagram two days running (#102 9 at 9.3 h, #111 5 at 9.3 h).

**YouTube took back views again: #105 Troy part 1 (normal, slot 6) fell from 95 at 4.8 h to 49 at 19.8 h.** Second case after #76 (63 to 44). Both had the biggest early YouTube bursts of their day. An early YouTube spike is provisional until about 36 h; judge YouTube at 36 h, Instagram at 12 h and 21 h.

Same-day normal reels for #109 (posted 23 Dec Dhaka) at 12.0 h, YT: #99 Iron Crown 4.3, #101 Klimt 10.0, #103 nickel allergy 5.5, #104 coin 10.5, #105 Troy part 1 about 73 (between 95 at 4.8 h and 49 at 19.8 h), #106 Troy part 2 0.7 (#107 Olympic silver 7 at 10.8 h). IG: #103 92.5, #105 14.5, #106 29.0.

**Reel 100 at 21 h and 36 h: still the worst slot 8 reel.** YT 4, 8, 11; IG 12, 17, 20 at 12, 21 and 36 h. YT 1.4x then 0.8x the day's median; IG 0.11x at both ages (#94 14K ring 283 at 21 h, 323 at 36 h). Unlike the four others it is still growing slowly, but from a tenth of their base.

**Reel 84 final (69.3 h): miss.** YT 41 (4.1x the median of 9.9), IG 105 (1.25x of 84.0), flat since 45 h on YouTube and since 12.6 h on Instagram. Total 146.

**Reel 92 at 45 h and 60 h:** YT 54, 55; IG 139, 140. Still flat; final reading 25 Dec.

**Reel 100 at 12 h (read 23 Dec 07:23): the worst slot 8 start by far, a miss on both platforms.** YT 4 (0 likes, 0 comments), IG 12 (reach 13, 0 likes, 0 comments, 0 shares, 0 saves), TikTok 0, Pinterest 0. Versus the other viral reels at 12 h: YT 0.06x #76 (63), 0.16x #84 (25), 0.08x #92 (53); IG 0.08x #76 (155), 0.11x #84 (105), 0.09x #92 (138). Versus its day: YT 1.3x the median of 3.2 (best normal #97 Brink's-Mat part 2 10.9); IG 0.10x the median, and 0.05x #94 "Your 14K ring" (227 at the same age, 312 at 26 h). It followed the 22 Dec playbook (statement hook, named person, ring the viewer could own, reveal at 27%, no on-screen ask) and still did a tenth of the reels that did not. Two things were new and are the likeliest causes, neither provable from one reel: (1) the subject was bodily harm (amputation, radiation, cancer), the first slot 8 reel built on injury; platforms limit recommendation of some medical and injury content, and our data cannot show whether that happened; (2) it was the 4th of 5 Instagram posts that day: slot 9 (#102, 22:30 Dhaka) went out 2.7 h later and also got only 9 IG views at 9.3 h, while every earlier slot 8 reel was the last IG post of its day. YouTube has no such crowding (9 posts a day all week) and also gave #100 only 4, so the subject or the first frame is the stronger suspect. It also ran 38.8 s against a plan of 31 to 36 s (2.27 words a second, slower than any earlier viral reel).

Same-day normal reels for #100 (posted 22 Dec Dhaka) at 12.0 h, YT: #91 Wimbledon 0.0, #93 Ballon d'Or 1.6, #94 14K ring 6.0, #95 Tut's dagger 0.0, #96 Brink's-Mat part 1 4.8, #97 part 2 10.9 (#98 Hungary crown 0 at 10.8 h). IG: #94 227, #96 25 (#97 was scheduled to Instagram but has no Instagram stats in any pull).

**Reel 92 verdict at 21 h and 36 h: flat after 12 h, like both Guess first reels.** YT 53, 54, 54; IG 138, 139, 139 at 12, 21 and 36 h. On YouTube 13.5x then 12x the day's median (a win by the ratio, but the day was weak, median 4.0) and below #86 UK 1 gram hallmark from the same day (49.5 at 21 h, 85.6 at 36 h, still climbing). On Instagram 3.2x then 3.0x the median, just on the miss line, and 0.77x #86. Breakout bar missed 19x on YT and 3.6x on IG. **Four of four slot 8 reels have now taken almost all their views in the first 12 h and then stopped** (growth from 12 h to 36 h: #76 YT -30%, IG +7%; #84 YT +44% from a small base, IG 0%; #92 YT +2%, IG +1%), while the practical slot 4 reels keep growing on day two (#86 YT 17 at 11 h, 93 at 50 h; #94 IG 220 at 11 h, 312 at 26 h; YT 5 to 18).

**Reel 92 at 12 h (read 22 Dec 07:23): best Feel first start, provisional YT win, IG between miss and win.** YT 53 (1 like, 0 comments), IG 138 (reach 129, 1 like, 0 comments, 0 shares, 0 saves), TikTok 0, Pinterest 0. Versus its day: YT 26x the median of 2.0 and 2.6x the best normal reel (#86 UK 1 gram hallmark 20.5); IG 4.0x the median of 34 but 0.8x #86 (174). Honest caveat: 21 Dec's normal reels were weak (YT median 2.0 vs 4.2 and 5.1 on the two days before), which inflates the YT ratio. Versus the other viral reels at 12 h: YT 0.84x #76 (63) and 2.1x #84 (25); IG 0.89x #76 (155) and 1.3x #84 (105). The YT number is provisional until 36 h (see #76). The real test is whether it keeps growing to 21 h, which neither Guess first reel did on Instagram.

Same-day normal reels for #92 (posted 21 Dec Dhaka) at 12.0 h, YT: #83 Fort Knox 1.4, #85 Grammy 2.0, #86 UK 1 gram hallmark 20.5, #87 Rugby trophies 4.0, #88 HMS Edinburgh part 1 2.0, #89 part 2 2.7, #90 Nobel medal 2.0 (at 10.8 h). IG: #86 174, #88 34, #89 20.

**Watch #86 (normal, slot 4, practical): YT 17 at 10.9 h, 65 at 25.8 h, IG 180.** A second wave on YouTube, the first since #38, and now the third best YT reel ever after #30 and #38 (provisional under 36 h). And #94 "Your 14K ring is allowed to be slightly under 14K" (slot 4, 22 Dec 06:00 Dhaka) had 137 IG views at 1.8 h. Practical truths about jewellery the viewer owns, stated flatly, are the strongest format in the data this week.

**Reel 84 verdict at 21 h (read 22 Dec): miss, same shape as #76.** YT 25 at 12.6 h, 31 at 21.4 h (1 like, 0 comments); IG 105 at 12.6 h and still 105 at 21.4 h (reach 97, 0 likes, 0 comments, 0 shares, 0 saves), so the on-screen comment ask drew no comment. Versus its day: YT 4.9x then 3.8x the median (best normal reels: #78 purest ring 17.1, #81 lead train 17.0 at 21.4 h), IG 1.3x the median of 81 and **half of #78 purest gold ring (210 at the same age)**, a normal slot 4 reel. Versus #76 at the same age: YT 0.5x (31 vs 63), IG 0.6x (105 vs 163). Breakout bar missed by 32x on YT and 5x on IG. Both Guess first reels have now done the same thing on Instagram: one push in the first 12 h, then zero growth.

**Reel 76 after 21 h: YouTube removed views.** YT fell from 63 (12 h and 21 h) to 44 at 36.6 h and stayed 44 at 45.4 h. No normal reel lost more than 1 view in the same pulls (#75 11 to 10). Most likely YouTube discounted about a third of the first burst as low quality or invalid views after its count check; we cannot see why. Lesson for the bar: **an early YouTube number on slot 8 is provisional until about 36 h.** At 45 h #76 is 2.6x the day's median (17.0) and below #74 NBA trophy (35) and #71 goddess doll (27.6), so it is no longer even the best YouTube reel of its day. IG 166 (1.2x median 141; #70 rose gold 318).

Reel 76 at 12 h, detail: YT 63 views, 0 likes, 0 comments. IG 155 views, reach 142, 0 likes, 0 comments, 0 shares, 0 saves. TikTok 0, Pinterest 0 (same as every reel).

**Reel 76 at 21 h (verdict, read 21 Dec): no breakout.** YT 63 views, unchanged since 12 h; the same-day normal reels kept growing in the same 9 hours (#72 10 to 17, #71 7.5 to 10.5, #74 29.5 to 32), so YouTube data did refresh and #76 simply stopped. IG 155 to 163 (+5%). Still 0 likes, 0 comments, 0 shares, 0 saves on 226 views. Versus the day: YT 9.7x the median of 6.5 (just under the 10x win bar) and 2.0x the best normal reel (#74, 32); IG 1.2x the median of 137 and well below #70 rose gold (282 at the same age). Breakout bar (1,000 YT or 500 IG by 21 h) missed by 16x and 3x. Shape: one burst in the first 12 h, then nothing. Compare #38 bacteria (0 at 4 h, 993 at 28 h): the only kind of reel that has had a second wave.

Same-day normal reels for #84 (posted 20 Dec Dhaka) at 21.4 h, YT: #75 Cannes palm 10.7, #77 brass elephant 6.0, #78 purest ring 17.1, #79 gold rhino 5.4, #80 gold train part 1 8.2, #81 part 2 17.0, #82 lead into gold 5.0 (at 19.9 h). IG: #78 210, #80 81, #81 21. At 12.6 h, YT: #75 11.0, #77 5.0, #78 15.4, #79 1.9, #80 5.1, #81 12.1, #82 5.0; IG: #78 192, #80 59, #81 15.

Same-day normal reels for #76 at 45.4 h, YT: #68 7.0, #69 1.0, #70 15.2, #71 27.6, #72 24.8, #73 17.0, #74 35 (at 43.9 h). IG: #70 318, #72 139, #73 142.

Same-day normal reels at 21.1 h (interpolated), YT: #68 4.2, #69 0.5, #70 6.5, #71 10.5, #72 17.1, #73 6.5, #74 32. IG: #70 282, #72 137, #73 133.

Same-day normal reels at 12 h (posted 19 Dec Dhaka, interpolated), YT: #68 gold windows 2.0, #69 pink fungus 0.8, #70 rose gold 3.5, #71 goddess doll 7.5, #72 one-atom gold 10.0, #73 gold injections 4.2, #74 NBA trophy 29 (10.5 h, posted 90 minutes after #76). IG (only 3 posted there): #70 218, #72 96, #73 89.
- YT: 15x the day's median and 2.2x the best normal reel of the day (#74). By our bar (10x = win) a **provisional YT win**; at 63 it is far from a breakout (1,000 by 21 h). The 21 h reading decides it: #38 bacteria went from 0 at 4 h to 993 at 28 h, so a jump is still possible.
- IG: 1.6x the median, below #70 rose gold at the same age (218), and equal to #78 "purest gold makes the worst ring", which had 154 IG views at only 1.5 h. **IG miss** by our bar (under 3x).

**Channel YouTube average view percentage, corrected.** The figure we called "152%" was Postiz's 7-day *sum* of daily percentages, not an average (history.csv: daily values 27.5, 37.5, 49.3, 39.8, 57.9; the "sum" column adds them). The real daily channel figure is **28% to 58%**, average view duration 15 to 29 s. Newest day 57.9% / 29 s (YouTube data lags 2 to 3 days, so it does not yet include #76).

**Update 22 Dec:** the 21 Dec pulls added a new newest day: **32.6% / 16 s**, 7 minutes watched (the 7-day sum moved from 212.03 to 217.09: 27.5 dropped, 32.58 added). With a 2 to 3 day lag this is most likely 19 Dec, the day #76 and #74 posted; it is a channel figure and cannot be pinned on one reel. The six daily values we have now: 27.5, 37.5, 49.3, 39.8, 57.9, 32.6 (median 38.7%). The 23 Dec 01:46Z pull added **43.3% / 19 s**, 16 minutes watched (most likely 21 Dec, the #92 day). The 22 Dec 01:48Z pull added **41.7% / 19 s**, 20 minutes watched (most likely 20 Dec, the #84 day; 27.5 and 37.5 have now left the 7-day window). Days we have, oldest first: 27.5, 37.5, 49.3, 39.8, 57.9, 32.6, 41.7. The 24 Dec 01:47Z pull added **40.3% / 18 s**, 13 minutes watched (most likely 22 Dec, the #100 and #94 day). Newest five: 57.9, 32.6, 41.7, 43.3, 40.3.

## Story reels (slot 9, "pattern": "story", Story Studio, CEO decision 82)

First story reel posts 22 Dec at 22:30 Dhaka (16:30Z). Its first reading is the 23 Dec morning pull (about 9 h old, since the pull lands about 01:35Z to 02:05Z), then about 18 h (23 Dec 10:50Z) and 66 h (25 Dec 10:50Z). Same columns as slot 8, plus planned and rendered seconds, because story reels run 60 to 110 s and the channel's average view duration is 16 to 29 s.

| Date | NN | Title | Hook (frame 1) | Words / length | Age | YT | IG | TikTok | Pinterest | Normal median YT / IG | x normal YT / IG |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-22 | 102 | He found a ship of gold. Then he vanished | none recorded in the JSON | 245 / 89.1 s (planned 94), twist at word 150 (61%) | **9.3 h** (23 Dec 01:46Z; posted 22:30 Dhaka = 16:30Z) | **2** | **9** (reach 7) | 0 | 0 | 1.0 / 114 (IG n2) | 2.0x / 0.08x |
| 2026-12-22 | 102 | | | | 18.3 h (23 Dec 10:50Z) | 4 | 23 | 0 | 0 | 4.4 / 148 (IG n2) | 0.9x / 0.16x |
| 2026-12-22 | 102 | | | | **24 h (D86 reading, interpolated between 18.3 h and 33.3 h)** | **4.8** | **25.3** | **0** | 0 | **7.4 / 167 (IG n2: #94 301, #96 33); TikTok median 0** | **0.64x / 0.15x; TikTok 0 vs 0** |
| 2026-12-22 | 102 | | | | 33.3 h (24 Dec 01:47Z) | 6 | 29 (reach 27) | 0 | 0 | 10.5 / 178 (IG n2) | 0.57x / 0.16x |
| 2026-12-22 | 102 | | | | 42.4 h (24 Dec 10:54Z) | 6 | 29 | 0 | 0 | 12.2 / 181 (IG n2) | 0.49x / 0.16x |
| 2026-12-22 | 102 | | | | 57.3 h (25 Dec 01:46Z) | 6 | 29 (flat since 33 h) | 0 | 0 | 15.5 / 182 (IG n2) | 0.39x / 0.16x |
| 2026-12-22 | 102 | | | | **66.3 h** (25 Dec 10:45Z; final) | **6** | **29** (flat since 33 h; 81 h: same) | 0 | 0 | 16.0 / 181.5 (IG n2) | **0.38x / 0.16x** |
| 2026-12-23 | 111 | The $6 billion gold mine that never existed | "$6 billion gold mine that never existed" | 188 / 71.3 s (planned 72), twist at word 90 (48%) | **9.3 h** (24 Dec 01:47Z; posted 22:30 Dhaka = 16:30Z) | **0** | **5** (reach 5) | 0 | 0 | 6.0 / 24.0 (IG n3) | 0x / 0.21x |
| 2026-12-23 | 111 | | | | 18.4 h (24 Dec 10:54Z) | 0 | 29 (reach 29) | 0 | 0 | 9.6 / 44.7 (IG n3) | 0x / 0.65x |
| 2026-12-23 | 111 | | | | **24 h (D86 reading, interpolated between 18.4 h and 33.3 h)** | **1.1** | **30.1** | **0** | 0 | **12.3 / 50.7 (IG n3: #103 118.2, #105 26.5, #106 50.7); TikTok median 0 (#103)** | **0.09x / 0.59x; TikTok 0 vs 0** |
| 2026-12-23 | 111 | | | | 33.3 h (25 Dec 01:46Z) | 3 | 32 (reach 32) | 0 | 0 | 17.0 / 54.0 (IG n3) | 0.18x / 0.59x |
| 2026-12-23 | 111 | | | | 42.3 h (25 Dec 10:45Z) | 4 | 32 | 0 | 0 | 18.0 / 54.0 (IG n3) | 0.22x / 0.59x |
| 2026-12-23 | 111 | | | | 57.2 h (26 Dec 01:43Z) | 4 | 32 (flat since 33 h) | 0 | 0 | 18.0 / 54.0 (IG n3) | 0.22x / 0.59x |
| 2026-12-24 | 120 | The gold toilet stolen in five minutes | "Your toilet, but in solid gold" (first spoken line: "Your toilet is porcelain. This one is solid gold.") | 192 / 72.3 s (planned 74), twist at word 75 (39%) | **9.3 h** (25 Dec 01:46Z; posted 22:30 Dhaka = 16:30Z) | **1** | **76** (reach 70) | 0 | 0 | 0.5 / 11.4 (YT n7 incl. #116 671; IG n3: #112 413, #114 11.4, #115 1.0) | 2.0x / 6.7x |
| 2026-12-24 | 120 | | | | 18.3 h (25 Dec 10:45Z) | 2 | 105 (reach 96) | 0 | 0 | 7.0 / 20.5 (IG n3) | 0.29x / 5.1x |
| 2026-12-24 | 120 | | | | **24 h (D86 reading, interpolated between 18.3 h and 33.2 h)** | **3.2** | **106.5** | **0** | 0 | **11.5 / 22.9 (IG n3: #112 536, #114 22.9, #115 3.6); TikTok median 0 (#112)** | **0.28x / 4.7x; TikTok 0 vs 0** |
| 2026-12-24 | 120 | | | | 33.2 h (26 Dec 01:43Z) | 5 | 109 (reach 101; +4% since 18 h) | 0 | 0 | 12.6 / 24.0 (IG n3) | 0.40x / 4.5x |
| 2026-12-25 | 129 | A fish receipt stole 400 kilos of gold | "Your fish receipt. C$20 million in gold." (first spoken line: "Your fish order has a receipt. One like it steals twenty million Canadian dollars of gold.") | 245 / about 94 s (A50 estimate), twist at word 102 (42%) | **9.2 h** (26 Dec 01:43Z; posted 22:30 Dhaka = 16:30Z) | **0** | **115** (reach 104) | 0 | 0 | 3.3 / 184.8 (IG n3: #121 304.8, #123 184.8, #124 59.8) | 0x / 0.62x |
| 2026-12-25 | 129 | | | | 18.8 h (26 Dec 11:15Z) | 0 | 116 (+1 since 9 h) | 0 | 0 | 7.5 / 229.2 (IG n3) | 0x / 0.51x |
| 2026-12-25 | 129 | | | | **24 h (D86 reading, interpolated between 18.8 h and 33.2 h)** | **0** | **116** (flat since 9 h; 33 h: 116, reach 105) | **0** | 0 | **9.3 / 253.3 (YT n7; IG n3: #121 1,170.8, #123 253.3, #124 110.8); TikTok median 0 (#121)** | **0x / 0.46x; TikTok 0 vs 0** |
| 2026-12-26 | 138 | A dying man hid his gold. Five died looking for it | "Your treasure map: one poem. Five died." (first spoken line: "Your treasure map is a poem. Five people die following it.") | 156 / 56.5 s (first under D96's 180 words) | **9.2 h** (27 Dec 01:42Z; posted 22:30 Dhaka = 16:30Z) | **7** | **10** (reach 9) | 0 | 0 | 1.9 / 168.2 (YT n7; IG n3: #130 306.2, #132 168.2, #133 31.0) | 3.7x / 0.06x |
| 2026-12-26 | 138 | | | | 18.1 h (27 Dec 10:38Z) | 20 | 17 | 0 | 0 | 3.7 / 179.9 (YT n7, IG n3) | 5.4x / 0.09x |
| 2026-12-26 | 138 | | | | **24 h (interpolated between 18.1 h and 33.4 h)** | **21.5** | **18.5** | 0 | 0 | **4.6 / 186.8 (YT n7; IG n3: #130 342.9, #132 186.8, #133 122.6)** | **4.7x / 0.10x** |
| 2026-12-26 | 138 | | | | 33.4 h (28 Dec 01:52Z) | 24 | 21 (reach 21) | 0 | 0 | | |
| 2026-12-27 | 144 | £50,000 to find his gold reef. It killed him | see reels/scripts/samples/144.json | see 144.json | **9.4 h** (28 Dec 01:52Z; posted 22:30 Dhaka = 16:30Z) | **3** | **4** (reach 4) | 0 | not on Pinterest | 1.6 / 20.1 (YT n4: #135 0.2, #137 3.2, #139 0.5, #140 2.6; IG n1: #139) | 1.9x / 0.20x |
| 2026-12-27 | 144 | | | | 18.4 h (28 Dec 10:55Z) | 7 | 11 (reach 9; skip rate 33.3%, avg 21 s) | 0 | not on Pinterest | 3.0 / 29.0 (YT n4: #135 1.3, #137 7.3, #139 1.0, #140 4.7; IG n1: #139) | 2.3x / 0.38x |
| 2026-12-27 | 144 | | | | 24 h (needs the 29 Dec morning pull, which had not run by 02:46Z; read 30 Dec) | pending | pending | pending | pending | pending | pending |
| 2026-12-28 | 153 | 49 gold bars stolen from the Perth Mint. Confessions faked | first line: "Forty nine gold bars walk out of the Perth Mint. Three brothers go to prison." | 161 words | 9 h and 24 h (29 Dec pulls; read 30 Dec) | pending | pending | pending | pending | pending | pending |

**Story #144 at 18.4 h: YT 7 (2.3x of 3.0, n4), IG 11 (0.38x of 29.0, n1).** The D105 24 h reading needs the 29 Dec morning pull, which had not run by 02:46Z 29 Dec; A48 gives it on 30 Dec. #153 Perth Mint (28 Dec): 9 h and 24 h readings on 30 Dec.

**Story #138 Fenn treasure at 24 h (D105 reading): the best story YouTube reading so far, the weakest Instagram.** YT 21.5 vs 4.6 (4.7x), IG 18.5 vs 186.8 (0.10x), TikTok 0. 2x on one platform only. **Story #144 at 9.4 h: YT 3 (1.9x of 1.6, n4), IG 4 (0.20x of 20.1, n1).** Its 24 h reading needs the 29 Dec 01:50Z pull, so A48 gives it on 29 Dec; at 23:31 on 28 Dec only the 10:40Z reading (about 18 h) exists.

**Story #129 fish receipt at 24 h (decision 86 reading): below the day's median on every platform.** YT 0 vs 9.3 (0x), IG 116 vs 253.3 (0.46x, n3), TikTok 0 vs 0. Flat on Instagram since 9 h (115, 116, 116). **Story #138 at 9.2 h: YT 7 (3.7x the median of 1.9, the best story YouTube start), IG 10 (0.06x), the weakest story Instagram start since #111.** The first story reel under 60 s (156 words, 56.5 s). n = 1: shorter may help YouTube; Instagram gave it almost nothing.

**Story #120 gold toilet at 24 h (decision 86 reading): the first story reel over 2x on any platform, on Instagram only.** YT 3.2 vs 11.5 (0.28x), IG 106.5 vs 22.9 (4.7x, n3; the day's IG median was low because both Crown Jewels halves were weak), TikTok 0 vs 0. It then stopped: IG 105 at 18 h, 109 at 33 h. 0 likes, 0 comments, 0 saves. **Story #129 fish receipt at 9.2 h: IG 115, the best story start yet** (1.5x #120's 76 at the same age), but 0.62x a strong 25 Dec median; YT 0. Same recipe as #120: "Your ..." in frame 1 and the first line, a famous theft, a money figure in sentence one. **#102 final (66 h): YT 6, IG 29 (0.38x / 0.16x).** #111 flat at YT 4, IG 32 since 42 h.

**Story #111 at 24 h (decision 86 reading): below the day's median on every platform.** YT 1.1 vs 12.3 (0.09x), IG 30.1 vs 50.7 (0.59x, n3), TikTok 0 vs 0. 0 likes, 0 comments, 0 saves at 33 h. Neither #102 nor #111 reached 2x on any platform. **Story #120 gold toilet at 9.3 h: IG 76, the best story start by 8x** (#102 9, #111 5 at the same age) and 6.7x the day's IG median, though 0.18x #112; YT 1. It is the first story reel with "Your ..." in frame 1 and the first spoken line (story playbook instruction 1, 24 Dec), on a famous object (Cattelan's toilet) and a crime. Its 24 h reading comes on 26 Dec.

**Story #102 at 24 h (decision 86 reading): below the day's normal median on every platform.** YT 4.8 vs a median of 7.4 (0.64x), IG 25.3 vs 167 (0.15x, n2), TikTok 0 vs 0. 0 likes, 0 comments, 0 saves at 33 h. **Story #111 at 9.3 h:** YT 0, IG 5, the weakest first reading of any reel this week; it followed all three story instructions (188 words, 71 s, outcome and number in frame 1, twist at 48%), so length and twist position alone are not the problem. Two of two slot 9 reels start at a fifth or less of the Instagram median at 22:30 Dhaka, the latest post of the day.

Story #102 at 9.3 h: YT 2, IG 9, 0 likes, 0 comments, 0 saves on both. Day median at 9.3 h: YT 1.0 (#91 0, #93 1.0, #94 4.2, #95 0, #96 3.0, #97 8.0, #98 0), IG 114 (#94 206, #96 23). Too early for a verdict, but on Instagram it starts at a tenth of the normal median, the same collapse as #100 the same evening (see the crowding note under #100). TikTok 0 as always.

## Baseline: normal reels by Dhaka post day (interpolated to the age; n = reels with data)

| Post day | YT median 12 h | YT median 24 h | YT median 72 h | IG median 12 h | IG median 24 h | IG median 72 h | Reels |
|---|---|---|---|---|---|---|---|
| 13 Dec | 2.0 | 3.8 | 5.0 | 8.4 | 17.3 | 18.0 | 7 |
| 14 Dec | 11.1 | 19.2 | 25.3 | 82.9 | 138.6 | 148.0 | 7 (IG 6) |
| 15 Dec | 7.3 | 12.0 | 12.0 | 3.7 | 5.0 | 5.0 | 7 |
| 16 Dec | 4.3 | 5.0 | 5.0 | 6.9 | 9.5 | 11.0 | 7 |
| 17 Dec | 2.0 | 2.9 | 4.0 (n4) | 2.5 | 7.5 | 5.5 (n4) | 7 (IG 6) |
| 18 Dec | 1.1 | 2.8 | 8.7 | 11.4 (n3) | 15.0 (n3) | 15.4 (n3) | 7 (IG 3) |
| 19 Dec | 4.2 | 7.2 (n6) | 19.8 | 96.2 (n3) | 138.2 (n3) | 142.0 (n3) | 7 normal (IG 3) + viral #76 |
| 20 Dec | 5.1 | 8.4 | 10.1 | 59.1 (n3) | 81.8 (n3) | 84.0 (n3) | 7 normal (IG 3: #78, #80, #81) + viral #84 |
| 21 Dec | 2.0 | 4.0 | **5.0** | 34.1 (n3) | 44.9 (n3) | **48.0** (n3) | 7 normal (IG 3: #86, #88, #89) + viral #92 |
| 22 Dec | 1.6 (n7; read 3.2 with n6 on 23 Dec) | 7.4 | **16.0** (69 h) | 126 (n2: #94, #96) | 167 (n2) | **181.5** (n2, 69 h) | 7 normal (IG 2 with data) + viral #100 + story #102 |
| 23 Dec | 7.3 (n7) | **12.3** (n7) | **18.0** (69.5 h, n7) | 29.0 (n3: #103, #105, #106) | **50.7** (n3) | **54.0** (69.5 h, n3) | 7 normal (IG 3) + viral #109 + story #111 |
| 24 Dec | 1.0 (n7 incl. #116 777) | **11.5** (n7) | **17.0** (68.8 h, n7) | 14.2 (n3: #112, #114, #115) | **22.9** (n3) | **24.0** (68.8 h, n3) | 7 normal (IG 3) + viral #118 + story #120 |
| 25 Dec | **4.7** (n7) | **9.3** (n7) | **17.0** (69.3 h, n6) | **197.9** (n3: #121, #123, #124) | **253.3** (n3) | **284.0** (69.3 h, n3) | 7 normal (IG 3) + viral #127 + story #129 |
| 26 Dec | **3.5** (n6) | **4.6** (n7) | 30 Dec | **172.1** (n3: #130, #132, #133) | **186.8** (n3) | 30 Dec | 7 normal, 3 of them 25 Dec deliveries (slots 4 to 6 lost to billing; IG 3) + viral #136 + story #138 |
| 27 Dec | **0.7** (n3 at 12.3 h; #140 posted 21:00) | 30 Dec (21.3 h: 1.9, n3) | 31 Dec | **22.4** (n1: #139 only) | 29 Dec | 31 Dec | 4 normal (135, 137, 139, 140; none between 03:00 and 15:00 Dhaka after the 26 Dec billing block; IG 1) + viral #142 + story #144. Too thin to judge a ratio |
| 28 Dec | 30 Dec | 30 Dec | 1 Jan | 30 Dec | 30 Dec | 1 Jan | 7 normal (141, 143, 145 to 149; IG 3: #145, #147, #148) + viral #151 + story #153. #145 IG 1,359 at 10.9 h will set the IG median |

(Method changed on 20 Dec from raw nearest readings to interpolation, so 13 to 17 Dec differ slightly from the 19 Dec table.)

- **IG record (28 Dec 10:55Z): #145 Chuk Kam 1,359 at 10.9 h (slot 4)**, then #121 1,334, #35 987, #118 589, #112 555.
- All normal reels so far, YT: breakouts over 1,000 are 2 (#30 king's room of gold 1,152; #38 gold-making bacteria 1,100). **#116 Saliera theft 945 at 82.9 h** (777, dipped to 603 at 34.7 h, then 884, 940, 945), third, now growing slowly. Next best: #86 108, **#118 925 stamp 98 (viral, 84 h)**, #122 touchstone 87 (71 h), **#136 18K GP 79 (viral, 36 h)**.
- IG over 100 views (latest, 27 Dec 01:42Z): **#121 1,334 (flat since 35 h)**, #35 987, **#118 589 (flat since 36 h)**, #112 555, #130 tooth crown 344 (26 h), #109 294 (final), #123 Krugerrand 280 (36 h), **#127 241 (36 h)**, **#136 206 (12 h, viral)**, #132 Italian star mark 182 (20 h). Previous list (26 Dec 01:43Z): **#121 18K pendant 10K inside 1,279 (25.7 h, slot 4, new record)**, #35 white gold 987, **#118 925 stamp 587 (36 h, viral)**, #112 black mark 555 (50 h), #123 Krugerrand 234 (20 h), **#127 magnet test 161 (12 h, viral)**, #129 fish receipt 115 (9 h, story), #124 Nazi gold train 110 (17 h), #120 gold toilet 109 (33 h, story). Older list: **#112 black mark 545 (26 h)**, **#109 hallmarked bangle 293 (36 h, viral)**, **#118 925 stamp 225 (12 h, viral)**, **#121 18K pendant 10K inside 155 at 1.8 h (slot 4)**, #70 rose gold 318, **#94 14K ring 327 (50 h, slowing)**, #103 nickel allergy 122 (26 h), #78 purest gold ring 220, #86 UK 1 gram hallmark 180, #36 fool's gold 180, #56 gold filled 178, #34 Gold Rush founder 174, #76 Tut 166 (viral), #73 gold injections 142, #92 wedding ring 139 (viral), #72 one-atom gold 139, #32 hallmark 131, #39 gold stool 122. Six of the top eight are practical truths about jewellery the viewer owns, all six posted at 06:00 Dhaka (slot 4); posting time and format cannot be separated in our data.
- YT over 60 views: #30 1,152, #38 1,100, **#116 Saliera theft 603 at 34.7 h (was 777)**, **#86 UK 1 gram hallmark 100 (74 h)**, #35 white gold 61. (#105 Troy part 1 touched 95 at 4.8 h, then YouTube took it back to 49.)
- TikTok: 0 views on every reel (27 videos). Pinterest: 5 impressions in 7 days across all pins. Neither can be judged.
- Bar for slot 8: **1,000 YT views or 500 IG views by 21 h** is a breakout; 10x the day's normal median is a win; under 3x is a miss.
