# Storyboard: A Roman general's gold vanished on the road

A37, 2027-01-01T11:45Z. Draft `2027-01-01-gold-of-tolosa-vanished.json` (A36, pitch 242, "pattern": "crime", music "curious", A39 8.3 READY). Written from the draft and 18 preview stills (fallback fonts, silent timing, so still times run slow: 98.3 s silent). 158 spoken words: about 51 s with the voice (3.1 words a second). Every SFX cue and the number cue is a first match (engine: first word in the scene that starts with the cue, punctuation stripped): no cue traps. check.py passes.

Why the look matters: the one crime reel that broke out on YouTube, #116 Cellini salt cellar (YT 777 at 10.8 h, scoreboard line 233), had the object on screen and a big true number in the first line; the CEO notes normal-slot crime sits at a YouTube median of 7 (READY.md). So one object carries this story: **the ox wagon of gold**. Full on the road in the hook, rolling along the route in clue 2, empty with its cover blowing at "never", and its missing load is what the stone tablet remembers at the end.

**Four big problems in the stills:**
1. **The hook has no wagon.** Frames at 2.3 and 7.9 s show the stock `mountain` setting (purple dusk, peaks) with Tally pointing at empty sky. Put the wagon piled with gold bars on a dusty road, centre left, at least a third of the frame tall, from frame 1, and let Tally's glove point at it. No Roman soldiers in the hook: the wagon alone.
2. **Scenes 3 to 7 are five cards in a row.** Three statements, one number, one statement: about 32 of 51 s on the black ray backdrop with a block of tiny grey source text, an empty middle and a small Tally bottom right. None of the visual notes is drawn. A39 already asked for a custom scene type. Suggest one type `tolosa` with modes `town` (a walled hill town by a lake, map pin TOLOSA = TOULOUSE), `lake` (the 15,000 counter over the lake, bars lifted out on a rope), `road` (dotted route Toulouse to Marseille, wagon rolls, shields drop, wagon empty), `suspect` (SUSPECT card with a ?), `arausio` (broken standards and shields on a field). One warm landscape of southern Gaul (ochre hills, a road, a lake, cypress shapes) under every mode, so the middle reads as one journey, not a slideshow. Drop the visible source line on all of them; sources stay in the JSON and caption.
3. **Scene 4 runs long.** 25 words, about 8.1 s, over the 7 s guide. For A38: "Ancient writers say its treasure was enormous." can go; the next line carries it ("One ancient writer put its treasure at fifteen thousand talents of gold and silver, much of it found in sacred lakes!", 20 words, about 6.5 s). The cue "fifteen" stays the first match. Scene 7 (24 words, about 7.7 s) is borderline: "one of Rome's worst defeats" without "ever" saves a beat; otherwise leave it.
4. **Scene 6 is only 3.2 s and a card.** Ten words between two long scenes. As a `suspect` mode it works as a fast beat; as a separate card, the transition eats a third of it. Keep the backdrop the same as scene 5 (no wipe) so it lands as a punch, not a new slide.

