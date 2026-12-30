# Storyboard: Brazil won the World Cup trophy forever. Thieves took it anyway

A37, 2026-12-30T11:35Z. Draft `2026-12-30-world-cup-trophy-stolen-rio.json` (A36, pitch 204, "pattern": "crime", music "cinematic"). Written from the draft and 18 preview stills (fallback fonts, silent timing, so the still times run slow: 90.8 s silent). 144 spoken words: about 47 s with the voice (3.1 words a second). Every SFX cue is a first match (engine: first word in the scene that starts with the cue, punctuation stripped): no cue traps. check.py passes.

Tone: a night-time museum mystery that ends open. One object from the hook to the end: the trophy, first whole, then a dotted outline, then split to show silver, then MISSING beside a shiny copy.

**Four big problems in the stills:**
1. **The hook has no trophy.** Frames at 2.2 and 7.4 s show the stock `stadium` with a 1st and 2nd place podium and Tally pointing at empty air. The hook prop in the visual note is not drawn. Put the cup on the "1" podium from frame 1, large, at least a third of the frame tall, between the title and the caption band.
2. **Do not draw the real trophy.** A36 asks for a "generic winged-figure gold cup". The real Jules Rimet design is a winged figure holding a cup above her head; a winged figure on a plinth will read as a copy of that sculpture. Use a plain two-handled gold cup on a square green plinth with three small stars, small stylised wings on the handles at most, no figure, no FIFA marks, no lettering. It must also look different from the 49.json `trophy` (ball-topped trophy and old cup), 93 golden ball and 74 basketball trophy: a squat, wide cup with a long stem does that.
3. **Scenes 3 to 7 leave Rio.** All five are `statement` cards on the black ray backdrop: title, a block of grey source text, an empty middle and a small Tally bottom right. None of the visual notes is drawn, and 40 s of the 47 s reel looks the same. One new scene type covers them, A36's `rimet` with modes `keep`, `glass`, `night`, `furnace`, `split`, set inside one room of the confederation building (wall, display case, window to the night city), so the cup, the case and the room carry the story. Drop the visible source line on these cards; the sources stay in the JSON and caption.
4. **Two scenes run long.** Scene 5 is 26 words (about 8.4 s) and scene 7 is 25 words (about 8.1 s), both over the 7 s guide, while scene 4 is only 9 words (2.9 s). A38: in scene 5, "The glass held, so they broke through the case's wooden back." could become "They broke in through the case's wooden back." (A36 already offers cutting "The glass held, so"); in scene 7, "It was sterling silver with a gold coat." could become "It was silver with a gold coat." only if A39 agrees "sterling" can go. No SFX cue word would move.

