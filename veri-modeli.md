# VERİ MODELİ — şema ve örnek hücre

**Durum:** taslak, onay bekliyor
**Girdi:** 12 fazın ürettiği kayıt gereksinimleri (`faz-12.md` sonu) + harita katmanı + export şartı
**Kararlar:** JSON kanonik · TR açıklama + EN prompt · 4 kenar tipli grafik · iki geçişli üretim · HTML/PWA

---

## 0. TASARIM İLKESİ

> **Veri, uygulamadan bağımsız olarak okunabilir ve düzenlenebilir olmalı.** Uygulama görüntüleyici; JSON ürün.

Ve on iki fazın en çok tekrarlanan dersi şemaya yazılıyor:

> ⚠️ **Hücrelerin çoğu BOŞ.** 107 tür × 12 faz = 1.284 hücre, **102’si dolu (%8).** Bu bir eksiklik değil, simülasyonun ana bulgusu (*durağanlık kuraldır*). Şema boş hücreyi saklamıyor — **yokluk, kaydın olmamasıyla ifade ediliyor.** Uygulama bunu bir hata gibi değil, veri gibi gösterecek.

---

## 1. DOSYA YAPISI

Üretim sırası kararıyla birebir örtüşüyor: **görünüm tür tür**, **not+grafik faz faz.**

```
/data
  world.json            # fazlar, bölgeler, kapılar, harita düğümleri   (1 kez yazılır)
  species.json          # tür kataloğu, 107 kayıt                        (1 kez yazılır)
  appearance.json       # görünüm anlıkları TR+EN, ~155 kayıt            ← TÜR TÜR üretilir
  /phases
    01.json ... 12.json # her fazın: bölge notları, hücreler,            ← FAZ FAZ üretilir
                        #   trofik kenarlar, rotalar
/maps
  region-1024.webp  region-2048.webp  region-4096.webp
  phys-1024.webp    phys-2048.webp    phys-4096.webp
/phases
  faz-01.md ... faz-12.md      # anlatı, DEĞİŞMEDEN, uygulamada okunur
index.html  app.js  style.css  manifest.webmanifest  sw.js
```

**Neden faz başına ayrı dosya:** her faz kendi içinde tam; bir fazı düzenlerken diğer 11'ine dokunulmuyor; ve üretim akışıyla aynı ritimde.

---

## 2. `world.json`

Bir kez yazılır, sonra neredeyse hiç değişmez.

