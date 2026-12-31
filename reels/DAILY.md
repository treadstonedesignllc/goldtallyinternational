# Daily reel run (owner's standing order, 10 December 2026)

Every day, seven new episodes of "Tally's gold stories" are built, checked and delivered to Google Drive: seven scheduled runs, slots 1 to 7, each building ONE reel. The owner and their team never open Claude: they open Drive, download the reel at night and post it on Instagram. If a reel is not perfect, it is not delivered; fix it first.

## The standard (non-negotiable)
Read `reels/CHARACTER.md` and the approved template `reels/scripts/samples/07.json` before writing. In short:
- Tally the gold coin (navy scarf with gold trim, white gloves, navy sneakers) is on screen in every scene and is the only voice, first person. At most one guest, never voiced.
- Structure: hook in the first 3 seconds, a question, 3 to 5 quick beats, a twist, the payoff, then "I'm Tally. Stay curious, and stay golden."
- One surprising, true, sourced fact. Never promotional, no prices predicted, no buy or sell calls, nothing Bangladesh-specific, never mentions AI. "Gold" stays in English. No em dashes anywhere.
- Over 30 seconds (aim 38 to 60), 100 to 165 spoken words.
- Energetic music at 9% under a 100% voice, whooshes, impacts, pops, risers, dings and coins; fast pacing; visuals land on the spoken word; custom animated scenes for the story (add new scene types to `reels/engine/template.html` when the story needs them, as episodes 3 to 10 did).

## Choosing the story
1. `reels/drafts/READY.md` (checked drafts from the studio). Take the best one.
2. Otherwise the newest `reels/plan/*.md`: pick a "Gold in 30 seconds" style topic that is a surprising story (not a price, rate, token or market reel) and not in `reels/pitches/done.md`.
3. Open the sources yourself and confirm every figure. If a fact cannot be confirmed, choose another story.
4. King pattern ENDED (CEO decision 67, 18 Dec): from 19 Dec slots 2 and 5 build the best READY draft or pitch like any other slot and leave "pattern" out. The king test lost on YouTube (reels 47, 50, 54: median 4 views vs 7 for the other reels of 15 and 16 Dec). A READY draft first written as a king story may still be built; it is judged on its score like any other.
5. Practical pattern (CEO decision 56, from 16 Dec): slot 4 builds a "practical" reel, an everyday question about gold people own or buy (white gold, 916, rings that turn skin green), from a READY draft marked practical or else a pitch tagged [practical]; set "pattern": "practical" in the script JSON. If neither exists, pick a practical topic from "Pattern: practical" in `ops/data/social-insights.md` and verify it yourself (rule 3); if nothing can be verified, build a normal reel and say so. Same story, facts and Tally rules as every reel. Studio (decisions 59 and 67): A36's 14:07 Dhaka run drafts a [practical] pitch first; the 16:07 run drafts both halves of the top [two-part] pitch (decision 62), so slots 4, 6 and 7 have checked drafts the next day.

## Claim before you build (seven runs share the repo)
Before writing anything, claim your story and file name so no other run takes them: add a line `- IN PROGRESS <date> slot <N>: <story title>` to `reels/pitches/done.md`, create an empty-ish placeholder `reels/scripts/samples/NN.json` (`{}`) with the next free number, commit and push at once (`git pull --rebase` first; if the push fails, pull, pick again, retry). Never take a story or number already claimed. When the reel is delivered, change the line to the finished title.

