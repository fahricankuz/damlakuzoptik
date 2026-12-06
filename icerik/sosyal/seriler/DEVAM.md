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
1. ✅ (6 Aralık) İki yaşam karesi üretildi: `sahne/01-deniz-amca.png`, `sahne/02-kafe-okuyan.png` (ElevenLabs, gpt-image-2.5-sunburst, ≈380 kredi; kalan ≈5.570). Model 16:9 veriyor; `c_foto` kırpıyor (`odak` alanı).
2. ✅ `c_foto` şablonu eklendi; C4 (gök) ve C5 (adaçayı) ızgarada ve `telefon/6-akis-sahne-yasam.png`'de. Kullanıcı onayı bekleniyor.
3. A serisi kapağına Fahri Kuz'un Drive'daki videosundan bir kare koy (hangi video olacağını kullanıcı söyleyecek).
4. Format onaylanınca Ocak'ın 21 paylaşımını üret ve `takvim/2027-01-ocak.md` dosyasını seri düzenine göre güncelle.

**Kural:** Hiçbir şey paylaşılmaz, reklam kurulmaz. 1 Ocak sonrası "ajansla ilişki bitti mi?" diye sor; onay gelmeden yayın yok.
