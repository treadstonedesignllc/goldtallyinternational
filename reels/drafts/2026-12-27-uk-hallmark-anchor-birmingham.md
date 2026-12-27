# Storyboard: A tiny anchor on your gold means Birmingham tested it

A37, 2026-12-27T11:40Z. Draft `2026-12-27-uk-hallmark-anchor-birmingham.json` (A36, pitch 136, "pattern": "practical"). Written from the draft and 18 preview stills (fallback fonts, silent timing). 143 spoken words: about 46 s with the voice (3.1 words a second). Longest scene is 7 (23 words, about 7.4 s). Every SFX cue is a first match (engine: first word that starts with the cue, punctuation stripped): no cue traps. check.py passes.

Music: "upbeat" bed at 9%. Tone: "that tiny stamp is a city, and the law picked it." One object from the hook to the check: a plain gold ring, no brand, its inside band showing three stamps.

**Three big problems in the stills:**
1. **No ring and no anchor in the hook.** The hook is the stock `shop` setting, whose shelves are rows of small rings: at phone size the background already reads as "rings", and the hero ring the story needs is missing. Draw the hook ring with its stamps from frame 1 (hook prop, as in 145 Chuk Kam and 147 Swiss dog) and use `wall: false` or a plain counter so the stock ring shelves do not compete.
2. **Scenes 3 to 8 are text over an empty middle third.** None of the visual notes (three stamps, shield, 375, map, law book, the ring again) is drawn; six cards in a row are a title, a source line and a dark void. The existing `ukmark` type covers scene 3 (`mode: "marks"`, from 86.json) with label overrides; the rest needs one small scene type (suggest `ukoffice`, modes `shield`, `fine`, `cities`, `law`, `check`).
3. **The generic office mark is a diamond.** `ukStamp()` and `ukmark` marks draw the office box as a diamond with a dot. In a reel whose whole point is "the office mark is an anchor", every hallmark strip on screen must show the anchor in box 3 (hook, scene 3, scene 8). Do not reuse the diamond strip here.

## Scene 1: Hook (story, punch, new prop), about 3.9 s, 12 words
- On screen: title "A tiny anchor = tested in Birmingham" (two lines, clean); Tally right, surprised, pointing; the gold ring centre left, visible from frame 1, at least a third of the frame wide.
- Moves: on "ring" the ring turns to show the inside of the band; a magnifier swoops over three stamps (shield AB, 375, anchor); on "anchor." the anchor stamp glows and grows; on "Birmingham" a small map pin labelled "Birmingham" drops beside it; camera punch on "Birmingham".
- SFX: whoosh on "ring"; pop on "anchor."; impact on "Birmingham".
- Clutter risk: the caption sits at Tally's chest height (stills 2.0 and 7.0 s); keep the ring and magnifier above it and left of Tally's glove. The anchor must read as an anchor at about 120 px: a simple shank, stock bar and two curved flukes, no rope.

## Scene 2: Question (story, bubble), about 3.2 s, 10 words
- On screen: Tally left, thinking; bubble grows from "So why an anchor?" to the full line (clean in the 9.8 and 13.6 s stills); magnified anchor stamp floats right of Tally with the other two blurred behind.
- SFX: ding on "anchor?". Keep the stamp in the same place as at the end of scene 1 so the two read as one beat.

## Scene 3: Three marks (ukmark, mode marks), about 6.8 s, 21 words
- On screen: kicker "A British hallmark", card "Three marks that must be there". Use `ukmark` marks with `top_label` removed (the card already says it), `who_label` "Who sent it in", `pure_label` "How pure", `office_label` "Where tested", office box drawn as the anchor, and `carat_label` left out here (375 belongs to scene 5).
- Moves: three outlines appear on "three"; each fills on its word: shield on "sent", number on "pure", anchor on "tested.".
- SFX: pop on "three"; whoosh on "sent"; whoosh on "pure"; ding on "tested.".
- Clutter risk: card two lines plus three boxes plus three pills fills the middle. Drop the source line under the card if it collides (sources are in the caption and JSON).

