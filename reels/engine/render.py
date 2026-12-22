#!/usr/bin/env python3
"""Gold Tally International reel renderer.

Turns one script file (reels/scripts/<date>/<NN>.json) into a 1080 x 1920 MP4:
live price tokens filled in, ElevenLabs voice-over with word timings, animated
branded scenes captured frame by frame with Playwright, word-by-word captions,
optional music bed, encoded with ffmpeg.

Usage:
  python3 reels/engine/render.py reels/scripts/2026-12-10/01.json --out reels/out
  options: --no-voice (estimate timings, silent track), --frames N (preview stills only)

Environment (GitHub Actions secrets):
  ELEVENLABS_API_KEY   required for voice
  ELEVENLABS_VOICE_ID  optional, defaults to reels/voice/voice.json
"""
import argparse, base64, json, os, re, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENGINE = ROOT / "reels" / "engine"
FPS = 30
OZT = 31.1034768
TOLA = 11.6638038
VORI = 11.664
PURITY = {"24": 1.0, "22": 0.9167, "21": 0.875, "18": 0.75, "14": 0.585}
UNITS = {"g": 1.0, "10g": 10.0, "tola": TOLA, "vori": VORI, "oz": OZT, "kg": 1000.0}
SYMBOL = {"USD": "$", "GBP": "£", "EUR": "€", "INR": "₹", "AED": "AED ", "PKR": "Rs ", "BDT": "৳", "SAR": "SAR ", "CAD": "C$", "AUD": "A$", "MYR": "RM ", "SGD": "S$", "TRY": "₺", "NGN": "₦"}


# ---------------------------------------------------------------- live data
def fetch_json(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": "GoldTallyReels/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def live_data(allow_sample=False):
    """Spot gold in USD per troy ounce plus FX rates. Fails loudly unless allow_sample."""
    try:
        spot = fetch_json("https://xaus.com/api/v1/spot")
        oz = float(spot.get("spot_usd_oz") or (spot.get("xau") or {}).get("price"))
        fx = fetch_json("https://open.er-api.com/v6/latest/USD")["rates"]
        return {"oz": oz, "fx": fx, "as_of": spot.get("price_as_of") or spot.get("updated_at") or time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime()), "live": True}
    except Exception as e:
        if not allow_sample:
            raise SystemExit(f"Live price feed failed ({e}); refusing to render a price reel with stale data.")
        brief = json.loads((ROOT / "src/static/data/market-brief.json").read_text())
        m = re.search(r"\$([\d,]+(?:\.\d+)?)", brief.get("headline", "") + " " + brief.get("price_note", ""))
        oz = float(m.group(1).replace(",", "")) if m else 3750.0
        return {"oz": oz, "fx": {"USD": 1, "GBP": .74, "EUR": .86, "INR": 88.0, "AED": 3.6725, "PKR": 281.0, "BDT": 122.0, "SAR": 3.75}, "as_of": "sample", "live": False}


def price(d, cur, karat, unit):
    usd = d["oz"] / OZT * PURITY[str(karat)] * UNITS[unit]
    return usd * float(d["fx"].get(cur, 1.0))


def fill_tokens(obj, d):
    """Replace {{price:CUR:KARAT:UNIT[:DEC]}}, {{spot}}, {{date}} in every string; numeric fields may hold a token too."""
    def one(m):
        parts = m.group(1).split(":")
        if parts[0] == "spot":
            return f"{d['oz']:,.0f}"
        if parts[0] == "date":
            return time.strftime("%-d %B %Y", time.gmtime())
        if parts[0] == "price":
            cur, k, u = parts[1], parts[2], parts[3]
            dec = int(parts[4]) if len(parts) > 4 else (2 if u == "g" and cur in ("USD", "GBP", "EUR") else 0)
            return f"{price(d, cur, k, u):,.{dec}f}"
        if parts[0] == "worth":
            # {{worth:CUR:KARAT:GRAMS[:DEDUCT_PERCENT[:DEC]]}}: value of that many grams, less a deduction
            cur, k, grams = parts[1], parts[2], float(parts[3])
            ded = float(parts[4]) if len(parts) > 4 and parts[4] else 0.0
            dec = int(parts[5]) if len(parts) > 5 else 0
            return f"{price(d, cur, k, 'g') * grams * (1 - ded / 100):,.{dec}f}"
        if parts[0] == "sym":
            return SYMBOL.get(parts[1], parts[1] + " ")
        return m.group(0)
    if isinstance(obj, dict):
        out = {k: fill_tokens(v, d) for k, v in obj.items()}
        if isinstance(out.get("value"), str) and re.fullmatch(r"-?[\d,]+(\.\d+)?", out["value"]):
            out["value"] = float(out["value"].replace(",", ""))
        return out
    if isinstance(obj, list):
        return [fill_tokens(v, d) for v in obj]
    if isinstance(obj, str):
        return re.sub(r"\{\{([^}]+)\}\}", one, obj)
    return obj


# ---------------------------------------------------------------- voice
def load_voice_cfg():
    p = ROOT / "reels/voice/voice.json"
    return json.loads(p.read_text()) if p.exists() else {}


def respell(text, cfg):
    for k, v in (cfg.get("pronunciations") or {}).items():
        text = re.sub(r"\b" + re.escape(k) + r"\b", v, text)
    return text


def elevenlabs(text, cfg):
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        return None
    voice = os.environ.get("ELEVENLABS_VOICE_ID") or cfg.get("voice_id")
    body = {"text": text, "model_id": cfg.get("model_id", "eleven_multilingual_v2"),
            "voice_settings": cfg.get("voice_settings", {"stability": 0.45, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 1.05})}
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128",
                                 data=json.dumps(body).encode(), method="POST",
                                 headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        j = json.loads(r.read().decode())
    al = j.get("alignment") or j.get("normalized_alignment")
    return base64.b64decode(j["audio_base64"]), al


