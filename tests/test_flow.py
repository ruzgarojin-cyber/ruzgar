"""Offline tests with a FAKE YouTube client. Does not prove real API access."""
import datetime as dt, json, os, shutil, tempfile, pathlib, unittest
SRC = pathlib.Path(__file__).resolve().parents[1]
TMP = pathlib.Path(tempfile.mkdtemp())
for d in ("config", "content"): shutil.copytree(SRC/d, TMP/d)
os.environ["AUTOPILOT_ROOT"] = str(TMP); os.environ.pop("LLM_API_KEY", None)
from autopilot import config as C, pipeline, story as S, strategy
class Fake:
    def __init__(s, cid="UC_A"): s.cid, s.uploads = cid, []
    def channel(s): return {"id": s.cid, "title": "t", "stats": {}}
    def upload(s, f, body): s.uploads.append(body); return {"id": f"vid{len(s.uploads)}"}
    def analytics(s, ids, a, b): return [{"video": i, "views": 10, "averageViewPercentage": 50} for i in ids]
    def trending_titles(s, *a): return []
NOW = dt.datetime(2027, 1, 4, 7, tzinfo=dt.timezone.utc)
fake_make = lambda cfg, s, out, synth: (pathlib.Path("x.mp4"), 30.0)
def setcfg(**kw):
    p = TMP/"config/channel_a.json"; c = json.loads(p.read_text()); c.update(kw); p.write_text(json.dumps(c))
class Flow(unittest.TestCase):
    def test_1_disabled_does_nothing(s):
        y = Fake(); pipeline.daily("channel_a", y, NOW, make=fake_make); s.assertEqual(y.uploads, [])
    def test_2_wrong_channel_blocked(s):
        setcfg(enabled=True, expected_channel_id="UC_A")
        y = Fake("UC_B")
        with s.assertRaises(RuntimeError): pipeline.daily("channel_a", y, NOW, make=fake_make)
        s.assertEqual(y.uploads, [])
    def test_3_public_scheduled_once_per_day(s):
        setcfg(enabled=True, expected_channel_id="UC_A", privacy="public")
        y = Fake(); r = pipeline.daily("channel_a", y, NOW, make=fake_make); pipeline.daily("channel_a", y, NOW, make=fake_make)
        s.assertEqual(len(y.uploads), 1); s.assertEqual(y.uploads[0]["status"]["privacyStatus"], "private")
        s.assertIn("publishAt", y.uploads[0]["status"]); s.assertIn("Yüklendi", r)
    def test_4_channels_isolated(s):
        s.assertFalse((TMP/"data/channel_b").exists())
        s.assertEqual(len(list((TMP/"content/channel_b/queue").glob("*.json"))), 1)
    def test_5_stories_valid(s):
        for p in SRC.glob("content/*/*/*.json"): s.assertEqual(S.validate(json.loads(p.read_text())), [], p)
    def test_6_strategy_needs_data_then_weights(s):
        ups = [{"video_id": str(i), "title": "t", "public": True, "category": "a" if i < 6 else "b",
                "uploaded_at": "2026-12-01T00:00:00+00:00"} for i in range(12)]
        st = {str(i): {"views": 1000 if i < 6 else 100, "averageViewPercentage": 80} for i in range(12)}
        s.assertEqual(strategy.analyze(ups[:5], st, NOW)["weights"], {})
        w = strategy.analyze(ups, st, NOW)["weights"]; s.assertGreater(w["a"], w["b"])
    def test_7_weekly(s): s.assertIn("Haftalık", pipeline.weekly("channel_a", NOW))
if __name__ == "__main__": unittest.main()
