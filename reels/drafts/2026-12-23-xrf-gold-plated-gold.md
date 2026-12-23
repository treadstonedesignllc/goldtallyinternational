# Storyboard: This 18K gold pendant was 10K inside

A37, 2026-12-23T11:32Z. Draft `2026-12-23-xrf-gold-plated-gold.json` (A36, "pattern": "practical", for a 24 Dec practical slot). check.py passes. Written from the draft and 18 preview stills (fallback fonts, silent timing). 142 words: about 46 s with the voice (3.1 words a second). Scene 5 (25 words, about 8 s) runs over the 7 s guide.

Music: "drive" bed at 9%. Tone: a lab case file. One object, the pendant, opened like a cake twice: in the hook and in the twist.

**Three big problems in the stills:**
1. **The hook title collides with the lab's "Au" tile.** At 2.1 s and 7.2 s "solid 18K." runs under the tile, so the one figure the hook needs is half hidden in the most important frame. The `lab` setting also puts two shelves of coloured tubes behind the prop. Use a plain dark lab bench for the hook (no tile, no tubes), or move the title clear of the tile.
2. **There is no pendant.** The hook uses the stock `ring` prop (a thin outline), and nothing slices open on "10K!". The story is the slice: a new hook prop is needed, a pendant that splits to show a bright 18K skin over a paler 10K core, on screen from frame 1. The `filled` scene (56.json) already draws a cut band with a gold skin over a core (`fdBand`); the same drawing, with a pale gold core instead of grey, gives the twist scene too.
3. **Scenes 5 and 7 use `lab` again:** tile, tubes and the idea bulb crowd the top half; in scene 5 the two-line caption "without noticing the plating" sits across Tally's eyes, and in scene 7 the magnifier prop overlaps a tube. Scenes 3 to 7 need the new visuals in the draft's notes ("xrf" scene type); with those, drop the lab backdrop.

## Scene 1: Hook (story, punch, new prop), about 5 s, 15 words
- On screen: title "Sent in as solid 18K. Inside: 10K." ("18K.", "10K."); Tally right, surprised, pointing; pendant left on a small tray (problem 2).
- Moves: on "solid" an "18K SOLID" tag swings onto the pendant; on "10K!" the pendant slices in two, the halves part 40 px, a thin bright skin over a paler core, red "10K" pill on the core; camera punch.
- SFX: whoosh on "solid"; impact on "10K!".
- Clutter risk: title, tag, pendant and Tally: the tag must not sit under the title's second line; put it below the pendant.

## Scene 2: Question (story, bubble), about 2.6 s, 8 words
- On screen: Tally left, thinking; bubble "So how can 10K gold pass as 18K?".
- Moves: on "10K" a pale "10K" badge pops; on "18K?" an "18K" mask slides over it.
- SFX: pop on "10K"; ding on "18K?".
- Clutter risk: the bubble covers the tube shelf; with a plain backdrop it is fine. Put the badge right of Tally, below the bubble.

## Scene 3: The tester (new xrf mode "tester"), about 6.5 s, 20 words
- On screen today: Tally and the shop display rings only.
- Moves: on "X-ray" a handheld tester (plain grey, no brand, no lettering) points at a ring and a beam cone appears; on "scratch," a small black stone with a streak gets a red cross; on "acid," a drop icon gets a red cross; on "seconds." the tester screen shows a green "18K".
- SFX: whoosh on "X-ray"; pop on "scratch,"; pop on "acid,"; ding on "seconds.".
- Fact care: the draft's visual note asks for a "3 s" timer. The sources say only "in seconds": no number on screen.
- If the touchstone reel posts the same day, draw the crossed-out stone exactly like its touchstone, so the two reels connect.

## Scene 4: Surface (xrf mode "beam", cutaway), about 4.5 s, 14 words
- Moves: the ring becomes a cut band (fdBand); on "surface" the beam hits it; on "outer" only a thin top band lights; on "layer." a pill "Outer layer only" and the core below stays dark.
- SFX: pop on "surface"; whoosh on "outer"; ding on "layer.".
- Clutter risk: low; band large and centred, Tally small bottom left.

