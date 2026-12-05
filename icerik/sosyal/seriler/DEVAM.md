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
   - **5 Aralık kararı:** Kullanıcı ElevenLabs ile **2 kare** onayladı (generations_count 1, tekrar deneme yok). ElevenLabs araçları o oturumda yüklenemediği için üretilemedi; bir sonraki oturumda ilk iş:
     - Kare 1: Deniz kenarında pembe tişörtlü, güneş gözlüklü, gülümseyen hayali bir amca; gök mavisi ve kum tonları, doğal gün ışığı, 4:5 dikey, yazı/logo yok.
     - Kare 2: Mercan rengi duvar önünde numaralı gözlük takmış, kitap okuyan hayali orta yaşlı bir kadın; mercan ve adaçayı tonları, 4:5 dikey, yazı/logo yok.
   - **5 Aralık sonucu:** ElevenLabs yüklenemedi; kullanıcı onayıyla **Canva** ile üretildi. İlk sakin denemeler beğenilmedi. Kullanıcının istediği tarz: doygun düz renk zemin (parlak gök mavisi), sert güneş, alt açı, karakterli/mizahi yaşlı modeller, gözlüğün kahraman olduğu yakın çekimler, aynalı camda yansıma. Bu tarzda üretilen ve kullanılan iki kare: `varliklar/yasam/dede-gok.jpg` (C1) ve `varliklar/yasam/yakin-deniz.jpg` (C3). Canva'dan tam boy almak için: görselleri tasarıma koy, export-design ile JPG al (export-download.canva.com izinli; media.canva.com değil).
   - Üçüncü kare (C2): `varliklar/yasam/dede-salon.jpg`, 70'ler salonunda ters gazete okuyan dede; gözlük sitedeki **Persol PER 649NE** ürün fotoğrafı (`urun/16.jpg`) referans verilerek üretildi. Kullanıcı isteğiyle atıf eklendi: `c_foto` içinde `"atif": true` → sol altta "FAHRİ KUZ · ATAKÖY ATRIUM AVM", sağ altta marka/model. Not: Canva arka arkaya üretimde "quota_cooldown" veriyor; birkaç dakika bekleyip tekrar dene.
2. ✅ Görseller `c_foto` şablonuyla ızgaraya ve telefon önizlemesine ekle, kullanıcıya göster.
3. A serisi kapağına Fahri Kuz'un Drive'daki videosundan bir kare koy (hangi video olacağını kullanıcı söyleyecek).
4. Format onaylanınca Ocak'ın 21 paylaşımını üret ve `takvim/2027-01-ocak.md` dosyasını seri düzenine göre güncelle.

**Kural:** Hiçbir şey paylaşılmaz, reklam kurulmaz. 1 Ocak sonrası "ajansla ilişki bitti mi?" diye sor; onay gelmeden yayın yok.
