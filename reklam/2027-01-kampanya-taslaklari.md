# Reklam Taslakları: Ocak 2027

> **12 Aralık güncellemesi:** Bu dosyanın yerini `reklam/2027-01-reklam-plani.html` aldı (8 kampanya, 43.000 TL; L1 Kuz İstanbul teaser'ı çıkarıldı, Şubat'ta ayrı plan). Aşağısı eski taslak olarak duruyor.

**Durum:** Taslak. **Hiçbir kampanya kurulmadı.** Kurulum, 1 Ocak sonrası şirketin "ajansla ilişki bitti, başlayabilirsin" onayından sonra yapılır. Her kampanya **duraklatılmış** kurulur ve yayına alma ayrıca onaylanır.
**Ocak bütçesi:** 43.000 TL (kış planı, `strateji/01-strateji-ve-butce.md`)
**Başa baş:** Brüt marj %30 → ROAS ≥ 3,33. Hedef ROAS 4+.

## 0. Ön koşullar (kampanyalardan önce)
1. Google: satın alma dönüşümü onarımı (GA4 `purchase` içe aktarma, hatalı web dönüşümünü ikincil yapma, gelişmiş dönüşümler). **Onarım bitmeden G1 açılmaz.**
2. Merchant Center ek feed'i (`reklam/google/merchant-ek-feed.tsv`) yüklenir.
3. Meta: piksel `claude-ajans` sistem kullanıcısına atanır (şu an API'de görünmüyor).
4. Ajansın açık kampanyaları şirketle birlikte gözden geçirilir; kapatma/devam kararı şirketindir.
5. Kuz İstanbul tarihi kesinleşir (L1 ve G4'teki yeni isim kelimeleri buna bağlı).

## 1. Bütçe tablosu

| Kod | Kampanya | Aylık | Günlük ≈ | Başlangıç |
|---|---|---|---|---|
| G1 | Performance Max (güneş gözlüğü, feed + görsel) | 6.000 | 195 | Dönüşüm onarımından sonra |
| G2 | Arama: marka + model | 3.500 | 115 | Onay günü |
| G3 | Yerel arama (Ataköy, Bakırköy, optik) | 8.000 | 260 | Onay günü |
| G4 | Marka koruma (+ "kuz istanbul" 20 Oca'dan) | 2.000 | 65 | Onay günü |
| M1 | Advantage+ satış | 4.000 | 130 | Onay günü |
| M2 | Katalog yeniden pazarlama | 4.000 | 130 | Onay günü |
| M3 | Reels testi | 3.500 | 115 | 2. hafta |
| M4 | Yerel mağaza (8 km) | 6.000 | 195 | Onay günü |
| L1 | Kuz İstanbul teaser (İstanbul) | 6.000 | ~550 (11 gün) | 21 Ocak |
| | **Toplam** | **43.000** | | |

M5 "Ustanın gözünden" Ocak'ta yok; organik Fahri Kuz içerikleri en iyi performans gösterirse Şubat'ta açılır.

## 2. Google

### G2 Arama: marka + model
- Reklam grupları: Ray-Ban, Tom Ford, Persol, Prada, Chopard, Maybach, Porsche Design, Serengeti (her birinde "orijinal", "fiyat", "modelleri" kalıpları, ifade eşleme).
- Negatif: replika, çakma, ucuz, ikinci el, sahibinden, numara, nasıl, wikipedia.
- Başlıklar (≤30): `{Marka} Orijinal Gözlükler` · `2 Yıl Distribütör Garantisi` · `Ücretsiz ve Hızlı Kargo` · `Yarım Asırlık Optik Ustalığı` · `Ataköy Atrium'da Mağaza` · `Kuz AI ile Çerçeveni Seç`
- Açıklamalar (≤90): `Orijinal {Marka} modelleri, 2 yıl resmi garanti ve ücretsiz kargoyla Damla Kuz Optik'te.` · `Yarım asırdır Fahri Kuz ustalığı. Online sipariş verin ya da Ataköy Atrium'da deneyin.`

### G3 Yerel arama
- Konum: mağaza çevresi 10 km (Bakırköy, Bahçelievler, Zeytinburnu, Küçükçekmece, Esenyurt hariç tutulabilir; ilk hafta veriye bakılır).
- Kelimeler: optik, gözlükçü, optisyen, gözlük camı, numaralı gözlük, lens, "yakınımdaki optik".
- Varlıklar: konum (GBP bağlantısı onarılınca), arama (0212 529 33 33), site bağlantıları.
- Başlıklar: `Ataköy Atrium'da Optik` · `Her Gün 09:00–22:00` · `Ustasından Ölçüm ve Cam` · `Yarım Asırlık Gözlükçü`
- Hedef: telefon araması + yol tarifi (GBP onarımı sonrası).

### G4 Marka koruma
- Kelimeler: damla kuz, damla kuz optik, fahri kuz, kuz optik; **20 Ocak'tan:** kuz istanbul.
- Başlıklar: `Damla Kuz Optik Resmi Sitesi` · `Yakında: Kuz İstanbul` (20 Oca sonrası).

### G1 Performance Max
- Feed: güneş gözlükleri (ek feed ile özel etiketler). Optik çerçeveler ayrı varlık grubu.
- Kitle sinyali: site ziyaretçileri, satın alanlar, ilgi alanı "lüks moda", "güneş gözlüğü".
- Görseller: Canva'daki 1:1, 4:5, 1,91:1 setleri (bkz. §4). Video: Reels #2 ve #4 uyarlaması.
- Başlıklar: `Orijinal Güneş Gözlükleri` · `Kışın da Güneşten Korunun` · `Tom Ford, Persol, Prada` · `2 Yıl Garanti, Ücretsiz Kargo`
- **Kural:** İlk 14 gün tROAS yok (maks. dönüşüm değeri), sonra tROAS 400%.

## 3. Meta

Ortak: Advantage+ yerleşimler **ama Audience Network kapalı**. Piksel 1032130095734490, olay: Purchase. Atıf: 7 gün tıklama, 1 gün görüntüleme (rapor ayrıca 7g tıklama ile okunur).

### M1 Advantage+ satış
- Kreatifler: carousel #4 (4 imza model), Reels #2 (kar), Reels #8 (Chopard), katalog (dinamik).
- Birincil metin:
  > Kışın güneş alçaktan ve keskin gelir. Tom Ford, Persol, Prada ve Chopard: orijinal, 2 yıl garantili, ücretsiz kargo. Yarım asırlık ustalıkla seçildi.
- Başlık: `Kış güneşine imza modeller` · Buton: Şimdi Alışveriş Yap

### M2 Katalog yeniden pazarlama
- Kitle: 30 gün ürün görüntüleyen + sepete ekleyen, son 30 gün satın alanlar hariç.
- Metin:
  > Gözünüz kaldıysa, {{product.name}} sizi bekliyor. Orijinal, 2 yıl garantili, ücretsiz kargo.
- Çerçeve şablonu: siyah bant + altın ince çizgi + "Damla Kuz Optik" (Canva'da hazır, §4).

### M3 Reels testi (2. hafta)
- 3 Reels yarışır: #3 Fahri Kuz 3 kural, #5 Kuz AI, #7 orijinal gözlük. Her biri ~1.150 TL, 7 gün.
- Kazanan Şubat'ta M1'e eklenir.

### M4 Yerel mağaza
- Konum: Atrium çevresi 8 km, 25–65 yaş. Hedef: mağaza ziyareti/yol tarifi (erişim + harita bağlantısı).
- Metin:
  > Ataköy Atrium AVM, Zemin Kat, Ana Giriş. Yarım asırlık ustalıkla göz ölçümü, cam ve çerçeve. Her gün 09:00–22:00.
- Kreatif: #9 mağaza gönderisi (mağaza fotoğrafı gerekli) + #1 carousel.

### L1 Kuz İstanbul teaser (21–31 Ocak)
- Hedef: video izlenme (ThruPlay) → 28 Ocak'tan itibaren erişim + profil ziyareti.
- Kitle: İstanbul, 25–60, geniş; ayrıca mevcut takipçi + site ziyaretçileri.
- Kreatifler: Teaser 1–3 ve isim açıklama Reels'leri (#13, #15, #17, #18).
- Bu kampanyanın en çok izleyen kitlesi Şubat lansmanında (L1/L2) yeniden hedeflenir.

## 4. Kreatif listesi (Canva)

| Kreatif | Formatlar | Kullanan |
|---|---|---|
| 4 imza model carousel | 1080×1350, 1080×1080 | M1, G1 |
| Kar yansıması Reels | 1080×1920 (güvenli alan alt 35%) | M1, M3 |
| Chopard Reels | 1080×1920 | M1 |
| Mağaza gönderisi | 1080×1350, 1080×1920 | M4 |
| Katalog çerçeve şablonu | 1080×1080 | M2 |
| PMax görselleri | 1200×628, 1200×1200, 960×1200 + logo 1200×1200 | G1 |
| Teaser 1–3 + isim açıklama | 1080×1920 | L1 |

## 5. Ölçüm ve karar kuralları
- Haftalık rapor (pazartesi): harcama, ikas net ciro, MER (ikas ciro / toplam reklam), kampanya ROAS.
- Bir kampanya 14 günde ROAS < 1,5 ise durdurma **önerisi** yazılır; karar şirketin.
- ROAS > 4 ise bütçe artırma önerisi (onaylı).
- Hedef MER (Ocak): ≥ 2,5. Ağustos–Kasım 2026 ortalaması 0,60 idi.