def words_from_alignment(spoken, al, shown_words):
    """Character timings -> word timings; captions show the script's own words (same word count after respelling)."""
    chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    out, cur, s0 = [], "", None
    for c, a, b in zip(chars, st, en):
        if c.isspace():
            if cur:
                out.append({"w": cur, "start": s0, "end": last}); cur = ""
            continue
        if not cur:
            s0 = a
        cur += c; last = b
    if cur:
        out.append({"w": cur, "start": s0, "end": last})
    if len(out) == len(shown_words):
        for o, w in zip(out, shown_words):
            o["w"] = w
    return out


def estimate_words(text, start=0.35, wps=2.75):
    t, out = start, []
    for w in text.split():
        d = max(0.18, len(w) / 13.0 + 1 / wps * 0.6)
        if re.search(r"[.!?]$", w): d += 0.28
        elif re.search(r"[,;:]$", w): d += 0.12
        out.append({"w": w, "start": round(t, 3), "end": round(t + d * 0.9, 3)}); t += d
    return out


# ---------------------------------------------------------------- timeline
def voice_for(scene, cfg):
    cast = cfg.get("cast") or {}
    if cfg.get("series_voice"):
        # the series has one voice: every line is spoken by the main character
        who = cfg["series_voice"]
        return who, cast.get(who) or cfg.get("voice_id")
    who = scene.get("voice") or ((scene.get("bubble") or {}).get("who")) or "narrator"
    return who, (cast.get(who) or cast.get("narrator") or os.environ.get("ELEVENLABS_VOICE_ID") or cfg.get("voice_id"))


def tts_scene(text, voice_id, cfg):
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key or not text:
        return None
    body = {"text": text, "model_id": cfg.get("model_id", "eleven_multilingual_v2"),
            "voice_settings": cfg.get("voice_settings", {"stability": 0.45, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True, "speed": 1.05})}
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}/with-timestamps?output_format=mp3_44100_128",
                                 data=json.dumps(body).encode(), method="POST",
                                 headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                j = json.loads(r.read().decode())
            return base64.b64decode(j["audio_base64"]), (j.get("alignment") or j.get("normalized_alignment"))
        except Exception as e:
            print(f"voice attempt {attempt + 1} failed: {type(e).__name__}", flush=True)
            if attempt == 2:
                raise
            time.sleep(3 * (attempt + 1))


def build_timeline(script, use_voice=True):
    """Each scene's line is voiced on its own (its character's voice), then laid end to end.
    Returns (clips [(start, bytes)], words, duration); scene start/end and word ranges are written into the scenes."""
    cfg = load_voice_cfg()
    GAP, t = 0.08, 0.0
    words, clips = [], []
    for i, sc in enumerate(script["scenes"]):
        say = (sc.get("say") or "").strip()
        sc["start"] = round(t, 3)
        sc["w0"] = len(words)
        lead = 0.15 if i == 0 else 0.05
        dur = 0.0
        if say:
            shown = say.split()
            res = None
            if use_voice:
                who, vid = voice_for(sc, cfg)
                print(f"voice scene {i + 1}/{len(script['scenes'])}", flush=True)
                res = tts_scene(respell(say, cfg), vid, cfg)
            if res:
                audio, al = res
                ws = words_from_alignment(respell(say, cfg), al, shown)
                for w in ws:
                    w["start"] = round(w["start"] + t + lead, 3); w["end"] = round(w["end"] + t + lead, 3)
                clips.append((t + lead, audio))
                dur = (al["character_end_times_seconds"][-1] if al and al.get("character_end_times_seconds") else ws[-1]["end"] - t) + lead
            else:
                ws = estimate_words(say, start=t + lead)
                dur = ws[-1]["end"] - t + 0.1
            words += ws
        sc["w1"] = len(words)
        hold = float(sc.get("hold", 0))
        if sc.get("type") == "end":
            hold = max(hold, 1.5)
        dur = max(dur + GAP + hold, float(sc.get("min", 1.6)))
        t += dur
        sc["end"] = round(t, 3)
    return clips, words, round(t + 0.15, 2)


SFX_GAIN = {"geiger": .42, "whoosh": .34, "whoosh2": .34, "impact": .5, "pop": .3, "riser": .32, "ding": .3, "coin": .32}

def _cue(sc, words, cue, fallback):
    """Local time (from scene start) of the first spoken word in the scene that starts with `cue`."""
    if cue is None:
        return fallback
    if isinstance(cue, (int, float)):
        return float(cue)
    c = re.sub(r"[^a-z0-9%]", "", str(cue).lower())
    for w in words[sc.get("w0", 0):sc.get("w1", 0)]:
        if re.sub(r"[^a-z0-9%]", "", str(w.get("w", "")).lower()).startswith(c):
            return w["start"] - sc["start"]
    return fallback

