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
        if parts[0] == "sym":
            return SYMBOL.get(parts[1], parts[1] + " ")
        return m.group(0)
    if isinstance(obj, dict):
        out = {k: fill_tokens(v, d) for k, v in obj.items()}
        if isinstance(out.get("value"), str):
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
def build_timeline(script, use_voice=True):
    cfg = load_voice_cfg()
    says = [s.get("say", "").strip() for s in script["scenes"]]
    shown_text = " ".join(x for x in says if x)
    shown_words = shown_text.split()
    audio, words = None, None
    if use_voice:
        spoken = respell(shown_text, cfg)
        res = elevenlabs(spoken, cfg)
        if res:
            audio, al = res
            words = words_from_alignment(spoken, al, shown_words)
    if words is None:
        words = estimate_words(shown_text)
    # scene boundaries = first word of each scene's line
    idx, starts = 0, []
    for s in says:
        n = len(s.split())
        starts.append(words[idx]["start"] - 0.15 if n and idx < len(words) else None)
        idx += n
    voice_end = words[-1]["end"] if words else 0
    t = 0.0
    for i, sc in enumerate(script["scenes"]):
        sc["start"] = max(0.0, starts[i]) if starts[i] is not None else t
        if i == 0:
            sc["start"] = 0.0
        t = sc["start"]
    for i, sc in enumerate(script["scenes"]):
        nxt = script["scenes"][i + 1]["start"] if i + 1 < len(script["scenes"]) else None
        sc["end"] = nxt if nxt is not None else max(voice_end + 1.6, sc["start"] + float(sc.get("hold", 2.6)))
    duration = round(script["scenes"][-1]["end"] + 0.2, 2)
    return audio, words, duration


# ---------------------------------------------------------------- render
def logo_data_uri():
    p = ROOT / "brand/icon.png"
    return "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode()


def make_html(reel):
    html = (ENGINE / "template.html").read_text()
    return html.replace("__REEL_JSON__", json.dumps(reel, ensure_ascii=False)).replace("__LOGO__", logo_data_uri())


def render(script_path, out_dir, use_voice=True, preview_frames=0, allow_sample=False):
    from playwright.sync_api import sync_playwright
    script = json.loads(Path(script_path).read_text())
    needs_data = "{{" in json.dumps(script)
    data = live_data(allow_sample=allow_sample) if needs_data else None
    if data:
        script = fill_tokens(script, data)
    audio, words, duration = build_timeline(script, use_voice=use_voice)
    reel = {"series_label": script.get("series_label", ""), "scenes": script["scenes"], "words": words, "duration": duration}
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    stem = Path(script_path).parent.name + "-" + Path(script_path).stem
    tmp = Path(tempfile.mkdtemp(prefix="reel-"))
    page_file = tmp / "reel.html"; page_file.write_text(make_html(reel))
    audio_file = None
    if audio:
        audio_file = tmp / "voice.mp3"; audio_file.write_bytes(audio)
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
        if music:
            pick = music[abs(hash(stem)) % len(music)]
            cmd += ["-stream_loop", "-1", "-i", str(pick), "-filter_complex", "[2:a]volume=0.10,afade=t=out:st=%.2f:d=1.2[m];[1:a][m]amix=inputs=2:duration=first:dropout_transition=0[a]" % max(0, duration - 1.2), "-map", "0:v", "-map", "[a]"]
        else:
            cmd += ["-map", "0:v", "-map", "1:a"]
        mp4 = out_dir / f"{stem}.mp4"
        cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS),
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(mp4)]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f"render({i / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close(); ff.wait()
        cover = out_dir / f"{stem}-cover.jpg"
        pg.evaluate(f"render({min(1.6, duration / 3)})"); pg.screenshot(path=str(cover), type="jpeg", quality=90)
        b.close()
    meta = {k: script.get(k) for k in ("id", "series", "title", "caption", "hashtags", "link", "slot_utc", "sources")}
    meta.update({"video": mp4.name, "cover": cover.name, "duration": duration, "voice": bool(audio), "data_as_of": data and data["as_of"], "data_live": data and data["live"]})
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
