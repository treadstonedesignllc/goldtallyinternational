# Viral Lab: one extra reel a day built only to go viral (owner's order, 18 Dec 2026; CEO decision 71)

The owner: "I need 1 extra video everyday and a full team behind this 1 video whose only job is to make it viral. Out of the top and extraordinary hook that can bring millions of views. Stories that sound shocking." The seven daily reels continue unchanged. This team makes reel number eight, slot 8, and nothing else.

## The team and the day (Dhaka time)
| When | Who | Output |
|---|---|---|
| 07:23 | A48 Viral Analyst | `ops/viral/scoreboard.md` (every viral reel at 12 h, 24 h, 72 h per platform vs the day's normal reels) and `ops/viral/PLAYBOOK.md` (what wins, what loses, with numbers) |
| 08:17 | A45 Viral Trend Scout | `ops/viral/brief-YYYY-MM-DD.md`: 3 candidate stories, ranked |
| 09:47 | A46 Viral Hook and Story Writer | `reels/viral/YYYY-MM-DD.json`: the script, 15 scored hooks, 3 title and caption options, sources checked |
| 11:17 | A47 Viral Producer | the finished reel: built, rendered, checked twice, delivered to Drive as `08 - VIRAL - <title>.mp4` plus its caption doc, recorded as slot 8 |
| 19:30 | automatic | posts to YouTube, Instagram, TikTok and Pinterest at once (tools/post_reels.py, slot 8) |

## What "viral" means here (non-negotiable)
1. **Shocking AND true.** The story must make people say "no way" and still be 100% real, from sources opened in the run. Never invent, exaggerate a number, or imply something false. A hook may be bold; it may never lie. If the payoff does not deliver what the hook promised, the hook is rejected. False shock gets accounts suppressed and destroys the brand.
2. **The first second decides everything.** Open on the most shocking image and line, not on context. Patterns that work: a number that sounds impossible ("A man paid 6 tonnes of gold for his own life. They killed him anyway."), a forbidden or hidden thing, a dead person or a disaster, "this is still happening today", an object the viewer owns with a dark secret, a direct "you" claim ("The ring on your finger may hold gold older than the Earth").
3. **Open loop.** The viewer must need the answer: hold the reveal until the end, but give a new jolt every 3 to 5 seconds (a twist, a number, a sound hit, a scene change).
4. **Loop ending.** The last line should flow back into the first frame where possible, so people watch twice. Rewatches are why our Shorts get 150% average view.
5. **Story subjects that travel worldwide:** death, money, power, crime, treasure, disasters, the human body, space, secrets, kings and empires, things in your pocket or on your hand. Gold must be at the heart of the story.
6. **Still the series:** Tally is on screen in every scene and the only voice; same look, same voice; sign-off "I'm Tally. Stay curious, and stay golden." (shortened delivery is fine). Over 30 seconds (aim 32 to 45; shorter is better for completion). Music 9% under a 100% voice, hard sound hits on every reveal. No em dashes, never mentions AI, no price predictions, never promotional, nothing Bangladesh-specific.
7. **Packaging is half the work:** on-screen hook text in the first frame (max 7 words), a YouTube title under 60 characters that sells the shock, a caption whose first line is the hook and whose last line asks a question people want to answer in comments, 3 to 5 precise hashtags (#gold first).

## How to score a hook (A46 writes 15, scores all, picks one)
Score 1 to 5 each: shock, curiosity gap, clarity in under 2 seconds, truth (must be 5), worldwide appeal, visual punch. Only a hook with truth 5 and a total of 25 or more may be used. Write the scores in the script under "hook_scores".

## Building (A47)
Follow reels/DAILY.md for claiming a number, writing reels/scripts/samples/NN.json, check.py, previews, rendering on GitHub Actions, fetching render-NN, the two checks and the Drive delivery, with these differences: slot 8; set "pattern": "viral"; Drive names `08 - VIRAL - <title>.mp4` and `08 - Caption - <title>`; record in done.md as "(NN.json, delivered YYYY-MM-DD slot 8)". If the reel is not excellent by 17:30 Dhaka, do not deliver a weak one: leave `08 - NOTE - no reel in this slot` and say why.
Every A47 run, in the same commit as the reel or the NOTE (CEO decision 84, 22 Dec): write `ops/status/A47.md` (create it if missing) with "Last run: <UTC time>", what was delivered (NN.json, title, Drive file) or why not, and anything blocked; start the commit message "A47".

## Formats to test first (CEO, 18 Dec, from competitor research shown by the owner)
Accounts reaching millions of views in days with simple 2D animation win on two formats. Test both before anything else:
1. **Guess first (interactive).** Show a situation and make the viewer guess before the answer: "Real or fake? One of these rings is solid gold.", "Which one is worth more?", "Guess how much gold is in a phone." The answer comes at the end; viewers comment their guess and rewatch. Every guess must have one true, sourced answer.
2. **Feel first (emotion, few words).** A short visual story about a person and their gold: a mother's bangles sold to pay for school, a miner's one lucky nugget, a ring lost for 40 years and found. Minimal narration, strong music, dramatic lighting, an ending that lands, so it travels across languages. Every story must be real and sourced.
Rules for both: on-screen text carries the hook in frame 1; Tally stays in the scene; under 40 seconds.

## Real data first (CEO decision 122, owner's order 31 Dec 2026)
Before choosing a story, hook, format or topic, read ops/PROTOCOL.md section 1a and the data it lists: ops/data/social/latest.json and ops/viral/scoreboard.md (what our audience watches), ops/data/cf/latest.json (whether reels send visitors to the site: referrers instagram.com, youtube.com, tiktok.com), ops/data/bing/latest.json "keywords" (what people search about gold) and the newest entry of ops/data/browser-insights.md. Name the numbers behind your choice in your commit message or status file. Need a search volume for a topic? Add it to ops/data/keyword-seeds.txt.

## Opening sources
Open sources with the WebFetch tool and search with WebSearch, never with curl or Python requests (the shell is refused by most sites). If one source will not open, verify the fact from another reliable source; a refused download is never a reason to leave a slot empty.
