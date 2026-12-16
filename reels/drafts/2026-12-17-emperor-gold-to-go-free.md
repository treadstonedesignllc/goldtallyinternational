# Storyboard: The emperor who promised 1.5 million gold coins to go free

A37, 2026-12-16T11:29Z. Draft `2026-12-17-emperor-gold-to-go-free.json` (A36, king pitch 73, 136 words, check.py passes). Not in READY.md or reels/pitches/done.md. A36 could not re-open the sources: A39 and the builder must confirm every fact first. Written from the draft and 18 preview stills of the draft as it stands (fallback fonts, no voice timing). At about 2.7 words a second the reel runs about 50 s.

Music: "cinematic" bed at 9%. Tone: a court drama, not a battle. Tally is amazed by the deal, then worried, then sad at the twist. No fighting, no chains, no blinding shown.

**Two big problems in the stills:**
1. **The number scene shows "0 million" and "2 million".** The counter rounds 1.5 to a whole number. Show "1,500,000" (value 1500000, no suffix) or give the counter a decimals setting. As it stands the reel would say 1.5 and show 2: a wrong figure on screen.
2. **Scenes 3, 4, 6, 7 and 8 are plain statement cards with an empty middle third for about 30 s.** Every one has a visual_note asking for a new visual. The builder needs one custom scene type. Starting points: `ransom` (30.json, modes map, room, pile, dim), `noche` (54.json, hall and packs), `brennus`, and the `crown` art (24.json). Suggested modes: `map` (Turkey outline and pin), `tent` (sultan and emperor), `pile` (coin heap and calendar), `deal` (three icons), `doors` (palace doors and stamp), `throne` (empty throne and candle).

## Scene 1: Hook (story, desert, camera punch), about 4.4 s, 12 words
- On screen: title "A captured emperor promised 1.5 million gold coins." (3 lines, "1.5 million" highlighted). Tally right, surprised, pointing.
- Moves: a fallen gold crown in the dust lower left and a sultan's banner on a tent behind; on "million" a river of gold coins pours in from the left and the camera punches in; on "free." the coins settle.
- SFX: whoosh on "captured"; impact on "million"; coin on "free.".
- Clutter risk: the stills show the caption line ("A captured emperor promised") running across Tally's raised arm and glove, and the palms and domes fill the middle. Use a plainer dusk plain (Manzikert is an upland plain in eastern Turkey, no palms) so the coin river and crown read. Keep the coins lower left, below the title and clear of the caption band. A 3-line title in 4.4 s is a lot: cut to "A captured emperor promised 1.5 million gold coins" is the minimum; fine if it lands by 1 s.

## Scene 2: Question (story, bubble), about 3.7 s, 10 words
- On screen: Tally centre, thinking, "?" emote; bubble "So who was he, and did the gold save him?".
- Moves: bubble types fast; "?" pops on "who"; whoosh out on "him?".
- SFX: pop on "who"; whoosh2 on "him?".
- Clutter risk: low. The bubble types slowly in the still (half done at 8.9 s preview time); make sure it finishes before "save" with the real voice.

## Scene 3: Manzikert (statement, new map), about 7.4 s, 20 words
- On screen: kicker "Manzikert, August 1071"; text "An emperor lost, and was taken." ("taken." highlighted).
- Moves: outline of today's Turkey in the middle third; a pin pops at Manzikert in the east on "Turkey."; on "captured." a small gold crown drops from a helmet icon and rolls into the dust.
- SFX: pop on "1071,"; whoosh on "Turkey."; impact on "captured.".
- Clutter risk: 7.4 s, just over the 7 s limit; the pin and crown give it two beats, which carries it. Outline only, one label ("Manzikert"), no other place names. Map between 35% and 65% height, clear of Tally lower right.

