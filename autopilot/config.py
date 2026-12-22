import json, os, pathlib
ROOT = pathlib.Path(os.environ.get("AUTOPILOT_ROOT", pathlib.Path(__file__).resolve().parents[1]))
def load(key):
    return json.loads((ROOT / "config" / f"{key}.json").read_text(encoding="utf-8"))
def path(*p):
    q = ROOT.joinpath(*p); q.parent.mkdir(parents=True, exist_ok=True); return q
def read_json(p, default):
    p = pathlib.Path(p)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default
def write_json(p, obj):
    pathlib.Path(p).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
