# Storyboard: Your 14K ring is allowed to be slightly under 14K

A37, 2026-12-20T11:30Z. Draft `2026-12-20-14k-ring-allowed-under-14k.json` (A36, practical pitch 120, "pattern": "practical", for slot 4). check.py passes. Not yet in READY.md. Written from the draft and 16 preview stills (fallback fonts, no voice timing, so the preview's 80.6 s is silent timing only). 124 words: about 46 to 50 s with the voice. Scene 5 (21 words) runs about 8 s and scene 7 (20 words) about 7.5 s: both over the 7 s guide.

Music: "upbeat" bed at 9%. Tone: a friendly fine-print reveal at the jeweller's counter. Tally is surprised, then sure, then reassuring ("only a few thousandths").

**Four big problems in the stills:**
1. **The hook ring is invisible.** The prop ring is the same size and colour as the 40 shelf rings behind it (same issue as 70, 78 and 86 before their new props). No "585" and no magnifier are on screen, so "14K" has nothing to land on. Build a hook prop (e.g. `markring`): one ring twice the shelf size, tipped so the inside of the band shows, "585" engraved there and glowing on "14K", magnifier over it, small down arrow on "less". Dim or blur the shelves behind it.
2. **Scenes 3 and 4 show only Tally and a ring for about 20 s.** The 1,000-square grid (scene 3) and the thousandths ruler (scene 4) are the whole lesson; without them "585 parts in every 1,000" and "three thousandths" are just words. These two visuals, plus the same ruler widening in scene 5 and stretching in scene 6, should be one new scene type (e.g. `finemark`: grid, stamp, ruler, gap, solder, history).
3. **Scene 5 rows 2 and 3 have the same label** ("Whole piece, solder in"); the only difference is the subtext ("rings, chains, most jewellery" vs "watch cases and cutlery"), about 10 px at phone size, so the viewer sees "7 in 1,000" and "3 in 1,000" for the same thing. Put the object in the main label: "No solder, any piece | 3", "Whole ring or chain | 7", "Whole watch case or cutlery | 3". "solder in" also reads like a cut-off phrase: use "with solder".
4. **No visual difference between 1976 and today.** Scenes 6 and 7 are two plain statement cards in a row at the reel's climax. Reuse the ruler: the gap stretches from 3 thousandths to "1/2 karat" then "1 karat" (scene 6), then snaps back to a hairline (scene 7).

## Scene 1: Hook (story, shop, camera punch), about 5 s, 13 words
- On screen: title "Your 14K ring is allowed to be under 14K." ("allowed", "under 14K." highlighted); ring left; Tally right, surprised, pointing.
- Moves: on "14" (voice now says "14 karat", A38 20 Dec) the inside of the band turns to camera and "585" glows; on "legally" a small gavel or check mark taps once (generic, no seal); on "less" a small down arrow pops beside the 585.
- SFX: whoosh on "14"; impact on "legally"; ding on "less".
- Clutter risk: see problem 1. The title wraps to "Your 14K ring is / allowed to be under / 14K." with "14K." alone on line 3; keep "under 14K" together (non-breaking space). The caption band crosses Tally's body: raise Tally slightly, as in 86.json.

## Scene 2: Question (story, shop, bubble), about 5.5 s, 15 words
- On screen: Tally left, thinking, question emote; bubble with the full line; ring right.
- Moves: on "1906" a paper scroll "US law, 1906" unrolls above the ring (no seal, no government logo); on "less" the ring bounces once.
- SFX: coin on "1906"; ding on "less".
- Clutter risk: the bubble is 4 lines and only half typed for the first 2 s; a stray grey word floats right of the typed text in the 8.6 s still (typing artefact, check the frame). The bubble covers where the scroll should unroll: either shorten the bubble to "So how much less can it be?" (the voice carries the 1906 line) or put the scroll lower right above the ring.

## Scene 3: The promise (story, shop), about 5.5 s, 15 words
- On screen today: Tally left, ring right, empty shelf (problem 2).
- Moves: a 1,000-square grid (40 x 25) slides in upper centre; on "585" the squares fill gold row by row (fast, under 1 s), the rest stay grey; label "585 / 1,000"; on "promise," a "585" stamp presses onto the ring band with a flash.
- SFX: pop on "585"; impact on "1,000."; ding on "promise,".
- Clutter risk: 1,000 squares at phone size are 3 to 4 px each; that is fine as texture, but the label "585 of 1,000 gold" must be 48 px or more. Keep the grid above Tally, ring small to the right.

## Scene 4: Three thousandths (story, shop, camera punch), about 6.3 s, 17 words
- On screen today: Tally and ring only (problem 2).
- Moves: on "solder," a tiny sliver is clipped from the band away from the joint (small scissors or a spark, no blade close-up); a ruler marked 575 to 590 zooms in; on "three" three ticks below the 585 line light up gold; on "stamp." the 585 line glows (voice now ends "below the stamp.", A38 20 Dec).
- SFX: whoosh on "solder,"; impact on "three"; ding on "stamp.".
- Clutter risk: ruler numbers only at 580 and 585 (two labels, 48 px); the gap itself is the point, so make it at least 120 px tall on the ruler even though it is "only" 3.

## Scene 5: Second hook, with solder (rows), about 8 s, 21 words: over 7 s
- On screen: title "How far below the mark, US law"; three rows (see problem 3); Tally lower right, surprised, shrug.
- Moves: rows land on their spoken words (row_cues, as in 78.json): row 2 on "seven", row 3 on "three."; better still, the scene 4 ruler gap widens from 3 to 7 on "seven" while a soldered joint on the ring glows grey.
- SFX: riser on "But"; impact on "seven"; pop on "three.".
- Trim: cut "and all" ("But test the whole ring, with solder, and the gap grows to seven thousandths.") or split at "thousandths." into 5a (seven) and 5b (watch cases).
- Clutter risk: in the still the first row is on screen before "But"; the second hook needs "But" to bring something new. Show only the row-1 recap at first.

## Scene 6: The twist (statement, riser), about 6 s, 16 words
- On screen: kicker "The twist"; "Before 1976: half a karat short was legal. With solder, a full karat." ("half a karat", "a full karat." highlighted); source "15 U.S.C. 295, 1976 amendment".
- Moves: a calendar flips back to "1976" on "1976,"; the ruler gap stretches to a band labelled "1/2 karat" on "half", then doubles to "1 karat" on "full".
- SFX: whoosh on "twist?"; impact on "1976,"; pop on "full".
- Clutter risk: the line breaks "half a / karat" and "a full / karat.", splitting both highlights. Shorter text keeps them whole: "Before 1976: half a karat short. With solder, a full karat." Source line is about 9 px at phone size: fine as a record, not readable.

## Scene 7: The rule (statement), about 7.5 s, 20 words: at the edge
- On screen: kicker "The rule"; "Today a US gold mark can be short by only a few thousandths."; Tally lower right, pointing.
- Moves: the ruler snaps back from 1 karat to the 3-thousandths hairline on "today,"; on "own" a small globe with three blank tags pops (no flags needed).
- SFX: pop on "today,"; ding on "thousandths."; pop on "own".
- Trim: cut "So" and "the number on" ("Today, your ring's mark can be short by only a few thousandths. Other countries set their own rules.").
- Clutter risk: the card text and the last caption ("Other countries set their") say different things at once; fine, but keep the globe small so three elements do not compete.

## Scene 8: End card, about 2.6 s, 7 words
- On screen: logo, "585 is a promise, in thousandths", site, pill.
- SFX: coin on "Tally."; coin on "golden.".
- Clutter risk: none; line fits on two lines. Note the line says 585 while the voice and the hook say 14K: fine, scene 3 made the link.

## Fact check for A39 (no change asked)
- "585" is the common stamp for 14K; 14/24 is 583.3. The draft never computes the tolerance in parts per thousand from 583.3, which keeps it safe.
- Scene 6: the pre-1976 words are "one-half of one carat" (part without solder) and "one carat" (whole article with solder), per the amendment note A36 quoted. The voice matches.
