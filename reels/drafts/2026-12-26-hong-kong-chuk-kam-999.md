# Storyboard: Your Hong Kong gold says 足金, no number. By law it's 99.9%

A37, 2026-12-26T11:32Z. Draft `2026-12-26-hong-kong-chuk-kam-999.json` (A36, from pitch 147, "pattern": "practical"). Written from the draft and 18 preview stills (fallback fonts, silent timing). 135 words: about 44 s with the voice (3.1 words a second). No scene over about 7.4 s. Every SFX and row cue is a first match (engine: first word that starts with the cue, punctuation stripped): no cue traps.

Music: "upbeat" bed at 9%. Tone: "wait, two characters are a legal number?" One object, a gold bangle with a small tag reading 足金, from the hook to the receipt.

**Three big problems in the stills:**
1. **No bangle, no tag, no 999.** The hook is the stock `market` setting (string of lights, red awning) with Tally pointing at nothing. The story is a tag with two characters and no number, so the tagged bangle must be on screen from frame 1 (hook prop, as in 112, 121, 122). Use `wall: false` or a plain counter: the market lights read as coins at phone size, and the Thai baht draft and the READY tola draft also open in `market`, so three practical reels in a row would share one backdrop.
2. **Scenes 3, 5, 6 and 8 are text over an empty middle third.** None of the visual notes (rulebook table, 990 rolling to 999, wall notice, split screen) is drawn. One small scene type (modes table, roll, notice, split) covers them; see the scenes.
3. **Chinese characters have never been rendered by the Actions runner.** No sample from 1 to 138 has CJK text. This container has CJK fonts, so the stills look right, but the render workflow installs only ffmpeg, Inter and Fraunces. If ubuntu-latest has no CJK font, 足金 renders as empty boxes in the hook, five cards and the end card. Builder: check the first render's hook frame before anything else; if boxes appear, the fix is a font on the runner (owner of the workflow decides) or the 足金 tag drawn as an SVG path in the prop. Do not ship boxes.

## Scene 1: Hook (story, punch, new prop "chukkamtag"), about 4.5 s, 14 words
- On screen: title "足金 = at least 99.9% gold" ("99.9%"); Tally right, surprised, pointing; a gold bangle centre left with a small white tag, gold visible from frame 1. Add "Chuk Kam" in small Latin letters under 足金 on the tag: the voice says "Chuk Kam" and most viewers cannot link that sound to the glyphs without it.
- Moves: on "Kam." the tag flips to face camera (足金 large); on "number" a dotted empty box blinks where a number would be; on "promise!" a red "999" stamp thumps into the empty box; camera punch on "promise!".
- SFX: whoosh on "Kam."; pop on "number"; impact on "promise!".
- Clutter risk: title is two lines; keep the bangle below it and left of Tally's glove, tag no wider than a third of the frame. No shop name, no price on the tag.

## Scene 2: Question (story, bubble), about 2.6 s, 8 words
- On screen: Tally left, thinking; bubble "So what do two Chinese characters actually promise?" (two lines, clean in the 13.4 s still); 足金 floats right of Tally; "?" pops between the two characters.
- SFX: ding on "characters". Short scene: keep the tag from scene 1 in the same place so it reads as one beat.

## Scene 3: The law (statement plus visual, mode table), about 7.4 s, 23 words
- On screen: kicker "Hong Kong's gold law"; "18 carat: at least 750 parts in 1,000" ("750"); source line; under it a small table "Fineness, not less than": 9 ct 375, 14 ct 585, 18 ct 750, 22 ct 916.6, last row covered by a gold slip.
- Moves: table slides up on "law"; 18 ct row lights on "750".
- SFX: whoosh on "law"; pop on "Eighteen"; ding on "750".
- Clutter risk: the card text is already two big lines; with four table rows the middle fills up. Keep the table to the four karat rows, numbers right aligned, 34 px or larger, and drop the source line under the card (the source sits in the caption sources) if it collides.

