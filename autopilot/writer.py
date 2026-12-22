"""Optional story writer (any OpenAI-compatible endpoint; default Gemini). Needs LLM_API_KEY."""
import os, json, requests
from . import story as S
def prompt(cfg, trends, strat, recent):
    return f"""Write ONE original English YouTube Short (35-45 seconds, 60-90 words) for this niche: {cfg['niche']}.
Return only JSON with keys id (lowercase slug), title, description, category, mood (warm|playful|mystery), tags (list), scenes (4-6).
Each scene: bg one of {sorted(S.BGS)}; lines (1-2 short sentences); actors list of {{type: {sorted(S.ACTORS)}, look: {sorted(S.LOOKS)}, x: 0-1, to_x, action: {sorted(S.ACTIONS)}}};
props list of {{type: {sorted(S.PROPS)}, x: 0-1}}. The visuals must match the lines. Strong hook in the first sentence.
Never copy an existing video, story, song, brand or real person. No violence, politics, medical or factual claims.
Trending titles this week, for topic awareness only, do not imitate: {trends[:10]}
Category weights from our analytics (higher is better): {strat.get('weights')}
Do not repeat these: {recent[-20:]}"""
def write(cfg, trends, strat, recent, post=requests.post):
    key = os.environ.get("LLM_API_KEY")
    if not key: return None, "LLM_API_KEY yok: yeni hikaye yazılmadı"
    url = os.environ.get("LLM_BASE_URL") or "https://generativelanguage.googleapis.com/v1beta/openai"
    r = post(url.rstrip("/") + "/chat/completions", headers={"Authorization": "Bearer " + key}, timeout=120,
             json={"model": os.environ.get("LLM_MODEL") or "gemini-3.8-flash", "response_format": {"type": "json_object"},
                   "messages": [{"role": "user", "content": prompt(cfg, trends, strat, recent)}]})
    r.raise_for_status()
    s = json.loads(r.json()["choices"][0]["message"]["content"])
    errs = S.validate(s)
    if errs: return None, f"Üretilen hikaye reddedildi: {errs[:3]}"
    if S.too_similar(s, recent): return None, "Üretilen hikaye öncekilere çok benziyor"
    return s, None
