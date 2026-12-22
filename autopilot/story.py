"""Story validation and duplicate protection."""
import difflib, re
BGS = {"village_day","village_dusk","village_night","forest","meadow","room","city_night"}
ACTORS = {"person","raccoon","dog","cat"}
LOOKS = {"old_man","old_woman","adult","woman","child"}
ACTIONS = {"idle","walk","jump","wave","point","angry"}
PROPS = {"clock","ladder","bus","chair","lamp","jar","tree","snow"}
MOODS = {"warm","playful","mystery"}
def text_of(s):
    return " ".join(l for sc in s["scenes"] for l in sc["lines"])
def validate(s):
    e = []
    for k in ("id","title","description","category","mood","scenes"):
        if not s.get(k): e.append(f"missing {k}")
    if e: return e
    if not re.fullmatch(r"[a-z0-9_-]{2,60}", s["id"]): e.append("bad id")
    if len(s["title"]) > 100 or re.search(r"[<>]", s["title"] + s["description"]): e.append("bad title/description")
    if s["mood"] not in MOODS: e.append("bad mood")
    if not 3 <= len(s["scenes"]) <= 8: e.append("need 3-8 scenes")
    words = len(text_of(s).split())
    if not 40 <= words <= 110: e.append(f"word count {words} outside 40-110")
    for sc in s["scenes"]:
        if sc.get("bg") not in BGS: e.append(f"bad bg {sc.get('bg')}")
        if not sc.get("lines"): e.append("scene without lines")
        for a in sc.get("actors", []):
            if a.get("type") not in ACTORS or a.get("action","idle") not in ACTIONS or a.get("look","adult") not in LOOKS:
                e.append(f"bad actor {a}")
        for p in sc.get("props", []):
            if p.get("type") not in PROPS: e.append(f"bad prop {p}")
    return e
def too_similar(s, previous_texts, limit=0.6):
    a = text_of(s).lower().split()
    return any(difflib.SequenceMatcher(None, a, t.lower().split()).ratio() > limit for t in previous_texts)