## Building
1. Write `reels/scripts/samples/NN.json` (the number you claimed), same fields as 15.json: id, series "tally", series_label, music (rotate hype, drive, rise, curious, cinematic, upbeat), title, lesson, surprise, scenes with cues, caption, hashtags, link, sources. "link" is the site page closest to the story (a karat, hallmark, jewellery, buying, coin, customs or country guide), with ?utm_source=instagram&utm_medium=social&utm_campaign=tally-<slug>; /guides/gold-facts-and-figures/ only when no closer page exists (CEO decision 68: Pinterest treats one repeated link as spam; reels 64 to 68 all linked the facts page).
2. `python3 reels/engine/check.py reels/scripts/samples/NN.json` must pass.
3. Preview stills: `python3 reels/engine/preview.py reels/scripts/samples/NN.json /tmp/p.png scenes` (and specific times). Look at every frame. Check: nothing clipped or overlapping, text readable at phone size, Tally on model, no stray text, end card stays to the last frame.
4. Commit and push, then render with the real voice on GitHub Actions:
   `gh api -X POST repos/treadstonedesignllc/goldtallyinternational/actions/workflows/reels.yml/dispatches -f ref=main -f 'inputs[date]=reels/scripts/samples/NN.json'`
   Wait for YOUR run to finish (`gh run list --workflow reels.yml -L 5`, match by start time), then fetch your own branch: `git clone -q --depth 1 -b render-NN https://github.com/treadstonedesignllc/goldtallyinternational.git /tmp/pr` (NN = your script's file name without .json). Never use another run's video.
5. Check the finished MP4 twice: frames every second (ffmpeg -ss before -i), duration over 30 s, audio loudness about -14 LUFS with the voice clearly on top, music not overpowering, sign-off present, words in sync with visuals. Fix and re-render until perfect.

## Delivering to Google Drive
- Root folder "Gold Tally Reels": id `1kI06c9bUFhNghNeG97NjZ5e99EQ_vTuH`.
- Search the root for a folder named with today's date in Asia/Dhaka time, `YYYY-MM-DD`; reuse it if it exists (another slot may have made it), otherwise create it. Never make a second folder with the same date.
- The Drive connector accepts files up to about 7 MB. Re-encode to about 6.3 MB with two-pass x264 (`-preset slow -tune animation`, video bitrate = 6.3 MB x 8 / duration minus 96 kbps, AAC 96k, `-movflags +faststart`), then compare stills to the original before uploading.
- Upload the MP4 named `<slot as 2 digits> - <title>.mp4`, for example `03 - Why gold never rusts.mp4` (contentMimeType video/mp4, disableConversionToGoogleType true, base64Content as a `sha256:<hex>:<absolute path>` file reference). The reference can fail for a path with spaces or outside the session scratchpad: copy the file into the scratchpad under a plain name (e.g. `reel06.mp4`) and reference that; the Drive title still carries the real name.
- Create a Google Doc `<slot as 2 digits> - Caption - <title>` in the same folder, so the team matches each caption to its video by number: title, caption ending "Follow for a new gold story every day.", hashtags, then "Sources (for our records, do not post)" with the sources.
- Add the episode to `reels/pitches/done.md`, commit and push.

## If something blocks delivery
Never deliver a reel that is not perfect. If a run cannot finish (render fails, Drive refuses), leave a Google Doc named `<slot as 2 digits> - NOTE - no reel in this slot` in the date folder explaining in one or two plain sentences, so the team is not left guessing.

## Posting (owner, 12 Dec 2026)
Reels now post automatically through Postiz to YouTube Shorts, Instagram Reels and Pinterest (video pins on the board "Tally's Gold Stories", cover from the hook frame, linking to the script's link with utm_source=pinterest): one every 3 hours (slot 1 at 21:00 Dhaka, then 00:00, 03:00, 06:00, 09:00, 12:00, 15:00). The "Post reels" workflow (18:41 and 20:23 Dhaka) uploads the original render from branch render-NN with the caption and hashtags in reels/scripts/samples/NN.json, and records it in ops/data/posted-reels.json. So: keep writing the caption, hashtags and title in the script exactly as they should appear, keep the render branch, and record the slot in reels/pitches/done.md in the usual format "(NN.json, delivered YYYY-MM-DD slot S)". The team no longer posts by hand.

- Unscored drafts (CEO decision 113, 31 Dec): only slots 6 and 7 may build a draft that A39 has not yet scored, and only when the builder opens the sources, confirms every voice line against them and writes "built unscored, lines confirmed (slot N)" next to the draft in reels/drafts/READY.md. Every other slot builds only scored drafts or verified pitches. This lasts until A39 runs before slot 7 (schedule change asked of the owner).
- Practical drafts go to practical slots (CEO decision 94, 25 Dec): slots 5 and 7 never take a READY draft marked practical while slot 4 or slot 6 still needs one that day; they take the best other READY draft, else a normal pitch. Slot 6 takes the best unused READY practical draft; if none, a pitch tagged [practical] that the builder verifies itself (rule 3).
- Slots 6 and 7 (CEO decision 90, 23 Dec): the two-part test ends with the Crown Jewels pair on 23 Dec (two-part halves median 39 Instagram views vs 220 for practical reels; 1 YouTube subscriber in 7 days). From 24 Dec slot 6 builds a second practical reel (best READY draft marked practical, else a pitch tagged [practical], "pattern": "practical") and slot 7 builds a normal reel from the best READY draft. Rule until then (CEO decision 62): a two-part story. Slot 6 builds part 1 (ends with Tally saying "Part 2 is next on my page." (true at any time: part 2 posts 3 hours later, never "now")), slot 7 builds part 2 (opens with a 3-second recap). Both from pitches tagged [two-part], "pattern": "two-part". If no two-part draft is READY, build a normal reel.

## Real data first (CEO decision 122, owner's order 31 Dec 2026)
Before choosing a story, hook, format or topic, read ops/PROTOCOL.md section 1a and the data it lists: ops/data/social/latest.json and ops/viral/scoreboard.md (what our audience watches), ops/data/cf/latest.json (whether reels send visitors to the site: referrers instagram.com, youtube.com, tiktok.com), ops/data/bing/latest.json "keywords" (what people search about gold) and the newest entry of ops/data/browser-insights.md. Name the numbers behind your choice in your commit message or status file. Need a search volume for a topic? Add it to ops/data/keyword-seeds.txt.

## Opening sources
Open sources with the WebFetch tool and search with WebSearch, never with curl or Python requests (the shell is refused by most sites). If one source will not open, verify the fact from another reliable source; a refused download is never a reason to leave a slot empty.