```jsonc
{
  "meta": { "ad": "…", "faz_sayisi": 12, "toplam_my": 3.96, "surum": 1 },

  "harita": {
    "boyut": 4096,                     // tüm koordinatlar bu uzayda
    "km_per_px": 2.52,                 // ölçek çubuğundan ölçüldü
    "katmanlar": {
      "bolge":   { "src": "maps/region-{res}.webp", "res": [1024, 2048, 4096] },
      "fiziksel":{ "src": "maps/phys-{res}.webp",   "res": [1024, 2048, 4096] }
    }
  },

  "fazlar": [
    {
      "no": 9,
      "ad": "Köprü Açılıyor",
      "perde": "II",
      "alt_perde": "kara",             // Faz 6'da eklendi: su (5-8) / kara (9-10)
      "bas_my": -1.36, "bit_my": -1.03,
      "ritim": "MPT",                  // stabil | 41kyr | MPT | 100kyr
      "buzul_kyr": [30, 60],
      "ds_m": [-105, -70],             // buzul dibi, buzularası tepe
      "kopru_esik_ustu_m": 5,          // null = kapalı. Faz 9 kuralı: sertlik ∝ 1/bu
      "kopru_nabiz": { "adet": 3, "uzunluk_kyr": 10 },
      "col_kapisi_acilma": 6,
      "refugia": "guclu",              // yok | zayif | duzenli | guclu | azami
      "b4_ee": [4, 12],
      "anlati": "faz-09.md"
    }
  ],

  "bolgeler": [
    {
      "id": 13,
      "ad": "İç Deniz Yarımadası",
      "analog": "İtalya / Yunanistan",
      "kita": "kucuk",
      "iklim": "Csa/Csb",
      "yagis_mm": [500, 800],
      "alan_km2": 1200000,
      "ee_baz": 10,
      "heterojenlik": "orta",          // ⚠️ Faz 8 kuralı — tür/EE SADECE aynı sınıfta karşılaştırılır
      "yirtici_sistemi": "coklu-sinirli",
      "merkez": [820, 2340],
      "komsular": [11, 12, 2],
      "ic_deniz_rimi": true            // ⚠️ Faz 6 kuralı: kapı komşuluğu ≠ kapı erişimi
    }
  ],

  "kapilar": [
    {
      "id": "kara-koprusu",
      "ad": "Kuzeybatı kara köprüsü",
      "tip": "filtre-kopru",           // koridor | filtre-kopru | sweepstakes | filtre-koridor | kapali
      "a": 2, "b": 13,
      "esik_m": -100,
      "acik_fazlar": [9, 10, 11, 12],
      "yon": "tek-yonlu-kuzey-guney",  // Faz 9-11'de üç kez denetlendi
      "filtre": ["soguk", "nemli", "acik-arazi"],
      "dugum": "n-kapi-koprusu",
      "not": "Filtre sertliği eşik üstü yüksekliğiyle ters orantılı (Faz 9 §1.2)"
    },
    { "id": "guney-bogazi", "tip": "sweepstakes", "a": 9, "b": 15,
      "esik_m": -200, "acik_fazlar": "hepsi", "yon": "asimetrik-15-9",
      "filtre": ["k3-torpor", "k3-hortumlu", "k3-timsah"], "dugum": "n-kapi-bogaz" },
    { "id": "b11-b14", "tip": "koridor", "a": 11, "b": 14,
      "acik_fazlar": "hepsi", "filtre": ["nem-duvari"],
      "not": "Fiziksel AÇIK (~90 km kıyı koridoru), K1+K2+D5 ile kapalı — denetim-11-14-kapisi.md" }
  ],

  "dugumler": [
    { "id": "n-b5",            "tip": "bolge",     "bolge": 5,  "x": 2450, "y": 1230 },
    { "id": "n-kapi-delta",    "tip": "kapi",      "ad": "3/5/7 delta düğümü", "x": 1880, "y": 1650 },
    { "id": "n-b1-cep-kuzey",  "tip": "alt-konum", "bolge": 1,  "ad": "kuzey vadi cebi", "x": 640, "y": 1120 },
    { "id": "n-b9-lomas-guney","tip": "alt-konum", "bolge": 9,  "ad": "güney lomas vahaları", "x": 2360, "y": 2870 }
  ]
}
```

**Düğüm sayısı: ~40.** 16 bölge merkezi + ~11 kapı + ~13 alt-konum. Her rota bunlardan geçen bir polyline; yeni rota eklemek bedava.

---

## 3. `species.json`

```jsonc
{
  "mamut": {
    "ad": "Mamut",
    "sablon": "Mammuthus primigenius",      // ⚠️ Mutlak Kural 1: vücut şablonu, TARİH DEĞİL
    "aile": "Elephantidae",
    "kademe": "cok-buyuk-otobur",
    "kutle_kg": [6000, 8000],
    "nesil_yil": 22,                 // ⚠️ Faz 11: türleşme sayacı NESİLLE işler
    "koken_bolge": 4,
    "ilk_faz": 0,
    "d_skor": 9, "e_skor": 6,
    "ata": null, "ayrilma_fazi": null, "ayrilma_bolgesi": null
  },

  "b9-primat-guney": {
    "ad": "Güney lomas gece primatı",
    "sablon": "Aotus/Cheirogaleus ızgarası",
    "aile": "Platyrrhini paraleli",
    "kademe": "kucuk-hepcil",
    "kutle_kg": [0.45, 0.55],
    "nesil_yil": 1,
    "koken_bolge": 9,
    "ilk_faz": 12,
    "ata": "b9-primat",                     // ⚠️ AYRILMA DÜĞÜMÜ — Faz 10'da eklendi
    "ayrilma_fazi": 12,
    "ayrilma_bolgesi": 9,
    "ayrilma_sebebi": "cografi"             // cografi | iklimsel
  }
}
```

