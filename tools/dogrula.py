# -*- coding: utf-8 -*-
"""Veri butunlugu denetimi. `python tools/dogrula.py` — cikis kodu 1 ise hata var."""
import json, io, os, sys, glob

K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
J = lambda p: json.load(io.open(os.path.join(K, p), encoding='utf-8'))

W, SP, AP = J('data/world.json'), J('data/species.json'), J('data/appearance.json')
TUR = {k for k in SP if not k.startswith('_')}
DUG = {d['id'] for d in W['dugumler']}
BOL = {b['id'] for b in W['bolgeler']}
KAPI = {k['id'] for k in W['kapilar']}
FAZ = {f['no'] for f in W['fazlar']}
OZEL = {'@ortu', '@taban', '@kiyi', '@deniz'}
TIP = {'avlanma', 'les', 'rekabet', 'habitat-etkisi', 'kleptoparazitizm'}
SONUC = {'yerlesti', 'kaynak-kuyu', 'nabiz', 'sondu', 'cekildi', 'parcalandi', 'durdu'}

hata, uyari = [], []
def H(m): hata.append(m)
def U(m): uyari.append(m)

# --- tur katalogu ---
for t in sorted(TUR):
    s = SP[t]
    if s['koken_bolge'] not in BOL: H('%s: bilinmeyen koken_bolge %s' % (t, s['koken_bolge']))
    if s.get('ata') and s['ata'] not in TUR: H('%s: ata bulunamadi -> %s' % (t, s['ata']))
    if s['ilk_faz'] and s['ilk_faz'] not in FAZ: H('%s: gecersiz ilk_faz' % t)

# --- gorunum anliklari ---
for k, v in AP.items():
    if k.startswith('_'): continue
    if v['tur'] not in TUR: H('gorunum %s: tur katalogda yok' % k)
    if v['bolge'] not in BOL: H('gorunum %s: bilinmeyen bolge' % k)
    if v['faz'] and v['faz'] not in FAZ: H('gorunum %s: gecersiz faz' % k)
    if k != '%s@%s@%s' % (v['tur'], v['faz'], v['bolge']): H('gorunum %s: anahtar alanlarla uyusmuyor' % k)
    if v.get('onceki'):
        o = v['onceki']
        if o not in AP: H('gorunum %s: onceki bulunamadi -> %s' % (k, o))
        else:
            ov = AP[o]
            # farkli tur ancak TURLESME ise mesru: onceki, bu turun atasinin anligi olmali
            if ov['tur'] != v['tur'] and SP.get(v['tur'], {}).get('ata') != ov['tur']:
                H('gorunum %s: onceki baska tur (%s) ve atasi da degil' % (k, ov['tur']))
            if ov['faz'] >= v['faz']: H('gorunum %s: onceki faz geride degil (%s >= %s)' % (k, ov['faz'], v['faz']))
    elif v['faz'] != 0: H('gorunum %s: faz %s ama onceki yok — zincir koksuz' % (k, v['faz']))
    for alan in ('tr', 'en', 'negatif'):
        if not v.get(alan): H('gorunum %s: %s bos' % (k, alan))

# --- faz dosyalari ---
fazlar = sorted(glob.glob(os.path.join(K, 'data/phases/*.json')))
mevcut = {}                                   # bolge -> set(tur), birikimli roster
for t in TUR:
    if SP[t]['ilk_faz'] == 0:
        mevcut.setdefault(SP[t]['koken_bolge'], set()).add(t)

