# -*- coding: utf-8 -*-
"""
Harita hazirlama.

Yontem: bolge haritasi = fiziksel harita + yari saydam renk katmani.
Ikisinin FARKI saf ortu rengini verir; altindaki arazi cizimi sadelesir.
(Olculdu: piksellerin %61'i birebir ayni -> taban cizim ortak.)

Siniflandirma: TOHUMDAN ONCELIKLI BUYUTME (seeded region growing).
Her bolge kendi tohumundan disari buyur; bir piksel ancak KOMSUSU o bolgeye
aitse o bolgeye katilabilir. Boylece ayni renkli uzak bolgeler karismaz
(onceki denemede Bolge 2 ile 12, Bolge 5 ile 7 karismisti).

Cikti:
  maps/region-{1024,2048,4096}.webp
  maps/phys-{1024,2048,4096}.webp
  maps/region-mask-{512,1024}.png    piksel degeri = bolge id, 0 = deniz/disari
  tools/centroids.json               bolge merkezleri, 4096 uzayinda
  tools/mask-preview.png             gozle kontrol icin
"""
import io, json, os, glob, heapq
import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAPS = os.path.join(BASE, 'maps')
os.makedirs(MAPS, exist_ok=True)

REGION_SRC = os.path.join(BASE, 'resources', 'REGION MAP.png')
PHYS_SRC = [f for f in glob.glob(os.path.join(BASE, 'resources', '*.png'))
            if 'Map' in os.path.basename(f)
            and 'REGION' not in os.path.basename(f)
            and 'Height' not in os.path.basename(f)][0]

FULL, WORK = 4096, 1024
S = FULL // WORK
MIN_MAG = 14          # bunun altinda ortu yok -> deniz / harita disi

# Etiket konumlari (4096 uzayinda). Tam olmak zorunda degil.
SEEDS = {
    1:  (625, 1420),  2:  (809, 1810),  3:  (1403, 1380), 4:  (707, 1090),
    5:  (2316, 1320), 6:  (3507, 1470), 7:  (2577, 1900), 8:  (2700, 2663),
    9:  (2093, 2700), 10: (2478, 2400), 11: (410, 2560),  12: (860, 2700),
    13: (820, 2380),  14: (656, 2960),  15: (1506, 2870), 16: (1526, 2060),
}


def seed_and_ref(nominal, diff, mag):
    """
    Nominal nokta cevresinde bir pencere al, MEDYAN fark vektorunu referans yap
    (etiket yazisi ve sinir cizgisi azinlikta kalir), sonra o medyana en yakin
    ortulu pikseli tohum sec.
    """
    H, W = mag.shape
    nx, ny = nominal[0] // S, nominal[1] // S
    for half in (20, 34, 50, 70):
        y0, y1 = max(0, ny - half), min(H, ny + half + 1)
        x0, x1 = max(0, nx - half), min(W, nx + half + 1)
        wd = diff[y0:y1, x0:x1]
        wm = mag[y0:y1, x0:x1]
        ok = wm > 25
        if ok.sum() < 40:
            continue
        ref = np.median(wd[ok], axis=0)
        d = np.sqrt(((wd - ref) ** 2).sum(axis=2))
        d[~ok] = 1e9
        iy, ix = np.unravel_index(int(np.argmin(d)), d.shape)
        return (x0 + ix, y0 + iy), ref
    return (nx, ny), diff[ny, nx].astype(np.float64)


def grow(diff, land, seeds, refs):
    """Tohumlardan oncelikli buyutme. Piksel ancak komsusundan devralinir."""
    H, W = land.shape
    label = np.zeros((H, W), dtype=np.uint8)
    cost = {r: np.sqrt(((diff - refs[r]) ** 2).sum(axis=2)).astype(np.float32)
            for r in seeds}
    pq = []
    for r, (sx, sy) in seeds.items():
        label[sy, sx] = r
        heapq.heappush(pq, (0.0, sx, sy, r))
    while pq:
        c, x, y, r = heapq.heappop(pq)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = x + dx, y + dy
            if 0 <= a < W and 0 <= b < H and label[b, a] == 0 and land[b, a]:
                label[b, a] = r
                heapq.heappush(pq, (float(cost[r][b, a]), a, b, r))
    return label