**Soy ağacı** `ata` + `ayrilma_fazi` üçlüsünden türetilir; ayrı bir ağaç dosyası gerekmiyor.

> ⚠️ **TÜRETİLEN, SAKLANMAYAN İKİ ALAN.** Taslakta `son_durum` ve `gorunum_baz` vardı; ikisi de **kaldırıldı.**
> - **Yaşıyor mu / nerede yaşıyor** → `mevcut(bolge, faz)` roster türetiminden okunur. Saklansaydı her faz dosyası eklendiğinde 107 kaydın elle güncellenmesi gerekirdi — ve bir gün unutulurdu.
> - **Baz görünüm** → `gorunumBul(tur, faz, bolge)` fazdan geriye en yakın anlığı bulur; ayrı bir işaretçiye gerek yok.
>
> Kural: **iki kaynaktan türetilebilen hiçbir şey üçüncü kez yazılmaz.**

---

## 4. `data/phases/NN.json` — fazın her şeyi

```jsonc
{
  "faz": 9,

  "bolgeler": {
    "13": {
      "ee": 10,
      "tur_sayisi": 10,
      "tur_ee": 1.0,
      "ortu": "Akdeniz makisi, güney eteğinde karışık orman",
      "durum": "gocmen-aliyor",

      "notlar": [
        { "baslik": "Üç yerleşik göçmen",
          "metin": "Kara köprüsü ilk kez açıldı; mamut, *Chasmaporthetes* ve *Euceratherium* yerleşti. Bölge 13 ikinci dönüşüm odası olarak çalışmaya başladı.",
          "kaynak": "faz-09.md#§2" },
        { "baslik": "Sürü şoku",
          "metin": "Küçük Kıta'nın yedi yırtıcısının yedisi de yalnız avlanıyordu. Dört milyon yılda ilk sürü avcısı bu sisteme girdi.",
          "kaynak": "faz-09.md#§4" }
      ],

      "hucreler": [
        {
          "tur": "mamut",
          "durum": "yerlesik",              // yerlesik | kaynak-kuyu | m5-nabiz | relikt | gecici | sondu
          "alt_konum": null,
          "form_adi": null,
          "kutle_kg": [3500, 4500],
          "gorunum": "mamut@9@13",          // → appearance.json
          "evrim": {
            "tetikleyici": ["T1", "T5"],
            "kapi": "kara-koprusu",
            "mod": "M1",
            "baski": "guclu",               // zayif | orta | guclu | asiri
            "butce": "%20-40",
            "epizot_tipi": ["B1", "B4"],    // varış | daralma | serbestleşme …
            "basamaklar": [
              { "no": 2, "ad": "Esneklik",   "metin": "Kurak yaz toleransı; mevsimsel göç ritmi (yaz kıyı, kış iç)." },
              { "no": 3, "ad": "Vücut boyu", "metin": "−%10-15. EE 10, yarımada, sınırlı alan." },
              { "no": 5, "ad": "Diş",        "metin": "Kaba ottan karma tarayıcılığa; sert yapraklı maki ve meşe dalı." }
            ],
            "besin_zinciri_etkisi": "Maki açılıyor — Bölge 7'de *Stegodon*'un yaptığının aynısı. 13-C ile 2-4 m tabakada çakışma başlıyor.",
            "not": "Dört fazlık kaynak-kuyu bitti; kapı tipi değişince evrim sayacı başladı."
          }
        }
      ],

      "trofik": [
        { "a": "homotherium", "b": "mamut",  "tip": "avlanma",       "siddet": "guclu", "not": "hortumlu yavrusu" },
        { "a": "pachycrocuta","b": "mamut",  "tip": "les",           "siddet": "orta" },
        { "a": "mamut",       "b": "13-C",   "tip": "rekabet",       "siddet": "guclu", "not": "2-4 m yem tabakası" },
        { "a": "mamut",       "b": "@ortu",  "tip": "habitat-etkisi","siddet": "guclu", "not": "maki açılıyor" },
        { "a": "chasmaporthetes","b":"13-E", "tip": "kleptoparazitizm","siddet":"guclu","not":"sürü × yalnız" }
      ]
    }
  },

  "rotalar": [
    { "id": "r09-mamut",
      "tur": "mamut",
      "yol": ["n-b4", "n-b3", "n-b2", "n-kapi-koprusu", "n-b13"],
      "kapi": "kara-koprusu", "mod": "M1",
      "sonuc": "yerlesti",                  // yerlesti | sondu | nabiz | kaynak-kuyu | durdu
      "not": "Rota yeni değil — 4→3 Faz 4'te, 3→2 Faz 5'te açılmıştı; Faz 9 son halkayı ekledi." }
  ]
}
```

