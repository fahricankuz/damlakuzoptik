#!/usr/bin/env python3
"""Seri A (Gözlerinizin Vazgeçilmez Dostu) Reels kurgusu.

Fahri Kuz'un kendi çekimi ve kendi sesi kullanılır; ses üretilmez/klonlanmaz.
Kelime zamanlı altyazı, başlık, isim bandı ve kapanış kartı HTML'den şeffaf PNG
olarak çizilir, ffmpeg ile videonun üstüne bindirilir.

Kullanım: python3 reels.py <spec.json> <kaynak_video> <cikti_klasoru>
"""
import json, sys, html, pathlib, subprocess

KOK = pathlib.Path(__file__).resolve().parents[2]
FONT = KOK / "araclar" / "fontlar"
ARAC = pathlib.Path(__file__).resolve().parent

W, H = 1080, 1920
VX, VY, VW, VH = 60, 480, 960, 1200      # video penceresi
SARI, KIRIK, SIYAH, GRI = "#F2C200", "#F6F4EF", "#141312", "#a19c94"
KART = 3.2                                 # kapanış kartı süresi (sn)


def ff():
    return "\n".join(
        f"@font-face{{font-family:M;font-weight:{w};src:url('{(FONT / f'montserrat-{s}-{w}-normal.woff2').as_uri()}')}}"
        for w in (200, 300, 400, 500, 600) for s in ("latin", "latin-ext"))


def sayfa(ic, bg="transparent"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{ff()}'
            f'*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;background:{bg};'
            f'font-family:M,sans-serif;-webkit-font-smoothing:antialiased;position:relative;overflow:hidden}}'
            f'b{{font-weight:500}}</style></head><body>{ic}</body></html>')


def e(s):
    p = html.escape(s).split("**")
    return "".join(f"<b>{x}</b>" if i % 2 else x for i, x in enumerate(p)).replace("\n", "<br>")


