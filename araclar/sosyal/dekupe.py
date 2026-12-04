#!/usr/bin/env python3
"""Beyaz fonlu ürün fotoğrafından şeffaf PNG çıkarır (kenardan taşma dolgusu).
Kullanım: python3 dekupe.py giris.jpg cikis.png"""
import sys
from PIL import Image, ImageFilter, ImageDraw
im = Image.open(sys.argv[1]).convert("RGB")
w, h = im.size
# beyaza yakın alanı kenarlardan doldur
mask = Image.new("L", (w, h), 0)
work = im.copy()
for seed in [(0, 0), (w-1, 0), (0, h-1), (w-1, h-1), (w//2, 0), (w//2, h-1), (0, h//2), (w-1, h//2)]:
    ImageDraw.floodfill(work, seed, (255, 0, 255), thresh=28)
px = work.load(); mp = mask.load()
for y in range(h):
    for x in range(w):
        mp[x, y] = 0 if px[x, y] == (255, 0, 255) else 255
# beyaz/açık gri yansıma ve saçak kalıntılarını sil
src = im.load()
for y in range(h):
    for x in range(w):
        r, g, b = src[x, y]
        if min(r, g, b) > 196 and max(r, g, b) - min(r, g, b) < 18:
            mp[x, y] = 0
mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
out = im.convert("RGBA"); out.putalpha(mask)
out = out.crop(out.getbbox())
out.save(sys.argv[2])
