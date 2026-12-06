#!/usr/bin/env python3
"""Damla Kuz Optik: seri şablonları (Instagram ızgara sistemi).

Seriler (ızgarada A/B/C sütunları):
  A  Gözlerinizin Vazgeçilmez Dostu  Reels kapağı, siyah zemin
  B  Göz Notları                     Carousel, tukan sarısı kapak
  C  Sahne                           Renkli zemin + dekupe ürün / yaşam karesi

Kullanım: python3 seri.py <spec.json> <cikti_klasoru>
Ardından: node render.cjs <klasor>  (boyut HTML içindeki body'den okunur)
"""
import json, sys, html, pathlib

KOK = pathlib.Path(__file__).resolve().parents[2]
FONT = KOK / "araclar" / "fontlar"
V = KOK / "icerik" / "sosyal"

RENK = {
    "siyah": "#141312", "sari": "#F2C200", "kirik": "#F6F4EF",
    # Sahne paleti: tukandan ve kışın sıcak tonlarından, hep aynı doygunlukta
    "mercan": "#E8624A", "gok": "#8FB8D6", "adacayi": "#A9B89A", "kum": "#E3CDB0", "pembe": "#EDA9A6",
}


def ff():
    out = []
    for w in (200, 300, 400, 500, 600):
        for s in ("latin", "latin-ext"):
            f = FONT / f"montserrat-{s}-{w}-normal.woff2"
            if f.exists():
                out.append(f"@font-face{{font-family:M;font-weight:{w};src:url('{f.as_uri()}')}}")
    return "\n".join(out)


BASE = """
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:M,sans-serif;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;font-feature-settings:"lnum"}
.etiket{font-weight:500;font-size:20px;letter-spacing:.24em;text-transform:uppercase}
.logo{position:absolute;height:84px}
b{font-weight:500}
"""


def e(s):
    s = html.escape(s)
    p = s.split("**")
    return "".join(f"<b>{x}</b>" if i % 2 else x for i, x in enumerate(p)).replace("\n", "<br>")


