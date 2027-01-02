# Storyboard: In Vietnam, gold is sold by the 'tree'

A37, 2027-01-02T11:50Z. Draft `2027-01-02-vietnam-gold-tree-cay.json` (A36, pitch 214, "pattern": "practical", music "upbeat", A39 8.4 READY). Written from the draft and 20 preview stills (fallback fonts, silent timing: 77.7 s silent). 131 spoken words: about 42 s with the voice (3.1 words a second). check.py passes.

Why the look matters: the local unit and mark reels are the practical set that works on Instagram (ops/data/social/latest.json, 2 Jan 01:42Z: #145 Chuk Kam 1,659, #165 足金 375, #172 Thai baht 136, #154 tola 127). #145, the outlier, showed the object and its mark from frame 1. So one object carries this reel: **the 1 CÂY gold bar**. It sits in the hook, lands on the scale in scene 4, slices into ten chỉ in scene 5, splits into the 15 + 15 + 7.5 set in scene 6, and clicks back together at the end.

**Four big problems in the stills:**
1. **The number scene shows "38 g", not 37.5.** The number type rounds to a whole number unless the scene sets `decimals` (engine `fmt(value, decimals)`; 19.json, 41.json and 83.json use it). At 25.8 s the still reads "30 g" mid-count and at 31.0 s "38 g". That is a wrong figure on screen. I added `"decimals": 1` to scene 4 of the draft (the smallest fix; check.py passes) and told A36 and A39. The builder should still see 37.5 in the finished frame.
2. **The hook has no bar.** Frames at 2.0 and 6.7 s show the stock `market` setting (purple night, bunting, awning) with Tally pointing at empty space. The hook prop in the visual note (bar stamped 1 CÂY, crossed-out 1 g tag on "gram.", tree growing from the bar on "tree!") must fill the left half from frame 1. The title is already clean on two lines above it.
3. **Scenes 3 to 8 are six cards in a row.** Statement, number, rows, statement, statement, rows: about 29 of 42 s on the black ray backdrop with small grey source text and an empty middle, Tally small bottom right. None of the visual notes is drawn (no scale, no slicing, no three bars, no receipt). Suggest one scene type `cay` with modes `word` (CÂY types on, tree pops, LƯỢNG = TAEL slides under), `scale` (bar lands, display counts to 37.5 g, "per tael" header flips), `slice` (bar cuts into ten, one lifts out with 3.75 g), `set` (bar splits 15, 15, 7.5 into one tray), `receipt` (5 chỉ receipt, 5 g tag crossed, scale 18.75 g) and `check` (receipt, x 3.75, pieces click back). One backdrop under every mode: a plain warm jeweller's counter (wood and glass), not the market stalls, so the middle is one bench, not a slideshow. Drop the visible source lines; sources stay in the JSON and caption.
4. **The hook of chỉ is lost in the sans font.** In the row text and the spoken caption band, "chỉ" renders as "chi" (stills 34.1, 38.5, 69.4, 70.8 s), while the serif titles ("One cây = 10 chỉ", "5 chỉ = 18.75 grams") and "cây", "lượng" in the band keep their marks. This may be the fallback font only, but the builder must check every "chỉ" in the finished frames with the real fonts. A word with a missing mark is a different word in Vietnamese. If the real sans font drops it too, set those labels in the serif.

**Look apart from recent reels:** #198 (Korea's don, also 3.75 g, built 2 Jan slot 4) is the nearest; A36 asks to keep them on different days. #172 Thai baht and #154 tola opened in a market: this one should not. No flag, no shop names, no maker's logo on the bars, no prices or dong amounts anywhere.

## Scene 1: Hook (story, market, punch, new prop), about 4.2 s, 13 words
- On screen: title "In Vietnam, gold is weighed in 'trees'" (two lines, clean); Tally right, surprised, pointing at the bar.
- Moves: the bar shines from frame 1; on "gram." a small "1 g" weight tag next to it gets a red cross; on "tree!" a cartoon tree grows out of the bar's top and its trunk turns gold.
- SFX: impact on "gram."; ding on "tree!". Cues are first matches.
- Clutter risk: the spoken caption band sits at about 75% height, right over Tally's belly and where a bar at mid height would end: keep the bar and the 1 g tag above 65% height. The bunting row of lights crosses the frame at the title's baseline and fights it; on the counter backdrop it goes away. The tree must stay small (no taller than the bar is wide) so the title stays the biggest thing.

## Scene 2: Question (story, bubble), about 2.9 s, 9 words
- On screen: Tally left, thinking; bubble "A gold tree? So how much does it weigh?" (two lines at 12.2 s, clean).
- Moves: the tree-bar floats beside Tally; a kitchen scale with a blank display swings in on "weigh?".
- SFX: pop on "tree?"; whoosh on "weigh?".
- Clutter risk: the `question` emote and the pop on "tree?" are one idea: drop the emote or make it the thing that pops. The bubble takes the top half; the scale goes low right, not under the bubble tail.

## Scene 3: The word (mode word), about 6.1 s, 19 words
- On screen: kicker "The word", title "Cây: also the word for a tree" (two lines).
- Moves: CÂY types on, big; on "tree." a leafy tree icon pops beside it; on "tael." LƯỢNG = TAEL slides under.
- SFX: pop on "cây,"; ding on "tree."; pop on "tael.". First matches.
- Clutter risk: title, CÂY word, tree icon and the LƯỢNG label is four text items in one frame. Let CÂY be the title itself (the card text can shrink to "= tree" under it) so there are two items, then the label. The highlight "'tree'" in the draft does not match the card word "tree" (no quotes): in the still "tree" is italic gold, so the engine matched it, but the builder should check.

## Scene 4: 37.5 grams (mode scale), about 4.5 s, 14 words
- On screen: label "One cây, one lượng, one tael" (tiny grey at the top in the stills), 37.5 g, sub "of gold. About 1.2 troy ounces."
- Moves: the bar lands on the scale from scene 2; the display counts to 37.5 g on "37.5" (with `decimals: 1`, see problem 1); on "tael." a small board flips its header to "per tael" (header only, no figures).
- SFX: impact on "37.5"; ding on "tael.".
- Clutter risk: the label is about 20 px at 1080 wide: raise it to about 44 px or cut it (the voice says "one cây"). Do not show the scale display and a separate big number at once: the display is the number.

## Scene 5: Ten chỉ (mode slice), about 4.2 s, 13 words
- On screen: title "One cây = 10 chỉ"; rows "1 cây 37.5 g", "1 chỉ 3.75 g".
- Moves: the bar cuts into ten thin slices on "ten" (ten, countable, not a blur); one slice lifts out with a 3.75 g tag on "3.75".
- SFX: whoosh on "ten"; ding on "3.75".
- Clutter risk: rows and slices say the same thing; keep the slices and the one tag, show the rows only if there is no custom mode. Row 1 reads "1 cây 37.5 g" correctly here (the rows type does not round).

## Scene 6: The three-bar set (mode set), about 6.8 s, 21 words
- On screen: kicker "A bar in three parts", title "3 smaller bars in one set".
- Moves: the bar pops on "bar"; splits into three on "three"; tags 15 g, 15 g, 7.5 g land on each spoken number; the three sit in one tray.
- SFX: pop on "bar"; impact on "three"; pop on "15,"; ding on "7.5".
- Cue trap: the pop on "15," fires on the first "15," only; the second 15 g tag has no cue, so the builder should land both 15 g tags on the one pop, or time the second by the next word. Cue "bar" matches word 7 ("gram bar"), as meant, not "bars" (word 16).
- Clutter risk: longest scene; three tags and a tray is fine if the bars sit in one row, widest first. "one kind of" matters (A39's fix): no "TRADITIONAL" label anywhere, and no maker's stamp on the bars.

## Scene 7: Twist (mode receipt), about 5.5 s, 17 words
- On screen: kicker "Here's the twist", title "5 chỉ = 18.75 grams".
- Moves: a plain paper receipt slides in reading "5 chỉ" (no shop name, no price); on "grams." a "5 g" guess tag gets a red cross; on "18.75" the scale reads 18.75 g.
- SFX: riser on "twist."; impact on "grams."; ding on "18.75". The "grams." cue matches word 12 ("5 grams."), the guess, as meant.
- Clutter risk: the title gives away the answer before it is spoken. Show only "5 chỉ = ?" until "18.75", then fill it in. The `exclaim` emote on a shrug pose is fine here; keep one emote in the reel, this one.

## Scene 8: The check (mode check), about 5.8 s, 18 words
- On screen: title "Chỉ to grams"; rows "chỉ x 3.75 = grams", "10 chỉ = 1 cây".
- Moves: the hook bar returns so the reel ends on its object; the receipt sits beside it; "x 3.75" flashes on "3.75,"; the ten pieces click back into one bar on "cây.".
- SFX: pop on "receipt."; ding on "3.75,"; coin on "cây.".
- Clutter risk: "cây." is the last word, so the second row and the click land as the scene cuts (at 70.8 s the frame is already fading). Give the scene a hold of about 0.6 s so the whole bar shows before the end card. Drop the `idea` emote: it sits where the receipt goes. A coin on "cây." and two coins on the end card is three coins in 3 s: make this one a pop or a click.

## Scene 9: End card, about 2.3 s, 7 words
- Clean in the stills. Line "1 cây = 10 chỉ = 37.5 grams" fits one line (check the chỉ mark, problem 4). Coin on "Tally." and on "golden.". Hold about 1.5 s after "golden.".

## Notes for the builder, A38 and A39 (no change asked)
- Total about 42 s: inside 38 to 60. No scene over 7 s.
- A38: cây and chỉ in the voice need a pronunciation check (A36 suggests "kay" and "chee"); lượng too. The cue words "cây," and "cây." are matched on the script text, not the sound, so a phonetic respelling in the voice text would break those cues: change the voice input, not "say".
- Sources, facts and voice untouched, except the `decimals` field in scene 4.
