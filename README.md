# ruzgar
benim depom

# Shorts Autopilot - iki bağımsız kanal

Her gün: analitik oku -> strateji güncelle -> (kuyruk azaldıysa) hikaye yaz -> seslendir + çiz + altyazı + müzik -> yükle -> rapor aç.
Pazartesi: haftalık rapor. Raporlar GitHub "Issues" olarak gelir.

## Kurulum (telefon tarayıcısından)
Gizli anahtarları sohbete YAZMAYIN; yalnızca GitHub Secrets'a girin.

1. console.cloud.google.com -> yeni proje -> "YouTube Data API v3" ve "YouTube Analytics API"yi etkinleştirin.
2. Google Auth Platform -> External -> yayın durumu **In production** (Testing'de token 7 günde bir biter).
3. OAuth client: tür "Web application", redirect URI: https://developers.google.com/oauthplayground
4. developers.google.com/oauthplayground -> dişli -> "Use your own OAuth credentials". Scope kutusuna:
   https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly https://www.googleapis.com/auth/yt-analytics.readonly
   Authorize -> Kanal A'yı seçin (uyarıda Advanced -> devam) -> Exchange code -> refresh token'ı kopyalayın.
   Aynısını Kanal B seçerek tekrarlayın.
5. GitHub'da **private** depo açın, dosyaları yükleyin (.github klasörü dahil).
6. Settings -> Secrets and variables -> Actions:
   GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, YT_REFRESH_TOKEN_A, YT_REFRESH_TOKEN_B, LLM_API_KEY (isteğe bağlı, aistudio.google.com)
7. Actions -> "Kanal A" -> Run workflow -> preview (video artifact olur), sonra check (log kanal kimliğini yazar).
8. config/channel_a.json: expected_channel_id = o kimlik, enabled = true. Kanal B için de aynısı.

## Ayarlar (config/channel_*.json)
- privacy: "private" (varsayılan) veya "public" (publishAt ile planlı otomatik yayın)
- publish_slots_utc: UTC saatleri (Türkiye = UTC+3)
- niche / research_query: kanalın konusu
- made_for_kids: içerik çocuklara yönelikse true yapılmalı (yasal beyan sizin)
- max_uploads_per_day: tekrarlı içerik riskine karşı 1

## Strateji
En az 10 adet, 72 saatten eski, herkese açık video olunca kategori ve saat ağırlıkları değişir
(kanalın kendi ortancasına göre). Basit bir kuraldır.

## Sınırlar
- Gerçek YouTube API ile denenmedi. Testler sahte istemci kullanır.
- LLM hikaye yazıcısı gerçek API ile denenmedi. Anahtar yoksa kuyruk tükenince yükleme durur.
- GitHub Actions üzerinde henüz hiç çalıştırılmadı.
- Basit 2D görseller; yalnızca autopilot/story.py içindeki arka plan/karakter/eşyalar çizilir.
- Thumbnail, yorum yanıtlama, gösterim/CTR verisi yok.
- Cron saatleri gecikebilir.

## Test
python -m unittest tests/test_flow.py
