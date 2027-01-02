#!/usr/bin/env python3
"""Quality gate for reel scripts. Fails (exit 1) on any script that breaks the rules.
Usage: python3 reels/engine/check.py reels/scripts/2026-12-10/*.json"""
import json, re, sys
from pathlib import Path

TYPES = {"phiale", "fr375", "croydon", "dolring", "goldbrick", "huid", "yakgold", "viking", "tolosa", "k875", "every", "uk15", "ophir", "norgold", "kingold", "yearcase", "tiara1896", "mint2015", "cairo2011", "dutyhead", "pt800", "darcy", "cheapside", "plumbkp", "alpgold", "nedjem", "rimet", "usmark", "hook", "story", "breakdown", "chain", "collide", "earth", "cube", "wire", "hammer", "light", "xray", "versus", "ageing", "shield", "flask", "dig", "scales", "roots", "leafzoom", "treemap", "route", "rain", "drop", "words", "balance", "pie", "family", "atom", "beam", "thermo", "scope", "cup", "statue", "egg", "foil", "sea", "lake", "crown", "core", "quake", "vault", "varna", "record", "ransom", "heist", "hallmark", "goldhat", "rush", "alloy", "pyrite", "edible", "microbe", "stool", "fleece", "reef", "hoard", "teeth", "spike", "erebus", "bigcoin", "brennus", "liberty", "trophy", "raleigh", "blanket", "bactria", "andes", "noche", "goldrock", "filled", "wash", "peacock", "strip", "edward", "manzikert", "goldrec", "greenring", "alaric", "davis", "gate", "echelon", "plaza", "fungus", "rosegold", "tara", "goldene", "goldcure", "hoop", "palme", "tutcoffin", "akan", "softgold", "rhino", "goldtrain", "alchemy", "knox", "youphone", "grammy", "ukmark", "webb", "edinburgh", "salvage", "nobel", "wimbledon", "lostring", "ballon", "fineness", "skydagger", "number", "rows", "list", "statement", "compare", "gauge", "end", "brinksmat", "holycrown", "ironcrown", "hotring", "klimt", "shipgold", "nickel", "tinycoin", "troy", "olympia", "tutbeard", "springcore", "finial", "brex", "blackmark", "faraday", "blood", "saliera", "owl", "stamp925", "hare", "toilet", "xrf", "touchstone", "kruger", "riese", "holter", "czgold", "magnet", "broighter", "fishbill", "dentcrown", "rillaton", "itstar", "chashitsu", "louvre", "fields", "gpstamp", "domus", "fenn", "dublin", "manching", "pharaoh", "rhenium", "bart", "lasseter", "chukkam", "strangnas", "swissdog", "mexheist", "goldhelm", "eugowra", "eagle33", "tombrob", "perthmint", "tola", "tutrings", "goldcare", "guarrazar", "teabowl", "drake", "gold333", "pietroasa", "klondike", "ukoffice", "sipan", "zujin", "goldsquad", "parisgold", "bmgold", "reeddoor", "seahorse", "atocha", "baht", "hatton"}
CAST = {"tally", "mira", "dev", "karim", "aisha", "sam", "leo", "ada", "omar", "yuki", "miner", "narrator"}
SETTINGS = {"yakutsk", "farmland", "gaul", "egyptian", "shop", "home", "market", "stadium", "lab", "space", "vault", "goldfield", "desert", "temple", "museum", "railroad", "antarctica", "mountain", "marsh", "bay", "siberia", "city", "nightmail", "arctic", "heathrow", "outback", "outbackday"}
BANNED = [r"\bbuy now\b", r"\bsell now\b", r"\byou should (buy|sell)\b", r"\btime to (buy|sell)\b", r"\b(will|is going to|set to) (rise|fall|soar|crash|climb|drop)\b",
          r"\bguarantee", r"\bprediction\b", r"\bforecast says\b", r"\bAI\b", r"artificial intelligence", r"\bdon'?t miss\b", r"\bsecret\b", r"\bshocking\b", r"\bto the moon\b", "—", "–"]
REQ = ["id", "series", "series_label", "title", "lesson", "surprise", "scenes", "caption", "hashtags", "link", "sources"]


def words(s):
    return len(re.sub(r"\{\{[^}]+\}\}", "9", s).split())


