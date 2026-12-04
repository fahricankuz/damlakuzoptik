# Ajansın Performans Raporu: Değerlendirme

Rapor: "Damla Kuz Optik Reklam Performans Raporu", 1 Ocak – 26 Kasım 2026 (ajans, 7 sayfa).
Karşılaştırma kaynakları: Meta Marketing API, Google Ads (Adspirer), ikas sipariş dökümü. Tarih: 4 Aralık 2026.

## 1. Ajansın rakamları

| | Google Ads | Meta Ads | Toplam |
|---|---|---|---|
| Harcama | 241.981 TL | 276.046 TL | **518.027 TL** |
| Raporlanan gelir | 378.930 TL | 463.137 TL | 842.067 TL |
| ROAS | 1,57 | 1,68 | **1,63** |
| Sipariş | 44 | 54 | 98 |
| Sipariş başı maliyet | 5.500 TL | 5.112 TL | 5.286 TL |

**Yeni bilgi:** Google Ads harcaması 2026'da 242 bin TL (ayda ~22 bin TL). Toplam reklam harcaması ayda ~47 bin TL.

## 2. Ajansın kendi rakamlarıyla bile zarar

Brüt kâr marjı %30 ise:
- Raporlanan 842.067 TL ciro → **252.620 TL brüt kâr**
- Reklam harcaması **518.027 TL**
- **Fark: ~265.000 TL zarar** (diğer giderler hariç)

Başa baş için ROAS'ın en az **3,33** olması gerekir; rapordaki 1,63 bunun yarısı.

## 3. Rapordaki rakamlar gerçek satışla uyuşmuyor

| | Ajans raporu | Bağımsız kaynak |
|---|---|---|
| Meta siparişi (2026) | 54 sipariş, 463.137 TL | **Meta'nın kendi API'si: 32 satış, 229.031 TL** (1 Oca – 18 Kas) |
| Google siparişi | 44 sipariş, 378.930 TL | Google Ads'te satın alma dönüşümü **"Hatalı yapılandırılmış"**; 9 Ağu – 19 Kas: 3 dönüşüm |
| Reklamdan gelen toplam sipariş | 98 | ikas'ta 2026'da **toplam** online sipariş: **109** (tüm kanallar) |
| Reklamdan gelen toplam ciro | 842.067 TL | ikas 2026 brüt online ciro: **935.628 TL**; iadeler düşülünce **762.576 TL** |

Yorum:
- Rapora göre online siparişlerin **%90'ı** reklamdan geliyor. Organik, doğrudan ve marka aramaları neredeyse yok sayılmış. Google ve Meta aynı siparişi ayrı ayrı sayıyor olabilir (çift sayım).
- Meta tarafında rapor, Meta'nın kendi ölçtüğünden ~%70 fazla satış gösteriyor. Hangi atıf penceresi veya hangi olayın kullanıldığı sorulmalı.
- Google'da satın alma dönüşümü bozukken 44 sipariş nereden geliyor? Muhtemelen GA4 veya rapor aracı üzerinden; kaynak sorulmalı.
- **İadeler hiç düşülmemiş.** 2026'da iade, brüt cironun ~%18'i.

## 4. Gerçeğe en yakın tablo (2026, 14 Kasım'a kadar)

| | Tutar |
|---|---|
| Toplam reklam harcaması (rapordan) | 518.027 TL |
| ikas net online ciro (tüm kanallar, iadeler düşülmüş) | 762.576 TL |
| Net ciro / reklam harcaması | **1,47** |
| %30 brüt kâr | ~228.800 TL |
| **Reklam sonrası** | **~289.000 TL zarar** |

Not: Ciro KDV dahil olabilir; KDV hariç hesapta zarar daha büyüktür. Mağaza satışlarına reklamın etkisi bu hesapta yok.

## 5. Kampanya bazında dikkat çekenler

- **Hiç sipariş getirmeyen Google kampanyaları** (null): Demand Gen ×2, PMax Feed Only, Vogue & Ray-Ban Blended PMax, DSA, Brands Search → ~30.000 TL.
- **Öne çıkarılan Instagram gönderileri** (Meta): listede 10+ adet, toplam ~22.000 TL, 0 sipariş.
- En iyi kampanyalar ajansa göre: Google Brand Search (ROAS 3,66), Meta MOF (2,13), Meta Remarketing (1,99), Meta ASC (1,96). Bunların hiçbiri %30 marjda başa baş noktasına (3,33) ulaşmıyor; Brand Search zaten markanızı arayan kişiler.

## 6. Ajansa sorulacaklar

1. Meta'da 54 sipariş hangi atıf ayarıyla ölçüldü? Meta'nın kendi raporunda aynı dönem 32 satış görünüyor.
2. Google'da 44 sipariş hangi kaynaktan geliyor? Google Ads'te `purchase` dönüşümü "Hatalı yapılandırılmış" durumda.
3. Google ve Meta'nın saydığı siparişler arasında çakışma kontrol edildi mi?
4. İadeler gelir hesabına dahil edildi mi?
5. Sipariş getirmeyen kampanyalar (~52.000 TL) neden açık tutuldu?
