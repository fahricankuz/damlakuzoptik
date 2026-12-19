# Seri sistemi: kaldığımız yer (5 Aralık 2026)

**Onaylananlar**
- Instagram ızgarası 3 sütun, paylaşım sırası hep C → B → A:
  - A: "Gözlerinizin Vazgeçilmez Dostu" (Reels, siyah)
  - B: "Göz Notları" (carousel, tukan sarısı)
  - C: "Sahne" (renkli zemin; dekupe ürün veya yapay zekâ yaşam karesi)
- Tasarımlarda **logo yok** (Kuz İstanbul geçişi). İsim vurgulanacaksa "FAHRİ KUZ".
- Konum yalnızca "Ataköy Atrium AVM". İmza cümleleri dönüşümlü: "Ailenizin gözlükçüsü", "Gözlerinizin vazgeçilmez dostu", "Gözlüklerinizin sihirli eli".
- Görsel üretimi için ElevenLabs. Biraz kredi harcamaya izin var; kalan kredi azsa yine sor. 4 Aralık'ta kalan hak %4,8'di, yenileme ≈19 Aralık.

**Araçlar**
- `araclar/sosyal/seri.py` (şablonlar): `python3 araclar/sosyal/seri.py icerik/sosyal/seriler/ornek.json icerik/sosyal/seriler/ornek`
- `render.cjs` (HTML → PNG)
- `mockup.py` + `mockup-render.cjs` (telefon önizlemesi)
- `dekupe.py` (beyaz fonu kaldırma)

**Sıradaki adımlar**
1. ElevenLabs ile Sahne serisi için 2–3 yaşam karesi üret. Örnek: deniz kenarında pembe tişörtlü, güneş gözlüklü amca. Palet: mercan, gök mavisi, adaçayı, kum, pembe. Kişiler hayali olsun, Fahri Kuz asla üretilmez. Yaşam karelerinde marka adı yazılmaz.
2. Görselleri `c_foto` şablonuyla ızgaraya ve telefon önizlemesine ekle, kullanıcıya göster.
3. A serisi kapağına Fahri Kuz'un Drive'daki videosundan bir kare koy (hangi video olacağını kullanıcı söyleyecek).
4. Format onaylanınca Ocak'ın 21 paylaşımını üret ve `takvim/2027-01-ocak.md` dosyasını seri düzenine göre güncelle.

**Kural:** Hiçbir şey paylaşılmaz, reklam kurulmaz. 1 Ocak sonrası "ajansla ilişki bitti mi?" diye sor; onay gelmeden yayın yok.

## 6 Aralık: 3 deneme (onay bekliyor)
- **A1 Reels** `a1/A1-reels.mp4` (34 sn): Fahri Kuz'un kendi sesi ve çekimi (Drive "videoplayback (2).mp4", 58.5–90 sn: "Gözlük alırken dikkat edilecek tek konu…"). Kelime zamanlı altyazı ElevenLabs Scribe ile çıkarıldı (`a1/a1.json`). Kurgu: `araclar/sosyal/reels.py` + `katman-render.cjs`. Kapak: `a_kapak_foto` (videodan gerçek kare, yapay zekâ yok).
- Kaynak kalitesi: elimizdeki en iyi Fahri Kuz videosu 640x360. Diğer iki video 384x288 arşiv derlemesi ve "avs4you" filigranlı. HD orijinal (çekimi yapan ajanstan) bulunursa netlik çok artar.
- **B1** Göz Notları carousel: 6 kare, iç sayfalar dengelendi, altta küçük "FAHRİ KUZ".
- **C1** Chopard kampanya karesi (onaylı) + **C4** Tiffany & Co. hareketli Sahne `c4-tiffany.mp4` (Luxottica videosu çerçevede, dokunulmadan).
- Luxottica klasörü (Drive "41a3bc1d… 2"): Tiffany & Co. (TF_ = Tiffany, Tom Ford değil) optik ve mixed, Dolce & Gabbana sun ve mixed, Jimmy Choo optik, Swarovski sun. Hepsi 15 sn, 1080x1920. İndirme: drive.usercontent.google.com doğrudan bağlantı çalışıyor (Drive bağlayıcısı 10 MB üstünü indirmiyor).