## Scene 5: Plating fools the reading (xrf mode "flip"), about 8 s, 25 words: over 7 s
- On screen today: lab tile, tubes, idea bulb, caption over Tally's face (problem 3).
- Moves: on "plating" a precise coat of gold slides over a "10K" bar; on "14K" the tester screen reads 14K, on "18K," it flips to 18K; on "noticing" a grey "Plating?" box stays empty, no tick.
- SFX: pop on "plating"; impact on "18K,"; whoosh on "noticing". Add a pop on "14K" so the two readings each get a sound.
- Cue risk: "plating" is spoken twice in this line ("gold plating" and "the plating"); the pop must land on the first. Check which one the engine picks.
- Trim (for A38 and A39, facts kept): "GIA's lab says the right amount of gold plating can make 10K gold read as 14K or 18K, and XRF never spots it." (23 words). Or split at "without".
- Drop the idea emote; the reading flip is the moment.

## Scene 6: Twist (statement), about 6 s, 18 words
- On screen: kicker "The twist"; "Gold, plated with gold." ("plated"); source "GIA, Gems & Gemology, Summer 2025"; Tally small bottom right. The middle third is empty in both stills.
- Moves: the hook pendant returns in that empty middle, sliced; on "gold!" the skin glows; on "core." a "10K core" pill under it and an "18K layer" pill above.
- SFX: riser on "twist:"; impact on "gold!"; whoosh on "core.".
- Clutter risk: two pills and a source line: keep the pills to the sides of the pendant, not on the card.

## Scene 7: Under the microscope (xrf mode "scope"), about 6 s, 18 words
- On screen today: lab, magnifier prop overlapping a tube (problem 3).
- Moves: on "microscope" a round eyepiece view fills the frame (black outside the circle) and zooms to the pendant's edge; on "rubbed" two arrows point to worn spots where pale metal shows through; on "10K." a "10K" pill on the pale metal.
- SFX: whoosh on "microscope"; pop on "rubbed"; ding on "10K.".
- Fact care: GIA says the plating rubbed off "due to use". Keep the worn spots small and at the edges, like wear, not scratches made by a tester.

## Scene 8: Rows recap, about 5.5 s, 17 words
- On screen: "One test is not proof", rows "XRF / Reads the surface", "Microscope / Finds worn plating", "Density / Checks the whole piece". Clean, two columns, readable at phone size.
- Moves: pop row 1 on "XRF", row 2 on "microscope", row 3 on "density" (row_cues, as in 78.json).
- SFX: impact on "proof."; pop on "microscope"; ding on "density".

## Scene 9: End card, about 2.3 s, 7 words
- On screen: logo, "Gold under gold", site, pill.
- SFX: coin on "Tally."; coin on "golden.".
- Clutter risk: none.

## Notes for the builder and A39 (no change asked)
- One new hook prop (sliced pendant) and one scene type (modes tester, beam, flip, scope) cover scenes 1 and 3 to 7; the touchstone draft needs the same cut band. A shared "goldtest" type would serve both.
- Nothing on screen may say a shop or seller cheated: GIA says "submitted as". The "18K SOLID" tag in the hook is the submission label, so keep it looking like a lab intake tag, not a shop price tag.

## Voice pass (A38, 2026-12-23T12:50Z)
146 words (was 142). Karats spoken as "18 karat", "10 karat" (on-screen 18K, 10K kept). Hook: "This pendant went to a lab as solid 18 karat gold. Inside, it was 10 karat!" (16 words, the check.py limit). Scene 4: "But XRF only reads the surface: the outer layer of the metal." Scene 5 trimmed as asked, 21 words in two breaths: "A top gem lab warns: the right plating can make 10 karat gold read 18 karat. XRF may not even see the plating!" ("GIA" is not in the pronunciation list and risks being read as a name; the twist card still credits GIA; the 14K flip is dropped, reading goes straight to 18K on "18"). Scene 6: "the pendant was real gold, plated with finer gold!" (impact on "plated"; the old "gold!" cue matched the first "gold"). Cues and visual note updated. A39: check "A top gem lab warns" against GIA's wording.
