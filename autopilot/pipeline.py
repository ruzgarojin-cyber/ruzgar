"""python -m autopilot.pipeline {daily|weekly|check|preview} channel_a"""
import sys, datetime as dt, pathlib, shutil, soundfile as sf
from . import config as C, story as S, audio, strategy, writer
UTC = dt.timezone.utc
def next_slot(cfg, weights, uploads, now):
    """Next slot at least 2h ahead; prefer higher-weighted slots, but explore every 4th upload."""
    slots = cfg["publish_slots_utc"]
    if len(uploads) % 4 == 3 or not weights: pick = slots[len(uploads) % len(slots)]
    else: pick = max(slots, key=lambda s: weights.get(s, 1.0))
    h, m = map(int, pick.split(":")); at = now.replace(hour=h, minute=m, second=0, microsecond=0)
    while at < now + dt.timedelta(hours=2): at += dt.timedelta(days=1)
    return pick, at
def queue(key):
    d = C.ROOT/"content"/key/"queue"
    return [(p, C.read_json(p, {})) for p in sorted(d.glob("*.json"))]
def pick_story(key, weights, previous):
    good, bad = [], []
    for p, s in queue(key):
        errs = S.validate(s)
        if errs: bad.append(f"{p.name}: {errs[0]}")
        elif S.too_similar(s, previous): bad.append(f"{p.name}: önceki videoya çok benziyor")
        else: good.append((p, s))
    good.sort(key=lambda x: -weights.get(x[1]["category"], 1.0))
    return (good[0] if good else (None, None)), bad
def make_video(cfg, s, outdir, synth=None):
    from . import render
    outdir.mkdir(parents=True, exist_ok=True)
    v, seg = audio.voice(s, cfg["voice"], cfg["speed"], synth)
    wav = outdir/f"{s['id']}.wav"; sf.write(wav, audio.mix(v, s["mood"]), audio.SR)
    mp4 = outdir/f"{s['id']}.mp4"; dur = render.render(s, seg, wav, mp4)
    if not 15 <= dur <= 60: raise RuntimeError(f"süre {dur:.1f}s kabul aralığında değil")
    return mp4, dur
def body(cfg, s, publish_at):
    st = {"privacyStatus": "private", "selfDeclaredMadeForKids": cfg["made_for_kids"], "containsSyntheticMedia": False}
    if publish_at: st["publishAt"] = publish_at.strftime("%Y-%m-%dT%H:%M:%SZ")
    return {"snippet": {"title": s["title"], "description": s["description"] + "\n\n" + " ".join(cfg["hashtags"]),
                        "tags": s.get("tags", [])[:15], "categoryId": cfg["category_id"], "defaultLanguage": "en"}, "status": st}
def guard(cfg, yt):
    ch = yt.channel()
    if not cfg["expected_channel_id"]:
        raise RuntimeError(f"config'e expected_channel_id yazın. Bu token'ın kanalı: {ch['title']} ({ch['id']})")
    if ch["id"] != cfg["expected_channel_id"]:
        raise RuntimeError(f"YANLIŞ KANAL: token {ch['title']} ({ch['id']}) kanalına ait, yükleme durduruldu")
    return ch