## 6 Aralık (2): A1 yeni yön: Apple tarzı anlatımlı Reels
- Kullanıcı: A1 Fahri Kuz görüntüsü kurgusu değil; Apple dinamiğinde geçişli, ElevenLabs seslendirmeli Reels olmalı.
- `a1/A1-tek-kural.mp4` (24,5 sn). Animasyon: `araclar/sosyal/apple/a1-tek-kural.html` (window.render(t)), kareler: `render-kare.cjs`, ses miksi ffmpeg (komut sohbette; ses dosyaları ElevenLabs akışında "Kuz – Reels A1 deneme").
- Ses: ElevenLabs "Saadet - Warm & Sophisticated" (EaGhLW8G52a4yYz9ESds), eleven_v4, 2. çekim. Fahri Kuz'un sesi kullanılmadı/klonlanmadı. Müzik: eleven_music_v2_5, 32 sn enstrümantal.
- Sahneler (7 Aralık revizyonu): siyah tipografik açılış (ürün yok) → beyaz teknik çizim, optik çerçeve Arra Blue Protection `urun/optik-arra.jpg`, artı işaretleri cam merkezlerinde (ölçü, cam, göz bebeği merkezi) → Chopard kampanya karesi açılır ("estetik olarak da doğrudur") → "Yarım asırdır, Fahri Kuz'un ilkesi" (altında ışık kurdelesi, çizgiye dönüşür) → "Optisyeninizi dinleyin" → kapanış.
- Kredi: bu oturumda ~1.600 harcandı; kalan ~3.900 (yenileme 19 Aralık).

## 12 Aralık
- İlk hafta planı (1–9 Ocak) tamam, 6/6 paylaşım hazır. Sayfa: `hafta1/plan.html` (yayında: claude.ai artifact "Ocak ilk hafta planı").
- B2 "Kar gözü yorar mı?" 6 kare (`ornek/B2-0*.png`). A1 yeni kapak `a1/A1-kapak-v2.jpg` (videonun açılış karesi).
- A2 "Yarım asırlık bir bakış" `a2/A2-yarim-asir.mp4` (25,5 sn). Kaynak: `araclar/sosyal/apple/a2-yarim-asir.html` (?kare=<klasör> ile k1/k2/k3 görüntü kareleri). k1 = v0 63–67,4 sn (kırpma 304x228+80+0), k2 = v0 97,5–101,9 sn (276x207+8+30), k3 = v2 86,6 sn 3,45 sn, %78 hız (480x360+80+0). v0/v1 = Drive arşiv derlemeleri (avs4you filigranı aralıklı; seçilen aralıklar temiz).
- Ses: ElevenLabs Saadet, tek take 77 kredi (`a2/a2-seslendirme.mp3`), müzik A1 ile aynı (`muzik.mp3`, seri ses imzası). Ses iki adımda karıştırılır (önce vo-yer.wav, sonra müzik + sidechain); tek komutta apad sonsuz akış ffmpeg'i kilitliyor.
- ElevenLabs: 12 Aralık sonu ≈100 kredi kaldı; yenileme 19 Aralık.

