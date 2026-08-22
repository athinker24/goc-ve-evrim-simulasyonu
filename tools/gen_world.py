# -*- coding: utf-8 -*-
"""world.json uretir: fazlar, bolgeler, kapilar, harita dugumleri."""
import io, json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CENT = json.load(io.open(os.path.join(BASE, 'tools', 'centroids.json'), encoding='utf-8'))['merkezler']
C = {int(k): v for k, v in CENT.items()}

# ---------------------------------------------------------------- FAZLAR
# kopru_esik_ustu: deniz seviyesinin -100 m esigin ne kadar altina indigi.
# null = kopru kapali. Faz 9 kurali: filtre sertligi bu sayiyla TERS orantili.
F = [
 (1,  "Sıcak Dünya",            "I",   None, -4.00, -3.67, "stabil", None,   [ 10,  25], None, 15, "yok",     [10,12], "Pliyosen sıcak dönemi. Küresel sıcaklık bugünden 2-3°C yüksek, buz tabakası yok."),
 (2,  "Sıcak Dünya II",         "I",   None, -3.67, -3.34, "stabil", None,   [ 10,  25], None, 15, "yok",     [10,12], "Aynı. Sıcak, stabil, düşük değişkenlik."),
 (3,  "Sıcak Dünya III",        "I",   None, -3.34, -3.01, "stabil", None,   [  5,  20], None, 15, "yok",     [10,10], "Sıcak dönemin sonu. İlk zayıf soğuma sinyalleri (MIS M2 tipi kısa denemeler)."),
 (4,  "Bozulma",                "I",   None, -3.01, -2.68, "gecis",  None,   [-60,   0], None, 14, "zayif",   [ 6,10], "Plio-Pleyistosen geçişi. İklim değişkenliği belirgin artıyor, kuzey soğuyor."),
 (5,  "Buz Geliyor",            "II",  "su",  -2.68, -2.35, "41kyr",  [20,25],[-70,   0], None, 10, "baslar",  [ 4,12], "NHG başlangıcı (~2,7 My). Kuzey Yarımküre'de ilk kalıcı buz; 41 bin yıllık ritim kuruluyor."),
 (6,  "41 Bin Yıllık Ritim",    "II",  "su",  -2.35, -2.02, "41kyr",  [20,25],[-80,   0], None, 9,  "duzenli", [ 6,10], "41 kyr eğiklik ritmi yerleşti. Buzullar orta şiddette, kısa, sık (~8 çevrim/faz)."),
 (7,  "41 Bin Yıllık Ritim II", "II",  "su",  -2.02, -1.69, "41kyr",  [20,25],[-85,   0], None, 8,  "duzenli", [ 6,10], "Aynı ritim, hafif şiddetlenme. İnsan katmanı bu fazda başlıyor (~2 My, Bölge 10)."),
 (8,  "Şiddetleniyor",          "II",  "su",  -1.69, -1.36, "41kyr",  [25,25],[-95,   0], None, 8,  "guclu",   [ 5,11], "41 kyr ritmi sürüyor ama genlik artıyor. Deniz eşiğe 5 m kalıyor — ve yetmiyor."),
 (9,  "Köprü Açılıyor",         "II",  "kara",-1.36, -1.03, "MPT",    [30,60],[-105,  0], 5,    6,  "guclu",   [ 4,12], "Orta Pleyistosen Geçişi başlıyor (1,2 My). 41 kyr ile 100 kyr ritimleri karışıyor."),
 (10, "Ana Değişim Dalgası",    "II",  "kara",-1.03, -0.70, "MPT",    [60,90],[-115,  0], 15,   5,  "guclu",   [ 4,13], "MPT sonu. 100 kyr ritmi hâkim oluyor; buzullar uzuyor ve derinleşiyor."),
 (11, "Yüz Bin Yıllık Dünya",   "III", None, -0.70, -0.37, "100kyr", [70,90],[-130,  0], 30,   4,  "azami",   [ 4,15], "Tam 100 kyr çevrimi. Buzul çevrimin %85-90'ı — buzul normal, buzularası bir kesinti."),
 (12, "Şimdi",                  "III", None, -0.37,  0.00, "100kyr", [70,90],[-130,  0], 30,   3,  "azami",   [ 4,15], "Son buzul maksimumu −20,5 kyr. Köprünün son nabzı ~15 bin yıl önce kapandı. Şu an buzularası."),
]

NABIZ = {9: {"adet": 3, "uzunluk_kyr": 10}, 10: {"adet": 3, "uzunluk_kyr": 12},
         11: {"adet": 3, "uzunluk_kyr": 15}, 12: {"adet": 3, "uzunluk_kyr": 15}}