def check(path):
    errs = []
    try:
        j = json.loads(Path(path).read_text())
    except Exception as e:
        return [f"invalid JSON: {e}"]
    for k in REQ:
        if not j.get(k):
            errs.append(f"missing {k}")
    sc = j.get("scenes") or []
    story = j.get("pattern") == "story"   # Story Studio (CEO decision 82): longer, three-act reels
    if not (7 <= len(sc) <= 11 if story else 5 <= len(sc) <= 9):
        errs.append("needs 7 to 11 scenes" if story else "needs 5 to 9 scenes")
    if sc and not (sc[0].get("type") == "hook" or (sc[0].get("type") == "story" and sc[0].get("title"))):
        errs.append("first scene must be a hook, or a story scene with a title")
    stories = sum(1 for s in sc if s.get("type") == "story")
    for i, s in enumerate(sc):
        if s.get("type") == "story":
            if s.get("setting") not in SETTINGS:
                errs.append(f"scene {i + 1}: setting must be one of {sorted(SETTINGS)}")
            for c in s.get("characters") or []:
                if c.get("who") not in CAST:
                    errs.append(f"scene {i + 1}: unknown character {c.get('who')}")
            if s.get("bubble") and len((s["bubble"].get("text") or s.get("say") or "").split()) > 22:
                errs.append(f"scene {i + 1}: speech bubble over 22 words")
        if s.get("with") and s["with"].get("who") not in CAST:
            errs.append(f"scene {i + 1}: unknown companion character")
    if sc and sc[-1].get("type") != "end":
        errs.append("last scene must be the end card")
    for i, s in enumerate(sc):
        if s.get("type") not in TYPES:
            errs.append(f"scene {i + 1}: unknown type {s.get('type')}")
        if s.get("type") != "end" and not s.get("say"):
            errs.append(f"scene {i + 1}: no voice line (say)")
    if sc and sc[0].get("type") in ("hook", "story"):
        hw = words(sc[0].get("text") or sc[0].get("title") or "")
        if hw > 12:
            errs.append(f"hook text has {hw} words; keep it to 12 or fewer")
        if words(sc[0].get("say", "")) > 16:
            errs.append("hook voice line is longer than 16 words; the first 2 seconds must land")
    total = sum(words(s.get("say", "")) for s in sc)
    # series rules (reels/CHARACTER.md): Tally in every reel, one voice, at most two characters
    who = set()
    for s_ in sc:
        for c in (s_.get("characters") or []):
            who.add(c.get("who"))
        if s_.get("with"):
            who.add(s_["with"].get("who"))
        if s_.get("voice") not in (None, "tally"):
            errs.append(f"scene voice {s_.get('voice')!r}: the series has one voice, Tally's")
        if (s_.get("bubble") or {}).get("who") not in (None, "tally"):
            errs.append("only Tally speaks: guests are shown, not voiced")
    who.discard(None)
    if "tally" not in who:
        errs.append("Tally, the series character, must star in the reel")
    if len(who) > 2:
        errs.append(f"too many characters ({', '.join(sorted(who))}): Tally plus at most one guest")
    missing = [i + 1 for i, s_ in enumerate(sc) if s_.get("type") != "end" and "tally" not in [c.get("who") for c in (s_.get("characters") or [])] + [(s_.get("with") or {}).get("who")]]
    if missing:
        errs.append(f"Tally must be on screen in every scene; missing in scene(s) {missing}")
    if sc and "stay curious" not in (sc[-1].get("say") or "").lower():
        errs.append("end with Tally's sign-off: \"I'm Tally. Stay curious, and stay golden.\"")
    if story and not 120 <= total <= 180:
        errs.append(f"story voice-over is {total} words; aim for 120 to 180 (about 45 to 70 seconds; CEO decision 96)")
    if not story and not 85 <= total <= 165:
        errs.append(f"voice-over is {total} words; every reel runs over 30 seconds: aim for 85 to 165 words")
    # value, not promotion: no product names or sales lines in what viewers hear or read in the story
    story_text = " ".join((s.get("say") or "") + " " + (s.get("title") or "") + " " + (s.get("text") or "") for s in sc if s.get("type") != "end")
    for b in [r"my gold vault", r"market signal", r"gold tally", r"\bour (site|app|tool|website)\b", r"\bdownload\b", r"\bsign up\b", r"\bvisit\b", r"link in bio"]:
        if re.search(b, story_text, flags=re.I):
            errs.append(f"promotional wording in the story ({b}); reels teach, they do not sell")
    for b in [r"bangladesh", r"\bbajus\b", r"\btaka\b", r"\bBDT\b", r"\bvori\b", r"\bbhori\b", "\u09f3"]:
        if re.search(b, json.dumps(j, ensure_ascii=False), flags=re.I):
            errs.append(f"reels are international: remove {b}")
    blob = json.dumps(j, ensure_ascii=False)
    # every reel is in English: no Bangla, Devanagari, Arabic or Urdu script (currency signs are fine)
    if re.search(r"[\u0980-\u09F2\u09F4-\u09FF\u0900-\u097F\u0600-\u06FF\u0750-\u077F]", re.sub(r"\{\{[^}]+\}\}", "", blob)):
        errs.append("reels are English only: remove non-English script")
    for b in BANNED:
        if re.search(b, blob, flags=re.I if b not in (r"\bAI\b",) else 0):
            errs.append(f"banned wording: {b}")
    link = j.get("link", "")
    if not link.startswith("https://www.goldtallyinternational.com/") or "utm_source=" not in link:
        errs.append("link must be a goldtallyinternational.com page with utm tags")
    if len(j.get("caption", "")) > 2000:
        errs.append("caption over 2,000 characters")
    if not 3 <= len(j.get("hashtags") or []) <= 8:
        errs.append("use 3 to 8 hashtags")
    return errs


if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        e = check(p)
        if e:
            bad += 1
            print(f"FAIL {p}"); [print("   -", x) for x in e]
        else:
            print(f"ok   {p}")
    sys.exit(1 if bad else 0)
