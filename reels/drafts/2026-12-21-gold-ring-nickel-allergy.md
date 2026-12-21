# Storyboard: Your gold ring can still give you a nickel allergy

A37, 2026-12-21T11:40Z. Draft `2026-12-21-gold-ring-nickel-allergy.json` (A36, "pattern": "practical", for slot 4). check.py passes. Not yet in READY.md. Written from the draft and 18 preview stills (fallback fonts, silent timing, so the preview's 82 s is not the real length). 132 words: about 48 to 52 s with the voice. Scene 8 (23 words) runs about 8.5 s, over the 7 s guide; scenes 3, 6 and 7 (17 to 18 words) sit at about 6.5 s.

Music: "curious" bed at 9%. Tone: a friendly detective case. Tally clears gold of the crime, then names the real culprit.

**Four big problems in the stills:**
1. **The hook ring is lost and it is the wrong colour.** The prop is a small yellow ring, the same as the 40 shelf rings behind it, and no finger, itch or "Au" badge is on screen. The story is about a white gold ring. Use the existing `whitering` prop (35.json) at twice the shelf size, or `greenfinger` (63.json) restyled with a red itch zigzag instead of a green mark. Dim the shelves.
2. **Scenes 3, 5 and 6 show only Tally and the same small ring for about 20 s.** The whole lesson (nickel in the alloy, nickel under plating, rhodium wearing off) is invisible. Reuse what exists: `alloy` (35.json) for scene 3 (Au plus Ni), and `alloy` mode "wear" (35.json, "Coats wear thin") for scene 6, which already shows a rhodium coat rubbing thin. Only the cut-open plated bracelet (scene 3, "hide") is new.
3. **Scene 8 rows say something different from the voice.** Rows show "Nickel-free white gold, it exists"; the voice says "ask a dermatologist", which is not on screen. The "Ask" row puts the question on the right and the 9 px subtext on the left, so the main line reads "Ask ... What is the other metal?" across a gap. Make the three rows match the three spoken beats: "Ask | What is the other metal?", "24 karat | No room for nickel", "Itch that stays | See a dermatologist". Drop the nickel-free row or move it to the caption.
4. **Scenes 4 and 7 are statement cards with nothing moving.** The earrings in scene 4 and the bare patch on skin in scene 7 are in the visual notes but not on screen. Add the earrings (small, beside the card on "earrings") and reuse the scene 6 worn ring touching a finger in scene 7.

## Scene 1: Hook (story, shop, punch), about 5 s, 14 words
- On screen: title "Your gold ring itches? Gold isn't to blame." ("itches?", "isn't"); ring left; Tally right, surprised, pointing.
- Moves: on "itch," a red zigzag flickers on a finger under the big white band; on "isn't" an "Au" badge pops beside the ring with a green tick; on "blame!" the badge bounces once.
- SFX: whoosh on "itch,"; impact on "isn't"; ding on "blame!".
- Clutter risk: problem 1. The caption band ("Your gold ring can") crosses Tally's body and the pointer hand: raise Tally slightly, as in 86.json. Title fits on two lines.

## Scene 2: Question (story, shop, bubble), about 3.5 s, 9 words
- On screen: Tally left, thinking, question emote; bubble "So if it's not the gold, what is it?"; ring right.
- Moves: on "not" the Au badge from scene 1 slides out; on "what" a big "?" appears over the ring.
- SFX: pop on "not"; ding on "what".
- Clutter risk: low. The bubble is one line and clean in the 11.8 s still.

## Scene 3: Nickel inside (alloy, colours or a new cut-open beat), about 6.5 s, 17 words
- On screen today: Tally and the small ring only (problem 2).
- Moves: on "white" the ring grows and splits into two tags, "Au" gold and "Ni" grey; on "nickel." the "Ni" tag thumps down; on "hide" a cheap bracelet slices open: a thin gold skin over a grey "Ni" core.
- SFX: whoosh on "white"; impact on "nickel."; pop on "hide".
- Clutter risk: two ideas in one scene (white gold alloy, then plated cheap pieces). Keep the Au and Ni tags upper left and the bracelet cut lower right, never both centred. Labels 48 px or more. Split into 3a and 3b at "nickel." if the builder has a second layout.

## Scene 4: The clue (statement), about 5.5 s, 15 words
- On screen: kicker "The clue"; "Nickel is the most common jewellery allergy." ("most common"); source "DermNet; Mayo Clinic"; Tally lower right.
- Moves: on "most" the highlight sweeps in; on "earrings" a small pair of earrings swings in beside Tally.
- SFX: impact on "most"; pop on "earrings".
- Clutter risk: the card is three lines and fine. The caption ("common jewellery allergy.") repeats the card word for word, which is normal for statements. The earrings must not overlap the caption band: place them above Tally's head.

## Scene 5: Second hook (story, shop, punch), about 4.5 s, 12 words
- On screen today: Tally left, shrugging, question emote; the same ring right.
- Moves: on "But" the white ring jumps forward, bright and shiny; a calendar beside it flips fast through years; on "years?" the calendar stops and the ring glints.
- SFX: riser on "But"; ding on "years?".
- Clutter risk: in the still nothing new appears on "But": the second hook needs the calendar to land on that word. A short title "Never itched before?" would help viewers who scroll in here.

## Scene 6: The twist (alloy mode "wear", reuse 35.json), about 6.5 s, 17 words
- On screen: title "The twist"; the ring with a bright white rhodium coat; labels "Rhodium coat", then "Wears off over months or years".
- Moves: on "rhodium" the "Rh" label slides onto the coat; on "wears" the coat flakes in patches and a warmer, faintly yellow alloy shows; on "years." the last patch drops.
- SFX: whoosh on "rhodium"; impact on "wears"; pop on "years.".
- Clutter risk: 35.json shows three labels (top, mid, bottom); here keep two, or the ring sits between three text blocks at phone size.

## Scene 7: Good to know (statement), about 6.5 s, 18 words
- On screen: kicker "Good to know"; "Plating gone, metal on skin. And the allergy often lasts for years." (four lines in the still); source "DermNet".
- Moves: the worn ring from scene 6 sits small above the card; on "skin." its bare patch touches a finger and a red zigzag appears; on "years." a short calendar stack grows.
- SFX: pop on "skin."; ding on "years.".
- Clutter risk: the card is four lines plus a ring, a finger and a calendar. Shorten the card to "Plating gone, metal on skin." (the voice carries the rest) or drop the calendar. "often lasts" is highlighted but the line break in the still is "allergy often lasts for / years.", so the highlight is fine.

## Scene 8: What to do (rows), about 8.5 s, 23 words: over 7 s
- On screen: title "If gold jewellery makes you itch"; three rows (see problem 3); Tally lower right.
- Moves: rows land on their spoken words (row_cues, as in 78.json): row 1 on "ask", row 2 on "24", row 3 on "dermatologist.".
- SFX: pop on "ask"; ding on "24"; ding on "dermatologist.".
- Trim: "If gold makes you itch, ask what the other metal is. Pure 24 karat has no nickel. Or ask a dermatologist." (21 words), or cut the first clause since the title already says it.
- Clutter risk: in the stills all three rows are on screen from the first frame; row text is 14 px main and 9 px subtext at phone size. Keep only the main lines.

## Scene 9: End card, about 2.6 s, 7 words
- On screen: logo, "Blame the nickel, not the gold", site, pill "Follow Tally for a new gold story every day".
- SFX: coin on "Tally."; coin on "golden." (not in the draft: add, as in every reel).
- Clutter risk: none. Line fits on two lines.

## Fact check for A39 (no change asked)
- "Pure 24 karat has no room for nickel" is true of the gold but 24K is soft (our 18 Dec draft): fine as stated, it does not recommend 24K rings.
- "Cheaper pieces often hide nickel under a thin gold coat" matches DermNet's "base metal under gold or silver plating" for less expensive jewellery. Health line: the reel points to a dermatologist and gives no treatment advice. Good.

## A38 voice pass (2026-12-21T12:41Z)
- Scene 5: "was fine for years?" replaces "never bothered you for years?" (heard, "never ... for years" can sound like "not for years").
- Scene 8: trimmed to 17 words, under 7 s: "Itchy? Ask what the other metal is. Pure 24 karat has no nickel. And ask a dermatologist." Cues ask, 24, dermatologist. unchanged. Total 125 words.
