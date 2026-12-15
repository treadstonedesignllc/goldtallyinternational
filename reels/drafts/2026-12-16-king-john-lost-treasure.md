# Storyboard: The king who lost his treasure to the tide

A37, 2026-12-15T11:40Z. Draft `2026-12-16-king-john-lost-treasure.json` (A36, king pitch 61, 131 words, check.py passes). Not in READY.md or reels/pitches/done.md. A36 could not re-open the sources: A39 and the builder must confirm every fact before building. Written from the draft and 18 preview stills of the draft as it stands (fallback fonts, no voice timing). At about 2.7 words a second the reel runs about 49 s (about 45 s on Flash v2.5).

Music: "curious" bed at 9%. Tone: a mystery with mud and tide. Tally is puzzled, then a little sad at the twist, then intrigued at the end. Nobody is shown sinking.

**The one big gap:** scenes 3 to 8 are plain statement cards with an empty middle third for about 35 s. The hook and question use the "vault" setting, which shows a modern round bank vault door and stacked bars: wrong for 1216 and nothing to do with mud or tide. The builder needs one custom scene type. Good starting points already in the engine: `hoard` (42.json, an English field with a detector, `field` and `pile` modes), `lake` (23.json, water and gold sinking) and `crown` (24.json, a gold crown). Suggested modes: `chest` (hook), `map` (England's east coast and the Wash), `tide`, `swallow`, `crown`, `chair`, `marsh`.

## Scene 1: Hook (story, vault, camera punch), about 5.6 s, 15 words
- On screen: title "A king lost his treasure to the tide." top left, "treasure" and "tide." highlighted. Tally right, surprised, pointing.
- Moves: replace the vault door and bar stacks with a medieval chest of gold coins, cups and a crown at lower left; on "mud" the chest sinks into brown mud with a wet glug and the camera punches in; on "nobody" the mud closes flat.
- SFX: whoosh on "King"; impact on "mud," (wet, low); pop on "nobody".
- Clutter risk: in the stills the vault door sits right behind the title and Tally's glove, and the bars fill the left: three big shapes plus a two-line title in the top half. With the chest instead, keep it lower left only. Title says "tide", voice says "mud": fine together, but the visual should show both (mud at the base, a thin water line at the back).

## Scene 2: Question (story, bubble), about 3.3 s, 9 words
- On screen: Tally centre, thinking, "?" emote; bubble "So how does a king lose a whole treasure?"
- Moves: bubble types in; "?" pops on "lose"; whoosh out on "treasure?".
- SFX: pop on "lose"; whoosh2 on "treasure?".
- Clutter risk: low. Bubble overlaps the vault door in the stills; with the mud scene behind it, fine. Short scene: keep the bubble typing fast so it finishes before the cut.

## Scene 3: The Wash (statement, new map), about 5.9 s, 16 words
- On screen: kicker "England, October 1216"; text "Across the Wash, a marshy bay." ("Wash," highlighted).
- Moves: a simple outline of England's east coast with the Wash as a square bite; on "wagons" a line of tiny wagons and packhorses crawls across the bay mouth; on "coast" a small pin pops on the Wash.
- SFX: pop on "1216."; whoosh on "wagons"; pop on "coast.".
- Clutter risk: text sits in the top third here; the map goes in the middle (35% to 70%), clear of Tally lower right. One label at most ("The Wash"). Outline only, no full map of Britain with other names. Text says "marshy bay", voice says "marshy estuary": fine, but keep one word on screen.

## Scene 4: The tide (statement, new tide), about 3.7 s, 10 words
- On screen: kicker "The tide"; text "Then the water came in." ("water" highlighted).
- Moves: same wagon line, closer; on "sand" the wet sand glistens; on "waves" the tide slides in from the right edge and rings the wagons.
- SFX: whoosh on "sand,"; whoosh2 on "waves".
- Clutter risk: in the stills "in." wraps alone onto line two. Shorten to "Then the tide came in." or "The water came in." Very short scene: one move only (tide in), no second animation.

## Scene 5: Swallowed (statement, new swallow), about 7.4 s, 20 words
- On screen: kicker "Roger of Wendover, chronicler"; text "The ground opened and swallowed it." ("swallowed" highlighted).
- Moves: on "opened" the sand cracks into a swirling mud pool; on "swallowed" a wagon, then a cart, then a packhorse silhouette slide in; on "all" a few gold coins glint and vanish.
- SFX: impact on "opened"; whoosh on "swallowed"; coin on "all.".
- Clutter risk: about 7.4 s, just over 7 s; three objects sliding in one after another is a lot at phone size. Show the wagon and cart only, or all three as one cluster that slides in together. Packhorse as a silhouette sliding, not struggling. Tally "surprised" is right here.

## Scene 6: The crown (statement, crown), about 5.6 s, 15 words
- On screen: kicker "What was inside?"; text "Maybe his grandmother's crown." ("crown." highlighted).
- Moves: reuse the `crown` art from 24.json; on "crown" it tumbles slowly through brown water with a "?" above it; on "Matilda" a small tag "Empress Matilda" fades in beside it.
- SFX: ding on "crown"; pop on "Matilda.".
- Clutter risk: text card, "?", crown and name tag: keep the tag small and to the left of the crown, never over Tally. The "?" keeps the "maybe" honest: do not drop it.

## Scene 7: The twist (statement, riser, new chair), about 6.7 s, 18 words
- On screen: kicker "The twist"; text "Days later, the king was dead." ("dead." highlighted).
- Moves: riser into the cut; an empty royal chair with one candle; the candle flickers out on "dead,"; a tag "18 October 1216, Newark" slides in; on "back" a faint ripple of the Wash shows behind the chair.
- SFX: whoosh2 on "twist."; impact on "dead," (soft, low); pop on "back.".
- Clutter risk: low. The tag must stay above the caption band (about 55% to 65%). No body, no crown on the chair. Tally sad, no sparkles.

## Scene 8: 800 years (number), about 5.2 s, 14 words
- On screen: label "Years of searching", counter "Over 800 years", sub "no gold, no jewels found". Tally lower right, surprised.
- Moves: counter runs up on "800"; behind it an empty marsh at low tide (reuse `hoard` field) with a metal detector sweeping left to right; on "Nothing" a "?" rises.
- SFX: impact on "800"; pop on "Nothing.".
- Clutter risk: in the 65.8 s still the counter's sunburst ring crosses the label "Years of searching" and the sub "no gold, no jewels found" (both small, both cut by the rays). Either drop the burst for this scene or move the label above the burst. The detector must stay behind the counter at low opacity. Sources (Artnet) mention digs in 2016 and 2024; the voice keeps them out, so do not show dates here.

## Scene 9: Payoff and sign-off (end), about 5.2 s, 14 words
- On screen: logo, line "The tide kept a king's treasure", site, "Follow Tally for a new gold story every day". Tally lower right, waving.
- Moves: a thin wave line draws under the end line on "lost"; Tally waves on "Tally".
- SFX: ding on "lost."; coin on "golden.".
- Clutter risk: low; stills are clean. The reel is short (about 45 to 49 s), fine, over the 30 s floor.

## Summary for the builder
1. Replace the vault setting in scenes 1 and 2 with a medieval chest sinking in mud.
2. One custom scene type (from `hoard`, `lake`, `crown`) fills the empty middle on scenes 3 to 8.
3. Scene 4 title wraps to a lone "in."; scene 8 burst covers the label and sub.
4. Scene 5: one cluster slides in, not three in a row.
5. Facts are unconfirmed by A36: open History Today, History Hit and Artnet before building.