### 4.1 Trofik kenar tipleri (karar: dört tip)

| tip | Ok | Anlamı | Örnek |
|---|---|---|---|
| `avlanma` | düz, dolu uç | A, B'yi avlıyor | *Homotherium* → mamut yavrusu |
| `les` | düz, boş uç | A, B'nin leşini kullanıyor | *Pachycrocuta* → mamut |
| `rekabet` | çift yönlü kesikli | Aynı kaynak | mamut ↔ 13-C |
| `habitat-etkisi` | kalın nokta-çizgi | A, ortamı değiştiriyor | *Stegodon* → örtü |
| `kleptoparazitizm` | düz, çatal uç | A, B'nin avını alıyor | *Pachycrocuta* → *Homotherium* |

> **Neden dört (beş) tip:** 12 fazın en değerli bulguları düz besin ağında **görünmüyor.** Bölge 16'da cüce hortumlunun timsahı besleyip 16-C'yi öldürmesi, Bölge 7'de *Stegodon*'un ormanı açıp *Megantereon*'u sürmesi, Bölge 11'de sığınak kayması — üçü de trofik olmayan kenarlar. `@ortu` özel düğümü bölgenin bitki örtüsünü temsil ediyor.

---

## 5. `appearance.json` — Gemini metinleri

**Anahtar: `tur@faz@bolge`** *(alt konum varsa `tur@faz@bolge#alt`)*

> ⚠️ **Neden bölge de anahtarda:** Faz 5 §3.3'te mamutun aynı anda iki formu var — Bölge 4'te arktik, Bölge 2/3'te ılıman, ve temas hâlindeler. Tür+faz anahtarı ikisini ayıramaz.

**Seyreklik kuralı:** Anlık **sadece görünür morfoloji değiştiğinde** yazılır. Uygulama "Faz P, Bölge R'deki X nasıl görünüyor?" sorusunu **P'den geriye doğru en yakın anlığı** bularak cevaplar. Davranış/diyet değişimleri anlık üretmez.