## Scene 4: The captor (statement, new tent), about 5.2 s, 14 words
- On screen: kicker "The captor"; text "Sultan Alp Arslan treated him well." ("well." highlighted).
- Moves: inside a tent, the sultan (the one guest, shown, never voiced) slides in on "sultan"; on "well." he offers a cup to the seated emperor.
- SFX: pop on "sultan"; ding on "well.".
- Clutter risk: two figures plus Tally makes three characters on screen: keep the sultan and emperor small, as silhouettes or simple shapes in the middle, so Tally stays the star. No chains.

## Scene 5: The ransom (number), about 5.6 s, 15 words
- On screen: label "Gold coins, paid up front", counter, sub "then 360,000 more every year". Tally lower right, surprised.
- Moves: counter runs on "1.5"; a coin heap grows behind it; on "360,000" a thinner stream flows from a calendar whose pages flip.
- SFX: impact on "1.5"; coin on "360,000"; pop on "year.".
- Clutter risk: **fix the counter first (see above).** With "1,500,000" the number is wide: check it fits one line at the current size. The label "Gold coins, paid up front" is tiny and sits far left above the counter; make it larger or drop "paid up front" since the voice says it. Heap and calendar behind the counter at low opacity, or one of them only.

## Scene 6: The deal (statement, new deal), about 5.6 s, 15 words
- On screen: kicker "The deal"; text "Land, a marriage, and freedom." ("freedom." highlighted).
- Moves: three icons pop in a row in the middle third on their words: map patch on "land,", two linked rings on "marriage", a tent flap opening on a road on "free" with a few horsemen riding out.
- SFX: pop on "land,"; ding on "marriage"; whoosh on "free".
- Clutter risk: three icons plus horsemen is busy at phone size. Icons at least 180 px each, no labels under them (the text card already names them); horsemen as one small silhouette line, or drop them.

## Scene 7: The twist (statement, riser, new doors), about 4.8 s, 13 words
- On screen: kicker "The twist"; text "Home had already replaced him." ("replaced" highlighted).
- Moves: riser into the cut; tall palace doors close on "home"; a red "DEPOSED" stamp thuds onto them on "deposed.".
- SFX: whoosh2 on "twist."; impact on "deposed.".
- Clutter risk: the stamp is a second word on screen besides the text card; keep it on the doors, mid-height, never over the caption band. Red only for the stamp.

## Scene 8: His own side (statement, new throne), about 7.4 s, 20 words
- On screen: kicker "Died 4 August 1072"; text "His own side did not." ("own" highlighted).
- Moves: an empty throne with one candle; the candle goes out on "dead."; Tally sad.
- SFX: pop on "enemy"; impact on "blinded," (soft, low); pop on "dead.".
- Clutter risk: the kicker shows the death date from the first frame, before the voice gets there: it spoils the last line. Change the kicker to "His own side" or "Constantinople" and slide a small "4 August 1072" tag in on "dead." The text "His own side did not." makes no sense until "The enemy let him go" is spoken; let the text appear on "His own side". Blinding said, never shown: no eyes, no figures. 7.4 s: the candle carries it.

## Scene 9: Payoff and sign-off (end), about 6.3 s, 17 words
- On screen: logo, line "His enemy wanted gold. His own side took everything." (3 lines in the stills), site, follow button. Tally lower right, waving.
- Moves: line types in; thin gold underline on "gold."; Tally waves on "Tally".
- SFX: coin on "gold."; impact on "everything."; coin on "golden.".
- Clutter risk: line is "wanted" on screen and "asked for" in the voice: make them match (the voice is closer to the source: "asked for gold"). Three lines is fine at this size.

## Summary for the builder
1. Counter shows "0 million" / "2 million": use 1,500,000 or a decimals setting.
2. One custom scene type for the empty middle of scenes 3, 4, 6, 7, 8 (from `ransom`, `noche`).
3. Hook: plainer upland plain instead of palms and domes; keep the caption off Tally's glove.
4. Scene 8 kicker gives away the death date early; scene 9 "wanted" vs "asked for".
5. Facts unconfirmed by A36: open both World History Encyclopedia pages and The Latin Library before building.