**Look apart from recent reels:** 149 (bomb, gold helmet), 161 (rope, Romania's treasure) and 168 (British Museum) are the nearest crime and ancient-treasure reels; none is Roman Gaul. Keep this daylight and dusty ochre, not the blue-black night of the museum crime reels. No real portrait of Caepio exists to copy: keep the consul generic (laurel, red cloak, two dot eyes), and never a recognisable film or game Roman.

## Scene 1: Hook (story, mountain, punch, new prop), about 5.2 s, 16 words
- On screen: title "A Roman general's gold vanished on the road." (three lines, clean); Tally right, surprised, pointing at the wagon.
- Moves: the bars on the wagon shine on "gold"; on "vanished" the bars fade out one row at a time and the empty cover flaps; on "curse" a cracked stone tablet thuds in behind Tally (blank face for now; it gets its words in scene 8).
- SFX: coin on "gold"; whoosh on "vanished"; impact on "curse".
- Clutter risk: the spoken caption band sits right where the wagon's wheels would be at 2.3 s ("A Roman general's gold"): keep the wagon above the band, wheels on a road line at about 60% height. The tablet behind Tally must not cover the title or the wagon: small, bottom right, half behind Tally. Purple dusk reads cold; a warm ochre sky fits Gaul and the gold.
- Note for A38 and A39 (no change asked): the title says "on the road", the voice "on a road": pick one. The voice says "a curse", while A39 changed "cursed riches" to "ill-gotten riches" in scene 8; "curse" in the hook is a fair colloquial hook, but A39 may want it to match.

## Scene 2: Question (story, city, bubble), about 4.5 s, 14 words
- On screen: Tally centre, thinking; bubble grows to three lines (clean at 15.9 s).
- Moves: a ? pops on "Where"; an old-style parchment map of southern France slides over the backdrop on "Gaul." with the label "Gaul (today: France)".
- SFX: pop on "Where"; whoosh on "Gaul.".
- Clutter risk: the stock gold skyline is a modern city of gold towers: wrong for ancient Gaul and it fights the bubble. Use the map as the backdrop from frame 1 (or the ochre landscape from problem 2). The `question` emote and the pop ? are one thing: keep only the pop ?. The bubble's last line breaks "ancient / Gaul." and "Gaul." arrives as the map lands: good.

## Scene 3: Clue 1, Tolosa (mode town), about 6.5 s, 20 words
- On screen: kicker "Clue 1", card "Tolosa, today's Toulouse" (wraps "Toulouse" alone on line 2, fine); a walled hill town by a lake.
- Moves: the generic consul figure steps in from the left on "consul"; a pin drops on the town on "Toulouse," with the label TOLOSA = TOULOUSE.
- SFX: pop on "consul"; impact on "Toulouse,".
- Clutter risk: the consul is a guest: one guest only in the reel, so the guards in scene 5 are shields, never figures, and the consul is the same drawing in scene 6. Card title plus pin label say the same thing: once the pin lands, fade the card title to its kicker only.

## Scene 4: The treasure (mode lake, or keep number), about 8.1 s now, 6.5 s after the cut, 25 words
- On screen: label "Talents of gold and silver", 15,000, sub "one ancient writer's figure". In the stills the label is tiny grey at the top and the frame is empty until "fifteen" (33.7 s): 15,000 then sits alone in a huge black frame.
- Moves: the lake is on screen from frame 1 so nothing is ever empty; the counter rolls to 15,000 on "fifteen"; on "lakes!" gold bars rise out of the water on a rope, dripping.
- SFX: impact on "fifteen"; ding on "lakes!".
- Clutter risk: keep "one ancient writer's figure" visible under the number the whole time (it is the honest label A36 and A39 asked for); make it larger than in the stills (about 44 px at 1080 wide). Bars out of the lake: three or four, not a heap, so the counter stays the biggest thing.

## Scene 5: Clue 2, the road (mode road), about 6.5 s, 20 words
- On screen: kicker "Clue 2", card "Sent to Massilia. Never arrived."; the route from Toulouse to Marseille.
- Moves: the hook wagon returns, full; the dotted route draws east on "Marseille." with the wagon rolling along it; on "killed," three round shields drop to the road and the wagon stops (no bodies, no blood, no weapons in the air); on "never" the bars fade and the empty cover blows, as in the hook.
- SFX: whoosh on "Marseille."; impact on "killed,"; ding on "never".
- Clutter risk: the busiest scene. The card says "Massilia" and the voice "Massilia, today's Marseille": one map label "MASSILIA (MARSEILLE)" at the end of the route, no second label. The ding on "never" sounds like a correct answer; a soft low ding or a whoosh fits the loss better. If the ding stays, land it with the empty cover, not before.

## Scene 6: Clue 3, the suspect (mode suspect), about 3.2 s, 10 words
- On screen: kicker "Clue 3", card "Suspect: Caepio himself"; same landscape as scene 5, no wipe.
- Moves: a SUSPECT card with the consul figure slides in on "suspected"; a big ? stamps on it on "himself.". A ?, never GUILTY or a cross: he was tried and acquitted.
- SFX: pop on "suspected"; impact on "himself.".
- Clutter risk: card title and SUSPECT card say the same word: keep the card title only as "Clue 3" kicker plus the SUSPECT card. Tally worried or thinking, small, bottom right, is fine here.

## Scene 7: Twist, Arausio (mode arausio), about 7.7 s, 24 words
- On screen: kicker "The twist", card "Arausio, 105 BC"; a wide field.
- Moves: riser through "twist."; broken Roman standards (the eagle shape simplified, no real legion numbers) and shields scatter across the field on "crushed"; the label ARAUSIO, 105 BC sits low.
- SFX: riser on "twist."; impact on "crushed".
- Clutter risk: no bodies, no blood, no fighting figures: objects only, as A36 asked. In the stills "105 BC" is not highlighted although the draft lists it: the engine may match single words, so the builder should check the highlight lands (or use "105"). "The gold did him no good." is the hinge of the story: if the builder has room, the empty wagon from scene 5 can sit small at the field's edge on "gold" (visual only).

## Scene 8: Payoff (story, temple, bubble), about 7.1 s, 22 words
- On screen: Tally centre, confident; bubble grows to five lines ("...riches: he has the gold / of Tolosa."). In the 89.6 s still the last word "gold" renders smaller than the words before it, mid-reveal: the builder should check the finished frame. The `idea` bulb sits right under the bubble's bottom edge in both stills (same fault as the Tut draft): drop the emote.
- Moves: a FINED 15,000 stamp lands on the bubble's left on "fined"; a small boat slips off toward "EXILE: SMYRNA" on "exile."; on "Tolosa." the stone tablet from the hook carves AURUM TOLOSANUM, with "He has the gold of Tolosa" under it.
- SFX: coin on "fined"; whoosh on "exile."; ding on "Tolosa.".
- Clutter risk: three props plus a five-line bubble is too much for a 1080 wide frame. Show them one at a time: stamp, then boat (stamp fades), then tablet (boat gone). The tablet goes low left, beside Tally, under the bubble tail, never over the bubble. A coin on "fined" sounds like money paid; the fine was never collected (source note). An impact or a stamp thud fits better and keeps the coin for the end card.
- The red temple setting (columns, candles) reads as a shrine, not Rome. Plain white marble columns on warm stone fit a Roman saying.

## Scene 9: End card, about 2.3 s, 7 words
- Clean in the stills. End line "The gold of Tolosa was never found" fits on two lines. No SFX in the draft: add coin on "Tally." and coin on "golden." as recent reels have. Hold about 1.5 s after "golden." so the line can be read.

## Notes for the builder, A38 and A39 (no change asked)
- Engine: scenes 3 to 7, the hook wagon and the scene 8 tablet need the new type and props above. The cards pass check.py, but they are what makes the middle a slideshow.
- Total about 51 s now, about 49 s after the scene 4 cut: inside 38 to 60.
- Data for whoever picks the slot: #116 (YT 777) opened with a true money number in the first line; this hook has none. "Fifteen thousand talents of gold vanished on a Roman road" would be the same shape, but the 15,000 is one writer's figure for gold and silver together, so any such change is A38's and A39's call against the sources, not mine.
