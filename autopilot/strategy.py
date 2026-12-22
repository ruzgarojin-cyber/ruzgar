"""Simple, explainable strategy: compare each video with its own channel median."""
import statistics, datetime as dt
MIN_PER_ARM, MIN_TOTAL = 4, 10
def score(m):
    return m.get("views", 0) * (0.5 + min(m.get("averageViewPercentage", 0), 150) / 100)
def analyze(uploads, latest, now):
    rows = []
    for u in uploads:
        m = latest.get(u.get("video_id"))
        live = u.get("publish_at") or u["uploaded_at"]
        if m and u.get("public") and (now - dt.datetime.fromisoformat(live)).total_seconds() >= 72*3600:
            rows.append({**u, **m, "score": score(m)})
    out = {"sample": len(rows), "weights": {}, "slot_weights": {}, "weak": [], "notes": []}
    if len(rows) < MIN_TOTAL:
        out["notes"].append(f"Strateji değiştirilmedi: {len(rows)} olgun video var, en az {MIN_TOTAL} gerekli.")
        return out
    med = statistics.median(r["score"] for r in rows) or 1
    for field, target in (("category", "weights"), ("slot", "slot_weights")):
        for v in {r.get(field) for r in rows if r.get(field)}:
            arm = [r["score"] for r in rows if r.get(field) == v]
            if len(arm) >= MIN_PER_ARM:
                out[target][v] = round(max(.3, min(2.0, statistics.median(arm)/med)), 2)
    for r in rows:
        if r["score"] < med*.5:
            why = "izleyici videoyu erken bırakıyor: ilk cümleyi ve tempoyu değiştir" if r.get("averageViewPercentage", 0) < 60 \
                  else "izlenme düşük: başlık/konu ilgi çekmiyor olabilir"
            out["weak"].append({"title": r["title"], "views": r.get("views"), "avp": r.get("averageViewPercentage"), "guess": why})
    return out