def sfx_events(script, words):
    """Sound design: a whoosh on every scene change, impacts on reveals, pops on bubbles and list items, a riser into the twist."""
    ev = []
    sc = script["scenes"]
    for i, s in enumerate(sc):
        st, t = s["start"], s.get("type")
        if i > 0:
            ev.append((max(0, st - 0.12), "whoosh" if i % 2 else "whoosh2"))
        if s.get("riser"):
            ev.append((max(0, st - 1.9), "riser"))
        if i == 0 and s.get("title"):
            ev.append((st + 0.22, "impact"))
        if s.get("bubble"):
            ev.append((st + 0.18, "pop"))
        if t == "number":
            ev.append((st + _cue(s, words, s.get("cue"), 0.2), "impact"))
            ev.append((st + _cue(s, words, s.get("cue"), 0.2) + 1.3, "coin"))
        if t == "collide":
            ev.append((st + _cue(s, words, s.get("cue"), 3), "impact"))
        if t == "cube":
            ev.append((st + _cue(s, words, s.get("size_cue"), 2), "impact"))
            if s.get("compare_cue"):
                ev.append((st + _cue(s, words, s.get("compare_cue"), 3), "pop"))
        if t == "breakdown":
            for k, p in enumerate(s.get("parts", [])):
                at = _cue(s, words, p.get("cue"), 0.45 + k * 0.55)
                ev.append((st + at, "impact" if p.get("highlight") else "pop"))
        if t == "chain":
            for n in s.get("nodes", []):
                if n.get("cue"):
                    ev.append((st + _cue(s, words, n["cue"], 0.3), "impact" if n.get("state") == "no" else "pop"))
        if t == "hammer":
            a0 = _cue(s, words, s.get("cue_start"), 0.3)
            b0 = max(a0 + 1, _cue(s, words, s.get("cue_end"), a0 + 2.4))
            n = s.get("hits", 6)
            for k in range(n):
                ev.append((st + a0 + (b0 - a0) * k / (n - 1), "impact" if k == n - 1 else "coin"))
            if s.get("room_cue"):
                ev.append((st + _cue(s, words, s["room_cue"], 3), "pop"))
        if t == "wire":
            ev.append((st + _cue(s, words, s.get("cue_start"), 0.3), "riser"))
            for f in s.get("flags", []):
                a0 = _cue(s, words, s.get("cue_start"), 0.3); b0 = max(a0 + .8, _cue(s, words, s.get("cue_end"), a0 + 2.4))
                # flags pop when the eased wire passes them; approximate with the eased inverse
                frac = f["km"] / s["km"]; u = next((k / 200 for k in range(201) if (k / 200) ** 2 * (3 - 2 * k / 200) >= frac - 0.06), 1.0)
                ev.append((st + a0 + (b0 - a0) * u, "pop"))
        if t == "xray":
            ev.append((st + _cue(s, words, s.get("cue"), .4), "riser"))
            ev.append((st + _cue(s, words, s.get("amount_cue"), 2), "impact"))
        if t == "versus":
            ev.append((st + _cue(s, words, s.get("left_cue"), .5), "pop"))
            ev.append((max(0, st + _cue(s, words, s.get("right_cue"), 2) + .9 - 1.9), "riser"))
            ev.append((st + _cue(s, words, s.get("right_cue"), 2) + .9, "impact"))
        if t == "ageing":
            ev.append((st + _cue(s, words, s.get("iron_cue"), 1), "pop"))
            ev.append((st + _cue(s, words, s.get("silver_cue"), 2), "pop"))
            ev.append((st + _cue(s, words, s.get("gold_cue"), 3), "ding"))
        if t == "shield":
            ev.append((st + _cue(s, words, s.get("label_cue"), 2), "pop"))
        if t == "flask":
            m0 = _cue(s, words, s.get("cue"), .4)
            ev.append((st + m0, "whoosh2"))
            ev.append((st + _cue(s, words, s.get("color_cue"), m0 + 1.5), "pop"))
            ev.append((st + _cue(s, words, s.get("dissolve_cue"), m0 + 2.5), "impact"))
        if t == "dig":
            sw0 = _cue(s, words, s.get("swing_cue"), .4)
            ev.append((st + sw0, "whoosh"))
            ev.append((st + max(sw0 + .35, _cue(s, words, s.get("hit_cue"), sw0 + 1)), "impact"))
            ev.append((st + _cue(s, words, s.get("depth_cue"), sw0 + 1.8), "pop"))
        if t == "scales":
            ev.append((st + .45, "coin"))
            ov0 = _cue(s, words, s.get("over_cue"), 1.2)
            ev.append((st + ov0, "riser"))
            ev.append((st + ov0 + .25, "pop"))
            ev.append((st + _cue(s, words, s.get("break_cue"), ov0 + 2), "impact"))
        if t == "roots":
            g0 = _cue(s, words, s.get("grow_cue"), .3)
            ev.append((st + g0, "whoosh"))
            r0 = max(g0 + 1, _cue(s, words, s.get("reach_cue"), g0 + 2))
            ev.append((st + r0, "impact"))
            ev.append((st + _cue(s, words, s.get("pump_cue"), r0 + 1), "riser"))
        if t == "leafzoom":
            z0 = _cue(s, words, s.get("cue"), .4)
            ev.append((st + z0, "whoosh2"))
            ev.append((st + _cue(s, words, s.get("found_cue"), z0 + 1.8), "ding"))
            ev.append((st + _cue(s, words, s.get("tag_cue"), z0 + 2.6), "pop"))
        if t == "treemap":
            a0 = _cue(s, words, s.get("cue"), .4)
            ev.append((st + a0, "whoosh"))
            h0 = _cue(s, words, s.get("hot_cue"), a0 + 1.2)
            ev.append((st + h0, "ding"))
            ev.append((st + _cue(s, words, s.get("x_cue"), h0 + 1), "impact"))
        if t == "route":
            a0 = _cue(s, words, s.get("cue"), .3)
            ev.append((st + a0, "whoosh"))
            b0 = max(a0 + 1.2, _cue(s, words, s.get("end_cue"), a0 + 2.8))
            for fr in (.62, 1.0):
                u = next((k / 200 for k in range(201) if (k / 200) ** 2 * (3 - 2 * k / 200) >= fr - .05), 1.0)
                ev.append((st + a0 + (b0 - a0) * u, "pop"))
        if t == "rain":
            a0 = _cue(s, words, s.get("cue"), .3)
            for k in range(5):
                ev.append((st + a0 + k * .45, "coin"))
        if t == "drop":
            c1 = _cue(s, words, s.get("cue_from"), .4)
            ev.append((st + c1, "pop"))
            ev.append((st + _cue(s, words, s.get("cue_to"), c1 + 1.6), "impact"))
        if t == "words":
            a0 = _cue(s, words, s.get("seed_cue"), .3)
            ev.append((st + a0 + .6, "pop"))
            w0 = _cue(s, words, s.get("word_cue"), a0 + 1); w1 = max(w0 + .8, _cue(s, words, s.get("end_cue"), w0 + 2))
            n = len(s.get("words", []))
            for k in range(n):
                ev.append((st + w0 + (w1 - w0) * k / max(1, n - 1), "ding" if k == n - 1 else "whoosh2"))
        if t == "balance":
            c0 = _cue(s, words, s.get("coin_cue"), .3)
            ev.append((st + c0 + .35, "coin"))
            s0 = _cue(s, words, s.get("seed_cue"), c0 + 1); s1 = max(s0 + .8, _cue(s, words, s.get("count_cue"), s0 + 2))
            ev.append((max(0, st + s1 - 1.9), "riser"))
            ev.append((st + s1, "impact"))
        if t == "pie":
            f0 = _cue(s, words, s.get("full_cue"), .3)
            ev.append((st + f0, "pop")); ev.append((st + f0 + .8, "ding"))
            ev.append((st + _cue(s, words, s.get("part_cue"), f0 + 2.5), "impact"))
        if t == "family":
            g0 = _cue(s, words, s.get("gold_cue"), .2)
            ev.append((st + g0, "pop"))
            ev.append((st + _cue(s, words, s.get("silver_cue"), g0 + 1), "pop"))
            ev.append((st + _cue(s, words, s.get("family_cue"), 2), "whoosh2"))
            q0 = _cue(s, words, s.get("q_cue"), 3)
            ev.append((st + q0 - .5, "pop")); ev.append((st + q0, "ding"))
        if t == "atom":
            if s.get("mode") == "shrink":
                ev.append((st + _cue(s, words, s.get("heavy_cue"), 1.5), "pop"))
                k0 = _cue(s, words, s.get("shrink_cue"), 3)
                ev.append((max(0, st + k0 - 1.9), "riser")); ev.append((st + k0, "impact"))
            else:
                ev.append((st + _cue(s, words, s.get("core_cue"), .2), "impact"))
                sp0 = _cue(s, words, s.get("speed_cue"), 2.5)
                ev.append((st + sp0, "whoosh")); ev.append((st + sp0 + 1.1, "ding"))
        if t == "beam":
            s0 = _cue(s, words, s.get("silver_cue"), .4)
            ev.append((st + s0, "whoosh2"))
            u0 = _cue(s, words, s.get("uv_cue"), s0 + 1)
            ev.append((st + u0, "pop"))
            g0 = _cue(s, words, s.get("gold_cue"), u0 + 2)
            ev.append((st + g0, "whoosh2"))
            ev.append((st + _cue(s, words, s.get("blue_cue"), g0 + .5), "impact"))
        if t == "thermo":
            h0 = _cue(s, words, s.get("hot_cue"), .6)
            ev.append((st + h0, "pop"))
            c0 = _cue(s, words, s.get("cold_cue"), h0 + 2)
            ev.append((st + c0, "whoosh"))
            ev.append((st + _cue(s, words, s.get("liquid_cue"), c0 + 1.2), "ding"))
        if t == "scope":
            m = s.get("mode", "build")
            if m == "build":
                h0 = _cue(s, words, s.get("hex_cue"), .6); h1 = max(h0 + .6, _cue(s, words, s.get("hex_end_cue"), h0 + 1.2))
                ev.append((st + h0, "whoosh2")); ev.append((st + h1, "ding"))
                ev.append((st + _cue(s, words, s.get("size_cue"), h1 + 1), "pop"))
            elif m == "coat":
                b0 = _cue(s, words, s.get("metal_cue"), .6)
                ev.append((st + b0, "pop"))
                g0 = _cue(s, words, s.get("gold_cue"), b0 + 1.5)
                ev.append((st + g0, "whoosh")); ev.append((st + g0 + .9, "coin"))
            elif m == "ir":
                i0 = _cue(s, words, s.get("ir_cue"), .5)
                ev.append((st + i0, "whoosh2"))
                g0 = _cue(s, words, s.get("gold_cue"), i0 + 2)
                ev.append((st + g0, "ding"))
                ev.append((st + _cue(s, words, s.get("silver_cue"), g0 + 1.2), "pop"))
            else:
                f0 = _cue(s, words, s.get("flow_cue"), .4)
                ev.append((st + f0, "whoosh"))
                m0 = _cue(s, words, s.get("mass_cue"), f0 + 2)
                ev.append((max(0, st + m0 - 1.9), "riser")); ev.append((st + m0, "impact"))
                ev.append((st + _cue(s, words, s.get("golf_cue"), m0 + 1.5), "pop"))
        if t == "cup":
            m = s.get("mode", "flip")
            if m == "flip":
                f0 = _cue(s, words, s.get("front_cue"), .8)
                ev.append((st + f0, "pop"))
                r0 = _cue(s, words, s.get("red_cue"), f0 + 2.2)
                ev.append((st + r0 - .1, "whoosh2")); ev.append((st + r0 + .1, "impact"))
            elif m == "zoom":
                z0 = _cue(s, words, s.get("zoom_cue"), .3)
                ev.append((st + z0, "whoosh"))
                g0 = _cue(s, words, s.get("gold_cue"), z0 + 1)
                ev.append((st + g0, "coin"))
                ev.append((st + _cue(s, words, s.get("silver_cue"), g0 + .6), "pop"))
                n0 = _cue(s, words, s.get("size_cue"), g0 + 1.8)
                ev.append((st + n0, "ding"))
                ev.append((st + _cue(s, words, s.get("salt_cue"), n0 + 1.5) - .3, "pop"))
            else:
                f0 = _cue(s, words, s.get("flow_cue"), .4)
                ev.append((st + f0, "whoosh2"))
                l0 = _cue(s, words, s.get("line_cue"), f0 + 1.5)
                ev.append((st + l0, "impact"))
                g0 = _cue(s, words, s.get("green_cue"), l0 + 1.5)
                ev.append((st + g0, "pop")); ev.append((st + g0 + .5, "ding"))
        if t == "statue":
            m = s.get("mode", "coat")
            if m == "coat":
                g0 = _cue(s, words, s.get("gold_cue"), .2)
                ev.append((st + g0, "ding"))
                t0 = _cue(s, words, s.get("tall_cue"), g0 + 1)
                ev.append((st + t0, "pop"))
                c0 = _cue(s, words, s.get("coat_cue"), t0 + 1.2)
                ev.append((st + c0, "whoosh2"))
                ev.append((st + _cue(s, words, s.get("hide_cue"), c0 + 1.6), "impact"))
            elif m == "drop":
                d0 = _cue(s, words, s.get("date_cue"), .2)
                ev.append((st + d0, "pop"))
                s0 = _cue(s, words, s.get("snap_cue"), d0 + 1.5)
                ev.append((st + s0, "whoosh"))
                f1 = max(s0 + .4, _cue(s, words, s.get("crash_cue"), s0 + .8))
                ev.append((st + f1, "impact"))
            else:
                c0 = _cue(s, words, s.get("chip_cue"), .4)
                ev.append((st + c0, "pop"))
                g0 = max(c0 + .8, _cue(s, words, s.get("gold_cue"), c0 + 1.6))
                ev.append((st + g0, "ding")); ev.append((st + g0 + .3, "coin"))
        if t == "egg":
            m = s.get("mode", "market")
            if m == "market":
                f0 = _cue(s, words, s.get("flea_cue"), .3)
                ev.append((st + f0, "pop"))
                p0 = _cue(s, words, s.get("price_cue"), f0 + 1.5)
                ev.append((st + p0, "coin"))
                ev.append((st + _cue(s, words, s.get("scrap_cue"), p0 + 1.5), "impact"))
            elif m == "saved":
                n0 = _cue(s, words, s.get("no_cue"), 1.2)
                for k in range(3):
                    ev.append((st + n0 + k * .28, "impact" if k == 0 else "pop"))
                c0 = max(n0 + 1, _cue(s, words, s.get("cold_cue"), n0 + 2))
                ev.append((st + c0, "ding"))
            else:
                s0 = _cue(s, words, s.get("search_cue"), .3)
                ev.append((st + s0, "pop"))
                o0 = _cue(s, words, s.get("open_cue"), s0 + 1.5)
                ev.append((st + o0, "whoosh2")); ev.append((st + o0 + .4, "ding"))
                t0 = _cue(s, words, s.get("tag_cue"), o0 + 1.5)
                ev.append((max(0, st + t0 - 1.9), "riser")); ev.append((st + t0, "impact"))
        if t == "foil":
            m = s.get("mode", "fire")
            if m == "shell":
                s0 = _cue(s, words, s.get("shell_cue"), .4)
                ev.append((st + s0, "whoosh2"))
                p0 = max(s0 + .6, _cue(s, words, s.get("paper_cue"), s0 + 1))
                ev.append((st + p0, "pop"))
                h0 = max(p0 + .5, _cue(s, words, s.get("hit_cue"), p0 + 1))
                ev.append((st + h0, "impact")); ev.append((st + h0 + .7, "pop"))
            elif m == "core":
                e0 = _cue(s, words, s.get("empty_cue"), 1)
                ev.append((st + e0, "pop"))
                ev.append((st + _cue(s, words, s.get("nucleus_cue"), e0 + 1.5), "ding"))
            elif m == "fire":
                f0 = _cue(s, words, s.get("fire_cue"), .6)
                ev.append((st + f0, "whoosh2"))
                ev.append((st + _cue(s, words, s.get("thin_cue"), f0 + 2), "pop"))
            elif m == "through":
                ev.append((st + _cue(s, words, s.get("pass_cue"), .8), "ding"))
            else:
                b0 = _cue(s, words, s.get("back_cue"), 1.5)
                ev.append((st + b0, "impact")); ev.append((st + b0 + .35, "pop"))
        if t == "sea":
            m = s.get("mode", "ship")
            if m == "ship":
                ev.append((st + _cue(s, words, s.get("ship_cue"), .3), "pop"))
                r0 = _cue(s, words, s.get("route_cue"), 1.2)
                ev.append((st + r0, "whoosh2"))
                s0 = _cue(s, words, s.get("sample_cue"), r0 + 1.5)
                ev.append((st + s0, "pop")); ev.append((st + s0 + .3, "ding"))
            elif m == "found":
                f0 = _cue(s, words, s.get("found_cue"), 1.4)
                ev.append((st + f0, "impact")); ev.append((st + f0 + .8, "pop"))
            else:
                h0 = _cue(s, words, s.get("hope_cue"), .8)
                for k in range(3):
                    ev.append((st + h0 + k * .35, "pop"))
                ev.append((st + h0 + 1.2, "coin"))
        if t == "lake":
            m = s.get("mode", "ceremony")
            if m == "ceremony":
                ev.append((st + _cue(s, words, s.get("place_cue"), .2), "pop"))
                g0 = _cue(s, words, s.get("dust_cue"), .8)
                ev.append((st + g0, "ding")); ev.append((st + g0 + .4, "coin"))
                ev.append((st + _cue(s, words, s.get("raft_cue"), 2.2), "whoosh2"))
            elif m == "offer":
                t0 = _cue(s, words, s.get("throw_cue"), .6)
                for k in range(4):
                    ev.append((st + t0 + k * .44, "coin"))
                ev.append((st + t0 + 1.2, "pop"))
            elif m == "drain":
                c0 = _cue(s, words, s.get("cut_cue"), 1.0)
                ev.append((st + c0, "impact"))
                ev.append((st + _cue(s, words, s.get("drop_cue"), c0 + 1.2), "whoosh"))
            elif m == "found":
                f0 = _cue(s, words, s.get("gold_cue"), .4)
                for k in range(3):
                    ev.append((st + f0 + k * .2, "pop"))
                e0 = _cue(s, words, s.get("emerald_cue"), f0 + 1.2)
                ev.append((st + e0, "ding"))
                ev.append((st + _cue(s, words, s.get("collapse_cue"), e0 + 1.5), "impact"))
            elif m == "raft":
                ev.append((st + _cue(s, words, s.get("cue"), .3), "impact"))
                ev.append((st + _cue(s, words, s.get("cue"), .3) + .4, "coin"))
                ev.append((st + _cue(s, words, s.get("size_cue"), 1.6), "pop"))
                ev.append((st + _cue(s, words, s.get("museum_cue"), 2.6), "pop"))
        if t == "crown":
            m = s.get("mode", "bath")
            if m == "bath":
                b0 = _cue(s, words, s.get("bath_cue"), .6)
                ev.append((st + .15, "pop")); ev.append((st + b0, "whoosh2"))
                s0 = _cue(s, words, s.get("spill_cue"), b0 + 1)
                ev.append((st + s0, "pop"))
                e0 = _cue(s, words, s.get("eureka_cue"), s0 + 2)
                ev.append((max(0, st + e0 - 1.9), "riser")); ev.append((st + e0, "impact"))
            elif m == "density":
                g0 = _cue(s, words, s.get("gold_cue"), .4)
                ev.append((st + g0, "coin"))
                s0 = _cue(s, words, s.get("silver_cue"), g0 + 1.2)
                ev.append((st + s0, "pop"))
                ev.append((st + _cue(s, words, s.get("space_cue"), s0 + 1.2), "ding"))
            elif m == "overflow":
                g0 = _cue(s, words, s.get("gold_cue"), .4)
                ev.append((st + g0, "whoosh2"))
                c0 = _cue(s, words, s.get("crown_cue"), g0 + 1.5)
                ev.append((st + c0, "whoosh2"))
                m0 = _cue(s, words, s.get("more_cue"), c0 + 1)
                ev.append((st + m0, "pop"))
                ev.append((st + _cue(s, words, s.get("cheat_cue"), m0 + 1), "impact"))
            else:
                ev.append((st + .2, "pop"))
                d0 = _cue(s, words, s.get("dip_cue"), .8)
                ev.append((st + d0, "whoosh"))
                t0 = max(d0 + .9, _cue(s, words, s.get("tip_cue"), d0 + 1.8))
                ev.append((st + t0, "impact")); ev.append((st + t0 + .3, "ding"))
        if t == "core":
            m = s.get("mode", "depth")
            if m == "depth":
                ev.append((st + .15, "pop"))
                c0 = _cue(s, words, s.get("cue"), 1.2)
                ev.append((st + c0 - .3, "whoosh2")); ev.append((st + c0 + 1, "impact"))
                ev.append((st + _cue(s, words, s.get("label_cue"), c0 + 1.2), "pop"))
            elif m == "coat":
                c0 = _cue(s, words, s.get("coat_cue"), .8)
                ev.append((st + c0 - .2, "whoosh")); ev.append((st + c0 + .6, "coin"))
                k0 = _cue(s, words, s.get("knee_cue"), c0 + 1.2)
                ev.append((st + k0 + .3, "pop"))
                ev.append((st + _cue(s, words, s.get("deeper_cue"), k0 + 2), "ding"))
            elif m == "island":
                r0 = _cue(s, words, s.get("rise_cue"), .4)
                ev.append((st + r0, "whoosh2"))
                l0 = _cue(s, words, s.get("leak_cue"), r0 + 1)
                ev.append((max(0, st + l0 - 1.9), "riser")); ev.append((st + l0, "impact"))
                h0 = _cue(s, words, s.get("place_cue"), l0 + 1.5)
                ev.append((st + h0, "pop"))
                ev.append((st + _cue(s, words, s.get("print_cue"), h0 + 1), "ding"))
            else:
                u0 = _cue(s, words, s.get("ru_cue"), .5)
                ev.append((st + u0, "pop"))
                r0 = max(u0 + .8, _cue(s, words, s.get("rise_cue"), u0 + 1.5))
                ev.append((st + r0, "whoosh"))
                h0 = max(r0 + 1, _cue(s, words, s.get("place_cue"), r0 + 2.2))
                ev.append((st + h0, "impact")); ev.append((st + h0 + .3, "coin"))
        if t == "quake":
            m = s.get("mode", "squeeze")
            if m == "squeeze":
                c0 = _cue(s, words, s.get("cue"), .5)
                ev.append((st + .15, "pop")); ev.append((st + c0 - .2, "impact"))
                e0 = _cue(s, words, s.get("elec_cue"), c0 + 1)
                ev.append((st + e0, "ding"))
                l0 = _cue(s, words, s.get("lighter_cue"), e0 + 1.5)
                ev.append((st + l0, "pop")); ev.append((st + l0 + .35, "whoosh2"))
            elif m == "shake":
                q0 = _cue(s, words, s.get("cue"), .4)
                ev.append((max(0, st + q0 - 1.9), "riser")); ev.append((st + q0, "impact")); ev.append((st + q0 + .5, "impact"))
                ev.append((st + _cue(s, words, s.get("vein_cue"), q0 + .6), "pop"))
                a0 = _cue(s, words, s.get("again_cue"), q0 + 1.5)
                ev.append((st + a0, "impact")); ev.append((st + a0 + .45, "ding"))
            elif m == "lab":
                y0 = _cue(s, words, s.get("year_cue"), .3)
                ev.append((st + y0, "pop"))
                h0 = _cue(s, words, s.get("shake_cue"), y0 + 1.2)
                for k in range(4):
                    ev.append((st + h0 + .1 + k * .25 * 2, "impact"))
                g0 = _cue(s, words, s.get("gold_cue"), h0 + 1)
                ev.append((st + g0, "pop"))
                ev.append((st + _cue(s, words, s.get("hour_cue"), h0 + 1.5), "ding"))
                ev.append((st + _cue(s, words, s.get("stuck_cue"), g0 + 1.5), "coin"))
            elif m == "grow":
                ev.append((st + .15, "pop"))
                k0 = _cue(s, words, s.get("stick_cue"), .8)
                ev.append((st + k0 - .2, "whoosh")); ev.append((st + k0 + .5, "coin"))
                g0 = _cue(s, words, s.get("grow_cue"), k0 + 1.6)
                ev.append((max(0, st + g0 - 1.9), "riser")); ev.append((st + g0, "impact")); ev.append((st + g0 + .3, "ding"))
            else:
                b0 = _cue(s, words, s.get("cue"), .3)
                ev.append((st + b0, "pop"))
                ev.append((st + _cue(s, words, s.get("electrode_cue"), b0 + 1.2), "ding"))
                q0 = _cue(s, words, s.get("quake_cue"), b0 + 2.4)
                ev.append((st + q0, "impact")); ev.append((st + q0 + .55, "coin")); ev.append((st + q0 + 1.1, "coin"))
        if t == "statement" and s.get("art"):
            for k in range(3 if s["art"].get("type") == "seeds" else 2):
                ev.append((st + .9 + k * .9, "pop"))
        if t == "light":
            ev.append((st + _cue(s, words, s.get("green_cue"), 2), "ding"))
        if t == "end":
            ev.append((st + 0.3, "ding"))
        for e in s.get("sfx", []):
            ev.append((st + _cue(s, words, e.get("at"), 0), e["s"]))
    return sorted((round(a, 3), n) for a, n in ev)