def sayfa(w, h, bg, ic, css=""):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{ff()}{BASE}
html,body{{width:{w}px;height:{h}px;background:{bg}}}{css}</style></head><body>{ic}</body></html>"""


def logo(tur, left, bottom):
    # Kuz İstanbul geçişi nedeniyle tasarımlarda logo kullanılmıyor (5 Aralık kararı).
    return ""


def imza(renk, left, bottom):
    """Bir isim vurgulanacaksa: Fahri Kuz."""
    return (f'<div style="position:absolute;left:{left}px;bottom:{bottom}px;color:{renk};font-weight:500;'
            f'font-size:22px;letter-spacing:.32em">FAHRİ KUZ</div>')


# --- A: Reels kapağı (1080x1920; ızgarada ortadaki 1080x1440 görünür) ---
def a_kapak(k):
    # güvenli alan: y 240..1680
    ic = f"""
    <div class="etiket" style="position:absolute;left:96px;top:330px;color:#a19c94">Gözlerinizin vazgeçilmez dostu</div>
    <div class="etiket" style="position:absolute;right:96px;top:330px;color:#F2C200">{k['no']}</div>
    <div style="position:absolute;left:96px;right:96px;top:{k.get('y',640)}px;color:#F6F4EF;font-weight:200;font-size:118px;line-height:1.02;letter-spacing:-.03em">{e(k['baslik'])}</div>
    <div style="position:absolute;left:96px;top:1080px;color:#a19c94;font-size:30px;font-weight:400">{e(k.get('alt',''))}</div>
    {imza('#F6F4EF', 96, 700)}"""
    return sayfa(1080, 1920, RENK["siyah"], ic)


def a_kapak_foto(k):
    """Reels kapağı, Fahri Kuz'un kendi çekiminden bir kare ile (yapay zekâ yok).
    Izgarada görünen orta 3:4 alan: y 240..1680."""
    img = (V / "seriler" / k["foto"]).as_uri()
    ic = f"""
    <div class="etiket" style="position:absolute;left:60px;top:300px;color:#a19c94">Gözlerinizin vazgeçilmez dostu</div>
    <div class="etiket" style="position:absolute;right:60px;top:300px;color:#F2C200">{k['no']}</div>
    <img src="{img}" style="position:absolute;left:60px;top:360px;width:960px;height:878px;object-fit:cover">
    <div style="position:absolute;left:60px;right:60px;top:1290px;color:#F6F4EF;font-weight:200;font-size:104px;line-height:1.0;letter-spacing:-.03em">{e(k['baslik'])}</div>
    {imza('#a19c94', 60, 300)}"""
    return sayfa(1080, 1920, RENK["siyah"], ic)


# --- B: Göz Notları carousel (1080x1350) ---
def b_kapak(k):
    ic = f"""
    <div class="etiket" style="position:absolute;left:96px;top:96px;color:#141312">Göz Notları</div>
    <div class="etiket" style="position:absolute;right:96px;top:96px;color:#141312">{k['no']}</div>
    <div style="position:absolute;left:96px;right:80px;top:{k.get('y',420)}px;color:#141312;font-weight:300;font-size:128px;line-height:1.0;letter-spacing:-.035em">{e(k['baslik'])}</div>
    {logo('siyah', 96, 80)}
    <div style="position:absolute;right:96px;bottom:104px;font-size:22px;font-weight:500;letter-spacing:.2em;color:#141312">KAYDIR →</div>"""
    return sayfa(1080, 1350, RENK["sari"], ic)


def b_ic(k, no, top):
    ic = f"""
    <div class="etiket" style="position:absolute;left:96px;top:96px;color:#8a857d">Göz Notları</div>
    <div style="position:absolute;right:96px;top:96px;font-size:20px;letter-spacing:.2em;color:#8a857d">{no:02d} / {top:02d}</div>
    <div style="position:absolute;left:96px;top:360px;width:150px;height:150px;border-radius:50%;background:#F2C200;
      display:flex;align-items:center;justify-content:center;font-weight:500;font-size:56px;color:#141312">{k['n']}</div>
    <div style="position:absolute;left:96px;right:96px;top:600px;color:#141312;font-weight:300;font-size:76px;line-height:1.08;letter-spacing:-.02em">{e(k['baslik'])}</div>
    <div style="position:absolute;left:96px;right:120px;top:{k.get('alt_y',900)}px;color:#6f6b65;font-weight:400;font-size:32px;line-height:1.5">{e(k.get('alt',''))}</div>
    <div style="position:absolute;left:96px;right:96px;bottom:150px;height:1px;background:#dedad3"></div>
    {imza('#8a857d', 96, 90).replace('font-size:22px','font-size:18px')}"""
    return sayfa(1080, 1350, RENK["kirik"], ic)


def b_son(k):
    ic = f"""
    <div class="etiket" style="position:absolute;left:96px;top:96px;color:#141312">Göz Notları</div>
    <div style="position:absolute;left:96px;right:96px;top:420px;color:#141312;font-weight:300;font-size:96px;line-height:1.04;letter-spacing:-.03em">{e(k['baslik'])}</div>
    <div style="position:absolute;left:96px;top:760px;color:#141312;font-size:32px;font-weight:500">{e(k.get('alt',''))}</div>
    <div style="position:absolute;left:96px;right:96px;top:1080px;color:#3a3833;font-size:20px;line-height:1.5">{e(k.get('dip',''))}</div>
    {logo('siyah', 96, 80)}"""
    return sayfa(1080, 1350, RENK["sari"], ic)


# --- C: Sahne (1080x1350) ---
def c_urun(k):
    bg = RENK[k["renk"]]
    img = (V / "urun" / "dekupe" / f"{k['foto']}.png").as_uri()
    yazi = "#141312"
    ic = f"""
    <div style="position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 38%, rgba(255,255,255,.22), rgba(255,255,255,0) 60%), {bg}"></div>
    <div style="position:absolute;left:0;right:0;top:760px;bottom:0;background:linear-gradient(180deg, rgba(0,0,0,0), rgba(0,0,0,.07) 30%, rgba(0,0,0,.02) 100%)"></div>
    <div style="position:absolute;left:50%;top:{k.get('golge_y',800)}px;width:720px;height:60px;transform:translateX(-50%);
      background:radial-gradient(closest-side, rgba(0,0,0,.28), rgba(0,0,0,0));filter:blur(6px)"></div>
    <img src="{img}" style="position:absolute;left:50%;top:{k.get('y',470)}px;width:{k.get('gen',820)}px;transform:translateX(-50%) rotate({k.get('aci',-4)}deg);
      filter:drop-shadow(0 30px 30px rgba(0,0,0,.18))">
    <div class="etiket" style="position:absolute;left:96px;top:96px;color:{yazi}">Sahne</div>
    <div style="position:absolute;right:96px;top:96px;font-size:20px;letter-spacing:.2em;color:{yazi}">{k['no']}</div>
    <div style="position:absolute;left:96px;bottom:110px;color:{yazi}">
      <div class="etiket" style="font-size:18px">{e(k['marka'])}</div>
      <div style="font-weight:300;font-size:46px;margin-top:10px;letter-spacing:-.01em">{e(k['model'])}</div></div>
    {logo('siyah', 96, 72)}"""
    return sayfa(1080, 1350, bg, ic)


def c_kampanya(k):
    """Distribütör kampanya görseli, dokunulmadan, renkli 'galeri' çerçevesi içinde.
    Görsel (2:3) kırpılmaz; markanın logosu ve metni olduğu gibi kalır."""
    bg = RENK[k["renk"]]
    img = "" if k.get("bos") else (V / "marka" / k["klasor"] / k["foto"]).as_uri()
    ph = 1062; pw = round(ph * 2 / 3); left = (1080 - pw) // 2; top = 132
    ic = f"""
    <div class="etiket" style="position:absolute;left:{left}px;top:64px;color:#141312">Sahne</div>
    <div style="position:absolute;right:{left}px;top:64px;font-size:20px;letter-spacing:.2em;color:#141312">{k['no']}</div>
    <{"div" if k.get("bos") else "img"} src="{img}" style="position:absolute;left:{left}px;top:{top}px;width:{pw}px;height:{ph}px;object-fit:cover;background:#000;
      box-shadow:0 24px 50px rgba(0,0,0,.18), 0 4px 10px rgba(0,0,0,.08)">{"</div>" if k.get("bos") else ""}
    <div style="position:absolute;left:{left}px;right:{left}px;top:{top+ph+34}px;display:flex;justify-content:space-between;align-items:baseline;color:#141312">
      <span style="font-weight:400;font-size:24px;letter-spacing:.06em">{e(k['model'])}</span>
      <span class="etiket" style="font-size:17px">{e(k.get('not',''))}</span></div>"""
    return sayfa(1080, 1350, bg, ic)


def c_yer_tutucu(k):
    bg = RENK[k["renk"]]
    ic = f"""<div style="position:absolute;inset:60px;border:3px dashed rgba(20,19,18,.35);display:flex;align-items:center;justify-content:center;
      text-align:center;font-size:40px;font-weight:300;color:#141312;line-height:1.3;padding:60px">{e(k['metin'])}</div>
      <div class="etiket" style="position:absolute;left:96px;top:96px;color:#141312">Sahne</div>"""
    return sayfa(1080, 1350, bg, ic)


def main():
    spec = json.load(open(sys.argv[1]))
    out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    for g in spec:
        ks = g["kareler"]; n = len(ks)
        for i, k in enumerate(ks, 1):
            t = k["tip"]
            if t == "a_kapak": h = a_kapak(k)
            elif t == "a_kapak_foto": h = a_kapak_foto(k)
            elif t == "b_kapak": h = b_kapak(k)
            elif t == "b_ic": h = b_ic(k, i, n)
            elif t == "b_son": h = b_son(k)
            elif t == "c_urun": h = c_urun(k)
            elif t == "c_yer": h = c_yer_tutucu(k)
            elif t == "c_kampanya": h = c_kampanya(k)
            (out / f"{g['kod']}-{i:02d}.html").write_text(h, encoding="utf-8")
    print("tamam")


if __name__ == "__main__":
    main()