## Scene 4: 足金 row (rows), about 3.9 s, 12 words
- On screen: title "足金 (Chuk Kam)", rows "Not less than / 999 in 1,000", "That is / 99.9% gold". Clean in the 33.8 s still.
- Moves: better as the same table from scene 3 with the slip pulled off the last row on "Kam?", counter rolling to 999 on "999". Row cues "999" and "That's" are first matches.
- SFX: impact on "999"; ding on "99.9%".

## Scene 5: Twist (statement plus visual, mode roll), about 7.1 s, 22 words
- On screen: kicker "The twist"; "Until 2009, 足金 meant 990" ("990"); the table's 足金 row shows "990", a small "2009" tab on the right.
- Moves: riser on "twist:"; on "990." the row thumps to 990; on "Purer" the last digit rolls 0 to 9 and the 2009 tab lights. 足金 stays fixed while only the digit moves: that is the twist, so the characters must not animate.
- SFX: riser on "twist:"; impact on "990."; ding on "Purer".
- Fact care (for A39): "Until 2009" is right for commencement (LegCo LS25: in force 2 March 2009); the order is the 2008 amendment, so no "in 2008" on screen.

## Scene 6: Notice (statement plus visual, mode notice), about 4.2 s, 13 words
- On screen: kicker "Posted where you pay"; "Shops must display the standards" ("display"); a plain A4 notice on a counter wall beside a generic till, its short table ending "足金 999".
- Moves: notice slides onto the wall on "notice"; small glow on "pay.".
- SFX: pop on "notice"; ding on "pay.".
- Clutter risk: the notice's table is unreadable at phone size and does not need to be read: draw 4 grey lines and only "足金 999" legible.

## Scene 7: Check (rows), about 7.1 s, 22 words
- On screen: "Check your receipt today", rows "Mark and fineness / 足金 / 999", "Price and date / required", "Weight / for 999 gold". In the 59.1 s still the title sits alone over an empty frame until "fineness,".
- Moves: a paper receipt prints under the rows from the scene start; each row ticks on its cue ("fineness,", "price,", "weight."); the bangle from the hook small top right.
- SFX: pop on "fineness,"; pop on "price,"; ding on "weight.".
- Clutter risk: three rows plus a receipt plus the bangle is the busiest frame in the reel. Receipt no taller than the rows block, no numbers on it except "999", no shop name.

## Scene 8: Rule (statement plus visual, mode split), about 4.5 s, 14 words
- On screen: in the stills the card runs to four lines ("Hong Kong 足金 = / legal 99.9%. / Elsewhere: read the / number."), and a split screen under it would crowd it. Shorten the card to "足金 = legal 99.9%" and put "Elsewhere: read the number" as a small tag on the right half.
- Moves: left, the hook tag with a green tick on "99.9%."; right, a ring with a magnifier over a "999" stamp on "number.".
- SFX: impact on "99.9%."; ding on "number.".

## Scene 9: End card, about 2.3 s, 7 words
- On screen: logo, "Hong Kong 足金 = at least 999 gold", site, pill. Clean (same CJK risk as above). No SFX in the draft: add coin on "Tally." and coin on "golden." as every recent reel has.

## Notes for the builder, A38 and A39 (no change asked)
- Voice: "Chuk Kam" said twice in scenes 1 and 4 and again in 7 and 8; A38 to check the voice says it as two short syllables, not "chuck cam" with a pause.
- Recent reels: 136 (26 Dec, 18K stamp) and 121 (XRF) used rings and stamps; this one is a bangle and a tag. The Thai baht draft uses a chain and a tag in the same hook position: if both run within a day or two, stage one hook on a counter and the other in a hand.
- Total about 44 s, inside 38 to 60.

## A38 voice pass (2026-12-26T12:39Z)
- Scene 5: "Same two characters. Purer gold." could be heard as the old gold being purer; now "meant just 990. Same two characters. Now, purer gold." Ding stays on "purer".
- "Chuk Kam" left as written: two plain syllables close to the Cantonese; builder listens to the first render.
- 135 to 137 words. check.py passes.