fazlar = []
for (no, ad, perde, alt, b, e, ritim, buzul, ds, esik, col, ref, b4, iklim) in F:
    fazlar.append({
        "no": no, "ad": ad, "perde": perde, "alt_perde": alt,
        "bas_my": b, "bit_my": e, "ritim": ritim,
        "buzul_kyr": buzul, "ds_m": ds,
        "kopru_esik_ustu_m": esik,
        "kopru_nabiz": NABIZ.get(no),
        "col_kapisi_acilma": col,
        "refugia": ref, "b4_ee": b4,
        "iklim": iklim,
        "anlati": "faz-%02d.md" % no,
    })

# ---------------------------------------------------------------- BOLGELER
# (id, ad, analog, kita, iklim, yagis, alan_km2, ee, heterojenlik, yirtici, komsular, ic_deniz)
B = [
 (1,  "Batı Kıyısı Kuzey",      "Britanya / Batı Norveç",        "buyuk", "Cfb kıyı / Dfb iç",      [700,1200], 900000,  10, "orta",   "bolunmus",      [2,3,4],        False),
 (2,  "Batı Kıyısı Güney",      "Kuzey İspanya / Portekiz",      "buyuk", "Csb/Csa batı, BSk iç",   [400, 800], 1000000, 13, "orta",   "bolunmus",      [1,3,13],       True),
 (3,  "Kuzey İç Ova",           "Polonya / Belarus + tayga",     "buyuk", "Dfb/Dfc",                [500, 700], 1300000, 13, "orta",   "coklu",         [1,2,4,5,7],    False),
 (4,  "Kuzey Şerit",            "Kuzey Norveç / Finlandiya",     "buyuk", "Dfc/ET",                 [300, 500], 800000,   4, "dusuk",  "tek",           [1,3,5],        False),
 (5,  "İç Yüksek Plato / Step", "Moğolistan / Kazakistan",       "buyuk", "BSk",                    [150, 350], 6800000, 100, "dusuk", "coklu",         [3,4,6,7],      False),
 (6,  "Doğu Şerit",             "Bölge 5'in doğu uzantısı",      "buyuk", "Dfb/Dfc",                [500, 800], 1400000,  5, "orta",   "tek",           [5,7],          False),
 (7,  "Kuzey Ova",              "Kuzey Hindistan / Po Vadisi",   "buyuk", "Cfa/Cfb",                [900,1800], 5240000, 40, "yuksek", "coklu",         [3,5,6,8,10],   True),
 (8,  "Güney Yarımada D. Kıyı", "Bengal Körfezi / kıyı Vietnam", "buyuk", "Aw/Cwa",                 [1200,2000],1500000, 13, "yuksek", "coklu",         [7,9,10],       False),
 (9,  "Boğaz Bölgesi",          "Kıyı Peru / Atacama",           "buyuk", "BWh/BSh",                [ 50, 250], 900000,   2, "yuksek", "coklu",         [8,10],         False),
 (10, "Güney Yarımada İç Vadi", "Rain-shadow iç step",           "buyuk", "BSh",                    [200, 400], 500000,   5, "orta",   "tek",           [7,8,9],        False),
 (11, "Batı Kıyısı",            "Orta Portekiz / Endülüs",       "kucuk", "Csb/Csa K, BSh G",       [200, 700], 1110000,  5, "yuksek", "tek",           [12,13,14],     False),
 (12, "İç Çöl",                 "Death Valley / İç İran",        "kucuk", "BWh/BWk",                [ 25, 150], 1400000, 1.5,"dusuk",  "tek",           [11,13,14],     False),
 (13, "İç Deniz Yarımadası",    "İtalya / Yunanistan",           "kucuk", "Csa/Csb",                [500, 800], 1200000, 10, "orta",   "coklu-sinirli", [2,11,12],      True),
 (14, "Güneybatı Yarımada",     "Batı Afrika / Batı Ghatları",   "kucuk", "Af/Am",                  [1500,3000],1680000,  5, "yuksek", "coklu",         [11,12,15],     True),
 (15, "Doğu Muson Ovası",       "Güney Çin / Florida",           "kucuk", "Cfa/Cfb K, Cfa/Cwa G",   [900,4000], 2600000, 21, "yuksek", "coklu",         [9,12,14],      True),
 (16, "Volkanik Ada / Kıta Parçası", "Girit / Korsika / Sicilya","ada",   "Csa/Csb kıyı, iç yayla", [300,1500], 250000,   4, "yuksek", "tek",           [],             True),
]

bolgeler = []
for (i, ad, an, kita, ik, yag, alan, ee, het, yirt, koms, icd) in B:
    bolgeler.append({
        "id": i, "ad": ad, "analog": an, "kita": kita,
        "iklim": ik, "yagis_mm": yag, "alan_km2": alan,
        "ee_baz": ee, "heterojenlik": het, "yirtici_sistemi": yirt,
        "merkez": C[i], "komsular": koms, "ic_deniz_rimi": icd,
    })