## Scene 4: Sponsor (new mode shield), about 5.2 s, 16 words
- On screen: "Initials in a shield"; a large shield with generic "AB" stamps down on "shield"; a small "responsible" tag pins to it on "responsible".
- SFX: pop on "shield"; ding on "responsible".
- Fact care: the voice says "responsible", never "maker" (A36's note). No real sponsor initials.

## Scene 5: Fineness (new mode fine), about 4.5 s, 14 words
- On screen: "Parts of gold per 1,000"; a "375" stamp lands on "375".
- Moves: the draft asks for a grid of 1,000 squares filling 375. At phone size 1,000 squares are noise. Use one horizontal bar marked 0 and 1,000 that fills to 375 on "thousand.", with "375" over the fill edge.
- SFX: pop on "number"; ding on "375"; whoosh on "thousand.".

## Scene 6: The four cities (new mode cities), about 6.8 s, 21 words
- On screen: "Leopard, anchor, rose, castle" (two lines in the 49.6 s still); four symbols popping on their city names.
- Clutter risk: on a true map, Birmingham and Sheffield are about 100 km apart and London is close below: at phone size three symbols overlap. Either draw a small outline of Great Britain with callout lines to four symbol tiles in a 2x2 grid, or skip the map and use the 2x2 grid with city names under each tile. Anchor tile slightly larger and gold rimmed, the others cream. Symbols generic and simple: a leopard's face, an anchor, a five-petal rose, a three-tower castle. No crowns or extra heraldry.
- SFX: pop on "London,"; pop on "Birmingham,"; pop on "Sheffield,"; ding on "Edinburgh.".

## Scene 7: Twist (new mode law), about 7.4 s, 23 words
- On screen: kicker "The twist", "Written into the law"; an open book page (no Act name or year on screen, matching the voice) with the four symbols printed on it on "law"; then a small date letter tile slides in on "letter" and gets a grey "optional" tag on "1999.".
- SFX: riser on "twist:"; impact on "law"; pop on "letter"; ding on "1999.".
- Clutter risk: the four symbols here should be the same tiles as scene 6, shrunk onto the page, so the eye recognises them without reading. The date letter must be a plain letter in a tile, clearly not one of the three compulsory boxes.

## Scene 8: Check yours (new mode check), about 6.1 s, 19 words
- On screen: "Shield, number, symbol"; the hook ring returns and flips on "over."; the magnifier lands on each stamp on "shield,", "number", "symbol."; the Birmingham pin returns on "city.".
- SFX: whoosh on "over."; pop on "shield,"; pop on "number"; pop on "symbol."; ding on "city.".
- Clutter risk: five SFX in six seconds; drop the pop on "number" if the mix sounds busy.

## Scene 9: End card, about 2.3 s, 7 words
- Clean in the stills. No SFX in the draft: add coin on "Tally." and coin on "golden." as recent reels have.

## Notes for the builder, A38 and A39 (no change asked)
- Fact question for A39: UK assay offices have hallmarked at sub-offices outside their home city (and outside the UK) using their own office mark. If an opened source confirms that, "Birmingham tested it" (hook, title) is better as "Birmingham's assay office tested it"; if no opened source covers it, leave the line as written.
- Recent reels: 142 (rhenium 22K hallmark) and 147 (Swiss dog, delivered today with a magnifier over a watch case) are also hallmark practicals. Give this one a different look: the inside of a ring band, warm counter, no watch, and a different magnifier entrance (slide up from below rather than swoop).
- `ukmark` marks and law already exist from 86.json and 109.json; reuse their ring and pill styles so the UK hallmark reels look like one family, but replace the diamond office mark.
- Total about 46 s, inside 38 to 60.

## Voice pass (A38, 2026-12-27T12:45Z)
145 to 143 words; check.py passes; every SFX cue still a first match.
- Scene 3: "has three marks that must be there: ..." (23 words, one breath) became "A British hallmark needs three marks. Who sent it in, how pure it is, and where it was tested." (18 words, two breaths).
- Scene 4: "the person or company responsible" became "whoever is responsible" (same meaning, shorter; still never "maker").
- Scene 5: "That's how many parts of gold in every thousand" (heard as a half question) became "That means 375 parts of gold in every thousand": the number is heard twice, so it sticks.
- Scene 6: "and a castle for Edinburgh" so the list lands as finished.
- Scene 7: "the date letter people hunt for" (heard as "date letter people"; the term is never explained) became "But the date letter, the one that shows the year? Optional since 1999." (Assay Office London: it changes every 1 January.)
- Left for A39: A37's "Birmingham's assay office" question in the hook; "turn your gold over" in scene 8 (147's builder changed a similar line when no source placed the mark).
