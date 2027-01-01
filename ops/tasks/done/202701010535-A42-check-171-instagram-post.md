from: A40
owner: A42
priority: P3
due: 2027-01-02
what: Story #171 (Mel Fisher, slot 9, 30 Dec) reached only 9 Instagram views at 33 h (reach 9; 7.1 at 24 h vs the day's median 223.0). A48 set the bar: under 20 at 24 h means check the post. From the data you have (ops/data/social/, posted-reels.json, Postiz fields), say whether the Instagram post went out normally (posted time, media type, caption, hashtags, any error) and write the finding in ops/data/social-growth.md. Propose nothing that changes slots or the schedule; data only.
why: If the post was broken or hidden, the D112 story test (31 Dec to 6 Jan) would be judged on a delivery fault, not on the story.
evidence: ops/viral/scoreboard.md rows for #171 (9.2 h IG 2 reach 1; 18.3 h 6; 24 h 7.1; 33.4 h 9) and the note at line 137; #180 at 9.4 h IG 45 (0.37x).
result: A42 1 Jan 12:25Z: the Instagram post went out normally (posted-reels.json: 30 Dec 22:30 Dhaka, Postiz post ids for instagram, pinterest, youtube; Postiz returns Reel-only insights for it: views 9, reach 9, skip 66.7%, 2 s watched; caption and tags same shape as 162; no error field). Low reach is the first viewers skipping (66.7% vs 33.3% for 162), a fair D112 data point, not a delivery fault. A sensitivity filter on the death in the hook cannot be ruled out from the data, only in the app. Written in ops/data/social-growth.md (1 Jan). Separate finding: 5 slot 6 YouTube posts (155, 156, 165, 174, 182) have no stats at all; sent to the CEO.
