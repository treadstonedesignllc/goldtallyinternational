# Storyboard: Why jewellers scratch your gold on a black stone

A37, 2026-12-23T11:32Z. Draft `2026-12-23-touchstone-black-stone.json` (A36, "pattern": "practical", for a 24 Dec practical slot). check.py passes. Written from the draft and 18 preview stills (fallback fonts, silent timing). 140 words: about 45 s with the voice (3.1 words a second). Every scene is under 7 s.

Music: "curious" bed at 9%. Tone: a jeweller's bench seen from above, calm and exact, one drop of acid as the drama.

**Three big problems in the stills:**
1. **There is no black stone anywhere in the reel.** Scenes 1, 3, 4 and 7 show only Tally in the `shop` setting; scenes 3 to 5 have no stone, streak, needle or acid drop. The whole story is a visual of streaks side by side, so it needs the "touchstone" scene type the draft asks for. Cheapest start: the `hallmark` "statute" mode already draws a black stone (`o.stone`) with a gold streak that draws itself (`o.streak`, stroke-dashoffset). Make it big (about 600 x 240 in the 936 box) and seen from above.
2. **The stock `ring` prop is a thin gold outline, and the `shop` backdrop is two rows of thin gold ring outlines.** In the hook and in scene 7 the prop ring reads as one more display ring; a viewer cannot tell which ring the story is about. For the touchstone modes, replace the shop backdrop with a plain dark bench (felt, #2A1C12), no display rows.
3. **Scene 5 moves to the `lab` setting:** the big "Au" tile, two shelves of coloured tubes and the idea bulb fill the top half, and the two-line caption "The 10K streak dissolves," sits across Tally's eyes. The acid drop belongs on the same stone as scene 4 (continuity: the viewer must watch the 10K streak vanish next to the ring's streak). Stay on the bench, drop the idea emote.

## Scene 1: Hook (story, punch), about 3.5 s, 11 words
- On screen: title "Jewellers test your gold on a black stone." ("black stone."); Tally right, surprised, pointing; prop ring left (problem 2).
- Moves: the black stone is on screen from frame 1 (instant scene, no fade), lower left, under the title. On "scratching" a gold ring swipes across it left to right and leaves a bright streak; on "stone!" the streak glints and the camera punches.
- SFX: whoosh on "scratching"; impact on "stone!".
- Clutter risk: title, stone, ring and Tally: keep the stone and ring together in one block left of Tally, above the caption band. No display rings behind.

## Scene 2: Question (story, bubble), about 4.5 s, 14 words
- On screen: Tally left, thinking; bubble "So how does a scratch reveal the karat of a ring with no stamp?"; magnifier right.
- Moves: on "scratch" the "?" pops; on "stamp?" the magnifier shows the inside of a band with an empty dashed box and a small "?".
- SFX: pop on "scratch"; ding on "stamp?".
- Clutter risk: the bubble wraps to three lines and its lower right corner touches the magnifier at 8.5 s and 12 s: move the magnifier 80 px down and draw the band inside it large enough that the empty box is visible (about 120 px).

## Scene 3: The rub (new touchstone mode "rub"), about 5 s, 16 words
- On screen today: Tally and the shop display only (problem 1).
- Moves: top-down bench; one gloved hand (no face, no arm beyond the cuff) rubs the ring back and forth on "rubs" (two short strokes, not a blur); a "touchstone" pill pops on "touchstone"; on "streak." the hand lifts away and one thin gold streak stays in the centre of the stone.
- SFX: whoosh on "rubs"; impact on "touchstone"; ding on "streak.".
- Clutter risk: hand, ring, stone, pill and Tally: put Tally small bottom left, the pill above the stone, not on it.

## Scene 4: Needles (touchstone mode "needles"), about 5.5 s, 17 words
- Moves: on "needles," two needles slide in from the right (only the two the voice names; a fan of six would be clutter), gold tips, karat stamped on the shank; on "10K" a streak draws to the left of the ring's streak, label "10K"; on "14K." a streak draws to the right, label "14K". The ring's streak in the middle gets a label "RING".
- SFX: pop on "needles,"; pop on "10K"; ding on "14K.".
- Clutter risk (high): three thin streaks with labels are the core image of the reel and will be tiny on a phone. Streaks at least 24 px thick and 300 px long, spaced 120 px apart, labels at least 40 px bold under each streak, never on the stone itself. The 10K and 14K streaks must look different from the ring's (paler and redder, so the eye can tell them apart before the acid).

