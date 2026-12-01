# Kuz İstanbul: Alan Adı ve Hesap Adı Geçiş Planı

**Karar (1 Aralık 2026):** Alan adı ve Instagram kullanıcı adı değişecek. Alan adı ikas üzerinden değiştirilecek, yeni alan adı hazır. İsim değişikliği **1 Şubat 2027** civarı.
**Bekleyen bilgi:** yeni alan adı ve yeni Instagram kullanıcı adı.

Amaç: arama sıralaması, reklam geçmişi, takipçiler ve ölçüm kaybolmadan geçmek.

## 1. Geçişten 2 hafta önce (≈ 15 Ocak)
| İş | Kim | Not |
|---|---|---|
| Yeni alan adının DNS'i ikas'a yönlendirilmiş, SSL hazır | Şirket / ikas | |
| **Eski alan adı (damlakuzoptik.com) iptal edilmez**, en az 2 yıl yenilenir | Şirket | Yönlendirmeler eski alan adı yaşadıkça çalışır |
| Tüm URL'lerin listesi alınır (sitemap: 342 ürün, 67 koleksiyon, 47 blog, 12 sayfa) | Claude | Geçiş sonrası kontrol listesi |
| Search Console'da **yeni alan adı mülkü** eklenip doğrulanır | Şirket + Claude | |
| Meta İşletme Ayarları'nda yeni alan adı doğrulanır | Şirket | |
| Merchant Center'da yeni alan adı için hazırlık | Claude (talimatla) | |

## 2. Geçiş günü (≈ 1 Şubat)
| Sıra | İş | Not |
|---|---|---|
| 1 | ikas'ta yeni alan adı **birincil** yapılır; eski alan adı **301 kalıcı yönlendirme** ile yeni adrese, **aynı yola** gider (damlakuzoptik.com/tom-ford → yenialan/tom-ford) | Ana sayfaya toplu yönlendirme yapılmaz; her sayfa kendi karşılığına gider |
| 2 | Yönlendirme testi: rastgele 30 URL (ürün, kategori, blog) | Claude |
| 3 | Search Console → eski mülk → **Adres değişikliği** aracı | Google'a taşınmayı bildirir |
| 4 | Yeni sitemap Search Console'a gönderilir | |
| 5 | Merchant Center: yeni alan adı doğrulanır ve sahiplenilir; ikas feed'inde yeni URL'ler kontrol edilir | Ürün reddi riski; aynı gün kontrol |
| 6 | Meta katalog: ikas feed'i yeni URL'lerle güncellenir, katalog hata ekranı kontrol edilir | |
| 7 | Google Ads ve Meta reklamlarındaki nihai URL'ler güncellenir | Yönlendirme çalışsa da doğrudan yeni adres kullanılır |
| 8 | GA4 veri akışı ve GTM'de alan adı ayarları güncellenir | Ölçüm kesintisi olmamalı |
| 9 | Instagram kullanıcı adı ve Facebook sayfa adı değişir (aynı hesaplar, yeni hesap açılmaz) | Facebook ad değişikliği Meta onayına tabidir, 1–3 gün önce başvurulur |
| 10 | Biyografi, bağlantılar, Google Business Profile adı ve web sitesi | GBP ad değişikliği yeniden doğrulama isteyebilir |
| 11 | Schema: `name`, `url`, `logo` güncellenir; "Damla Kuz Optik" `alternateName` olarak kalır | `seo/schema/` |

## 3. Geçişten sonra (ilk 4 hafta)
- Search Console'da her gün 404 ve tarama hataları kontrol edilir.
- Organik trafik ve sıralamalar haftalık izlenir. İlk 2–4 hafta dalgalanma normaldir.
- Marka araması kampanyasına "kuz istanbul" kelimeleri eklenir (talimatla).
- Eski alan adına gelen trafik izlenir; dış bağlantılar (Google Business Profile, sosyal profiller, distribütör siteleri) yeni adrese çevrilir.

## Riskler
| Risk | Önlem |
|---|---|
| Toplu yönlendirmeyle sıralama kaybı | Sayfa bazında 301 yönlendirme; ikas'ın birden fazla alan adı desteği kontrol edilir |
| Merchant Center ürün reddi | Aynı gün doğrulama ve feed kontrolü |
| Instagram'da eski kullanıcı adının başkası tarafından alınması | Değişiklikten hemen sonra eski adla yedek bir hesap açılıp yeni hesaba yönlendirilir |
| Ölçüm kesintisi | GA4, Pixel ve GTM geçiş günü test edilir |
