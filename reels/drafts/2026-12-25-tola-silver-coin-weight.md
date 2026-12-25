# Storyboard: Your tola of gold weighs the same as an old silver coin

A37, 2026-12-25T11:45Z. Draft `2026-12-25-tola-silver-coin-weight.json` (A36, from pitch 146, "pattern": "practical", second practical draft for the next practical slot). check.py passes. Written from the draft and 18 preview stills (fallback fonts, silent timing). 144 words: about 46 s with the voice (3.1 words a second). Scene 7 (25 words, about 8 s) runs over the 7 s guide.

Music: "drive" bed at 9%. Tone: a quick "huh, so that's why" about a unit people hear at every gold counter. One object pair, a 1 TOLA gold bar and a plain silver coin on a balance, from the hook to the check.

**Three big problems in the stills:**
1. **No balance, no bar, no coin.** The hook is the stock `market` setting: a string of lights, a red awning and Tally large in the middle, pointing at nothing. The story is "this bar weighs the same as that coin", so the balance must be on screen from frame 1. The `balance` scene (15.json, `buildBalance`) already draws a beam, two pans and a coin that drops onto a pan; a hook prop built from it (gold bar "1 TOLA" on the left pan, coin drops on the right pan, beam swings level) does the job. Its coin uses the gold `sol` gradient and the label SOLIDVS: recolour it silver (#E6E8EC to #A9AEB6, darker milled edge) so nobody reads it as a gold coin, or as Tally.
2. **Scenes 3, 4, 5 and 7 are text over an empty middle third.** None of the visual notes (100 seeds, three wobbling balances, rupee rolling to the balance, 1956 stamp, ten bars stacking) is drawn. Each needs its picture: see the scenes.
3. **Scene 2's bubble covers the awning and wraps to three lines**, with "So why" cut off at the end of line 3 in the 14.7 s still and "a coin?" pushed out. Split it (below) or shrink the market top.

## Scene 1: Hook (story, punch, new prop "tolabalance"), about 3.9 s, 12 words
- On screen: title "A tola of gold weighs the same as an old coin." ("tola", "coin."); Tally right, surprised, pointing at the balance; balance centre left, gold bar "1 TOLA" already on the left pan, beam tipped left, from frame 1.
- Moves: on "tola" the bar glints (shine sweep); on "silver" a plain silver coin drops onto the right pan; on "coin!" the beam swings and settles dead level, a small "=" tag pops over the pivot; camera punch on "silver".
- SFX: whoosh on "tola"; impact on "silver"; ding on "coin!". All three cues are first matches, no trap.
- Fact care: the coin is generic: no portrait, no crown, no real legend. Label it "RUPEE" and "180 grains" only. Drop "1830s": no opened source gives the coin's issue year (1833 is the British tola, not the coin). A36 flagged this too.
- Clutter risk: title is three lines at phone size; keep the balance below the title and left of Tally's glove, beam no wider than 60% of the frame. No market lights behind the balance (they read as coins at phone size): use `wall: false` or a plain counter, as in 121 and 122.

## Scene 2: Question (story, bubble), about 5.2 s, 16 words
- On screen: Tally left, thinking; bubble; a gold counter at the bottom with three small "per tola" tags; the silver coin small at right.
- Moves: on "tolas." the three "per tola" tags pop up one after another; on "coin?" a big "?" pops over the coin.
- SFX: pop on "tolas."; ding on "coin?".
- Clutter risk (problem 3): two bubbles, "Gold counters from India to the Gulf still weigh gold in tolas." then "So why a coin?" from "So", or shorten the first to "Gold counters still weigh gold in tolas." (the caption keeps "India to the Gulf"). Keep the "?" right of the bubble tail.

## Scene 3: The name and the seeds (statement plus visual), about 6.1 s, 19 words
- On screen: kicker "Where the word comes from"; "Tola: from the Sanskrit for 'weighing'." ("weighing"); source line; Tally small bottom right. English only, no Devanagari.
- Moves: card lands on "Sanskrit"; on "seeds." one pan (reuse the balance pan) fills with a 10 by 10 grid of tiny seeds and a "100 seeds" tag.
- SFX: whoosh on "Sanskrit"; pop on "seeds.".
- Look: draw the seeds red with a black spot (ratti look), not the brown carob ellipses of the 15.json carat reel, so the two reels never share a picture. 100 seeds at phone size are dots: that is fine, the tag carries the number.

## Scene 4: One tola, many weights (statement plus visual), about 4.8 s, 15 words
- On screen: kicker "The problem"; "One tola, many weights." ("many"); three small balances in a row under the text, each tagged "1 tola", beams at different tilts.
- Moves: first balance tips on "aren't", the other two wobble.
- SFX cue trap: both pops are cued on "town" and "town."; the engine strips punctuation and takes the first match, so both fire on the first "town". Fix: pop on "change" and pop on "town" (the first), or a third pop on the scene end for the second "town".
- Clutter risk: three balances side by side are small; no labels on them beyond "1 tola", no numbers (no source gives the local weights).

## Scene 5: The fix (statement plus visual), about 5.8 s, 18 words
- On screen: kicker "The fix"; the line wraps badly in the stills ("One silver rupee = 180 / grains = one tola"). Use "1 silver rupee = 180 grains" on line 1 and "= 1 tola" on line 2 (highlight "180 grains").
- Moves: on "rupee" the silver coin from the hook rolls in; on "180" a counter spins to "180 grains"; on "tola." the coin lands on the right pan opposite the 1 TOLA bar and the beam levels (same prop as the hook, so the story closes its loop).
- SFX: coin on "rupee"; impact on "180"; ding on "tola.".
- Fact care: "East India Company" may appear on screen as words only; no Company arms or flag.

## Scene 6: One tola today (rows), about 4.2 s, 13 words
- On screen: rows "180 grains", "11.66 grams", "3/8 troy ounce". Clean at phone size in the stills.
- Moves: the draft's visual note asks for row_cues but the JSON has none: add `"row_cues": ["", "11.66", "three"]` (first row with the scene), as in 78.json.
- SFX: pop on "11.66"; ding on "eighths".
- Fact care: "exactly" belongs to 3/8 troy ounce only; 11.66 g is rounded (11.6638). Keep the voice order as written ("11.66 grams, exactly three eighths").

## Scene 7: Twist (statement plus visual), about 8.1 s, 25 words: over 7 s
- On screen: kicker "The twist"; "Metric since 1956. The tola never left." ("never left.").
- Moves: riser on "twist:"; a "METRIC 1956" stamp thumps onto the counter on "1956.", the "per tola" tags from scene 2 stay standing; on "ten" ten small bars slide together into one bar tagged "10 TOLA"; glow on "traded.".
- SFX: riser on "twist:"; impact on "1956."; pop on "ten"; ding on "traded.". Cues are first matches.
- Trim (for A38 and A39, facts kept): "Here's the twist: India went metric in 1956. But the tola stayed, and the ten tola bar is the most traded tola bar." (22 words, about 7 s).
- Fact care (for A39): Wikipedia says "officially replaced by metric units since 1956", citing the 1956 Act; "went metric in 1956" matches that sentence. "Most traded" should stay tied to tola bars (Wikipedia: "a ten tola bar being the most commonly traded"), never "the most traded gold bar".

## Scene 8: Check (rows), about 6.1 s, 19 words
- On screen: "Check your gold today", rows "1 tola / 11.66 g" and "10 tola / about 116.6 g". Readable; half the frame below is empty.
- Moves: the 1 TOLA bar from the hook returns on a small kitchen scale under the rows, readout rolls to "11.66 g" on "11.66"; row 2 on "116.6".
- SFX: pop on "grams,"; pop on "116.6"; ding on "too.".
- Fact care: "Ask for the weight in grams too" is the only advice; no price, no "per tola" rate, no country.

## Scene 9: End card, about 2.3 s, 7 words
- On screen: logo, "1 tola = 11.66 grams", site, pill. Clean.
- SFX: coin on "Tally."; coin on "golden.".

## Notes for the builder and A39 (no change asked)
- One hook prop (balance from `buildBalance` with a gold bar and a silver coin) carries scenes 1, 5 and 8; one small scene type (modes seeds, wobble, stamp) covers 3, 4 and 7.
- Recent reels: 123 (24 Dec) used a digital scale and a coin; this reel's brass balance and silver coin are a different picture. Keep the scale in scene 8 small.
- Total after the scene 7 trim: about 141 words, 45 s.

## Voice pass (A38, 2026-12-25T12:45Z)
144 to 142 words; check.py passes. Facts unchanged.
- S1: "weighs exactly the same as an old silver coin!" (ends on the object, not "did").
- S2: "Shops from" for "Gold counters from" (no "gold... gold" in one breath; one word shorter for the bubble).
- S3: "a hundred tiny seeds" (said as people say it).
- S4: SFX trap fixed: pops on "change" and "town".
- S6: "about 11.66 grams. That's exactly three eighths..." so "exactly" is heard on 3/8 only (11.66 is rounded).
- S7: 25 to 22 words (about 7 s): "But the tola stayed, and the ten tola bar is the most traded size." Ding moved to "size.".
- S8: 19 to 16 words; drops the repeat of 11.66 and the bare "116.6" with no unit: "ten tolas should be about 116.6 grams." Pops on "tolas" and "116.6". Rows unchanged.
