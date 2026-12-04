#!/usr/bin/env python3
"""Damla Kuz Optik sosyal medya kareleri: sade, premium şablon.

Kullanım: python3 olustur.py <spec.json> <cikti_klasoru>
Her kare için HTML üretir; render.cjs ile PNG'ye çevrilir.

Tasarım dili (damlakuzoptik.com ile uyumlu):
- Beyaz zemin, ürün fotoğrafı sahnenin kahramanı
- Tek font: Montserrat (200/300/500), siyah metin, gri ikincil metin
- Tek vurgu: logodaki "optik" sarısı, yalnızca küçük bir çizgi
- Logo küçük, hep sol altta; sayfa numarası sağ altta
"""
import json, sys, html, pathlib

KOK = pathlib.Path(__file__).resolve().parents[2]
FONT = KOK / "araclar" / "fontlar"
VARLIK = KOK / "icerik" / "sosyal"

W, H = 1080, 1350

def font_face():
    out = []
    for w in (200, 300, 400, 500, 600):
        for s in ("latin", "latin-ext"):
            f = FONT / f"montserrat-{s}-{w}-normal.woff2"
            if f.exists():
                out.append(f"@font-face{{font-family:M;font-weight:{w};src:url('{f.as_uri()}')}}")
    return "\n".join(out)

CSS = """
:root{--ink:#141312;--mute:#6f6b65;--line:#dcd7ce;--acc:#F2C200;--bg:#F6F4EF;--m:96px}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%dpx;height:%dpx}
body{font-family:M,sans-serif;color:var(--ink);background:var(--bg);position:relative;overflow:hidden;
  -webkit-font-smoothing:antialiased;font-feature-settings:"lnum"}
body.koyu{--ink:#F6F4EF;--mute:#a19c94;--line:#2c2a27;--bg:#141312}
.ust{position:absolute;top:var(--m);left:var(--m);right:var(--m);display:flex;justify-content:space-between;
  font-weight:500;font-size:19px;letter-spacing:.26em;text-transform:uppercase;color:var(--mute)}
.alt{position:absolute;bottom:72px;left:var(--m);right:var(--m);display:flex;justify-content:space-between;align-items:flex-end}
.logo{height:84px}
.no{font-weight:400;font-size:18px;letter-spacing:.2em;color:var(--mute)}
.cizgi{width:56px;height:3px;background:var(--acc);margin:0 0 36px}
.blok{position:absolute;left:var(--m);right:var(--m)}
h1{font-weight:200;font-size:112px;line-height:1.02;letter-spacing:-.025em}
h1 b{font-weight:500}
h2{font-weight:300;font-size:72px;line-height:1.08;letter-spacing:-.02em}
h2 b{font-weight:500}
p.alt-metin{font-weight:400;font-size:30px;line-height:1.5;color:var(--mute);margin-top:32px;max-width:760px}
.buyuk-no{font-weight:200;font-size:220px;line-height:.8;letter-spacing:-.04em;color:var(--line)}
.urun{position:absolute;left:0;right:0;display:flex;justify-content:center;align-items:center}
.urun img{mix-blend-mode:multiply}
.marka{font-weight:500;font-size:20px;letter-spacing:.28em;text-transform:uppercase}
.model{font-weight:300;font-size:44px;letter-spacing:-.01em;margin-top:14px}
.not{font-weight:400;font-size:22px;color:var(--mute);margin-top:12px;letter-spacing:.02em}
""" % (W, H)


def esc(s):
    # **kalın** desteği
    s = html.escape(s)
    parts = s.split("**")
    return "".join(f"<b>{p}</b>" if i % 2 else p for i, p in enumerate(parts)).replace("\n", "<br>")


def kare(k, no, toplam, ust_sol):
    tip = k["tip"]
    koyu = k.get("koyu", False)
    logo = (VARLIK / "varliklar" / ("logo-acik.png" if koyu else "logo.png")).as_uri()
    numara = f"{no:02d} / {toplam:02d}" if toplam > 1 else ""
    govde = ""
    if tip == "tipo":
        govde = f"""<div class="blok" style="top:{k.get('y',420)}px">
          <div class="cizgi"></div><h1>{esc(k['baslik'])}</h1>
          {f'<p class="alt-metin">{esc(k["alt"])}</p>' if k.get('alt') else ''}</div>"""
    elif tip == "madde":
        govde = f"""<div class="blok" style="top:300px"><div class="buyuk-no">{k['n']}</div></div>
          <div class="blok" style="top:640px"><div class="cizgi"></div><h2>{esc(k['baslik'])}</h2>
          {f'<p class="alt-metin">{esc(k["alt"])}</p>' if k.get('alt') else ''}</div>"""
    elif tip == "urun":
        img = (VARLIK / "urun" / f"t-{k['foto']}.jpg").as_uri()
        govde = f"""<div class="urun" style="top:250px;height:600px"><img src="{img}" style="max-width:{k.get('gen',860)}px;max-height:520px"></div>
          <div class="blok" style="top:900px"><div class="marka">{esc(k['marka'])}</div>
          <div class="model">{esc(k['model'])}</div>
          {f'<div class="not">{esc(k["not"])}</div>' if k.get('not') else ''}</div>"""
    elif tip == "kapanis":
        govde = f"""<div class="blok" style="top:360px"><div class="cizgi"></div><h2>{esc(k['baslik'])}</h2>
          <p class="alt-metin">{esc(k.get('alt',''))}</p></div>"""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{font_face()}{CSS}</style></head>
<body class="{'koyu' if koyu else ''}"><div class="ust"><span>{esc(ust_sol)}</span><span>{esc(k.get('ust_sag',''))}</span></div>
{govde}
<div class="alt"><img class="logo" src="{logo}"><span class="no">{numara}</span></div></body></html>"""


def main():
    spec = json.load(open(sys.argv[1]))
    out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    for g in spec:
        n = len(g["kareler"])
        for i, k in enumerate(g["kareler"], 1):
            (out / f"{g['kod']}-{i:02d}.html").write_text(kare(k, i, n, g.get("ust", "Damla Kuz Optik")), encoding="utf-8")
    print("tamam")


if __name__ == "__main__":
    main()