def mix_sfx(events, duration, out_path):
    """Lay every sound effect at its time into one stereo track. Each effect is decoded once by ffmpeg and summed in Python
    (same gains, no normalising): one ffmpeg graph with 45+ inputs hung on the GitHub runner on 18 Dec 2026 (72.json)."""
    import array, wave
    kit = ROOT / "reels/sfx"
    have = [(a, n) for a, n in events if (kit / f"{n}.mp3").exists()]
    if not have:
        return None
    pcm = {}
    for n in {n for _, n in have}:
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(kit / f"{n}.mp3"), "-f", "s16le", "-ac", "2", "-ar", "44100", "-"],
                             check=True, capture_output=True, timeout=120).stdout
        pcm[n] = array.array("h", raw[:len(raw) // 2 * 2])
    total = int(duration * 44100) * 2
    buf = array.array("f", bytes(4 * total))
    for a, n in have:
        off, g, src = max(0, int(a * 44100)) * 2, SFX_GAIN.get(n, .3), pcm[n]
        for i in range(min(len(src), total - off)):
            buf[off + i] += src[i] * g
    out = array.array("h", (32767 if v > 32767 else -32768 if v < -32768 else int(v) for v in buf))
    with wave.open(str(out_path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(44100); w.writeframes(out.tobytes())
    return out_path

def mix_voice(clips, duration, out_path):
    """Lay each scene clip at its start time into one track."""
    if not clips:
        return None
    tmp = Path(tempfile.mkdtemp(prefix="vo-"))
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    parts = []
    for k, (start, audio) in enumerate(clips):
        f = tmp / f"c{k}.mp3"; f.write_bytes(audio)
        cmd += ["-i", str(f)]
        ms = int(start * 1000)
        parts.append(f"[{k}:a]adelay={ms}|{ms},apad[a{k}]")
    mix = ";".join(parts) + ";" + "".join(f"[a{k}]" for k in range(len(clips))) + f"amix=inputs={len(clips)}:normalize=0:duration=longest,atrim=0:{duration}[out]"
    cmd += ["-filter_complex", mix, "-map", "[out]", "-ar", "44100", "-ac", "2", str(out_path)]
    subprocess.run(cmd, check=True, timeout=600)
    return out_path



def music_by_act(script, music, duration, tmp):
    """Story reels (slot 9): one music bed per act ("music_by_act": {"1": "cinematic", "2": "rise", ...}), each act's track
    loudness-matched and crossfaded in at the act's first scene; scenes with "hush": true duck the bed to a third.
    Returns a wav at full level (the caller applies the 9% bed volume), or None to fall back to one track."""
    by = script.get("music_by_act") or {}
    starts = {}
    for sc in script["scenes"]:
        a = str(sc.get("act", ""))
        if a in by and a not in starts:
            starts[a] = sc["start"]
    acts = sorted(starts, key=lambda a: starts[a])
    files = {m.stem: m for m in music}
    if not acts or any(by[a] not in files for a in acts):
        return None
    XF = 1.5
    ins, parts = [], []
    for k, a in enumerate(acts):
        st = 0.0 if k == 0 else starts[a]
        en = duration if k == len(acts) - 1 else starts[acts[k + 1]] + XF
        ln = max(0.5, en - st)
        ins += ["-stream_loop", "-1", "-i", str(files[by[a]])]
        f = "[%d:a]atrim=0:%.2f,asetpts=PTS-STARTPTS,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,aformat=channel_layouts=stereo" % (k, ln)
        if k:
            f += ",afade=t=in:d=%.2f" % XF
        if k < len(acts) - 1:
            f += ",afade=t=out:st=%.2f:d=%.2f" % (max(0, ln - XF), XF)
        f += ",adelay=%d|%d[p%d]" % (int(st * 1000), int(st * 1000), k)
        parts.append(f)
    mix = ";".join(parts) + ";" + "".join("[p%d]" % k for k in range(len(acts))) + "amix=inputs=%d:duration=longest:dropout_transition=0:normalize=0" % len(acts)
    for a, b in [(sc["start"], sc["end"]) for sc in script["scenes"] if sc.get("hush")]:
        mix += ",volume=0.33:enable='between(t,%.2f,%.2f)'" % (a, b)
    mix += ",atrim=0:%.2f[o]" % duration
    out = tmp / "music_acts.wav"
    try:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", mix, "-map", "[o]", "-ar", "44100", str(out)], check=True, timeout=600)
    except Exception as e:
        print(f"music by act failed ({e}); one track instead", flush=True)
        return None
    return out


# ---------------------------------------------------------------- render
def logo_data_uri():
    p = ROOT / "brand/icon.png"
    return "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode()


def make_html(reel):
    html = (ENGINE / "template.html").read_text()
    chars = (ENGINE / "characters.js").read_text()
    return html.replace("__CHARACTERS_JS__", chars).replace("__REEL_JSON__", json.dumps(reel, ensure_ascii=False)).replace("__LOGO__", logo_data_uri())


def render(script_path, out_dir, use_voice=True, preview_frames=0, allow_sample=False):
    from playwright.sync_api import sync_playwright
    script = json.loads(Path(script_path).read_text())
    needs_data = "{{" in json.dumps(script)
    data = live_data(allow_sample=allow_sample) if needs_data else None
    if data:
        script = fill_tokens(script, data)
    clips, words, duration = build_timeline(script, use_voice=use_voice)
    events = sfx_events(script, words)
    reel = {"series_label": script.get("series_label", ""), "scenes": script["scenes"], "words": words, "duration": duration,
            "impacts": [a for a, n in events if n == "impact"]}
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    stem = Path(script_path).parent.name + "-" + Path(script_path).stem
    tmp = Path(tempfile.mkdtemp(prefix="reel-"))
    page_file = tmp / "reel.html"; page_file.write_text(make_html(reel))
    print(f"mixing voice ({len(clips)} clips, {duration:.1f} s)", flush=True)
    audio_file = mix_voice(clips, duration, tmp / "voice.wav") if clips else None
    print(f"mixing sfx ({len(events)} events)", flush=True)
    sfx_file = mix_sfx(events, duration, tmp / "sfx.wav") if not preview_frames else None
    print("loading page", flush=True)
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--disable-gpu-vsync"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        pg.goto(page_file.as_uri()); pg.wait_for_function("window.READY !== undefined"); pg.evaluate("window.READY")
        pg.wait_for_timeout(400)
        if preview_frames:
            for k, sc in enumerate(script["scenes"]):
                t = sc["start"] + min(2.2, (sc["end"] - sc["start"]) * 0.75)
                pg.evaluate(f"render({t})"); pg.screenshot(path=str(out_dir / f"{stem}-scene{k + 1:02d}.png"))
            b.close(); return None
        n = int(duration * FPS)
        music = sorted((ROOT / "reels/music").glob("*.mp3")) if (ROOT / "reels/music").exists() else []
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-"]
        if audio_file:
            cmd += ["-i", str(audio_file)]
        else:
            cmd += ["-f", "lavfi", "-t", str(duration), "-i", "anullsrc=r=44100:cl=stereo"]
        acts_bed = music_by_act(script, music, duration, tmp) if music and script.get("music_by_act") else None
        if acts_bed:
            cmd += ["-i", str(acts_bed)]
            fx = "[2:a]aresample=44100,volume=0.09,afade=t=in:d=0.6,afade=t=out:st=%.2f:d=1.2[m];" % max(0, duration - 1.2)
        elif music:
            want = script.get("music") or ""
            named = [m for m in music if m.stem == want]
            pick = named[0] if named else music[sum(map(ord, stem)) % len(music)]
            cmd += ["-stream_loop", "-1", "-i", str(pick)]
            fx = "[2:a]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,volume=0.09,afade=t=in:d=0.6,afade=t=out:st=%.2f:d=1.2[m];" % max(0, duration - 1.2)
        if music:
            if sfx_file:
                cmd += ["-i", str(sfx_file)]
                fx += "[1:a]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[v];[3:a]aresample=44100[x];[v][m][x]amix=inputs=3:duration=first:dropout_transition=0:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[a]"
            else:
                fx += "[1:a]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[v];[v][m]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[a]"
            cmd += ["-filter_complex", fx, "-map", "0:v", "-map", "[a]"]
        else:
            cmd += ["-map", "0:v", "-map", "1:a"]
        mp4 = out_dir / f"{stem}.mp4"
        cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS),
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(mp4)]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        print(f"frames: {n}", flush=True)
        for i in range(n):
            if i % 300 == 0:
                print(f"frame {i}/{n}", flush=True)
            pg.evaluate(f"render({i / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close(); ff.wait()
        cover = out_dir / f"{stem}-cover.jpg"
        pg.evaluate(f"render({min(1.6, duration / 3)})"); pg.screenshot(path=str(cover), type="jpeg", quality=90)
        b.close()
    meta = {k: script.get(k) for k in ("id", "series", "title", "caption", "hashtags", "link", "slot_utc", "sources")}
    meta["sfx_events"] = len(events)
    meta.update({"video": mp4.name, "cover": cover.name, "duration": duration, "voice": bool(clips), "data_as_of": data and data["as_of"], "data_live": data and data["live"]})
    (out_dir / f"{stem}.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    return mp4


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("scripts", nargs="+")
    ap.add_argument("--out", default=str(ROOT / "reels/out"))
    ap.add_argument("--no-voice", action="store_true")
    ap.add_argument("--frames", type=int, default=0)
    ap.add_argument("--allow-sample-data", action="store_true", help="local previews only: use the last brief's price if the live feed is unreachable")
    ap.add_argument("--workers", type=int, default=1, help="render several reels at once (one browser each)")
    a = ap.parse_args()
    if a.workers > 1 and len(a.scripts) > 1:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(max_workers=a.workers) as ex:
            futs = {ex.submit(render, s, a.out, not a.no_voice, a.frames, a.allow_sample_data): s for s in a.scripts}
            failed = 0
            for f, s in futs.items():
                try:
                    print("rendered", f.result() or "frames", "from", s)
                except BaseException as e:
                    failed += 1; print("FAILED", s, e, file=sys.stderr)
            sys.exit(1 if failed else 0)
    for s in a.scripts:
        r = render(s, a.out, use_voice=not a.no_voice, preview_frames=a.frames, allow_sample=a.allow_sample_data)
        print("rendered", r or "frames", "from", s)
