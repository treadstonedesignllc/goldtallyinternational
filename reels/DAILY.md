# Daily reel run (owner's standing order, 10 December 2026)

Every day, one new episode of "Tally's gold stories" is built, checked and delivered to Google Drive. The owner and their team never open Claude: they open Drive, download the reel at night and post it on Instagram. If a reel is not perfect, it is not delivered; fix it first.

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

## Building
1. Write `reels/scripts/samples/NN.json` (next number), same fields as 15.json: id, series "tally", series_label, music (rotate hype, drive, rise, curious, cinematic, upbeat), title, lesson, surprise, scenes with cues, caption, hashtags, link, sources.
2. `python3 reels/engine/check.py reels/scripts/samples/NN.json` must pass.
3. Preview stills: `python3 reels/engine/preview.py reels/scripts/samples/NN.json /tmp/p.png scenes` (and specific times). Look at every frame. Check: nothing clipped or overlapping, text readable at phone size, Tally on model, no stray text, end card stays to the last frame.
4. Commit and push, then render with the real voice on GitHub Actions:
   `gh api -X POST repos/treadstonedesignllc/goldtallyinternational/actions/workflows/reels.yml/dispatches -f ref=main -f 'inputs[date]=reels/scripts/samples/NN.json'`
   Wait for the run (`gh run list --workflow reels.yml -L 1`), then fetch: `git clone -q --depth 1 -b preview-renders https://github.com/treadstonedesignllc/goldtallyinternational.git /tmp/pr`.
5. Check the finished MP4 twice: frames every second (ffmpeg -ss before -i), duration over 30 s, audio loudness about -14 LUFS with the voice clearly on top, music not overpowering, sign-off present, words in sync with visuals. Fix and re-render until perfect.

## Delivering to Google Drive
- Root folder "Gold Tally Reels": id `1kI06c9bUFhNghNeG97NjZ5e99EQ_vTuH`.
- Create a folder named with today's date in Asia/Dhaka time, `YYYY-MM-DD`, inside the root (skip creating it if it already exists).
- The Drive connector accepts files up to about 7 MB. Re-encode to about 6.3 MB with two-pass x264 (`-preset slow -tune animation`, video bitrate = 6.3 MB x 8 / duration minus 96 kbps, AAC 96k, `-movflags +faststart`), then compare stills to the original before uploading.
- Upload the MP4 named `<title>.mp4` (contentMimeType video/mp4, disableConversionToGoogleType true, base64Content as a `sha256:<hex>:<absolute path>` file reference).
- Create a Google Doc `Caption <date>` in the same folder: title, caption ending "Follow for a new gold story every day.", hashtags, then "Sources (for our records, do not post)" with the sources.
- Add the episode to `reels/pitches/done.md`, commit and push.

## If something blocks delivery
Never deliver a reel that is not perfect. If a run cannot finish (render fails, Drive refuses), leave a Google Doc named `NOTE <date> - no reel today` in the date folder explaining in one or two plain sentences, so the team is not left guessing.