# ---------------------------------------------------------------- DUGUMLER
def n(i, tip, x, y, ad=None, bolge=None):
    d = {"id": i, "tip": tip, "x": x, "y": y}
    if ad: d["ad"] = ad
    if bolge: d["bolge"] = bolge
    return d

dugumler = [n("n-b%d" % i, "bolge", C[i][0], C[i][1], bolge=i) for i in sorted(C)]
dugumler += [
    n("n-kapi-koprusu",  "kapi",  870, 2160, "Kuzeybatı kara köprüsü"),
    n("n-kapi-bogaz",    "kapi", 2080, 2900, "Güney boğazı"),
    n("n-kapi-delta",    "kapi", 1950, 1620, "3/5/7 delta düğümü"),
    n("n-kapi-b10",      "kapi", 2564, 2400, "Bölge 10 kuru vadi"),
    n("n-kapi-col",      "kapi",  972, 2864, "Çöl kapısı"),
    n("n-kapi-56",       "kapi", 3380, 1350, "5↔6 aşınmış sınır"),
    n("n-kapi-67",       "kapi", 3300, 1750, "6↔7 dar kıyı geçidi"),
    n("n-kapi-78",       "kapi", 2820, 2500, "7↔8 ova sistemi"),
    n("n-kapi-89",       "kapi", 2600, 2760, "8↔9 nem duvarı"),
    n("n-kapi-1114",     "kapi",  440, 2890, "11↔14 kıyı koridoru"),
    n("n-kapi-1215",     "kapi", 1300, 2950, "12↔15 duvarı (geçilemez)"),
    n("n-kapi-1311",     "kapi",  700, 2500, "13↔11 geçişi"),
    n("n-kapi-23",       "kapi", 1150, 1700, "2↔3 sınırı"),

    n("n-b1-cep-k",  "alt-konum", 600, 1350, "kuzey vadi cebi", 1),
    n("n-b1-cep-o",  "alt-konum", 750, 1420, "orta vadi cebi", 1),
    n("n-b1-cep-g",  "alt-konum", 680, 1530, "güney vadi cebi", 1),
    n("n-b2-cep-b",  "alt-konum", 760, 1800, "batı vadi cebi", 2),
    n("n-b2-cep-o",  "alt-konum", 900, 1900, "orta vadi cebi", 2),
    n("n-b2-cep-d",  "alt-konum", 950, 2000, "doğu iç cep", 2),
    n("n-b4-kiyi",   "alt-konum", 700, 1000, "batı kıyı şeridi", 4),
    n("n-b5-kuzey",  "alt-konum", 2500, 1080, "kuzey kuşak (mamut stepi)", 5),
    n("n-b5-guney",  "alt-konum", 2600, 1400, "güney kuşak (yarı-çöl)", 5),
    n("n-b7-etek",   "alt-konum", 2700, 1700, "kuzey dağ eteği ormanı", 7),
    n("n-b9-lomas-k","alt-konum", 2300, 2650, "kuzey lomas vahaları", 9),
    n("n-b9-lomas-g","alt-konum", 2420, 2860, "güney lomas vahaları", 9),
    n("n-b11-guney", "alt-konum",  420, 2700, "güney sıcak step + sis", 11),
    n("n-b13-etek",  "alt-konum",  900, 2560, "güney eteği karışık ormanı", 13),
    n("n-b16-bati",  "alt-konum", 1480, 2150, "batı nemli yamaç", 16),
    n("n-b16-dogu",  "alt-konum", 1650, 2210, "doğu kurak yamaç", 16),
]