def parcala(kel):
    """Kelimeleri 1-3 kelimelik, nefese göre bölünmüş altyazı parçalarına ayırır."""
    out, cur = [], []
    for i, (t, a, b) in enumerate(kel):
        if cur and (a - cur[-1][2] > 0.35 or len(cur) >= 3):
            out.append(cur); cur = []
        cur.append((t, a, b))
        if t[-1] in ".,:;!?":
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def main():
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    src = pathlib.Path(sys.argv[2]).resolve()
    out = pathlib.Path(sys.argv[3]).resolve(); out.mkdir(parents=True, exist_ok=True)
    kat = out / "katman"; kat.mkdir(exist_ok=True)
    for f in kat.glob("*"):
        f.unlink()

    bas, son = spec["bas"], spec["son"]
    sure = son - bas
    vurgu = set(spec.get("vurgu", []))

    # 1) sabit katman: seri etiketi + başlık + altyazı için yumuşak koyulaştırma
    sabit = f"""
    <div style="position:absolute;left:{VX}px;top:250px;font-weight:500;font-size:20px;letter-spacing:.24em;color:{GRI}">GÖZLERİNİZİN VAZGEÇİLMEZ DOSTU</div>
    <div style="position:absolute;left:{VX}px;top:{VY}px;width:{VW}px;height:{VH}px;
      background:linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.55) 100%)"></div>"""
    (kat / "00-sabit.html").write_text(sayfa(sabit), encoding="utf-8")

    # başlık: üstte, kısa; video penceresinin hemen üstünde
    baslik = f"""<div style="position:absolute;left:{VX}px;right:{VX}px;bottom:{H - VY + 26}px;color:{KIRIK};font-weight:200;
      font-size:64px;line-height:1.02;letter-spacing:-.025em">{e(spec['baslik'])}</div>"""
    (kat / "01-baslik.html").write_text(sayfa(baslik), encoding="utf-8")

    # 2) isim bandı
    isim = f"""<div style="position:absolute;left:{VX + 36}px;top:{VY + 36}px;color:{KIRIK};background:rgba(20,19,18,.78);padding:22px 28px 20px">
      <div style="font-weight:500;font-size:26px;letter-spacing:.3em">FAHRİ KUZ</div>
      <div style="margin-top:10px;font-weight:400;font-size:24px;color:rgba(246,244,239,.85)">{html.escape(spec['isim_alt'])}</div></div>"""
    (kat / "02-isim.html").write_text(sayfa(isim), encoding="utf-8")

    # 3) altyazılar
    parcalar = parcala(spec["kelimeler"])
    zaman = []
    for i, p in enumerate(parcalar):
        a = p[0][1] - bas - 0.05
        b = (parcalar[i + 1][0][1] - bas - 0.05) if i + 1 < len(parcalar) else (p[-1][2] - bas + 0.5)
        b = min(b, p[-1][2] - bas + 0.6)
        metin = " ".join(
            f'<span style="color:{SARI}">{html.escape(t)}</span>' if t in vurgu else html.escape(t) for t, _, _ in p)
        ic = f"""<div style="position:absolute;left:{VX + 40}px;right:{VX + 40}px;top:{VY + VH - 330}px;text-align:center;
          color:#fff;font-weight:500;font-size:58px;line-height:1.15;letter-spacing:-.01em;
          text-shadow:0 2px 4px rgba(0,0,0,.5),0 2px 22px rgba(0,0,0,.55)">{metin}</div>"""
        ad = f"10-alt-{i:02d}"
        (kat / f"{ad}.html").write_text(sayfa(ic), encoding="utf-8")
        zaman.append((ad, round(a, 3), round(b, 3)))

    # 4) kapanış kartı (opak)
    k1, k2 = spec["kapanis"]
    kart = f"""
    <div style="position:absolute;left:{VX + 36}px;top:700px;color:{KIRIK};font-weight:200;font-size:96px;line-height:1.02;letter-spacing:-.03em">
      {html.escape(k1)}<br><b>{html.escape(k2)}</b></div>
    <div style="position:absolute;left:{VX + 36}px;top:960px;color:{GRI};font-size:30px;font-weight:400">{html.escape(spec['kapanis_alt'])}</div>
    <div style="position:absolute;left:{VX + 36}px;top:1120px;color:{KIRIK};font-weight:500;font-size:22px;letter-spacing:.32em">FAHRİ KUZ</div>"""
    (kat / "90-kart.html").write_text(sayfa(kart, SIYAH), encoding="utf-8")

    subprocess.run(["node", str(ARAC / "katman-render.cjs"), str(kat)], check=True)

    # 5) ffmpeg
    girdiler = ["-ss", str(bas), "-to", str(son + KART), "-i", str(src)]
    katmanlar = ["00-sabit", "01-baslik", "02-isim"] + [z[0] for z in zaman]
    for k in katmanlar:
        girdiler += ["-loop", "1", "-t", f"{sure:.3f}", "-i", str(kat / f"{k}.png")]
    girdiler += ["-loop", "1", "-t", f"{KART:.3f}", "-i", str(kat / "90-kart.png")]
    kart_idx = len(katmanlar) + 1

    f = [f"[0:v]trim=0:{sure:.3f},setpts=PTS-STARTPTS,crop={spec['kirp']},scale={VW}:{VH}:flags=lanczos,"
         f"unsharp=5:5:0.7:5:5:0,eq=contrast=1.05:saturation=1.06:gamma=0.98,"
         f"pad={W}:{H}:{VX}:{VY}:color={SIYAH},setsar=1,fps=30,format=yuv420p[v0]"]
    son_et = "v0"
    zaman_map = {"00-sabit": (0, sure), "01-baslik": (0, sure), "02-isim": (1.5, 5.8)}
    zaman_map.update({z[0]: (z[1], z[2]) for z in zaman})
    for j, k in enumerate(katmanlar, 1):
        a, b = zaman_map[k]
        yeni = f"v{j}"
        f.append(f"[{son_et}][{j}:v]overlay=0:0:enable='between(t,{max(a,0):.3f},{b:.3f})'[{yeni}]")
        son_et = yeni
    f.append(f"[{kart_idx}:v]fps=30,format=yuv420p,setsar=1[kart]")
    f.append(f"[{son_et}][kart]xfade=transition=fade:duration=0.5:offset={sure - 0.5:.3f}[vout]")
    toplam = sure - 0.5 + KART
    f.append(f"[0:a]atrim=0:{toplam:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.25,"
             f"afade=t=out:st={toplam - 2.4:.3f}:d=2.4,loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
    cikti = out / "A1-reels.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", *girdiler, "-filter_complex", ";".join(f),
           "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(cikti)]
    subprocess.run(cmd, check=True)
    print(cikti, f"{toplam:.1f} sn, {len(zaman)} altyazı")


if __name__ == "__main__":
    main()
