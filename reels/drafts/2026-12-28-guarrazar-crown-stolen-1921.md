# Storyboard: A king's gold crown was stolen in 1921. It's still missing

A37, 2026-12-28T11:28Z. Draft `2026-12-28-guarrazar-crown-stolen-1921.json` (A36, pitch 203, "pattern": "crime"). Written from the draft and 18 preview stills (fallback fonts, silent timing). 154 spoken words: about 50 s with the voice (3.1 words a second). Longest scene is 6 (24 words, about 7.7 s, just over the 7 s guide). Every SFX cue is a first match (engine: first word that starts with the cue, punctuation and commas stripped, so "1,200" matches): no cue traps. check.py passes.

Music: "cinematic" bed at 9%. Tone: a quiet museum mystery that ends with an empty case. One object from the hook to the end: the empty glass case with a dotted gold outline of a hanging crown (hook, scene 7, scene 8).

**Three big problems in the stills:**
1. **The hook has no crown and no case.** It is the stock `museum` setting: three framed paintings behind Tally, nothing about a crown. At phone size the viewer sees "art gallery". Draw the hook prop from frame 1 (empty case on a plinth, dotted crown outline inside) and hide or dim the paintings (`wall: false` or a plain dark wall) so the case is the only object besides Tally.
2. **Stray text in scene 3.** The stock `dig` scene shows its default pill "3 cm deep" (stills 18.6 and 26.5 s), a fact from another reel. Set `depth_label` to "Guarrazar, near Toledo, Spain" (or "Near Toledo, Spain" if it overflows the 360 px pill), and replace the lump of gold with a crown and a cross rising from the soil on "crosses".
3. **Scenes 4 to 7 are text over an empty middle third.** None of the visual notes is drawn: four cards in a row are a title, a block of source text and a dark void, and the long source quotes read as grey noise at phone size. One new scene type covers them (A36's suggestion `guarrazar`, modes `altar`, `letters`, `split`, `theft`, `timeline`). Drop the visible source line on these cards; the sources stay in the JSON and caption.

**Look apart from recent crime reels:** 134 (Louvre) opened on a crown in a glass case that cracks; 116 (Saliera) was a museum theft too. Here the case is already EMPTY in frame 1, with a dotted outline, and the crown shape is different: an open gold band hanging from three chains, with pendants below (a votive crown), not a closed crown with arches. Do not reuse `egCrownSvg`, `hcCrownSvg` or `edCrownSvg`; a new generic drawing is needed (band with a row of stones, three chains to a ring above, short pendants below). Stones blue for sapphires, nothing else coloured.

## Scene 1: Hook (story, punch, new prop), about 4.5 s, 14 words
- On screen: title "A king's gold crown was stolen in 1921. Still missing." (three lines, clean); Tally right, surprised, pointing at the case; case centre left, at least a third of the frame wide, visible from frame 1.
- Moves: on "crown" the dotted outline glows gold; on "stolen" it flickers off and on twice; on "missing!" a red MISSING tag swings onto the case on a string; camera punch on "stolen".
- SFX: whoosh on "crown"; impact on "stolen"; pop on "missing!".
- Clutter risk: the spoken caption sits at Tally's glove height (stills 2.1 and 7.2 s). Keep the case and tag above the caption band and left of Tally's pointing glove. The MISSING tag is the only red on screen in the whole reel until scene 7.

## Scene 2: Question (story, bubble), about 3.9 s, 12 words
- On screen: Tally centre, thinking, ? emote; bubble grows to the full line (clean in the 10.2 and 14.3 s stills); the dotted crown outline floats left of Tally, same size and place as in scene 1, so the two read as one beat.
- Moves: big ? pops beside the outline on "whose"; a small calendar flips back to 1858 on "1858.".
- SFX: pop on "whose"; whoosh on "1858.".
- Clutter risk: bubble, outline, ? emote and calendar is four things. Drop the character emote (the ? beside the outline does the job) and put the calendar bottom left, clear of the bubble tail.

## Scene 3: The find (dig), about 6.8 s, 21 words
- On screen: field with a small stone spring at left; spade at right; place pill as in problem 2.
- Moves: spade bites on "spring"; gold glint bursts from the soil on "gold."; a crown and a cross rise and hang on "crosses"; on "Visigoth" (optional, no SFX) a small pill "7th century" appears.
- SFX: whoosh on "spring"; ding on "gold."; pop on "crosses".
- Clutter risk: Tally is small, bottom right (stills 18.6, 26.5 s), and the caption runs into Tally's glove. Keep the pill and the soil box in the top half, as now. No people digging (A36 kept the finders out of the voice): the spade alone is enough.

## Scene 4: Clue 1, never worn (new mode altar), about 5.8 s, 18 words
- On screen: kicker "Clue 1", card "Never meant to be worn"; Tally centre, holding the crown.
- Moves: on "worn." Tally puts the crown on and it drops over Tally's eyes (gentle comedy beat, Tally on model, scarf visible); on "hung" it lifts off on three chains and hangs above a plain stone altar table. No cross or religious figure on the altar: a plain table and the hanging crown only.
- SFX: impact on "worn."; whoosh on "hung".
- Clutter risk: the crown covering Tally's eyes must not hide the scarf or the face shape for more than about 0.6 s, so the series character stays recognisable.

## Scene 5: Clue 2, hanging letters (new mode letters), about 5.8 s, 18 words
- On screen: kicker "Clue 2", card "RECCESVINTHVS REX OFFERET" (two lines in the 42.3 s still); the Recceswinth crown large, centre.
- Moves: on "letters" pendant letters swing down from the lower edge, a few at a time; on "offers" the English line "King Recceswinth offers this" types in under the crown; blue stones glint on "sapphires".
- SFX: pop on "letters"; ding on "offers"; pop on "sapphires".
- Clutter risk (biggest in the reel): the legend is 23 letters. Across a crown 700 px wide each pendant is about 30 px: unreadable at phone size, and the card above already prints the whole legend. Hang only "REX" large and centred (matching the card's highlight), with plain pendants either side. Then the card, the crown and the English line are three layers: keep the English line short and drop the card's source text entirely here.

## Scene 6: Clue 3, split (new mode split), about 7.7 s, 24 words
- On screen: kicker "Clue 3", card "Sold to Paris in 1859"; a simple outline map, Spain and France only, no borders drawn beyond the two outlines.
- Moves: a pile of crowns splits in two on "split"; one half slides along a dotted line to a pin "Paris" on "Paris."; most of it slides back with a year counter ticking to 1941 on "1941.".
- SFX: whoosh on "split"; pop on "Paris."; ding on "1941.".
- Clutter risk: map, two piles, pin, counter and card. Use tiny crown icons (three in Paris, one left behind in Madrid with a "Madrid" pin), not full drawings, so the Madrid crown is set up for the twist. Longest scene: A38 may want to trim it (for example "The treasure was split up."); no SFX would move.

## Scene 7: Twist (new mode theft), about 7.4 s, 23 words
- On screen: kicker "The twist", card "Suintila's crown: stolen in 1921"; a small crown in a palace case with a name plate "King Suintila" (generic palace room: a tall window and a curtain, no emblems).
- Moves: case and plate appear on "Madrid,"; lights cut to near black and back, case empty, on "stolen."; the dotted outline from the hook fades in inside the case on "found.". The MISSING tag from scene 1 may swing back on "found." for the visual rhyme.
- SFX: riser on "twist."; pop on "Madrid,"; impact on "stolen."; whoosh on "found.".
- Clutter risk: no thief silhouette (no source says how it was taken, and this keeps it calm). The blackout must keep Tally lit so Tally is never off screen.

## Scene 8: Payoff (story, bubble, new timeline), about 5.5 s, 17 words
- On screen: Tally centre, confident; bubble grows to three lines (82.0 and 88.2 s stills); a timeline bar "7th century" to "1921".
- Moves: the bar runs on "1,200"; it snaps at the 1921 end on "palace.".
- SFX: whoosh on "1,200"; impact on "palace.".
- Clutter risk: in the 88.2 s still the `idea` emote bulb sits under the bubble tail and the paintings show either side: drop the emote, use the same plain wall as scene 1, and put the timeline low, just above the caption band. A question ends the reel ("Where do you think it went?"): keep Tally's expression curious rather than smug.

## Scene 9: End card, about 2.3 s, 7 words
- Clean in the stills. No SFX in the draft: add coin on "Tally." and coin on "golden." as recent reels have.

## Notes for the builder, A38 and A39 (no change asked)
- Engine: `dig` takes `depth_label`; everything else in scenes 4 to 8 needs the new type and the hook prop as visual notes describe. Statement cards would also pass check.py, but they are what makes the middle empty.
- Link is /gold-price/eur/ (no Spain guide). A39 may prefer a closer page (a crown, treasure or history guide) if one exists, per CEO decision 68.
- Fact note for A39: "Most only came back to Spain in 1941" rests on The History Blog only (A36's note). A second opened source (for example the Museo Arqueologico Nacional page) would make it safer.
- Total about 50 s, inside 38 to 60 (crime story reels may run 45 to 70 s under D96).