# ---------------------------------------------------------------- KAPILAR
kapilar = [
 {"id":"kara-koprusu","ad":"Kuzeybatı kara köprüsü","tip":"filtre-kopru","a":2,"b":13,
  "esik_m":-100,"acik_fazlar":[9,10,11,12],"yon":"tek-yonlu-kuzey-guney",
  "filtre":["soguk","nemli","acik-arazi"],"dugum":"n-kapi-koprusu",
  "not":"Filtre sertliği eşik üstü yüksekliğiyle TERS orantılı (Faz 9 §1.2). "
        "Faz 9-11-12'de üç kez denetlendi: %100 tek yönlü. Son nabız ~15 kyr önce kapandı."},
 {"id":"guney-bogazi","ad":"Güney boğazı","tip":"sweepstakes","a":9,"b":15,
  "esik_m":-200,"acik_fazlar":"hepsi","yon":"asimetrik-15-9",
  "filtre":["k3-torpor","k3-hortumlu","k3-timsah"],"dugum":"n-kapi-bogaz",
  "not":"Hep açık, hep neredeyse geçilmez. Simülasyonun TEK türleşme motoru — "
        "kolay kapı kolonileşmeyi engeller, zor kapı türleşme üretir (Faz 8)."},
 {"id":"delta","ad":"3/5/7 delta koridoru","tip":"koridor","a":5,"b":7,"ucuncu":3,
  "acik_fazlar":"hepsi","yon":"cift","filtre":["k1-iklim"],"dugum":"n-kapi-delta",
  "not":"Fiziksel olarak filtresiz ama dar; iklim filtresi sert. "
        "5↔7 duvarı (7-8000 m) batı ucunda bitiyor."},
 {"id":"col-kapisi","ad":"Çöl kapısı (Bölge 12)","tip":"filtre-koridor","a":13,"b":14,"ucuncu":11,
  "acik_fazlar":"hepsi","yon":"cift","filtre":["kuru-step-toleransi"],"dugum":"n-kapi-col",
  "not":"12 faz boyunca EN SIK açılan kapı (~100 açılma) ve SIFIR kalıcı yerleşim. "
        "Presesyona bağlı (~21 kyr), kara köprüsüyle ZIT fazda."},
 {"id":"b10-vadi","ad":"Bölge 10 kuru vadi","tip":"filtre-koridor","a":7,"b":9,
  "acik_fazlar":"hepsi","yon":"cift","filtre":["kuru-step-toleransi"],"dugum":"n-kapi-b10",
  "not":"Bölge 9'u yarı-izole tutan şey. İnsanın ve küçükbaşın kökeni aynı vadi."},
 {"id":"b8-b9","ad":"8↔9 nem duvarı","tip":"filtre-koridor","a":8,"b":9,
  "acik_fazlar":"hepsi","yon":"cift","filtre":["nem"],"dugum":"n-kapi-89",
  "not":"1200-2000 mm ↔ 50-250 mm. Fiziksel engel zayıf (900-1000 m tepe), asıl filtre NEM."},
 {"id":"b11-b14","ad":"11↔14 kıyı koridoru","tip":"koridor","a":11,"b":14,
  "acik_fazlar":"hepsi","yon":"cift","filtre":["nem","ortu","d5"],"dugum":"n-kapi-1114",
  "not":"FİZİKSEL OLARAK AÇIK (~90 km, duvarın batı ucunda — 3/5/7 delta yapısı). "
        "K1+K2+D5 ile kapalı: 200-400 mm → 1500-3000 mm, dünyanın en büyük tek adımlık "
        "nem sıçraması. denetim-11-14-kapisi.md"},
 {"id":"b12-b15","ad":"12↔15 duvarı","tip":"kapali","a":12,"b":15,
  "acik_fazlar":[],"yon":None,"filtre":["yukseklik"],"dugum":"n-kapi-1215",
  "not":"6000-7000 m, geçit yok. Bölge 15'i kara yolundan tamamen ayıran şey."},
 {"id":"b16","ad":"Bölge 16 (kapalı ada)","tip":"kapali","a":16,"b":None,
  "acik_fazlar":"hepsi","yon":None,"filtre":["ucan-yuzen"],"dugum":"n-b16",
  "not":"Sadece uçan ya da yüzen. İç deniz rimi: 2, 7, 13, 15, 16 — "
        "KAPI KOMŞULUĞU ≠ KAPI ERİŞİMİ (Faz 6)."},
]

world = {
 "meta": {"ad": "Göç ve Evrim Simülasyonu", "faz_sayisi": 12, "toplam_my": 3.96, "surum": 1,
          "not": "Tür isimleri VÜCUT ŞABLONUDUR, tarih değil (Mutlak Kural 1)."},
 "harita": {
   "boyut": 4096, "km_per_px": 2.52,
   "katmanlar": {
     "bolge":    {"src": "maps/region-{res}.webp", "res": [1024, 2048, 4096], "ad": "Bölge haritası"},
     "fiziksel": {"src": "maps/phys-{res}.webp",   "res": [1024, 2048, 4096], "ad": "Fiziksel harita"}},
   "maske": {"src": "maps/region-mask-1024.png", "boyut": 1024,
             "not": "Piksel değeri = bölge id, 0 = deniz/harita dışı"}},
 "fazlar": fazlar, "bolgeler": bolgeler, "kapilar": kapilar, "dugumler": dugumler,
}

out = os.path.join(BASE, 'data')
os.makedirs(out, exist_ok=True)
with io.open(os.path.join(out, 'world.json'), 'w', encoding='utf-8') as fh:
    json.dump(world, fh, ensure_ascii=False, indent=1)
print('data/world.json  —  %d faz, %d bölge, %d kapı, %d düğüm'
      % (len(fazlar), len(bolgeler), len(kapilar), len(dugumler)))
