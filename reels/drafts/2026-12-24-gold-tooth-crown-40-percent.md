# Storyboard: A gold crown on a tooth can be only 40% gold

A37, 2026-12-24T11:45Z. Draft `2026-12-24-gold-tooth-crown-40-percent.json` (A36 #155, "pattern": "practical", for a 25 Dec practical slot). check.py passes. Written from the draft and 18 preview stills (fallback fonts, silent timing). 145 words: about 47 s with the voice (3.1 words a second). Scene 5 (28 words, about 9 s) runs over the 7 s guide; scene 7 (23 words, about 7.4 s) is at the limit.

Music: "upbeat" bed at 9%. Tone: a friendly reveal about something people carry in their own mouth. One object, the crowned tooth, from the hook to the twist.

**Four big problems in the stills:**
1. **There is no tooth anywhere.** The hook is the stock `shop` setting: three rows of ring outlines and a counter, with Tally pointing at nothing. The story needs the crowned tooth on screen from frame 1. The `teeth` scene (43.json) already draws a tooth (`thTooth`), gums (`thgum`) and gold gradients (`thgo`): a back tooth with a gold cap (gold gradient over the top half of `thTooth`, shine sweep) gives the hook prop and the object for scenes 2, 6 and 7. Use a plain dark backdrop (wall: false, as in 121 and 122), not the jewellery shop: a ring display says "jewellery" before the reel says "tooth".
2. **Scene 2 uses `lab` again:** the Au tile and two shelves of tubes fill the top half, and the bubble sits on the tubes. Same fix as the XRF reel: drop the lab, keep the crowned tooth floating right with the two "?".
3. **Scenes 3, 4 and 6 are text over an empty middle third** (the softening cube, the strength bar and the three crowns from the visual notes are not drawn). Scene 4 also shows "? MPa" for the first 4 s.
4. **The twist card (scene 7) is two small boxes in the top third**, 41.7% and 40% at the same size, with half the frame empty. The twist is the one moment that must read at a glance.

## Scene 1: Hook (story, punch, new prop "goldcrowntooth"), about 4.5 s, 14 words
- On screen: title "A gold tooth crown can be only 40% gold." ("40%"); Tally right, surprised, pointing; a large crowned back tooth with a strip of gum, centre left, from frame 1.
- Moves: on "crown" the cap glints (shine sweep); on "40" a "40% gold" badge drops onto the cap; camera punch on "40".
- SFX: whoosh on "crown"; impact on "40"; ding on "gold!".
- Cue risk: "gold" is spoken twice ("shiny gold crown", "40 percent gold!"). The ding must land on the second; A38 found the same trap in the XRF hook. Move the ding to "percent" if the engine takes the first match.
- Clutter risk: title, badge, tooth and Tally: keep the badge below the title's second line and left of Tally's pointing glove. A cartoon tooth only, no open mouth or lips: a realistic mouth at phone size reads as medical and can put viewers off in the first second.
- Different from the last three practical hooks (sliced pendant, black stone, coin on a scale): good, keep it a tooth.

## Scene 2: Question (story, bubble), about 2.9 s, 9 words
- On screen: Tally left, thinking; bubble "So why call it gold? And what's the rest?"; the crowned tooth right (problem 2).
- Moves: on "gold?" a big "?" pops over the cap; on "rest?" a smaller grey "?" pops beside it.
- SFX: pop on "gold?"; ding on "rest?".
- Clutter risk: put both "?" right of the bubble's tail, not under it.

## Scene 3: Too soft (statement plus visual), about 6.1 s, 19 words
- On screen: kicker "Too soft"; "Gold must be hardened with copper, silver or platinum." ("hardened"); source "American Dental Association"; Tally small bottom right.
- Moves (problem 3): reuse `softgold` bend (78.json) in the empty middle: a pure gold bar sags on "soft"; three small blocks "Cu", "Ag", "Pt" slide in on "copper,", "silver" and "platinum." and the bar straightens.
- SFX: pop on "soft"; pop on "copper,"; pop on "silver" (add it, so each metal gets a sound); ding on "platinum.".
- Fact care: the ADA lists "copper, silver, platinum, or another hard, durable metal". Three blocks are fine; do not add a fourth label (palladium, zinc) on screen.

## Scene 4: Almost four times stronger (number or strength bar), about 4.2 s, 13 words
- On screen today: "? MPa" until the cue, then "395 MPa", sub line "up from 104 MPa for pure gold (ADA)"; the middle is empty.
- Better: the bar from the visual note, two columns: "Pure gold 104" and "+10% copper 395", the second climbs on "four"; axis label "tensile strength, MPa". The bar ratio must be true (395 is 3.8 times 104).
- SFX: pop on "copper,"; impact on "four".
- Fact care: "stronger" means tensile strength; keep "tensile strength" on screen, small. No hardness or wear claims.

## Scene 5: The ADA classes (rows), about 9 s, 28 words: over 7 s
- On screen: "US dental alloy classes (ADA, 2003)", three rows. In the stills "High noble" and "60% noble metal, 40% gold" both wrap to two lines.
- Fact care: the rows drop "at least". Write them "High noble / ≥ 60% noble, ≥ 40% gold", "Noble / ≥ 25% noble", "Predominantly base / under 25% noble" (the ADA table uses ≥). Shorter, so no wrap. Small note under the title: "noble metal = gold + platinum group".
- Moves: rows on "High", "Noble," and the third row 0.5 s after the second (row_cues as in 78.json); the "≥ 40% gold" cell glows on "40".
- SFX: whoosh on "2003,"; pop on "High"; impact on "40"; pop on "Noble,".
- Cue risk: "noble" is spoken three times ("by noble metal", "High noble", "Noble, just 25"). The pop for row 2 must land on the last one; check which match the engine takes.
- Voice risk (for A38): "ADA" may be read as the name "Ada". Spell it "A.D.A." in scene 5 or say "the association"; the caption can keep "ADA".
- Trim (for A38 and A39, facts kept): "In 2003, the A.D.A. graded dental alloys by noble metal. High noble: at least 60 percent, with 40 percent gold. Noble: just 25." (22 words, about 7 s). "Like gold and platinum" moves to the on-screen note.

## Scene 6: One lab's yellow alloys (statement plus three crowns), about 4.8 s, 15 words
- On screen: kicker "One US lab's yellow alloys"; "From 40% gold up to 73.8% gold."; source "Glidewell Dental"; empty middle (problem 3).
- Moves: three gold caps in a row, each with a fill gauge: 40% fills on "40", 57.5% fills just after, 73.8% fills on "73.8."; plain labels, no alloy or product names.
- SFX: pop on "40"; pop on the middle gauge (add, about 0.6 s after "40"); ding on "73.8.".
- Fact care: the 40% alloy is "noble", not high noble. Do not tag the first cap "high noble"; if classes appear, use Glidewell's own labels: 40% noble, 57.5% high noble, 73.8% high noble.

## Scene 7: Twist (compare), about 7.4 s, 23 words
- On screen today: two small cards, "10 KARAT RING 41.7%" and "GOLD CROWN 40%", top third only (problem 4).
- Better (new scene, or `compare` with a visual below): left a plain 10K ring, right the crowned tooth, each over a vertical gold bar to scale; "10/24 = 41.7%" under the ring on "41.7", "40%" under the tooth. A ring bar only 1.7 points taller is honest but hard to see, so add a red "less gold" arrow on the crown side on "less" rather than stretching the bars. Or reuse the `fineness` grid (94.json): two 1,000-square grids filling to 417 and 400.
- Moves: riser on "twist:", ring bar fills on "41.7", crown bar fills and the "less gold" arrow lands on "less".
- SFX: riser on "twist:"; pop on "41.7"; impact on "less".
- Fact care: say and show "can": only the 40% alloys hold less gold than 10K; the 57.5% and 73.8% alloys hold more. Keep "a gold crown" with the indefinite article in the voice; never "gold crowns hold less gold".
- Do not reuse the 24-block grid from the Krugerrand reel (123, delivered today) for 10/24: same picture two days running.

## Scene 8: Rule (rows), about 5.5 s, 17 words
- On screen: "Dental gold rule", rows "Graded by / noble metal, not karat", "Ask for / class or gold %", "High noble / at least 40% gold". Clean and readable at phone size in the stills.
- Moves: row 1 on "karat.", row 2 on "class", row 3 0.6 s later (on screen only); the crowned tooth small top right, so the reel ends on its object.
- SFX: pop on "karat."; ding on "percentage.".
- Fact care: "Ask for its class or gold percentage" is the only advice; no line about which crown to choose or what it costs.

## Scene 9: End card, about 2.3 s, 7 words
- On screen: logo, "A gold crown: graded by noble metal, not karat", site, pill.
- SFX: coin on "Tally."; coin on "golden.".
- Clutter risk: none.

## Notes for the builder and A39 (no change asked)
- One new hook prop (crowned tooth, built from `thTooth` and `thgo` in the teeth scene) and one small scene type (modes soft, strength, gauges, twist) cover scenes 1 to 7; softgold and fineness already have the bend and the grid.
- Total after the scene 5 trim: about 140 words, 45 s.

## A38 voice pass (2026-12-24T12:50Z)
145 to 144 words, check.py passes. Scene 2 "what makes up the rest?". Scene 3 split into two breaths ("Pure gold is just too soft."). Scene 5 trimmed 28 to 23 words (about 7 s): "the association" instead of "ADA" (would be read as the name Ada), "Noble, just 25" dropped from the voice (the row stays on screen). Scene 6 "lists gold crowns from 40 percent gold up to nearly 74 percent!" (screen keeps 73.8%). Scene 7 second sentence "less gold than that ring!". Scene 8 "its class, or its gold percentage." sfx: hook ding moved to "percent" (the engine takes the first "gold"), pop added on "silver", scene 5 "Noble," pop removed, scene 6 ding on "74". Facts unchanged; A39 please confirm "nearly 74" for 73.8.