```jsonc
{
  "mamut@9@13": {
    "tur": "mamut", "faz": 9, "bolge": 13, "alt_konum": null,
    "onceki": "mamut@5@2",                 // birikim zinciri — uygulama "4 fazda şöyle değişti" gösterir

    "yapisal": {
      "omuz_yuksekligi_cm": [300, 330],
      "kutle_kg": [3500, 4500],
      "govde": "Fıçı gövdeli ama ataya göre belirgin ince; omuz hörgücü küçülmüş",
      "kafa": "Yüksek kubbeli kafatası, alın dik",
      "kulak": "Büyük, yelpaze biçimli — arktik atadan ~3 kat geniş (ısı atma)",
      "uzuvlar": "Sütun bacaklar, ataya göre göreli uzun ve ince",
      "kurk": "Yün YOK. Seyrek, kaba, kısa kıl — deri büyük ölçüde çıplak",
      "renk": "Gri-kahve, kuru toz kaplı; kulak kenarları daha açık",
      "dis_boynuz": "Uzun, güçlü kıvrımlı fildişleri; uçları içe dönük ve birbirine yakın",
      "hortum": "Uzun, iki parmaklı uç",
      "durus": "Sırt hattı omuzdan kalçaya doğru hafif alçalan"
    },

    "ortam": "Akdeniz makisi ve seyrek meşe; kireçtaşı yamaç; kurak yaz ışığı, uzak deniz",

    "tr": "Yünsüz bir mamut. Arktik atasının kalın kürkü tamamen gitmiş, geriye seyrek ve kaba bir kıl örtüsü kalmış; deri çoğunlukla çıplak ve kuru tozla kaplı. Kulakları yelpaze gibi büyümüş — atasınınkinin üç katı — çünkü artık ısı tutmak değil atmak gerekiyor. Kütlesinin üçte birini kaybetmiş: omuz yüksekliği üç metre civarında, gövdesi ince, bacakları göreli uzun. Uzun ve güçlü kıvrımlı fildişleri kalmış. Bir Akdeniz makisinde, kireçtaşı bir yamaçta, hortumuyla meşe dalı kırarken.",

    "en": "A hairless mammoth on a sun-bleached Mediterranean limestone hillside. Its ancestral thick woolly coat is entirely gone — only sparse coarse bristles remain over largely bare, dust-caked grey-brown skin. Enormous fan-shaped ears, roughly three times the size of an arctic mammoth's, spread wide for heat dissipation. Body noticeably lighter and leaner than a woolly mammoth: about 3 metres at the shoulder, slender torso, relatively long columnar legs, only a small shoulder hump. High domed skull, steep forehead. Long, strongly curved tusks with inward-turning tips. Two-fingered trunk tip, reaching up to break a branch from a scrubby oak. Surrounded by Mediterranean maquis and sparse oaks, harsh dry summer light, distant sea. Photorealistic wildlife photography, natural daylight, full body side view.",

    "negatif": "NOT a woolly mammoth: no thick shaggy fur, no small rounded ears, no heavy shoulder hump, no snow or tundra. NOT a modern African or Asian elephant either: the skull is higher and more domed, the tusks longer and more strongly curved. No humans, no ice.",

    "kaynak": "faz-09.md#§3"
  }
}
```

### 5.1 `negatif` alanı neden zorunlu

**Mutlak Kural 3 (göze yabancılık) görsel araçlarda kendiliğinden çalışmıyor.** Gemini "kılıç dişli" deyince tanıdık bir kaplan, "mamut" deyince yünlü mamut çiziyor. 12 fazın tasarım disiplini — *"kedi kafatası yok, kedi çenesi yok, o çene çıkıntıları hiçbir plasentalde yok"* — ancak açık bir dışlama cümlesiyle görsele geçer.

**Her `negatif` iki şey söyler:** (1) hangi tanıdık hayvana benzememeli, (2) hangi ata formundan ne kadar uzaklaşmış.

### 5.2 Üretim kuralı (tür tür geçiş)

Bir türün bütün anlıkları **tek oturuşta, sırayla** yazılır:

```
mamut@0@4  →  mamut@4@3  →  mamut@5@2  →  mamut@9@13
arktik dev    yün incelmiş   yün gitti     Akdeniz formu
              +%10-15        −%15-20        −%10-15
```

Böylece birikim tutarlı kalır ve `onceki` zinciri kendiliğinden doğru olur.

---

## 6. EXPORT — `.txt`

Dört kapsam, hepsi düz metin, hepsi tek tıkla:

| Kapsam | İçerik | Dosya adı |
|---|---|---|
| **Tek görünüm** | Bir türün bir fazdaki TR tarifi + EN prompt + negatif | `mamut_faz09_bolge13.txt` |
| **Bölge-faz** | O bölgenin o fazdaki notları + besin zinciri (metin listesi) + oradaki her türün görünüm metni | `faz09_bolge13.txt` |
| **Faz** | Fazın 16 bölgesi, aynı yapı | `faz09_tam.txt` |
| **Tür ömrü** | Bir türün 12 fazlık tüm görünüm zinciri, sırayla | `mamut_tum_fazlar.txt` |

