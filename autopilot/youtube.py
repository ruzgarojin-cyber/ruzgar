"""Real YouTube Data + Analytics API client. One refresh token per channel."""
import os
SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube.readonly",
          "https://www.googleapis.com/auth/yt-analytics.readonly"]
class YouTube:
    def __init__(self, channel_key):
        from google.oauth2.credentials import Credentials
        from googleapiclient.discovery import build
        suffix = channel_key.split("_")[-1].upper()
        need = ["GOOGLE_CLIENT_ID", "GOOGLE_CLIENT_SECRET", f"YT_REFRESH_TOKEN_{suffix}"]
        missing = [n for n in need if not os.environ.get(n)]
        if missing: raise RuntimeError("Eksik secret: " + ", ".join(missing))
        cred = Credentials(None, refresh_token=os.environ[need[2]], client_id=os.environ[need[0]],
                           client_secret=os.environ[need[1]], token_uri="https://oauth2.googleapis.com/token", scopes=SCOPES)
        self.data = build("youtube", "v3", credentials=cred, cache_discovery=False)
        self.an = build("youtubeAnalytics", "v2", credentials=cred, cache_discovery=False)
    def channel(self):
        it = self.data.channels().list(part="snippet,statistics", mine=True).execute()["items"][0]
        return {"id": it["id"], "title": it["snippet"]["title"], "stats": it["statistics"]}
    def upload(self, file, body):
        from googleapiclient.http import MediaFileUpload
        req = self.data.videos().insert(part="snippet,status", body=body,
              media_body=MediaFileUpload(str(file), mimetype="video/mp4", resumable=True))
        resp = None
        while resp is None: _, resp = req.next_chunk(num_retries=3)
        return resp
    def analytics(self, ids, start, end):
        r = self.an.reports().query(ids="channel==MINE", startDate=start, endDate=end, dimensions="video",
              filters="video==" + ",".join(ids[-200:]), sort="-views", maxResults=200,
              metrics="views,averageViewPercentage,averageViewDuration,likes,comments,shares,subscribersGained").execute()
        cols = [c["name"] for c in r["columnHeaders"]]
        return [dict(zip(cols, row)) for row in r.get("rows", [])]
    def trending_titles(self, query, since_iso):
        r = self.data.search().list(part="snippet", q=query, type="video", videoDuration="short",
              order="viewCount", publishedAfter=since_iso, maxResults=15, relevanceLanguage="en").execute()
        return [i["snippet"]["title"] for i in r.get("items", [])]
