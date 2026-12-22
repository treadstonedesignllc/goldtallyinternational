# Storyboard: A man stole the Crown Jewels, and the King rewarded him (part 1)

A37, 2026-12-22T11:30Z. Draft `2026-12-22-crown-jewels-blood-part-1.json` (A36, "pattern": "two-part", slot 6). check.py passes. Not yet in READY.md. Written from the draft and 18 preview stills (fallback fonts, silent timing). 147 words: about 55 to 58 s with the voice. Scene 7 (25 words, about 9.5 s) and scene 8 (21 words, about 8 s) run over the 7 s guide; scene 3 (20 words) is at the edge.

Music: "drive" bed at 9%. Tone: a heist caper, quick and a little comic, never violent.

**Three big problems in the stills:**
1. **The hook shows no crown.** The `vault` setting gives a round safe door and stacks of bars: it reads as a bank, and "Crown Jewels" has nothing to point at. Build one prop: a jewelled gold crown on a red cushion behind bars (the visual_note). `hcrown` (98.json) has a crown with a glow cue, but it is Hungary's crown with the bent cross; do not reuse it as is, or viewers of reel 98 see the same crown in a different story. A new simple crown (arches, a cross on top, red and blue stones) is worth building: part 2 needs it flattened, so it serves both reels.
2. **Six statement cards in a row (scenes 3 to 8, about 45 s).** Every frame from 16 s to 82 s is a dark card with Tally small in the corner. This is the fourth two-part story with the same problem (Brink's-Mat, Troy). A crown, a gate and four silhouettes are enough for a whole heist; reuse what exists: `brinksmat` "van" and "where" (96.json) for the run and the cliffhanger, `troy` "bunker" (105.json) round safe for the Jewel House door, `heathrow` with `lit: true` for the 7 am arrival.
3. **The guest rule.** Blood is the one guest. The keeper, the nephew and the two other men must be silhouettes or objects (keys, hats), never faces. The draft already says so; the builder should hold it in scenes 3 to 8.

## Scene 1: Hook (story, vault, punch), about 4.5 s, 12 words
- On screen: title "A man stole the Crown Jewels. The King rewarded him." ("Crown", "Jewels.", "rewarded"); Tally right, surprised, pointing; crown on cushion behind bars left (problem 1).
- Moves: on "Crown" the crown glows; on "stole" a cartoon gloved hand (not Tally's) snatches it and the cushion is empty; on "rewarded" a red wax royal seal thumps onto the frame.
- SFX: whoosh on "Crown"; impact on "stole"; ding on "rewarded".
- Clutter risk: the title is three lines and the bar stacks fill the left; hide the bars, the crown is the only prop. The voice says "stole" before "Crown", so the impact lands first and the glow after: show the crown glowing from frame 1, then snatch it on "stole".

## Scene 2: Question (story, bubble), about 4 s, 11 words
- On screen: Tally centre, thinking; bubble "How do you rob the Tower of London? Meet Thomas Blood."
- Moves: on "How" the "?" pops; on "Blood." the guest steps in at the edge: black parson's hat, white collar, a sly grin.
- SFX: pop on "How"; whoosh2 on "Blood.".
- Clutter risk: the bubble is two lines and overlaps the safe door; drop the vault props here and let Blood's entrance be the only movement.

## Scene 3: The disguise (replace the card), about 7.5 s, 20 words: at the edge
- On screen today: statement "Dressed as a parson, he befriends the keeper." (problem 2).
- Moves: on "1671." a "London, 1671" tag; on "parson" Blood's hat drops onto his head; on "friends" a handshake with a hand holding a big ring of keys (the keeper shown only as a sleeve and keys); on "Edwards." a small name tag "Talbot Edwards, keeper".
- SFX: pop on "parson"; ding on "friends"; whoosh on "Edwards.".
- Trim: "It's 1671. Blood dresses as a parson and befriends the old keeper of the jewels, Talbot Edwards." (17 words).
- Clutter risk: three tags in 7 s; keep only the name tag and let the kicker carry the date.

## Scene 4: The wedding plan (statement, keep, add rings), about 6 s, 16 words
- On screen: kicker "Getting close"; "A wedding plan: his 'nephew' and the keeper's daughter." ("wedding").
- Moves: on "marriage" two gold rings clink above the card; on "Not" they crack in half.
- SFX: pop on "marriage"; ding on "daughter."; impact on "Not".
- Clutter risk: low. Keep this one as a card: one clean beat between moving scenes, and the cracking rings are a strong small gag. Put "nephew" in the card without quotes (quotes at phone size look like stray marks), or use italics.

## Scene 5: 7 am (use `heathrow` lit or a Tower gate drawing), about 6.5 s, 17 words
- On screen today: statement "Four men at the Jewel House." (problem 2).
- Moves: on "seven" a clock hand snaps to 7; four silhouettes step in one by one on "Blood", "nephew", "two" and "men.".
- SFX: whoosh on "seven"; pop on "nephew"; pop on "two"; impact on "men.". Four SFX in 6 s: drop the pop on "nephew"; the step-ins carry it.
- Clutter risk: four figures plus a clock; put the clock top right small, and line the silhouettes along the bottom so Tally's corner stays clear.

## Scene 6: Second hook (statement, add keys and door), about 7 s, 18 words
- On screen: kicker "But"; "No wedding. The keeper is knocked down." ("knocked").
- Moves: on "But" freeze the silhouettes; on "knock" the ring of keys drops and clatters (no blow shown, no figure falling); on "treasure." the round door (`troy` "bunker" safe) swings open to a gold glow.
- SFX: whoosh2 on "But"; impact on "knock"; coin on "treasure.".
- Clutter risk: low. This is the second hook at about 20 s with voice. Keep it bloodless: the keys are enough.

## Scene 7: Crown, orb, sceptre (new three-beat scene), about 9.5 s, 25 words: over 7 s
- On screen today: statement "Crown flattened. Orb hidden. Sceptre sawn." (problem 2).
- Moves: three props side by side, lit one at a time: on "flattens" a mallet comes down and the crown squashes flat (the same crown as scene 1); on "breeches." the orb drops into baggy breeches; on "saw" a small saw zigzags on the sceptre.
- SFX: impact on "flattens"; pop on "orb"; whoosh on "breeches."; whoosh2 on "saw".
- Trim: "Blood flattens the crown with a mallet. The orb goes down some breeches. And the sceptre? They try to saw it!" (20 words).
- Clutter risk (high): three props, three tags and Tally at once. Show one prop at a time, each replacing the last, full width; never all three together. This is the funniest beat of the reel: give it room.

## Scene 8: Cliffhanger (reuse `brinksmat` "van" then "where"), about 8 s, 21 words: over 7 s
- On screen today: statement "They run for the gate with the crown." (problem 2).
- Moves: on "run" the silhouettes race right with a bag; on "gate" a big iron gate appears ahead; on "make" freeze frame and riser; on "Part" a gold "PART 2" tag slides in.
- SFX: whoosh on "run"; impact on "gate"; riser on "make"; ding on "Part".
- Trim: "They run for the gate with the crown. Will they make it? Part 2 is next on my page." (19 words, cuts "Then" and "King's").
- Clutter risk: keep the "PART 2" tag small and low; the frozen run is the image people remember. The 80.2 s still shows the caption "Part 2 is next" under the card while the end card pill repeats it 3 s later: fine.

## Scene 9: End card, about 2.6 s, 7 words
- On screen: logo, "The Crown Jewels heist", site, pill "Part 2 is next on my page".
- SFX: coin on "Tally."; coin on "golden.".
- Clutter risk: none.

## Notes for A39 (no change asked)
- Hook "stole" vs The National Archives "attempted to steal": the draft notes it. On screen the hook frame shows the snatch, which is true (he did take it, part 2 shows the catch).
- Scene 7 says "They try to saw it in half": the sources differ on who; the voice names nobody, good. The orb "down a pair of breeches" is in Historic UK and WHE.

## A38 voice pass (2026-12-22T12:41Z)
- Scene 3: "He dresses up as a parson..." ("Blood dresses up", right after his name, heard as the word blood).
- Scene 4: "his so-called nephew" (quote marks are silent; heard, it was a real nephew).
- Scene 5: "On the ninth of May, ... Blood shows up with the fake nephew..." ("9 May" can be read "nine May").
- Scene 7: "The orb goes down someone's trousers." ("breeches" is rare worldwide; still names nobody); sfx cue and visual note now on "trousers.". Total 150 words.