def inner_point(m):
    """Maske icinde kalan, centroide en yakin nokta (icbukey bolgeler icin)."""
    ys, xs = np.nonzero(m)
    if len(xs) == 0:
        return 0, 0
    cx, cy = xs.mean(), ys.mean()
    if m[int(round(cy)), int(round(cx))]:
        return int(round(cx)), int(round(cy))
    i = int(np.argmin((xs - cx) ** 2 + (ys - cy) ** 2))
    return int(xs[i]), int(ys[i])


def main():
    print('Haritalar okunuyor...')
    reg = np.asarray(Image.open(REGION_SRC).convert('RGB')
                     .resize((WORK, WORK), Image.LANCZOS)).astype(np.int16)
    phy = np.asarray(Image.open(PHYS_SRC).convert('RGB')
                     .resize((WORK, WORK), Image.LANCZOS)).astype(np.int16)
    diff = (reg - phy).astype(np.float32)
    mag = np.abs(diff).sum(axis=2)
    land = mag > MIN_MAG

    seeds, refs = {}, {}
    for r in sorted(SEEDS):
        seeds[r], refs[r] = seed_and_ref(SEEDS[r], diff, mag)

    print('Buyutme...')
    label = grow(diff, land, seeds, refs)

    print()
    print(' id |   piksel |  %alan | tohum(4096) | ortu vektoru')
    print(' ---+----------+--------+-------------+--------------')
    centroids = {}
    for r in sorted(SEEDS):
        m = label == r
        n = int(m.sum())
        px, py = inner_point(m)
        centroids[r] = [px * S, py * S]
        rv = refs[r].astype(int)
        print(' %2d | %8d | %5.2f%% | %4d,%4d   | (%d,%d,%d)'
              % (r, n, n / float(WORK * WORK) * 100,
                 seeds[r][0] * S, seeds[r][1] * S, rv[0], rv[1], rv[2]))
    print()
    print(' kara kapsami: %.1f%%' % (100.0 * (label > 0).mean()))
    a11 = float((label == 11).sum()); a14 = float((label == 14).sum())
    if a11 > 0:
        print(' denetim  14/11 alan orani: %.2f   (ansiklopedi: 1.51)' % (a14 / a11))

    img = Image.fromarray(label, mode='P')
    pal = [0, 0, 0] * 256
    cols = [(230, 60, 60), (240, 150, 40), (250, 220, 60), (150, 220, 70),
            (70, 200, 120), (60, 200, 210), (70, 150, 240), (120, 110, 240),
            (190, 100, 235), (240, 90, 190), (200, 140, 110), (150, 150, 150),
            (110, 200, 170), (220, 180, 90), (100, 180, 200), (200, 120, 160)]
    for i, c in enumerate(cols, start=1):
        pal[i * 3:i * 3 + 3] = list(c)
    img.putpalette(pal)
    img.save(os.path.join(MAPS, 'region-mask-1024.png'), optimize=True)
    img.resize((512, 512), Image.NEAREST).save(
        os.path.join(MAPS, 'region-mask-512.png'), optimize=True)
    img.convert('RGB').save(os.path.join(BASE, 'tools', 'mask-preview.png'))
    print(' maske: maps/region-mask-1024.png   onizleme: tools/mask-preview.png')

    print()
    for path, name in ((REGION_SRC, 'region'), (PHYS_SRC, 'phys')):
        im = Image.open(path).convert('RGB')
        for res in (4096, 2048, 1024):
            o = im if res == FULL else im.resize((res, res), Image.LANCZOS)
            f = os.path.join(MAPS, '%s-%d.webp' % (name, res))
            o.save(f, 'WEBP', quality=82 if res == FULL else 88, method=5)
            print('  %-18s %6.2f MB' % (os.path.basename(f),
                                        os.path.getsize(f) / 1048576.0))

    with io.open(os.path.join(BASE, 'tools', 'centroids.json'), 'w', encoding='utf-8') as fh:
        json.dump({'merkezler': centroids, 'uzay': 4096}, fh, ensure_ascii=False, indent=2)
    print()
    print(' merkezler: tools/centroids.json')


if __name__ == '__main__':
    main()