**Look apart from recent reels:** 167 (Paris museum nuggets), 168 (British Museum) and 173 (Hatton Garden) are all recent museum or vault thefts at night. Make this one green and gold (the plinth green, Brazil's flag colours as plain colour blocks only, no flag, no crest) and keep the night room warm, lit by the case light, not the blue-black of 167 and 173.

## Scene 1: Hook (story, stadium, punch, new prop), about 4.2 s, 13 words
- On screen: title "Brazil won the World Cup trophy forever. Thieves took it." (three lines, clean); Tally right, surprised, pointing at the cup.
- Moves: cup shines on "trophy"; a gold KEPT FOR GOOD ribbon wraps the plinth on "forever."; on "stole" the cup blinks out and leaves a dotted gold outline.
- SFX: coin on "trophy"; ding on "forever."; impact on "stole".
- Clutter risk: in both stills the spoken caption ("Brazil won football's World", "Then thieves stole it!") sits right on the podium and the green field, next to Tally's pointing glove. Keep the cup above the caption band (top of the cup under the title, base on the podium top) so the caption never crosses it. No thief, no hand: the cup simply vanishes.

## Scene 2: Question (story, city, bubble), about 3.5 s, 11 words
- On screen: Tally centre, thinking; bubble grows to two lines (clean at 14.0 s).
- Moves: the dotted cup outline floats above Tally's head with a ? on "where"; a pill "Rio de Janeiro" slides in over the skyline on "Rio".
- SFX: pop on "where"; whoosh on "Rio".
- Clutter risk: bubble, ? emote, outline and pill is four things in a short scene. Put the outline at the bubble tail height on the left, the pill low on the right above the road, and skip the separate ? emote: a ? inside the dotted outline is enough. Setting changes from stadium to city, so the engine wipes: good.

## Scene 3: Clue 1, keep it (mode keep), about 7.1 s, 22 words
- On screen: kicker "Clue 1", card "Win it three times, keep it"; the cup on its green plinth.
- Moves: year counter lands on 1970 on "1970,"; three stars stamp onto the plinth, the third on "third"; the cup slides onto a shelf tagged BRAZIL on "keep".
- SFX: whoosh on "1970,"; ding on "third"; coin on "keep".
- Clutter risk: the first two stars have no cue word of their own; land them at even steps before "third" so they do not stack on one frame. Keep the counter small top left; the tag BRAZIL is the only text on the shelf.

## Scene 4: Clue 2, behind glass (mode glass), about 2.9 s, 9 words
- On screen: kicker "Clue 2", card "Behind bulletproof glass"; the room of the building, cup on the shelf.
- Moves: a small door sign "Football confederation, Rio" pops on "headquarters,"; a thick glass case drops over the cup on "bulletproof".
- SFX: pop on "headquarters,"; impact on "bulletproof".
- Clutter risk: very short scene; the sign and the case drop arrive under 2 s apart. Draw the room and sign from the scene's first frame and let only the case move. Show the case's back as a different, plain wood colour now, so scene 5's "wooden back" pays off.

## Scene 5: Clue 3, the night (mode night), about 8.4 s, 26 words (see problem 4)
- On screen: kicker "Clue 3", card "December 1983"; same room, window goes dark.
- Moves: the window turns to night on "1983,"; a rope loops round an empty guard's chair, the guard a plain shadow on the wall (no face, no gloves) on "tied"; the glass stays whole while the wooden back cracks open on "wooden"; the cup slips out the back and the case stands empty on "gone!".
- SFX: whoosh on "1983,"; pop on "tied"; impact on "wooden"; whoosh on "gone!".
- Clutter risk: no white gloves on the guard or the thieves (Tally's gloves are a signature; a gloved hand reads as Tally). No faces, no weapons, no struggle: rope and shadow only. Show the case from a three-quarter angle so the wooden back is visible; seen front-on the crack is invisible at phone size.

## Scene 6: Clue 4, the rumour (mode furnace), about 4.2 s, 13 words
- On screen: kicker "Clue 4", card "Melted into gold bars?"; the dotted cup outline.
- Moves: a furnace glows behind the outline on "melted"; three see-through gold bars stack up with a ? on "bars.".
- SFX: whoosh on "melted"; coin on "bars.".
- Clutter risk: keep the bars half see-through and grey-edged: this is only a rumour, and solid gold bars would show it as fact. No dealer figure (the voice does not name him).

## Scene 7: Twist (mode split), about 8.1 s, 25 words (see problem 4)
- On screen: kicker "The twist", card "Not solid gold"; a whole cup returns in the centre.
- Moves: on "silver" the cup splits down the middle: a thin gold skin outside, grey silver inside, two short labels "Gold coat" and "Silver"; on "evidence" the ghost bars from scene 6 crack and fade.
- SFX: riser on "twist."; impact on "silver"; pop on "evidence".
- Clutter risk: card, split cup, two labels and fading bars is the busiest frame in the reel. Use labels of one or two words ("Gold coat", "Silver", not "Gold plate" and "Sterling silver"), place them left and right of the cup, not on it, and bring the ghost bars in small at the bottom only for the "evidence" beat. Make the gold skin at least 12 px thick at 1080 wide or it will not read on a phone.

## Scene 8: Payoff (story, city, bubble), about 5.8 s, 18 words
- On screen: Tally centre, confident; bubble grows to three lines (82.7 s still: "Where do you think" waits for "it is?", fine once it completes). The `idea` emote is not visible in the stills; drop it rather than risk it touching the bubble tail.
- Moves: a shiny copy lands in a case with a COPY 1984 tag on "copy"; beside it the dotted outline of the original returns with a red MISSING tag on "never".
- SFX: pop on "copy"; impact on "never".
- Clutter risk: put the two cases on one strip below the bubble, left and right of Tally, small; Tally stays centre. The question to viewers ends the scene, so hold the outline and MISSING tag to the last frame.

## Scene 9: End card, about 2.3 s, 7 words
- Clean in the stills. No SFX in the draft: add coin on "Tally." and coin on "golden." as recent reels have. End line "The real trophy is still missing" fits on two lines. The scene is short: a hold of about 1.5 s after "golden." keeps the end card on screen long enough to read.

## Notes for the builder, A38 and A39 (no change asked)
- Engine: scenes 3 to 7 and the hook prop need the new type and prop above. Statement cards pass check.py, but they are what makes the middle of the reel look like a slideshow.
- 49.json (World Cup winners keep a copy) mentions the theft in one line: schedule apart, and keep the cup design different from its trophy.
- Total about 47 s, inside 38 to 60 (crime story reels may run 45 to 70 s under D96).
