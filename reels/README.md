> **How reels are made now (owner, 10 December 2026):** the studio agents only pitch and draft (`reels/pitches/backlog.md`, `reels/drafts/`, `reels/drafts/READY.md`). Claude builds each episode in the owner's chat, checks it, and uploads it with its caption to Google Drive under "Gold Tally Reels/<date>". The scheduled render is off; renders run only when started by hand.

> **Draft timing (A13, 13 December 2026, task from A09):** drafts are for the NEXT day's builds. A36 (16:07 Dhaka) names each draft `reels/drafts/<tomorrow's date>-<slug>.json`; A39 (20:17) checks and scores it and A38 (21:37) gives it the voice pass the same evening, so `reels/drafts/READY.md` holds checked, voiced drafts before the first build slot. Builders take only drafts listed in READY.md and otherwise backlog pitches; a draft dated for a later day is not built early.
>
> **Hook scenes (A13, 13 December 2026):** in a hook story scene with no bubble, put Tally at pos "right" so the lower-left captions never cover Tally, and keep the spoken hook to short phrases (captions show about four words at a time).

# Reels

> **Series standard (owner, 9 December 2026):** every reel is an episode of "Tally's gold stories". Read `CHARACTER.md` first: Tally stars in every reel and is the only voice (`series_voice` in voice/voice.json), at most one silent guest, story formula hook > question > beats > twist > payoff > sign-off, 35 to 60 seconds, visuals cued to spoken words, music bed at 9%. Reference episode: `scripts/samples/07.json`. Scene types added: `chain` (nodes with sym, label, cue, state "no"; note, note_cue), `collide` (title, cue), `earth` (mode sink or meteors, cue, coat_cue, label); `number` and others accept `cue`; props accept `pos` left or right. Retired scripts in `scripts/retired/` must not be copied.


The reels team writes 25 scripts a day; GitHub Actions turns each script into a branded 1080 x 1920 video with an ElevenLabs voice-over and word-by-word captions, four times a day, close to each reel's posting slot so prices are fresh.

## How a reel is made
1. **Plan** (A13 Reels Showrunner, 14:47 Dhaka): tomorrow's 25 topics, series mix, angles and slots in `reels/plan/<date>.md`.
2. **Script** (A36 Hook and Script Writer, 16:07 and 18:07): one JSON file per reel in `reels/scripts/<UTC date>/<NN>.json` (01 to 25).
3. **Edit** (A39 Reels Editor, 20:17): scores every script, fixes or rejects, runs `python3 reels/engine/check.py`.
4. **Voice** (A38 Voice Director, 21:37): voice lines read naturally, pronunciations in `reels/voice/voice.json`.
5. **Render** (`.github/workflows/reels.yml`, 01:30, 07:30, 13:30, 19:30 Dhaka): live prices filled in, voice generated, video built, kept as a workflow artifact for 14 days.
6. **Design** (A37 Motion Designer, 11:27): improves the scene templates in `reels/engine/template.html` and adds new scene types.
7. **Publish**: connected when the owner has created the accounts (Instagram, Facebook Page, YouTube, TikTok); see the game plan doc.

## Stories and characters (the default format)
At least 15 of the 25 daily reels are short stories with the cast: a real situation, a problem, a turn, and what the viewer learns. Stories hold attention far better than facts alone.

**Cast** (original characters, `reels/engine/characters.js`):
| who | Character | Voice (`reels/voice/voice.json` cast) |
| --- | --- | --- |
| tally | Tally, the gold coin mascot and guide; turns up with the answer | playful, bright |
| mira | Mira, a careful saver with family jewellery | warm |
| dev | Dev, a young professional buying his first gold | casual |
| karim | Karim, the experienced jeweller | older, calm |
| aisha | Aisha, a bride-to-be planning wedding gold | bright |
| sam | Sam, a first-time investor curious about bars and coins | friendly |

**Story scene** (`"type": "story"`): `setting` (shop, home, market), `characters` (up to 2: `who`, `pos` left/right/center, `expr` happy/worried/surprised/thinking/sad/angry/confident/neutral, `pose` idle/point/wave/shrug/hold/think/cheer, `emote` exclaim/question/sweat/idea/sparkle/heart/shock), optional `title` (the hook, big text), `bubble` (`{"who": "karim"}` puts the spoken line in a speech bubble typed in sync with the voice; who "narrator" = narration card), `prop` (necklace, ring, phone, scale, receipt, coins, magnifier, bar; with an optional `label`; held when a character's pose is hold; on `magnifier` a label of up to 8 characters is drawn inside the lens, sized to fit, for example `"585"`, `"750"`, `"22K916"`, and no label leaves the lens empty; longer labels sit under the prop), `camera` ("punch" zooms in on the first beat), `shake` (true on a surprise), `voice` (who speaks the line; defaults to the bubble's character, else the narrator).
Any scene can carry a `sticker` (`{"text": "WAIT!"}`): a playful tilted label that pops on the beat; use one or two per reel on the turn or the reveal. Fact scenes can carry a character too: `"with": {"who": "tally", "expr": "happy", "pose": "point"}` puts Tally beside a number, table or comparison. `"burst": "coins"` rains gold coins on a big reveal.

**Story shape:** 1. hook (story scene with `title`, a character in a moment of doubt) 2. the problem in their words (bubble) 3. the turn (Tally or Karim with the answer, `shake` or an emote) 4. the proof (number, rows or compare with `with` and live tokens) 5. the payoff (the character happy, using the tool) 6. end card. Stories are illustrative: say so in the caption; every figure in them is real or live.

## Motion and captions (automatic)
Captions stay steady at the lower left, up to four words at a time, in big heavy white type with a dark outline; the word being spoken turns gold. The owner prefers this calm style: do not add pop or zoom animation to captions. Transitions rotate between a gold wipe, an iris reveal and a zoom-blur. Hooks slam in word by word with a small impact shake; numbers count up and land with a ring pulse and burst lines; the background has turning light rays, drifting shapes and gold particles. Characters hop in, breathe, blink, tilt their heads and gesture while they talk, and look at whoever is speaking. Every reel is in English; the quality gate rejects other scripts.

## Script format
```json
{
  "id": "2026-12-10-07", "series": "gold-in-30-seconds", "series_label": "Gold in 30 seconds",
  "slot_utc": "2026-12-10T06:30Z",
  "title": "What 916 stamped on gold means",
  "scenes": [
    {"type": "hook", "kicker": "optional small line", "text": "12 words or fewer", "highlight": ["word"], "say": "what the voice says"},
    {"type": "number", "label": "...", "value": 91.6, "decimals": 1, "prefix": "", "suffix": "%", "sub": "...", "change": 0.42, "say": "..."},
    {"type": "rows", "title": "...", "rows": [["24K", "$120.76", "small note"]], "note": "...", "say": "..."},
    {"type": "list", "title": "...", "items": ["...", "...", "..."], "say": "..."},
    {"type": "statement", "kicker": "...", "text": "...", "highlight": ["word"], "source": "...", "say": "..."},
    {"type": "compare", "title": "...", "left": {"label": "...", "value": "...", "note": "...", "win": true}, "right": {"label": "...", "value": "..."}, "verdict": "...", "say": "..."},
    {"type": "gauge", "label": "Today's reading", "score": -0.1, "reading": "Neutral", "score_text": "...", "say": "..."},
    {"type": "end", "line": "...", "cta": "Open My Gold Vault", "say": "..."}
  ],
  "caption": "...", "hashtags": ["#gold", "..."],
  "link": "https://www.goldtallyinternational.com/<page>/?utm_source=instagram&utm_medium=social&utm_campaign=<series>",
  "sources": ["..."]
}
```
- First scene is always the hook, last is always the end card; 4 to 7 scenes; voice-over 45 to 115 words.
- Live prices: write tokens, never typed numbers: `{{worth:BDT:22:20:15}}` (value of 20 g of 22K in BDT less a 15% deduction; last two parts optional), `{{price:USD:22:g}}` (currency, karat 24/22/21/18/14, unit g/10g/tola/vori/oz/kg, optional decimals), `{{spot}}` (USD per troy ounce), `{{sym:USD}}`, `{{date}}`. A `value` field may hold a token. The render fails if the live feed is down, so a stale price is never published.
- `say` is written as it should be spoken ("twenty-two karat", "nine one six"); screen text uses figures ("22K", "916").

## Daily slots (UTC)
25 slots: every hour at :30 from 00:30 to 23:30, plus 12:00. Morning price reels go at 02:00 (South Asia morning), 07:00 (UK morning) and 12:30 (US morning) by swapping with the nearest slot. The Showrunner assigns slots in the plan.

## Run locally
`python3 reels/engine/render.py reels/scripts/samples/02.json --out /tmp/out --no-voice --frames 1 --allow-sample-data` writes one still per scene for review.
`--workers 2` renders two reels at once.

## Secrets (GitHub Actions)
`ELEVENLABS_API_KEY` (required for voice), `ELEVENLABS_VOICE_ID` (optional; otherwise `reels/voice/voice.json`).
