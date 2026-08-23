# -*- coding: utf-8 -*-
"""Refugia cepleri -- v4 (nihai).

v2/v3'te esik 'hedef sayiya ilk ulasan nokta' idi; bu, bolgenin ana
ovasini tek dev cep olarak birakiyordu. Gercek refugia buzul maksimumunda,
yasanabilir kusak DARALDIGI an olusur -- ve o an bolge dengeli parcalara
ayrilir. Bu yuzden esik artik 'en dengeli parcalanma' ile seciliyor:
N'inci cebin 1.'ye orani en yuksek olan esik.

Alan artik mutlak km2 degil, bolgenin YUZDESI olarak veriliyor --
world.json'daki alan_km2 degerleri elle yazilmis anlati rakamlari,
haritadan turetilmedigi icin piksel sayimiyla carpmak sahte kesinlik
uretiyordu. Yuzde ic tutarli.
"""
import json, io, collections
import numpy as np
from PIL import Image

K = r"C:\Users\Talha\Desktop\Osman\Claude\Proje 2"
SC = r"C:\Users\Talha\AppData\Local\Temp\claude\C--Users-Talha-Desktop-Osman-Claude-Proje-2\d5abef2d-547e-4464-96a3-193e3f4c9785\scratchpad"
HB = 4096

hm = np.asarray(Image.open(K + r"\resources\Heightmap-Rough.png").convert('L')).astype(np.int16)
maske = np.asarray(Image.open(K + r"\maps\region-mask-1024.png").convert('RGB'))
MB = maske.shape[0]
PAL = [(230,60,60),(240,150,40),(250,220,60),(150,220,70),(70,200,120),(60,200,210),
       (70,150,240),(120,110,240),(190,100,235),(240,90,190),(200,140,110),(150,150,150),
       (110,200,170),(220,180,90),(100,180,200),(200,120,160)]

def renk_bolge(px):
    r, g, b = int(px[0]), int(px[1]), int(px[2])
    if r + g + b < 30: return 0
    for i, (pr, pg, pb) in enumerate(PAL):
        if abs(pr-r) < 12 and abs(pg-g) < 12 and abs(pb-b) < 12: return i+1
    return 0

bid_map = np.zeros((MB, MB), dtype=np.uint8)
for y in range(MB):
    row = maske[y]
    for x in range(MB):
        bid_map[y, x] = renk_bolge(row[x])

olcek = hm.shape[0] // MB
hm_k = hm.reshape(MB, olcek, MB, olcek).mean(axis=(1, 3))

def bilesenler(m, min_alan):
    gor = np.zeros_like(m, dtype=bool); out = []
    ys, xs = np.nonzero(m)
    for sy, sx in zip(ys, xs):
        if gor[sy, sx]: continue
        q = collections.deque([(sy, sx)]); gor[sy, sx] = True; px = []
        while q:
            y, x = q.popleft(); px.append((y, x))
            for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                ny, nx = y+dy, x+dx
                if 0 <= ny < MB and 0 <= nx < MB and m[ny, nx] and not gor[ny, nx]:
                    gor[ny, nx] = True; q.append((ny, nx))
        if len(px) >= min_alan: out.append(px)
    out.sort(key=len, reverse=True); return out

def en_ic_nokta(pikseller):
    kume = set(pikseller); mes = {}; q = collections.deque()
    for (y, x) in pikseller:
        if any((y+dy, x+dx) not in kume for dy, dx in ((1,0),(-1,0),(0,1),(0,-1))):
            mes[(y, x)] = 0; q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            n = (y+dy, x+dx)
            if n in kume and n not in mes:
                mes[n] = mes[(y, x)] + 1; q.append(n)
    if not mes: return pikseller[0], 0
    return max(mes.items(), key=lambda kv: kv[1])

def cepleri_bul(bid, hedef):
    sec = (bid_map == bid) & (hm_k > 8)
    tot = int(sec.sum())
    if tot < 200: return [], None
    yuk = hm_k[sec]
    min_alan = max(25, tot // 80)

    en_iyi, en_skor = None, -1
    for p in range(70, 11, -1):
        esik = np.percentile(yuk, p)
        c = bilesenler(sec & (hm_k <= esik), min_alan)
        if len(c) < hedef: continue
        ilk = c[:hedef]
        skor = len(ilk[-1]) / len(ilk[0])          # denge: N'inci / 1.
        if skor > en_skor:
            en_skor, en_iyi = skor, (p, esik, ilk)
    if en_iyi is None:
        esik = np.percentile(yuk, 45)
        c = bilesenler(sec & (hm_k <= esik), min_alan)
        if not c: return [], None
        en_iyi, en_skor = (45, esik, c[:hedef]), 0

    p, esik, c = en_iyi
    out = []
    for px in c:
        (cy, cx), ic = en_ic_nokta(px)
        arr = np.array(px)
        out.append({'x': int(round(cx*HB/MB)), 'y': int(round(cy*HB/MB)),
                    'alan_px': len(px), 'bolge_yuzde': round(100*len(px)/tot, 1),
                    'ic_derinlik': ic,
                    'ort_yukseklik': round(float(hm_k[arr[:,0], arr[:,1]].mean()), 1)})
    return out, (p, round(en_skor, 2))

HEDEF = {1: 3, 2: 3, 13: 2, 14: 2, 16: 2}
cikti, hata = {}, 0
for bid, adet in HEDEF.items():
    cepler, bilgi = cepleri_bul(bid, adet)
    cikti[str(bid)] = cepler
    print('Bolge %-2d  esik %%%s  denge %s' % (bid, bilgi[0] if bilgi else '?', bilgi[1] if bilgi else '?'))
    for i, c in enumerate(cepler, 1):
        mx, my = int(c['x']*MB/HB), int(c['y']*MB/HB)
        g = int(bid_map[my, mx]); ok = 'OK' if g == bid else '<<< YANLIS(%d)' % g
        if g != bid: hata += 1
        print('   %d: (%4d,%4d)  bolgenin %%%-5s  ic=%-2d  yuk=%.1f  %s'
              % (i, c['x'], c['y'], c['bolge_yuzde'], c['ic_derinlik'], c['ort_yukseklik'], ok))

io.open(SC + r"\refugia_ham.json", 'w', encoding='utf-8').write(json.dumps(cikti, ensure_ascii=False, indent=1))
print('\nyanlis bolgede:', hata)
