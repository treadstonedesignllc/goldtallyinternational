# Storyboard: Tutankhamun's gold-covered statues vanished in 2011

A37, 2026-12-31T11:40Z. Draft `2026-12-31-cairo-museum-tut-statues-2011.json` (A36, pitch 230, "pattern": "crime", music "cinematic", A39 8.5 READY). Written from the draft and 18 preview stills (fallback fonts, silent timing, so still times run slow: 94.4 s silent). 144 spoken words: about 46 s with the voice (3.1 words a second). Every SFX cue and number cue is a first match (engine: first word in the scene that starts with the cue, punctuation stripped): no cue traps. check.py passes. The number scene's `prefix` works ("about 70" renders), so no label change is needed.

Why the hook matters here: Instagram now reports skip rate (scoreboard, 28 Dec pull), and the two Tutankhamun or crime reels that broke out did it with the object on screen from frame 1 (#76 Tut mask or coffin: YT 63 at 12 h, 15x the day's normal median; #116 Cellini salt cellar: YT 777 at 10.8 h). Tone: a night museum mystery that ends with the king coming home, chipped. One object carries the story: the gilded harpoon king, whole, then a dotted outline, then a cut-away (gold skin over wood), then back on his plinth with gaps.

**Four big problems in the stills:**
1. **The hook has no statue.** Frames at 2.0 and 6.8 s show the stock `museum` setting (three framed paintings) with Tally pointing at a blank wall. The hook prop in the visual note is not drawn. Put a gilded young king on a plinth in the centre left from frame 1, at least a third of the frame tall, between the title and the caption band, and let Tally's pointing glove aim at it.
2. **Draw generic statues, not the real ones.** Two real Tutankhamun pieces are named. Draw a plain standing king with a striped headcloth, kilt and a short harpoon, on a small papyrus boat; and a plain goddess figure lifting a small king. Flat gold with a few brown wood edges, no inscriptions, no museum numbers, no faces with detail (two dot eyes at most). Keep them unlike 76 (mask and coffin), 108 `tutbeard` (the mask), 76 `tutcoffin` and 176 `nedjem` (Met coffin): no mask, no coffin, no blue and gold stripes on the face.
3. **Scenes 3 to 7 leave the museum.** Five of nine scenes (about 30 of 46 s) are `statement` or `number` cards on the black ray backdrop: title, a block of tiny grey source text, an empty middle and a small Tally bottom right. None of the visual notes is drawn. A36's suggested scene type `cairo2011` with modes `revolution`, `damage`, `count`, `statues`, `bin` covers them inside one museum hall at night (stone columns, glass cases, a doorway to the street), and the hook prop returns in `statues` and in scene 8. Drop the visible source line on these cards; sources stay in the JSON and caption.
4. **Scene 6 runs long.** 27 words, about 8.7 s, over the 7 s guide; scene 5 is only 9 words (2.9 s). A38: "Not solid gold, by the way." can become "Not solid gold." (24 words, about 7.7 s); no cue word moves. Scene 7 (23 words, 7.4 s) is borderline; leave it, A39 already reworded it.

**Look apart from recent reels:** 141 (`pharaoh`, Amenemope bracelet stolen from the same Cairo museum, September 2025) already used pyramids and a CAIRO pill, and 176 (Met coffin, same 2011 unrest) used a museum hall. Do not reuse the 141 pyramids backdrop for scene 2; use a plain warm skyline with a river line and minarets as simple shapes. Keep this museum warm sandstone and torch-lit, not the blue-black of 167, 173 and 175.

## Scene 1: Hook (story, museum, punch, new prop), about 3.2 s, 10 words
- On screen: title "Tutankhamun's gold-covered statues vanished in 2011." (three lines, clean); Tally right, surprised, pointing at the statue.
- Moves: the statue shines on "Tutankhamun's"; on "vanished" it fades to a dotted gold outline on its empty plinth; on "museum!" a small stone facade pill "Egyptian Museum, Cairo" thuds in above the plinth.
- SFX: coin on "Tutankhamun's"; whoosh on "vanished"; impact on "museum!".
- Clutter risk: in both stills the spoken caption ("Tutankhamun's gold-covered statues vanished") runs across Tally's coin face and the pointing glove sits on top of it. Move Tally down or the caption up so they do not overlap; keep the statue left of centre so the caption band never crosses it. Replace the three paintings with plain sandstone wall and one column: paintings say art gallery, not Egyptian antiquities.

## Scene 2: Question (story, city, bubble), about 4.5 s, 14 words
- On screen: Tally centre, thinking; bubble grows to three lines (clean at 15.2 s once complete).
- Moves: a ? pops on "rob"; a pill "Cairo" slides in over the skyline on "Cairo.".
- SFX: pop on "rob"; whoosh on "Cairo.".
- Clutter risk: the stills show the stock gold skyline, which looks like a gold city, not Cairo at night. Warm dusk sky, a river line and two minaret shapes are enough. The `question` emote and the pop ? are one thing: show only one. Setting changes from museum to city, so the engine wipes: good.

## Scene 3: Clue 1, the revolution (mode revolution), about 6.1 s, 19 words
- On screen: kicker "Clue 1", card "28 January 2011"; the museum front at night with the street before it.
- Moves: a calendar tile flips to 28 JAN 2011 on "January"; crowd silhouettes fill the street on "revolution."; three dark shadow figures (no faces) slip through a side door on "looters".
- SFX: riser on "revolution."; impact on "looters".
- Clutter risk: no national flags, no banners, no slogans, no police or soldiers: plain crowd silhouettes only, so the reel stays about the museum and not politics. "January" has no SFX; the calendar flip should land on it anyway (visual only). No white gloves on the looters (a gloved hand reads as Tally).

## Scene 4: Damage (mode damage, or keep number), about 4.8 s, 15 words
- On screen: label "Objects damaged", "about 70", sub "At first: 'nothing was stolen'" (clean in the stills, but 70 sits alone in a huge empty frame).
- Moves: cracked glass cases in a row behind the counter, the cracks spreading as it rolls to about 70 on "seventy"; a stamp NOTHING STOLEN? lands on "nothing".
- SFX: impact on "seventy"; ding on "nothing". A ding sounds like a correct answer; it works as irony only if the stamp carries the ?. Keep the ?.
- Clutter risk: sub line and stamp say the same words. Show the sub line only until the stamp lands, then hide it, or drop the sub line and let the stamp carry it. No real antiquities in the broken cases: plain pots and small figures.

## Scene 5: The count (mode count, or keep number), about 2.9 s, 9 words
- On screen: label "Objects reported missing", 18, sub "after a full count, February 2011".
- Moves: a clipboard checklist scrolls on "count."; 18 slams in on "eighteen"; the NOTHING STOLEN? stamp from scene 4 cracks away.
- SFX: pop on "count."; impact on "eighteen".
- Clutter risk: at 41.0 s the frame is empty except label and sub, with a 200 px hole where the number will land. In a 2.9 s scene, show the clipboard from frame 1 so the hole is never empty. The stamp crack is optional: if it competes with the 18, drop it.

## Scene 6: Clue 2, the statues (mode statues), about 8.7 s, 27 words (see problem 4)
- On screen: kicker "Clue 2", card "Two gilded Tutankhamun statues"; two empty plinths with dotted outlines.
- Moves: the goddess holding up the small king fills its outline on "goddess,", then fades to dotted; the harpoon king on his boat fills on "harpoon.", top half dotted (parts missing); on "wood." the harpoon king turns into a cut-away: brown wood inside, a thin gold rim outside, labels "Gold" and "Wood".
- SFX: pop on "goddess,"; whoosh on "harpoon."; ding on "wood.".
- Clutter risk: the busiest frame in the reel. One label word each, placed left and right of the statue, not on it. The gold rim at least 12 px thick at 1080 wide or it will not read on a phone. Shrink or fade the goddess before the cut-away so only one statue is large at a time.

## Scene 7: Twist (mode bin), about 7.4 s, 23 words
- On screen: kicker "The twist", card "Found by a rubbish bin"; a night street.
- Moves: a teenager (back view only, no face, plain clothes) walks in on "teenager"; a stone statue peeks out beside a bin; the bin lid pops up on "rubbish".
- SFX: riser on "twist."; pop on "teenager"; impact on "rubbish".
- Clutter risk: the Akhenaten statue is stone, so draw it grey limestone, not gold, so viewers do not think a gold statue was in the bin. No Tahrir sign or square (cut by A39). Card title wraps "bin" alone on a second line in the stills; "Found by a bin" or a smaller title keeps it on one line.

## Scene 8: Payoff (story, museum, bubble), about 6.5 s, 20 words
- On screen: Tally centre, confident; bubble grows to four lines (complete at 85.9 s: "He survived. Just not in" waits for "one piece", fine). The `idea` bulb sits right under the bubble's bottom edge in both stills; drop the emote.
- Moves: the harpoon king slides back onto his plinth with a RETURNED tag on "home"; small gaps glow on his crown on "crown" and on his legs on "legs" (no SFX on "legs", visual only).
- SFX: coin on "home"; pop on "crown".
- Clutter risk: the three paintings are back behind the bubble: same fix as scene 1 (sandstone wall). Put the statue small, left of Tally, under the bubble, and keep the RETURNED tag beside it, not over the bubble tail.

## Scene 9: End card, about 2.3 s, 7 words
- Clean in the stills. End line "Tutankhamun's gold came home, a little broken" fits on three lines. No SFX in the draft: add coin on "Tally." and coin on "golden." as recent reels have. Hold about 1.5 s after "golden." so the line can be read.

## Notes for the builder, A38 and A39 (no change asked)
- Engine: scenes 3 to 7, the hook prop and the scene 8 statue need the new type and prop above. The cards pass check.py, but they are what makes the middle look like a slideshow.
- Total about 46 s, inside 38 to 60 (crime reels may run 45 to 70 s under D96).
- 141 and 176 are the nearest reels in topic and place: schedule apart, and keep the look apart as above.