**Sadece EN prompt modu:** her export ekranında bir anahtar — Gemini'ye toplu yapıştırmak için sadece İngilizce prompt'ları alt alta veren sürüm.

Teknik: `Blob` + `URL.createObjectURL` + `<a download>`. GitHub Pages'te sorunsuz; **claude.ai artifact'inde çalışmaz** (o yüzden artifact yolu elendi).

---

## 7. UYGULAMA — dört ekran

**Ana omurga: HARİTA.** Alt kısımda 12 fazlık zaman çizelgesi.

| Ekran | İçerik |
|---|---|
| **1 · Harita** | Pan/zoom. Katman anahtarı: **bölge ↔ fiziksel**. Faz kaydırıcısı → o fazın rotaları çizilir. Rotaya dokun → göç kaydı. Bölgeye dokun → bölge-faz kartı. Tür seç → o türün 12 fazlık tüm yolculuğu tek seferde çizilir |
| **2 · Bölge-faz kartı** | EE, tür/EE, örtü, notlar, tür listesi, **besin zinciri grafiği**, export düğmesi |
| **3 · Tür sayfası** | Künye, 12 fazlık zaman şeridi (dolu/boş hücreler görünür), birikimli görünüm zinciri, soy ağacı (ata/ayrılma), export |
| **4 · Faz anlatısı** | `faz-NN.md` olduğu gibi, markdown olarak |

**Besin zinciri grafiği:** kuvvet-yönlü değil, **kademeye göre katmanlı** yerleşim (üstte dominant yırtıcı, altta taban katman). Kütleye göre düğüm boyu, tipe göre kenar stili. Dokun → o türün kartı.

**PWA:** `manifest.webmanifest` + service worker → ana ekrana eklenir, çevrimdışı çalışır.

---

## 8. ÖRNEK HÜCRE — tam işlenmiş

Onay için: **Faz 9 × Bölge 13.** Yukarıdaki §4 ve §5 blokları bu hücrenin gerçek verisi (kısaltılmamış hâli `data/phases/09.json` ve `appearance.json`'a girecek).

Bu tek hücre şemanın her parçasını kullanıyor:
- ✅ Üç yerleşik göçmen (`durum: yerlesik`)
- ✅ Bir kademe düşüşü (13-E, `durum` değişmiyor ama `evrim` var)
- ✅ Beş trofik kenar, **üç farklı tipte**
- ✅ Bir rota, dört düğümlü polyline, kara köprüsünden
- ✅ Bir görünüm anlığı, `onceki` zinciriyle bağlı
- ✅ İki bölge notu, ikisi de `faz-09.md`'ye bağlı

---

## 9. AÇIK KALAN İKİ KALEM

1. **Harita düğüm koordinatları.** ~40 düğümün `x,y` değerleri haritadan okunacak. Bölge merkezleri otomatik hesaplanabilir (bölge haritasının renk maskelerinden centroid); kapı ve alt-konum düğümleri elle konacak.
2. **Refugia harita çıktısı** (Karar 7'nin talebi, `faz-12.md` §6.3'te tek açık kalem). Simülasyon refugia'yı sayı ve sonuç olarak üretti; heightmap'ten konum çıkarımı yapılmadı. **Uygulamada alt-konum düğümü olarak temsil edilebilir** — yani veri modeli buna hazır, sadece koordinatlar eksik.

---

## 10. SONRAKİ ADIM

**İskelet + Faz 1'in tam verisi.** Sırasıyla:

1. Haritaları WebP'ye çevir, üç çözünürlük üret (26 MB → ~1,5 MB)
2. Bölge merkezlerini renk maskelerinden hesapla, kapı/alt-konum düğümlerini yerleştir
3. `world.json` + `species.json` (tüm türler, görünüm metinleri hariç)
4. `index.html` + harita/zaman çizelgesi/grafik/export — çalışan iskelet
5. `data/phases/01.json` + Faz 1'de evrim alan 8 türün görünüm metinleri
6. Bilgisayarda aç, gör, yön ver
7. Onaydan sonra: **tür tür** görünüm geçişi, **faz faz** not+grafik geçişi
