"""Generate the instrumental background beds with the ElevenLabs Music API (run in the cloud, once).

Each bed is written to reels/music/<name>.mp3 and skipped if it already exists, so credits are spent only once.
The renderer mixes the bed at 9% volume under a full-volume voice-over.
"""
import json, os, sys, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BEDS = {
    "hype": "High-energy upbeat electronic pop instrumental for viral short-form videos. Punchy driving drums, big claps on every beat, "
            "bouncy synth bass, bright plucked lead hooks, euphoric and motivational, 128 bpm, full energy from the very first second, "
            "no vocals, no quiet intro, no breakdowns, constant momentum all the way through.",
    "drive": "Energetic, motivational modern cinematic pop instrumental for a fast-paced educational short video. Driving four-on-the-floor drums, "
             "punchy bass, bright synth plucks, uplifting piano chords and claps, 124 bpm, confident and inspiring, constant forward momentum, "
             "no vocals, no long quiet intro, no breakdowns, steady energy from the first second to the last.",
    "rise": "Upbeat inspiring corporate-cinematic instrumental, 120 bpm, energetic drums and handclaps, rhythmic staccato strings, bright piano, "
            "motivational and adventurous, strong momentum from the first second, no vocals, no quiet sections.",
    "curious": "Light, curious documentary underscore. Soft pizzicato strings, warm felt piano, gentle marimba and brushed percussion. "
               "Steady 92 bpm, wonder and discovery, no big drops, no vocals, even dynamics so a narrator can talk over it the whole time.",
    "cinematic": "Warm cinematic underscore for an educational story. Soft piano motif, sustained strings, light pulse of muted guitar, "
                 "hopeful and elegant, 84 bpm, no vocals, no sudden hits, consistent level from start to end.",
    "upbeat": "Modern minimal upbeat bed for a short explainer. Clean plucked synths, soft kick, light claps, bright but calm, 100 bpm, "
              "no vocals, no drops, loops smoothly.",
}

def main():
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        print("music: no ELEVENLABS_API_KEY, skipping"); return 0
    out = ROOT / "reels/music"; out.mkdir(parents=True, exist_ok=True)
    made = 0
    for name, prompt in BEDS.items():
        f = out / f"{name}.mp3"
        if f.exists() and f.stat().st_size > 100_000:
            continue
        body = json.dumps({"prompt": prompt, "music_length_ms": 90000, "force_instrumental": True, "model_id": "music_v1"}).encode()
        for attempt in range(3):
            try:
                req = urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128", data=body,
                                             headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"})
                data = urllib.request.urlopen(req, timeout=300).read()
                if len(data) < 100_000:
                    raise RuntimeError(f"short response {len(data)} bytes")
                f.write_bytes(data); made += 1; print(f"music: wrote {f.name} ({len(data)//1024} KB)"); break
            except Exception as e:
                print(f"music: {name} attempt {attempt+1} failed: {e}"); time.sleep(5)
    print(f"music: {made} new bed(s)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