def daily(key, yt=None, now=None, synth=None, make=make_video):
    cfg = C.load(key); now = now or dt.datetime.now(UTC); notes = []
    if not cfg["enabled"]:
        return report(key, cfg, now, "daily", ["Kanal kapalı (enabled=false). Hiçbir işlem yapılmadı."], [], {})
    if yt is None:
        from .youtube import YouTube
        yt = YouTube(key)
    ch = guard(cfg, yt)
    up_p = C.path("data", key, "uploads.json"); uploads = C.read_json(up_p, [])
    stats_p = C.path("data", key, "stats.json"); stats = C.read_json(stats_p, {})
    # 1) analytics
    ids = [u["video_id"] for u in uploads]
    if ids:
        try:
            rows = yt.analytics(ids, uploads[0]["uploaded_at"][:10], now.date().isoformat())
            for r in rows: stats[r["video"]] = r
            C.write_json(stats_p, stats)
            hist = C.path("data", key, "history.json"); h = C.read_json(hist, {}); h[now.date().isoformat()] = rows; C.write_json(hist, h)
        except Exception as e: notes.append(f"Analytics okunamadı: {e}")
    # 2) strategy
    strat = strategy.analyze(uploads, stats, now); C.write_json(C.path("data", key, "strategy.json"), strat)
    previous = [u["text"] for u in uploads]
    # 3) refill queue
    if len(queue(key)) < cfg["min_queue"]:
        try:
            try: trends = yt.trending_titles(cfg["research_query"], (now-dt.timedelta(days=7)).strftime("%Y-%m-%dT00:00:00Z"))
            except Exception as e: trends = []; notes.append(f"Trend araması başarısız: {e}")
            s, why = writer.write(cfg, trends, strat, previous + [S.text_of(x) for _, x in queue(key)])
            if s: C.write_json(C.path("content", key, "queue", f"{s['id']}-{now:%Y%m%d}.json"), s); notes.append("Yeni hikaye yazıldı: " + s["title"])
            else: notes.append(why)
        except Exception as e: notes.append(f"Hikaye yazımı başarısız: {e}")
    # 4) produce + upload
    today = sum(u["uploaded_at"][:10] == now.date().isoformat() for u in uploads)
    if today >= cfg["max_uploads_per_day"]:
        notes.append("Bugünkü yükleme sınırı dolu.")
    else:
        (p, s), bad = pick_story(key, strat["weights"], previous); notes += bad
        if not s: notes.append("KUYRUK BOŞ: yükleme yapılmadı.")
        else:
            mp4, dur = make(cfg, s, C.ROOT/"out"/key, synth)
            slot, at = next_slot(cfg, strat["slot_weights"], uploads, now)
            public = cfg["privacy"] == "public"
            res = yt.upload(mp4, body(cfg, s, at if public else None))
            uploads.append({"video_id": res["id"], "story": s["id"], "title": s["title"], "category": s["category"],
                            "text": S.text_of(s), "duration": round(dur, 1), "public": public, "slot": slot if public else None,
                            "publish_at": at.isoformat() if public else None, "uploaded_at": now.isoformat()})
            C.write_json(up_p, uploads)
            shutil.move(str(p), str(C.path("content", key, "published", p.name)))
            notes.append(f"Yüklendi: https://youtu.be/{res['id']} " + (f"(yayın: {at:%d.%m %H:%M} UTC)" if public else "(gizli, siz yayınlayana kadar görünmez)"))
    left = len(queue(key))
    if left < 2: notes.append(f"UYARI: kuyrukta {left} hikaye kaldı.")
    return report(key, cfg, now, "daily", notes, uploads, stats, ch)
def weekly(key, now=None):
    cfg = C.load(key); now = now or dt.datetime.now(UTC)
    uploads = C.read_json(C.path("data", key, "uploads.json"), []); stats = C.read_json(C.path("data", key, "stats.json"), {})
    strat = strategy.analyze(uploads, stats, now)
    notes = strat["notes"] + [f"Kategori ağırlıkları: {strat['weights'] or '-'}", f"Saat ağırlıkları: {strat['slot_weights'] or '-'}"]
    notes += [f"Zayıf: {w['title']} ({w['views']} izlenme) - tahmin: {w['guess']}" for w in strat["weak"][:5]]
    week = [u for u in uploads if (now - dt.datetime.fromisoformat(u["uploaded_at"])).days < 7]
    return report(key, cfg, now, "weekly", notes, week, stats)
def report(key, cfg, now, kind, notes, uploads, stats, ch=None):
    lines = [f"# {cfg['label']} - {'Günlük' if kind=='daily' else 'Haftalık'} rapor {now.date()}", ""]
    if ch: lines += [f"Abone: {ch['stats'].get('subscriberCount','?')} · Toplam izlenme: {ch['stats'].get('viewCount','?')}", ""]
    lines += [f"- {n}" for n in notes]
    if uploads:
        lines += ["", "| Video | İzlenme | İzlenme % | Beğeni |", "|---|---|---|---|"]
        for u in uploads[-10:]:
            m = stats.get(u["video_id"], {})
            lines.append(f"| {u['title']} | {m.get('views','-')} | {m.get('averageViewPercentage','-')} | {m.get('likes','-')} |")
    text = "\n".join(lines) + "\n"
    C.path("reports", key, f"{now.date()}-{kind}.md").write_text(text, encoding="utf-8")
    C.path("out", f"{key}-{kind}.md").write_text(text, encoding="utf-8")
    return text
if __name__ == "__main__":
    cmd, key = sys.argv[1], sys.argv[2]
    if cmd == "daily": print(daily(key))
    elif cmd == "weekly": print(weekly(key))
    elif cmd == "check":
        from .youtube import YouTube
        print(YouTube(key).channel())
    elif cmd == "preview":
        (p, s), bad = pick_story(key, {}, [])
        print(bad, make_video(C.load(key), s, C.ROOT/"out"/key))
    else: sys.exit("daily | weekly | check | preview")
