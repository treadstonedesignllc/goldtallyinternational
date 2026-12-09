"""Generate the sound-effect kit with the ElevenLabs Sound Effects API (run in the cloud, once).

Files land in reels/sfx/<name>.mp3 and are skipped when present, so credits are spent once.
The renderer places them on transitions, reveals and impacts (see sfx_events in render.py).
"""
import json, os, sys, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KIT = {
    "whoosh":  ("Fast punchy cinematic whoosh swipe transition, short, airy and clean, modern social media edit", 0.8),
    "whoosh2": ("Quick crisp swish swoosh pass-by transition, tight and modern, no tail", 0.7),
    "impact":  ("Deep cinematic boom impact hit with a short sub bass tail, punchy and clean, trailer style", 1.5),
    "pop":     ("Bright satisfying cartoon bubble pop, short UI pop click", 0.5),
    "riser":   ("Fast rising tension riser whoosh building up energy, cinematic, ends abruptly at the peak", 2.0),
    "ding":    ("Bright magical sparkle chime ding, positive success sound, short", 1.2),
    "coin":    ("Single gold coin clink with a bright metallic ring, short", 0.8),
}

def main():
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        print("sfx: no ELEVENLABS_API_KEY, skipping"); return 0
    out = ROOT / "reels/sfx"; out.mkdir(parents=True, exist_ok=True)
    for name, (text, dur) in KIT.items():
        f = out / f"{name}.mp3"
        if f.exists() and f.stat().st_size > 2000:
            continue
        body = json.dumps({"text": text, "duration_seconds": dur, "prompt_influence": 0.6}).encode()
        for attempt in range(3):
            try:
                req = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128", data=body,
                                             headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"})
                data = urllib.request.urlopen(req, timeout=120).read()
                if len(data) < 2000:
                    raise RuntimeError(f"short response {len(data)} bytes")
                f.write_bytes(data); print(f"sfx: wrote {f.name} ({len(data)//1024} KB)"); break
            except Exception as e:
                print(f"sfx: {name} attempt {attempt+1} failed: {e}"); time.sleep(4)
    return 0

if __name__ == "__main__":
    sys.exit(main())