for yol in fazlar:
    P = json.load(io.open(yol, encoding='utf-8'))
    n, ad = P['faz'], os.path.basename(yol)
    if n not in FAZ: H('%s: gecersiz faz no' % ad)

    for g in P.get('giris', []):
        if g['tur'] not in TUR: H('%s giris: tur yok -> %s' % (ad, g['tur']))
        if g['bolge'] not in BOL: H('%s giris: bolge yok' % ad)
        elif g['tur'] in TUR:
            if g.get('kaynak_bolge') and g['tur'] not in mevcut.get(g['kaynak_bolge'], set()):
                H('%s giris: %s kaynak Bolge %s\'te mevcut degil' % (ad, g['tur'], g['kaynak_bolge']))
            mevcut.setdefault(g['bolge'], set()).add(g['tur'])
            if g.get('kaynak_kalir') is False:
                mevcut.get(g['kaynak_bolge'], set()).discard(g['tur'])
    ayrilan = set()                           # bu fazda cikan/sonen — hucre kaydi hala mesru
    for c in P.get('cikis', []) + P.get('sondu', []):
        if c['tur'] not in mevcut.get(c['bolge'], set()):
            H('%s cikis/sondu: %s zaten Bolge %s\'te yok' % (ad, c['tur'], c['bolge']))
        mevcut.get(c['bolge'], set()).discard(c['tur'])
        ayrilan.add((c['bolge'], c['tur']))
    for t in TUR:
        if SP[t]['ilk_faz'] == n and SP[t].get('ayrilma_bolgesi'):
            mevcut.setdefault(SP[t]['ayrilma_bolgesi'], set()).add(t)

    for h in P.get('hucreler', []):
        yer = '%s hucre %s@%s' % (ad, h['tur'], h['bolge'])
        if h['tur'] not in TUR: H(yer + ': tur katalogda yok')
        elif h['tur'] not in mevcut.get(h['bolge'], set()) and (h['bolge'], h['tur']) not in ayrilan:
            H(yer + ': tur o bolgede mevcut degil')
        if h.get('gorunum'):
            if h['gorunum'] not in AP: H(yer + ': gorunum anligi yok -> ' + h['gorunum'])
            # faz/bolge kasten sapabilir (uydu populasyon kaynagin anligini gosterir) ama TUR sapamaz
            elif AP[h['gorunum']]['tur'] != h['tur']: H(yer + ': gorunum baska turun -> ' + h['gorunum'])
        if not h.get('evrim') and not h.get('degisim_yok'): H(yer + ': ne evrim ne degisim_yok')
        e = h.get('evrim')
        if e:
            if e.get('kapi') and e['kapi'] not in KAPI and e['kapi'] != 'ucucu' and not e['kapi'].startswith('b'):
                U(yer + ': tanimsiz kapi -> ' + e['kapi'])
            if not e.get('basamaklar'): H(yer + ': evrim var ama basamak yok')
            if not e.get('besin_zinciri_etkisi'): U(yer + ': besin_zinciri_etkisi bos')

    for bid, kenarlar in (P.get('trofik') or {}).items():
        if int(bid) not in BOL: H('%s trofik: bilinmeyen bolge %s' % (ad, bid))
        for e in kenarlar:
            yer = '%s trofik B%s %s->%s' % (ad, bid, e['a'], e['b'])
            for uc in (e['a'], e['b']):
                if uc in OZEL: continue
                if uc not in TUR: H(yer + ': tur yok -> ' + uc)
                elif uc not in mevcut.get(int(bid), set()): H(yer + ': %s o bolgede mevcut degil' % uc)
            if e['tip'] not in TIP: H(yer + ': bilinmeyen kenar tipi ' + e['tip'])

    for r in P.get('rotalar', []):
        yer = '%s rota %s' % (ad, r['id'])
        if r['tur'] not in TUR: H(yer + ': tur yok')
        if r['sonuc'] not in SONUC: H(yer + ': bilinmeyen sonuc ' + r['sonuc'])
        for d in r['yol']:
            if d not in DUG: H(yer + ': dugum yok -> ' + d)
        if len(r['yol']) < 2: H(yer + ': yol en az iki dugum olmali')

    for bid, bd in (P.get('bolgeler') or {}).items():
        if int(bid) not in BOL: H('%s bolgeler: bilinmeyen bolge %s' % (ad, bid)); continue
        ger = len(mevcut.get(int(bid), set()))
        if bd.get('tur_sayisi') is not None and bd['tur_sayisi'] != ger:
            H('%s B%s: tur_sayisi %s yazili, roster %d' % (ad, bid, bd['tur_sayisi'], ger))
        if bd.get('tur_ee') is not None and bd.get('ee') and bd.get('tur_sayisi') is not None:
            bek = round(bd['tur_sayisi'] / float(bd['ee']), 2)
            if abs(bek - bd['tur_ee']) > 0.06:
                H('%s B%s: tur_ee %s yazili, %s/%s=%s' % (ad, bid, bd['tur_ee'], bd['tur_sayisi'], bd['ee'], bek))

# --- komsuluk simetrisi (world.json kendi icinde) ---
kom = {b['id']: set(b.get('komsular', [])) for b in W['bolgeler']}
for a in sorted(kom):
    for n in sorted(kom[a]):
        if n not in kom: H('B%s: bilinmeyen komsu %s' % (a, n))
        elif a not in kom[n]: H('komsuluk ASIMETRIK: B%s->B%s var, ters yok' % (a, n))

print('tur: %d  ·  gorunum anligi: %d  ·  faz dosyasi: %d' % (len(TUR), len(AP) - 1, len(fazlar)))
for u in uyari: print('UYARI ', u)
for h in hata: print('HATA  ', h)
print('SONUC:', 'TEMIZ' if not hata else '%d hata' % len(hata))
sys.exit(1 if hata else 0)
