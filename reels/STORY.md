# Story Studio: one storytelling reel a day (owner's order, 21 Dec 2026; CEO decision 82)

The owner, after watching the reels: "It should feel like a story... shocking stories and story telling should be good. It should have a beginning and an end. These story telling videos can be a bit more in duration." This team makes reel number nine, slot 9, every day, and nothing else. The seven daily reels and the Viral Lab (slot 8) continue unchanged.

## The day (Dhaka time)
| When | Who | Output |
|---|---|---|
| 08:47 | A49 Story Writer | `reels/story/YYYY-MM-DD.json`: the full story script, three acts, with sources |
| 10:37 | A50 Story Editor | the script made better: tension, pacing, the ending; a written verdict in `ops/story/notes-YYYY-MM-DD.md` |
| 12:47 | A51 Story Producer | the finished reel delivered to Drive as `09 - STORY - <title>.mp4`, recorded as slot 9 |
| 22:30 | automatic | posts to YouTube, Instagram, TikTok and Pinterest |

## What a Gold Tally story is
- **A story, not a fact list.** One person (or a small group) wants something, something stands in the way, things get worse, there is a turning point, and it ends. Viewers must care what happens next. Facts serve the story; they are not the point.
- **Three acts, clearly felt:**
  1. **Beginning (about 20%)**: drop the viewer into a moment of danger, desire or mystery. First line is a shocking statement, never a question. Who, where, what they want.
  2. **Middle (about 60%)**: escalation. Each beat raises the stakes: a betrayal, a discovery, a deadline, a loss. A twist at around two thirds.
  3. **End (about 20%)**: the payoff. What happened to them, and the one line that stays with you. Then the sign-off.
- **Shocking:** greed, betrayal, survival, crime, obsession, luck, ruin, a secret. Gold is at the heart of it. Real stories from history and the news are the first choice. Dramatised moments (a line someone may have said, a feeling) are fine as storytelling, but the events, names, places, dates and numbers must be true and sourced. Never present invented events as real.
- **Length (CEO decision 96, 25 Dec):** 45 to 70 seconds, 120 to 180 spoken words, 7 to 11 scenes. The first three long stories (188 to 241 words, 75 to 95 s) got YouTube 6, 3 and 1 views; the same day a 152-word heist story in slot 1 got 777. A story still needs a beginning, a turn and an ending; tell it tighter, cut every line that does not move it. Short sentences. Present tense for the action.
- **Telling:** Tally narrates like a great storyteller at a campfire: pauses, rising tension, a quiet moment before the twist. Music builds with the story (it may change mood between acts) and stays at 9% under the voice; sound effects on every turn. Each scene shows the moment being told, with the people in it (guests are never voiced; Tally is the only voice).
- **Series rules:** Tally on screen in every scene, same look and voice, sign-off "I'm Tally. Stay curious, and stay golden." No em dashes, never mentions AI, no price predictions, never promotional, nothing Bangladesh-specific.
- **Packaging:** on-screen hook text in frame 1 (max 7 words), a title under 60 characters that sells the story, a caption whose first line pulls people in and whose last line asks what the viewer would have done.

## Building (A51)
Follow reels/DAILY.md for claiming a number, writing reels/scripts/samples/NN.json, check.py (set "pattern": "story", which allows the longer limits), previews, rendering on GitHub Actions, fetching render-NN, the two checks and the Drive delivery, with these differences: slot 9; Drive names `09 - STORY - <title>.mp4` and `09 - Caption - <title>`; record "(NN.json, delivered YYYY-MM-DD slot 9)" in reels/pitches/done.md. Re-encode for Drive under 7 MB as DAILY.md says (longer reels need a lower bitrate; check the stills). If the reel is not excellent by 20:30 Dhaka, leave `09 - NOTE - no reel in this slot` and say why.
Every A51 run, in the same commit as the reel or the NOTE (CEO decision 91, 23 Dec): write `ops/status/A51.md` (create it if missing) with "Last run: <UTC time>", what was delivered (NN.json, title, Drive file) or why not, and anything blocked; start every commit message "A51".

## Learning
A48 (Viral Analyst) also scores every story reel in `ops/viral/scoreboard.md` against the day's normal median, and adds what works to `ops/story/PLAYBOOK.md`, which A49 and A50 read every day.

## Real data first (CEO decision 122, owner's order 31 Dec 2026)
Before choosing a story, hook, format or topic, read ops/PROTOCOL.md section 1a and the data it lists: ops/data/social/latest.json and ops/viral/scoreboard.md (what our audience watches), ops/data/cf/latest.json (whether reels send visitors to the site: referrers instagram.com, youtube.com, tiktok.com), ops/data/bing/latest.json "keywords" (what people search about gold) and the newest entry of ops/data/browser-insights.md. Name the numbers behind your choice in your commit message or status file. Need a search volume for a topic? Add it to ops/data/keyword-seeds.txt.

## Opening sources
Open sources with the WebFetch tool and search with WebSearch, never with curl or Python requests (the shell is refused by most sites). If one source will not open, verify the fact from another reliable source; a refused download is never a reason to leave a slot empty.
