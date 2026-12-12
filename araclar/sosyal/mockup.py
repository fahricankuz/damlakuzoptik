#!/usr/bin/env python3
"""Telefon ekranında gerçekçi Instagram önizlemeleri (profil ızgarası, akış, Reels).
Yalnızca iç onay içindir; yayın değildir.
Kullanım: python3 mockup.py <ornek_png_klasoru> <cikti_klasoru>
"""
import sys, pathlib, html

KOK = pathlib.Path(__file__).resolve().parents[2]
FONT = KOK / "araclar" / "fontlar"
AVATAR = (KOK / "icerik" / "sosyal" / "varliklar" / "logo.png").as_uri()  # mevcut profil fotoğrafı
SRC = pathlib.Path(sys.argv[1]).resolve()
OUT = pathlib.Path(sys.argv[2]).resolve(); OUT.mkdir(parents=True, exist_ok=True)

KULLANICI = "damlakuzoptik"
W, H = 430, 932


def u(name):
    return (SRC / name).as_uri()


def ff():
    return "\n".join(
        f"@font-face{{font-family:S;font-weight:{w};src:url('{(FONT/f'montserrat-{s}-{w}-normal.woff2').as_uri()}')}}"
        for w in (400, 500, 600, 700) for s in ("latin", "latin-ext"))


ICON = {
    "kalp": '<path d="M12 21s-7.5-4.6-9.5-9.2C1.2 8.6 3.3 5 6.8 5c2 0 3.4 1.1 5.2 3 1.8-1.9 3.2-3 5.2-3 3.5 0 5.6 3.6 4.3 6.8C19.5 16.4 12 21 12 21z"/>',
    "yorum": '<path d="M20.5 11.5a8.5 8.5 0 0 1-12.6 7.4L3.5 20.5l1.6-4.2A8.5 8.5 0 1 1 20.5 11.5z"/>',
    "gonder": '<path d="M21 3 10 14M21 3l-7 18-4-7-7-4 18-7z"/>',
    "kaydet": '<path d="M6 3h12v18l-6-5-6 5z"/>',
    "nokta": '<circle cx="5" cy="12" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="19" cy="12" r="1.3"/>',
}


def ic(n, renk="#111", s=24):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{renk}" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICON[n]}</svg>')


CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%dpx;height:%dpx;background:#fff;font-family:-apple-system,"SF Pro Text",S,sans-serif;color:#111;overflow:hidden}
.st{height:47px;display:flex;justify-content:space-between;align-items:center;padding:0 28px;font-weight:600;font-size:16px}
.bar{height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 16px}
.av{border-radius:50%%;background:#fff;object-fit:contain;border:1px solid #e5e5e5}
.gr{display:grid;grid-template-columns:repeat(3,1fr);gap:2px}
.gr div{aspect-ratio:3/4;background-size:cover;background-position:center}
.cap{font-size:14px;line-height:1.42;padding:0 14px}
.mute{color:#737373}
.nav{position:absolute;left:0;right:0;bottom:0;height:82px;border-top:1px solid #efefef;background:#fff;display:flex;justify-content:space-around;padding-top:14px}
.nav i{width:24px;height:24px;border:2px solid #111;border-radius:6px;display:block}
""" % (W, H)


def sayfa(govde, extra=""):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{ff()}{CSS}{extra}</style></head><body>{govde}</body></html>'


def durum(renk="#111"):
    return f'<div class="st" style="color:{renk}"><span>20:30</span><span style="letter-spacing:2px">▮▮▮ ◔</span></div>'


def nav():
    return '<div class="nav"><i></i><i></i><i></i><i></i><i style="border-radius:50%"></i></div>'


def profil(grid):
    hl = "".join(
        f'<div style="text-align:center;width:72px"><div style="width:64px;height:64px;border-radius:50%;margin:0 auto 6px;'
        f'border:1px solid #ddd;padding:3px"><div style="width:100%;height:100%;border-radius:50%;background:{c}"></div></div>'
        f'<div style="font-size:12px">{t}</div></div>'
        for c, t in [("#141312", "Fahri Kuz"), ("#F2C200", "Göz Notları"), ("#E8624A", "Sahne"), ("#8FB8D6", "Mağaza")])
    tiles = "".join(f'<div style="background-image:url({u(g)})"></div>' for g in grid)
    g = f"""{durum()}
    <div class="bar"><b style="font-size:22px;font-weight:700">{KULLANICI}</b><span>{ic('nokta')}</span></div>
    <div style="display:flex;align-items:center;padding:8px 16px 0;gap:26px">
      <img class="av" src="{AVATAR}" style="width:86px;height:86px">
      <div style="display:flex;gap:26px;text-align:center;font-size:14px">
        <div><b style="font-size:17px">574</b><br>gönderi</div><div><b style="font-size:17px">5.713</b><br>takipçi</div><div><b style="font-size:17px">136</b><br>takip</div></div></div>
    <div style="padding:10px 16px 0;font-size:14px;line-height:1.4"><b>DamlaKuzOptik</b><br>Yarım asırdır Fahri Kuz ustalığıyla<br>📍 Ataköy Atrium AVM · ☎ 0212 529 33 33<br>🛒 Online alışveriş · Ücretsiz kargo</div>
    <div style="display:flex;gap:6px;padding:12px 16px">
      <div style="flex:1;background:#efefef;border-radius:8px;text-align:center;padding:8px;font-weight:600;font-size:14px">Takip et</div>
      <div style="flex:1;background:#efefef;border-radius:8px;text-align:center;padding:8px;font-weight:600;font-size:14px">Mesaj</div></div>
    <div style="display:flex;gap:10px;padding:4px 12px 12px">{hl}</div>
    <div style="display:flex;border-top:1px solid #efefef"><div style="flex:1;text-align:center;padding:10px;border-bottom:1.5px solid #111">▦</div><div style="flex:1;text-align:center;padding:10px" class="mute">▷</div><div style="flex:1;text-align:center;padding:10px" class="mute">◫</div></div>
    <div class="gr">{tiles}</div>{nav()}"""
    return sayfa(g)


def akis(img, caption, begeni, sayfa_sayisi=1, aktif=1, konum="Ataköy Atrium AVM"):
    dots = ""
    if sayfa_sayisi > 1:
        dots = '<div style="display:flex;justify-content:center;gap:4px;margin-top:-26px;width:100%;position:absolute">' + "".join(
            f'<span style="width:6px;height:6px;border-radius:50%;background:{"#0095f6" if i == aktif else "#c7c7c7"}"></span>'
            for i in range(1, sayfa_sayisi + 1)) + "</div>"
        badge = f'<div style="position:absolute;right:12px;top:12px;background:rgba(0,0,0,.6);color:#fff;border-radius:12px;padding:3px 9px;font-size:12px">{aktif}/{sayfa_sayisi}</div>'
    else:
        badge = ""
    g = f"""{durum()}
    <div class="bar" style="border-bottom:1px solid #efefef"><b style="font-size:20px">Gönderiler</b><span></span></div>
    <div style="display:flex;align-items:center;gap:10px;padding:10px 12px">
      <img class="av" src="{AVATAR}" style="width:34px;height:34px">
      <div style="flex:1;font-size:13.5px;line-height:1.25"><b>{KULLANICI}</b><br><span style="font-size:12px">{konum}</span></div>{ic('nokta')}</div>
    <div style="position:relative"><img src="{u(img)}" style="width:{W}px;height:{int(W*1.25)}px;object-fit:cover;display:block">{badge}</div>
    <div style="position:relative;height:30px">{dots}</div>
    <div style="display:flex;justify-content:space-between;padding:0 14px 8px;margin-top:-22px">
      <div style="display:flex;gap:16px">{ic('kalp')}{ic('yorum')}{ic('gonder')}</div>{ic('kaydet')}</div>
    <div class="cap"><b>{begeni} beğenme</b></div>
    <div class="cap" style="margin-top:4px"><b>{KULLANICI}</b> {caption}</div>
    <div class="cap mute" style="margin-top:6px;font-size:12px">2 saat önce</div>{nav()}"""
    return sayfa(g)


def reels(img, caption):
    g = f"""<div style="position:absolute;inset:0;background:#000 url({u(img)}) center 0/100% auto no-repeat"></div>
    <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,0) 15%,rgba(0,0,0,0) 65%,rgba(0,0,0,.55))"></div>
    <div style="position:relative">{durum('#fff')}<div class="bar"><b style="font-size:22px;color:#fff">Reels</b></div></div>
    <div style="position:absolute;right:12px;bottom:120px;display:flex;flex-direction:column;gap:22px;align-items:center;color:#fff;font-size:12px">
      <div style="text-align:center">{ic('kalp','#fff',28)}<br>482</div><div style="text-align:center">{ic('yorum','#fff',28)}<br>36</div>
      <div>{ic('gonder','#fff',28)}</div><div>{ic('nokta','#fff',28)}</div></div>
    <div style="position:absolute;left:14px;right:70px;bottom:104px;color:#fff;font-size:14px;line-height:1.4">
      <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px"><img class="av" src="{AVATAR}" style="width:32px;height:32px">
        <b>{KULLANICI}</b><span style="border:1px solid #fff;border-radius:8px;padding:2px 10px;font-size:13px">Takip et</span></div>
      {caption}<div style="margin-top:8px;font-size:13px">♫ Kuz · Orijinal ses</div></div>
    <div class="nav" style="background:#000;border-color:#222"></div>"""
    return sayfa(g)


def cap(s):
    s = html.escape(s).replace("\n", "<br>")
    return s


EKRAN = {
    "1-profil": profil(["C3-01.png", "B3-01.png", "A3-01.png", "C2-01.png", "B2-01.png", "A2-01.png",
                        "C1-01.png", "B1-01.png", "A1-01.png"]),
    "2-reels-vazgecilmez-dost": reels("A1-kare.png", cap(
        "Gözlük alırken tek kural: optisyeninizi dinleyin. Fahri Kuz anlatıyor…") +
        ' <span style="opacity:.75">daha fazla</span>'),
    "3-akis-goz-notlari": akis("B1-01.png", cap(
        "Yeni yıla eski bir reçeteyle girmeyin. Bu dört işaretten biri size tanıdık geliyorsa gözlüğünüzü birlikte yenileyelim.") +
        ' <span class="mute">… daha fazla</span>', "214", 6, 1),
    "4-akis-goz-notlari-2": akis("B1-02.png", cap("Yeni yıla eski bir reçeteyle girmeyin.") +
        ' <span class="mute">… daha fazla</span>', "214", 6, 2),
    "6-akis-sahne-tiffany": akis("C4-kare.png", cap(
        "Tiffany & Co. optik koleksiyonu. Zarif metal detaylar, zamansız bir bakış. Gözlüklerinizin sihirli eli.") +
        ' <span class="mute">… daha fazla</span>', "189"),
    "5-akis-sahne": akis("C1-01.png", cap(
        "İnceliğin yeni hali: Chopard 2027. Çiçek detaylı çerçevesiz form, ışığı yakalayan zarif bir imza. Gözlüklerinizin sihirli eli.") +
        ' <span class="mute">… daha fazla</span>', "167"),
}

# İlk hafta (1-9 Ocak 2027) önizlemeleri
EKRAN.update({
    "h1-0-profil": profil(["C4-kare.png", "B2-01.png", "A2-kapak.png", "C1-01.png", "B1-01.png", "A1-kapak.png"]),
    "h1-1-a1-reels": reels("A1-kapak.png", cap("Yeni yıla net bakın. Gözlük alırken tek bir kural var…") +
        ' <span style="opacity:.75">daha fazla</span>'),
    "h1-2-b1-carousel": akis("B1-01.png", cap("Gözünüz kaç yaşında? Yeni yıla eski bir reçeteyle girmeyin.") +
        ' <span class="mute">… daha fazla</span>', "214", 6, 1),
    "h1-3-c1-chopard": akis("C1-01.png", cap("İnceliğin yeni hali: Chopard SCHM93S. Çiçek detaylı çerçevesiz form…") +
        ' <span class="mute">… daha fazla</span>', "167"),
    "h1-4-a2-reels": reels("A2-kapak.png", cap("Yarım asırlık bir bakış. Modalar değişti, özen değişmedi…") +
        ' <span style="opacity:.75">daha fazla</span>'),
    "h1-5-b2-carousel": akis("B2-01.png", cap("Kar gözü yorar mı? Kışın da güneş gözlüğü için 4 not.") +
        ' <span class="mute">… daha fazla</span>', "198", 6, 1),
    "h1-6-c2-tiffany": akis("C4-kare.png", cap("Tiffany & Co. optik koleksiyonu. Zarif metal detaylar…") +
        ' <span class="mute">… daha fazla</span>', "189"),
})

# İkinci hafta (11-17 Ocak 2027)
EKRAN.update({
    "h2-0-profil": profil(["C5-kare.png", "B4-01.png", "A4-kapak.png", "C2-01.png", "B3-01.png", "A3-kapak.png",
                           "C4-kare.png", "B2-01.png", "A2-kapak.png", "C1-01.png", "B1-01.png", "A1-kapak.png"]),
    "h2-1-a3-reels": reels("A3-kapak.png", cap("Gözlüğünüz iz bırakıyorsa, sorun yüzünüzde değil; ayarda…") +
        ' <span style="opacity:.75">daha fazla</span>'),
    "h2-2-b3-carousel": akis("B3-01.png", cap("Ekran başında göz konforu için 4 not.") +
        ' <span class="mute">… daha fazla</span>', "231", 6, 1),
    "h2-3-c3-police": akis("C2-01.png", cap("Police UPLV68. Net hatlar, güçlü bir duruş…") +
        ' <span class="mute">… daha fazla</span>', "158"),
    "h2-4-a4-reels": reels("A4-kapak.png", cap("Yüzünüze hangi çerçeve yakışır?") +
        ' <span style="opacity:.75">daha fazla</span>'),
    "h2-5-b4-carousel": akis("B4-01.png", cap("Gözlük nasıl temizlenir? Kaydedin.") +
        ' <span class="mute">… daha fazla</span>', "205", 6, 1),
    "h2-6-c4-jimmychoo": akis("C5-kare.png", cap("Jimmy Choo optik koleksiyonu. İnce metal pilot formu…") +
        ' <span class="mute">… daha fazla</span>', "176"),
})

# Üçüncü hafta (18-24 Ocak 2027)
EKRAN.update({
    "h3-0-profil": profil(["C7-kare.png", "B6-01.png", "A6-kapak.png", "C6-01.png", "B5-01.png", "A5-kapak.png",
                           "C5-kare.png", "B4-01.png", "A4-kapak.png", "C2-01.png", "B3-01.png", "A3-kapak.png"]),
    "h3-1-a5-reels": reels("A5-kapak.png", cap("Aynı numara, farklı kalınlık…") + ' <span style="opacity:.75">daha fazla</span>'),
    "h3-2-b5-carousel": akis("B5-01.png", cap("Orijinal gözlüğün 4 işareti.") + ' <span class="mute">… daha fazla</span>', "247", 6, 1),
    "h3-3-c5-furla": akis("C6-01.png", cap("Furla VFUB64. Geometrik asetat, yumuşak bir duruş…") + ' <span class="mute">… daha fazla</span>', "171"),
    "h3-4-a6-teaser": reels("A6-kapak.png", cap("Yarım asır. Aynı usta. Aynı özen. Yeni bir sayfa…") + ' <span style="opacity:.75">daha fazla</span>'),
    "h3-5-b6-carousel": akis("B6-01.png", cap("Reçeteniz nasıl okunur? SPH, CYL, AKS, ADD.") + ' <span class="mute">… daha fazla</span>', "263", 6, 1),
    "h3-6-c6-dolcegabbana": akis("C7-kare.png", cap("Dolce & Gabbana. Roma'dan, cesur hatlarla…") + ' <span class="mute">… daha fazla</span>', "194"),
})

# Dördüncü hafta (25-31 Ocak 2027)
EKRAN.update({
    "h4-0-profil": profil(["C9-kare.png", "B8-01.png", "A8-kapak.png", "C8-01.png", "B7-01.png", "A7-kapak.png",
                           "C7-kare.png", "B6-01.png", "A6-kapak.png", "C6-01.png", "B5-01.png", "A5-kapak.png"]),
    "h4-1-a7-reels": reels("A7-kapak.png", cap("Uzak, ara, yakın. Hepsi tek camda…") + ' <span style="opacity:.75">daha fazla</span>'),
    "h4-2-b7-carousel": akis("B7-01.png", cap("Çerçeve hangi malzemeden? Asetat, metal, titanyum.") + ' <span class="mute">… daha fazla</span>', "238", 6, 1),
    "h4-3-c7-robertocavalli": akis("C8-01.png", cap("Roberto Cavalli SRC189. Altıgen hatlar, metal zarafet…") + ' <span class="mute">… daha fazla</span>', "182"),
    "h4-4-a8-yeniisim": reels("A8-kapak.png", cap("Aynı usta. Aynı adres. Aynı özen. Yeni bir isim…") + ' <span style="opacity:.75">daha fazla</span>'),
    "h4-5-b8-carousel": akis("B8-01.png", cap("Güneş camında 0'dan 4'e kategoriler.") + ' <span class="mute">… daha fazla</span>', "251", 6, 1),
    "h4-6-c8-swarovski": akis("C9-kare.png", cap("Swarovski. Işıltı, gözlüğün üzerinde…") + ' <span class="mute">… daha fazla</span>', "203"),
})

for k, v in EKRAN.items():
    (OUT / f"{k}.html").write_text(v, encoding="utf-8")
print(len(EKRAN), "ekran")
