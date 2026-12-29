# Storyboard: This police squad has chased stolen gold since 1907

A37, 2026-12-29T11:30Z. Draft `2026-12-29-australia-gold-squad-1907.json` (A36, pitch 212, "pattern": "crime", music "rise"). Written from the draft and 18 preview stills (fallback fonts, silent timing, so the still times run slow). 154 spoken words: about 50 s with the voice (3.1 words a second). Longest scenes are 6 and 8 (22 words each, about 7.1 s, right at the 7 s guide). Every SFX cue is a first match (engine: first word that starts with the cue, punctuation stripped): no cue traps. check.py passes.

Tone: a calm outback detective story with one sad turn, told gently. One object from the hook to the end: the 1907 squad badge with a gold nugget at its centre (hook, scene 4, scene 8).

**Three big problems in the stills:**
1. **The hook has no badge.** Frame 1 is the stock `outback` dusk with Tally pointing at empty sky. Reels 144 (Lasseter) and 150 (Eugowra) also opened on this outback in the last two weeks, so without the prop this hook looks like a rerun. Draw the badge from frame 1, large, centre left, at least a third of the frame wide. A generic police badge: a six-pointed star or a round shield with "1907" and a nugget in the middle. No crown, no state emblem, no wording that copies the real WA Police insignia.
2. **Scenes 3 to 7 drop the place.** All five are `statement` cards on the black ray backdrop: title, a block of grey source text, an empty middle and a small Tally bottom right. The viewer leaves the red outback after 8 s and never sees it again until scene 8. None of the visual notes is drawn. One new scene type covers them (A36's suggestion `goldsquad`, modes `report`, `badge`, `furnace`, `bikes`, `today`) on red outback ground, so every clue happens in the same place. Drop the visible source line on these cards; the sources stay in the JSON and caption.
3. **Scene 8 emote collides with the bubble.** In the 77.4 and 86.4 s stills the `idea` bulb sits under the bubble tail, touching it. Drop the emote; the OLDEST ribbon is the idea beat.

**Look apart from recent outback reels:** 144 and 150 used the outback land and their own scene types (`lasseter`, `eugowra`); 153 (Perth Mint) is a vault. Here the badge is the hero object and the colour accent is navy police blue (Tally's scarf colour, #1F3A68) plus gold. Use `outback` kind "day" (bright noon) for this reel, not dusk, so the red ground and blue badge read differently from 144 and 150.

## Scene 1: Hook (story, punch, new prop), about 3.9 s, 12 words
- On screen: title "One police squad has chased stolen gold since 1907." (three lines, clean); Tally right, surprised, pointing at the badge.
- Moves: badge slides up into place on "police"; on "stolen" the nugget pops out of the badge and vanishes off screen left (a quick dark streak, no hand); on "1907!" the year on the badge flashes gold and the empty centre shines.
- SFX: whoosh on "police"; impact on "stolen"; pop on "1907!".
- Clutter risk: A36's note asks for "a gloved hand" snatching the nugget. Tally's white cartoon gloves are a signature; a gloved thief hand would read as Tally stealing. Use a dark streak or a shadow sleeve only. The spoken caption sits at Tally's glove height (2.0 and 7.0 s stills, "chased stolen gold since" runs under the pointing glove): keep the badge above the caption band, left of the glove.

## Scene 2: Question (story, bubble), about 3.9 s, 12 words
- On screen: Tally centre, thinking; bubble grows to the full line (clean in the 10.0 and 14.4 s stills).
- Moves: ? pops over Tally on "police?"; a small map of Australia slides in bottom left and zooms west, a pin "Kalgoorlie" drops on "Kalgoorlie.".
- SFX: pop on "police?"; whoosh on "Kalgoorlie.".
- Clutter risk: bubble, ? emote, map and pin is four things in one frame. Keep the map under 300 px wide, bottom left, clear of the bubble tail, and shorten the pin to "Kalgoorlie" (A36's "Kalgoorlie, Western Australia" overflows a small pin). Same setting as scene 1, so the engine cuts rather than wipes: good, keep it.

## Scene 3: Clue 1, report (new mode report), about 5.2 s, 16 words
- On screen: kicker "Clue 1", card "Gold theft was serious"; a plain desk on the outback ground with a paper report.
- Moves: report lands on the desk on "warned"; a red stamp SERIOUS hits it on "serious."; a gavel taps and a small "ROYAL COMMISSION" label nods on "agreed.".
- SFX: pop on "warned"; impact on "serious."; ding on "agreed.".
- Clutter risk: no year on the report or the stamp (A36 kept the 1906 versus 1907 conflict out of the voice; keep it off screen too). The stamp and label are short words only.

## Scene 4: Clue 2, the squad (new mode badge), about 5.5 s, 17 words
- On screen: kicker "Clue 2", card "1907: a squad just for gold"; the hook badge returns, now with the nugget back in its centre.
- Moves: calendar flips to 1907 on "1907,"; nugget drops into the badge on "gold,"; a small station sign "Kalgoorlie" pops up beside it on "Kalgoorlie.".
- SFX: whoosh on "1907,"; ding on "gold,"; pop on "Kalgoorlie.".
- Clutter risk: calendar, badge and sign: put the calendar top left, small, and let the badge own the middle third. "Western Australia" is spoken here; no text needed for it.

## Scene 5: Clue 3, hidden furnace (new mode furnace), about 5.2 s, 16 words
- On screen: kicker "Clue 3", card "Furnaces hidden in the bush"; thick bush on the right of the frame.
- Moves: a sack of rock rolls in on "ore"; a small glowing furnace flares on "furnaces,"; bush closes around it until only an orange glow shows on "bush.".
- SFX: whoosh on "ore"; impact on "furnaces,"; pop on "bush.".
- Clutter risk: no thief figures (A36 kept them out). The glow is the only orange on screen; keep the sky plain so it pops. Tally may peek through the bush at the glow (curious, on model).

## Scene 6: Twist (new mode bikes, part 1), about 7.1 s, 22 words
- On screen: kicker "The twist", card "April 1926: two detectives vanish"; two bicycles ridden off by two small dark silhouettes, seen from behind, far away.
- Moves: calendar flips to April 1926 on "1926,"; the riders shrink into the scrub; on "back." the riders are gone and two bicycle tracks fade out.
- SFX: riser on "twist."; whoosh on "1926,"; impact on "back.".
- Clutter risk: the card text "two detectives vanish" is shown but the voice later says they were murdered; that is fine as a beat, but keep it gentle: no weapons, no bodies, light stays on Tally. Longest scene with scene 8: A38 may trim "went out to investigate gold theft" to "went out after gold thieves" only if A39 agrees it still matches the sources; no SFX would move.

## Scene 7: After (mode bikes, part 2), about 6.8 s, 21 words
- On screen: kicker "After", card "Bicycles found 27 km away"; Tally sad, small.
- Moves: two bicycles lying in red scrub on "bicycles"; a dotted line from Kalgoorlie to a pin "27 km" on "kilometres"; a small gavel falls on "guilty" (no faces, no names).
- SFX: pop on "bicycles"; whoosh on "kilometres"; impact on "guilty".
- Clutter risk: card "27 km" and pin "27 km" repeat the same figure twice in one frame; label the pin with a bicycle icon only. A pop on a sad image ("bicycles") can feel light: a soft whoosh or no SFX there fits the tone better (builder's call).

## Scene 8: Payoff (story, bubble), about 7.1 s, 22 words
- On screen: Tally centre, confident; bubble grows to four lines (86.4 s still: the last word "many" sits alone on its own line until "remote mines" arrives, fine once the line completes).
- Moves: the 1907 badge reappears bottom left and a short timeline "1907 to today" runs out from it on "stopped."; a gold ribbon OLDEST unfurls on "oldest"; three tiny mine headframes pop on a strip of ground on "mines.".
- SFX: impact on "stopped."; ding on "oldest"; pop on "mines.".
- Clutter risk: the biggest in the reel: a 4-line bubble, the badge, a timeline, a ribbon and headframes. Drop the `idea` emote (problem 3), put the timeline and headframes on one strip just above the caption band, and the ribbon on the badge itself, not a separate object.

## Scene 9: End card, about 4.8 s, 15 words
- Clean in the stills. No SFX in the draft: add coin on "Tally." and coin on "golden." as recent reels have. The end line "Gold has had its own police since 1907" fits on two lines.

## Notes for the builder, A38 and A39 (no change asked)
- Engine: `outback` takes kind "day"; scenes 3 to 7 and the hook prop need the new type as above. Statement cards pass check.py, but they are what takes the story out of the outback.
- Fact note for A39: "Today it's Western Australia's oldest specialist police service, and the only regular police at many remote mines" rests on Wikipedia alone (A36's sources). A WA Police page saying the same would make the present-tense line safer.
- Total about 50 s, inside 38 to 60 (crime story reels may run 45 to 70 s under D96).
