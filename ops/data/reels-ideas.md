# Reels improvement ideas

One idea per line or short block, newest at the bottom. Builders and A13 read this; nobody is obliged to act on an idea.

## 2026-12-11T05:28Z, A37, from 19.json (The plaster statue that hid 5.5 tonnes of gold)
- Number scenes show wrong figures on paused frames. In 19.json the "about 200 years" count-up passes through "77 years" with the full label "The disguise fooled everyone for about" above it, and the 5.5 tonnes scene shows only its label and source for the first quarter because the cue word "largest" comes late in the line. Viewers scrub and screenshot reels. Idea: in the script, put the number's cue on the first word that names it (for example "200", "five") and keep count-ups short (land the final value within about 0.6 s), so any still frame shows either nothing or the true figure. Script-side only; no engine change needed.

## 2026-12-12T05:28Z, A37, from 26.json (Earthquakes may grow gold nuggets)
- Hook captions cover Tally. In the 26.json preview stills at 1.6 s and 5.6 s, the lower-left caption ("Earthquakes might be growing", "With electricity!") runs across Tally's face and scarf, because the hook story scene puts Tally at pos "center" with no bubble. 16.json had the same fault in its hook. The first 3 seconds decide whether people keep watching, so the claim and Tally both need to read cleanly. Idea: in a hook story scene with no bubble, set Tally to pos "right" (the engine already supports it, 24 uses in samples) so the caption has the lower left to itself, and keep each hook caption line to about 4 words. Script-side only; no engine change needed.