## 12 Aralık (2. hafta)
- 2. hafta (11–17 Ocak) sayfası: `hafta2/plan.html`. A3 `a3/A3-iz.mp4` (çizim, `apple/a3-iz.html`, VO 62 kredi), A4 `a4/A4-yuz-taslak.mp4` (`apple/a4-yuz.html`, süperelips yüz/çerçeve; VO 19 Aralık'ta, cümleler 4.1/8.1/12.1 sn), B3/B4 carousel, C3 Police (ornek C2), C4 Jimmy Choo `c4-jimmychoo.mp4`.
- Sahne videosu: `araclar/sosyal/sahne-video.sh <cerceve.png> <video> <cikti>` (çerçeve iç alanı 708x1062, 186,132). Tiffany yeniden üretildi: `c2-tiffany.mp4` (Sahne 02).
- ElevenLabs: 42 kredi kaldı; 19 Aralık 11:00 UTC'ye A4 seslendirme hatırlatması kuruldu.

## 12 Aralık (3. hafta)
- 3. hafta (18–24 Ocak) sayfası: `hafta3/plan.html`. 20 Ocak Çarşamba hikâye günü.
- A5 `a5/A5-cam-taslak.mp4` (22 sn, yalnızca müzik; `apple/a5-cam.html`, eksi cam kesiti 1.50→1.74). VO 19 Aralık: "Aynı numara, farklı kalınlık. Cam inceldikçe, gözlük hafifler. Yüksek numarada, fark ilk bakışta görünür. Doğru camı, birlikte seçelim." cümle başları 0.6/4.2/8.0/12.8 sn; ses gelince .k data-t değerleri gerçek zamanlara göre düzeltilecek.
- A6 `a6/A6-teaser.mp4` (18 sn, sessiz tipografi + müzik, `apple/a6-teaser.html`). Yeni isim gösterilmez; Kuz İstanbul tarihi kesinleşmeden yayınlanmaz.
- B5/B6 carousel, C5 Furla (ornek C6, mercan), C6 Dolce & Gabbana `c6-dolcegabbana.mp4` (kum).
- 19 Aralık: A4 (≈44) + A5 (≈55) seslendirme ≈100 kredi; yenileme sonrası yeterli.

## 12 Aralık (4. hafta)
- 4. hafta (25–31 Ocak) sayfası: `hafta4/plan.html`. 27 Ocak Çarşamba hikâye günü.
- A7 `a7/A7-progresif-taslak.mp4` (22 sn, yalnızca müzik; `apple/a7-progresif.html`: süperelips cam, uzak/orta/yakın bölgeleri, bakış noktası 5 m → 70 cm → 40 cm). VO 19 Aralık: "Uzak. Orta. Yakın. Hepsi tek camda. Progresif camda geçiş görünmez; göz, doğru yeri kendiliğinden bulur. Sırrı, doğru ölçüde." cümle başları 0.6/4.2/8.4/12.8 sn.
- A8 `a8/A8-fotokromik-taslak.mp4` (22 sn, yalnızca müzik; `apple/a8-fotokromik.html`: gözlük çizimi, güneş doğunca camlar koyulaşır). VO 19 Aralık: "İçeride şeffaf. Dışarıda koyu. Fotokromik cam, ışığa göre kendini ayarlar. Tek gözlük, gün boyu. Size uygun camı, birlikte bulalım." cümle başları 0.6/4.2/8.4/12.8 sn.
- Kullanıcı kararı (12 Aralık): Kuz İstanbul isim duyurusu Ocak takviminde olmayacak; planlaması Şubat'ta ayrıca konuşulacak. Progresif camda "ara mesafe" değil **"orta mesafe"** terimi kullanılır.
- B7 malzeme, B8 güneş camı kategorileri; C7 Roberto Cavalli SRC189 (ornek C8, gök), C8 Swarovski `c8-swarovski.mp4` (ornek C9, pembe; Drive SK_SS2026_Sun 1080x1920).
- Seri müziği artık repoda: `araclar/sosyal/apple/muzik-seri.mp3`. Yalnızca müzikli taslak: atrim, volume 0.55, afade in 0.4 / out 1.8, loudnorm I=-14.

## 12 Aralık (A6 değişti)
- A6 "Yakında" teaser'ı takvimden çıktı (Kuz İstanbul Şubat'ta ayrıca planlanacak). Taslak saklandı: `kuz-istanbul-subat/teaser.mp4`, kaynak `apple/kuz-istanbul-teaser.html`.
- Yeni A6 `a6/A6-cocuk-taslak.mp4` "Çocuğun ilk gözlüğü" (22 sn, yalnızca müzik; `apple/a6-cocuk.html`). VO 19 Aralık: "Çocuk gözlüğü, küçük bir yetişkin gözlüğü değildir. Esnek menteşe, darbeye dayanıklı cam ve küçük buruna göre ped. Küçük yüze, doğru oturuş. İlk gözlüğünü, birlikte seçelim." cümle başları 0.6/4.2/8.4/12.8 sn.

## 19 Aralık (seslendirmeler)
- ElevenLabs kredisi yenilendi (Creator, ≈120 bin). A4–A8 seslendirmeleri Saadet, eleven_v4, tek take, akış 6qjhZ1PKCm2BRBLltPeK: A4 44, A5 67, A6 86, A7 62, A8 65 kredi (toplam 324). Üretim kelime zamanlarını da veriyor; ayrı transkripsiyon gerekmedi.
- Son videolar: `a4/A4-yuz.mp4` (24 sn), `a5/A5-cam.mp4`, `a6/A6-cocuk.mp4`, `a7/A7-progresif.mp4`, `a8/A8-fotokromik.mp4` (22'şer sn). Taslaklar artık geçersiz.
- Cümle yerleşimi (kaynak aralığı → video saniyesi):
  - A4: 4.1 / 8.1 / 12.1.
  - A5: 0.6 / 4.2 / 8.0 / 12.8.
  - A6: 0.15 (ilk sahne 3.6'da kapandığı için öne alındı) / 4.2 / 8.6 / 12.8.
  - A7: "Uzak. Orta. Yakın." 0.6 / "Hepsi tek camda." 4.2 / "Progresif camda geçiş görünmez;" 6.0 / "göz, doğru yeri kendiliğinden bulur." 8.7 (bakış noktası inerken) / "Sırrı, doğru ölçüde." 12.8.
  - A8: 0.6 / 4.6 (güneş 5.2'de doğuyor) / 8.6 / 12.8.
- Ekrandaki .k data-t değerleri = yerleşim + kelime başlangıcı − 0,05 sn (A5, A6, A7, A8 HTML'lerinde güncellendi; A4'te seslendirilen metin ekranda .k olarak yok).
- Ses: cümle kesitleri atrim + adelay ile `vo-yer.wav`, sonra müzik 0.45 + sidechaincompress (threshold 0.03, ratio 6) + loudnorm I=-14. Ham seslendirmeler repoda: `araclar/sosyal/apple/ses/a4..a8.mp3` (ayrıca ElevenLabs akışında).
- 2., 3. ve 4. hafta sayfaları güncellendi: bütün paylaşımlar "Hazır".