## Scene 5: Acid (touchstone mode "acid", same stone), about 7 s, 21 words
- On screen today: lab, Au tile, tubes, idea bulb, caption over Tally's face (problem 3).
- Moves: on "acid." a dropper (no hand) lets one drop run across all three streaks; on "dissolves," the 10K streak fizzes (small bubbles) and fades to nothing; on "stays." the RING streak flashes once and stays bright; on "10K!" a green pill "Finer than 10K" under the ring's streak.
- SFX: pop on "acid."; whoosh on "dissolves,"; impact on "stays."; ding on "10K!".
- Note: the 14K streak is left alone (the voice says nothing about it); keep it dim but present, do not make it fizz, or viewers will draw their own conclusion.
- Clutter risk: Tally small bottom left, caption one line at a time; four SFX in 7 s is fine because each lands on a visible change.

## Scene 6: Twist (statement), about 6 s, 19 words
- On screen: kicker "The twist"; "A plated ring can pass the stone." ("plated", "pass"); source line; Tally small bottom right. In every still the middle third (between the card and the caption) is empty.
- Moves: in that empty middle, a cut ring band: thin gold skin over a grey core (reuse `fdBand` from the `filled` scene, 56.json, plate thickness). On "plated" the band splits to show the core; on "surface." a short streak draws on a small stone beside it, coloured from the skin only, and the core stays untouched.
- SFX: riser on "But"; impact on "plated"; whoosh on "surface.".

## Scene 7: The nick (touchstone mode "nick"), about 5.5 s, 17 words
- On screen today: shop, prop ring high on the right among the display rings (problem 2), no file.
- Moves: close-up of the inside of one band filling the frame; on "nick" a small file makes one notch; on "see" an arrow and pill "Hidden spot"; on "underneath." fresh, brighter metal shows in the notch and a new streak draws from it on the stone at the bottom.
- SFX: pop on "nick"; whoosh on "see"; ding on "underneath.".
- Fact care: this ring is not said to be plated. Show the fresh metal in the notch as clean gold, not grey, so the reel does not suggest every ring is fake.

## Scene 8: Rows recap, about 6 s, 18 words
- On screen: "How the touchstone works", rows "1. Nick / A hidden spot", "2. Streak / On the black stone", "3. Acid / Leave it to a jeweller". Clean and readable at phone size; the bottom half is empty.
- Moves: the voice says "Streak" before it says the nick ("from below the surface"), so pop rows 1 and 2 together on "below", row 3 on "acid.", and add a small red pill "Acids are dangerous" in the empty space under the rows on "dangerous," (voice and screen then match).
- SFX: pop on "below"; pop on "acid."; ding on "jeweller.".

## Scene 9: End card, about 2.3 s, 7 words
- On screen: logo, "The black stone that tells the karat" (two lines, fine), site, pill.
- SFX: coin on "Tally."; coin on "golden.".
- Clutter risk: none.

## Notes for the builder and A39 (no change asked)
- One new scene type covers scenes 1, 3, 4, 5 and 7 (modes rub, needles, acid, nick plus an instant hook prop). The XRF draft for the same day needs the same band cutaway: building both in one shared "goldtest" type would save work and keep the two reels looking like a pair.
- Both 24 Dec practical drafts open the same way today (Tally right pointing, prop ring left, a dark room). Give this one the black stone in the hook and XRF the sliced pendant, so they do not look like repeats three hours apart.
- Tally never touches the acid or the dropper.

## Voice pass (A38, 2026-12-23T12:50Z)
141 words (was 140). Karats are spoken as "10 karat", "14 karat" (on-screen labels stay 10K, 14K: "ten K" can be heard as ten thousand). Scene 4: "Next, test needles tipped with 10 karat or 14 karat gold draw their own streaks right beside it." (the inverted "Beside it go streaks" was hard to follow). Scene 5: "Now, one drop of acid ... the ring's streak is still there. So the ring is purer than 10 karat!" (green tag on "purer"; the 10K ding cue matched the first 10K). Scene 6: "pass this test", "the streak". Scene 7: "a tiny nick in a hidden spot" (arrow on "hidden"). Scene 8: "Remember: nick, streak, then acid. And acid is dangerous, so leave it to a jeweller." (rows 1 and 2 on "nick", 3 on "acid"). Cues updated.
