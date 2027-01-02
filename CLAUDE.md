# Worldbuilding — Göç ve Evrim Simülasyonu

## Proje nedir

16 iklim bölgesinden oluşan kurgusal bir dünyada, hayvan türlerinin fazlar halinde göç etmesini simüle etmek. Her fazda: kim nereye gitti, **neden** gitti, gittiği yerde **besin zincirinde ne değişti**, ve tür oraya uyum sağlamak için **nasıl evrimleşti**.

Nihai ürün: kişisel kullanım için bir **mobil uygulama**. Ama asıl ürün onun içindeki **veri**. Uygulama sadece görüntüleyici — veri sağlamsa uygulama kolay kısım.

Veri modelinin çekirdeği: **Tür × Faz × Bölge = bir kayıt.** Kayıtta: konum, tetikleyici, besin zinciri etkisi, kazanılan adaptasyon. Adaptasyonlar **birikimli** — bir türün 3. fazdaki hali, 1. ve 2. fazdaki evrimlerin toplamı olmak zorunda. Evrim silinmez, üstüne yazılır.

---

## ŞU ANKİ DURUM: ATLAS DÖNEMİ (31 Aralık 2026, önce bunu oku)

Sahibi türleri kendi dünyasının atlasına taşıdı: `athinker24/dunyam-atlas-mobil`. **Coğrafya ve iklimde esas olan atlas.** Aşağıdaki 16 bölgeli
harita, faz takvimi, komşuluklar ve `resources/` eski ve farazidir; atlas işinde kullanılmaz. Mutlak Kurallar 1-5 geçerlidir.

- **Hayvanlar:** `atlas-eslestirme.md`, `atlas-faz-01..17`, `atlas-deniz-*`, `atlas-gol-*`, varsayımlar `atlas-varsayimlar.md`. Atlasta 147 yaşayan tür
  (118 kara, 23 deniz, 6 göl). Hesap `tools/atlas/`, resimler `gorseller/`.
- **İnsan:** `insan-01..51`. 17 dönem; ata 5,65 milyon yıl önce, bugün insanın çağı. Tek insan türü. Hiçbir hayvan insan yüzünden sönmedi (sahibinin
  varsayımı), av kaybı hesapları (`insan-47`, `48`, `50`) atlasta kullanılmıyor. Yaşanır yer: `insan-49`.
- **Halklar:** `insan-51-halklar.md` (on iki halk, kararlar; hepsi atlasta yayında), çizimler `insan-gorsel-03-halk-cizim.md`. Adlar geçici.
- **Tarım (büyük ölçekli tarıma kadar bitti):** `tarim-01..07`. Son buzul 10 bin yıl önce biter; hedef 3.000 ile 2.000 yıl önce büyük ölçekli tarım; atlasın bugünü 17-18. yüzyıl düzeyi.
  Her belgenin durum satırı onayı gösterir. Atlasa 2.000 yıl öncesine kadarki hali verildi (sahibinin isteği, 1 Ocak 2027; `tools/atlas/atlas_ilk_tarim.py` → `veri-donem/insan/ilk-tarim.*`, atlasta `uretim/insan/ilk_tarim.py --kaynak`): halk yurtları, ilk tarım, yayılma, orman kaybı. 2 Ocak 2027'de yayına alındı. Kasaba ve yollar verilmedi.
- **Son 2.000 yıl (sürüyor):** `son2000-01-baslangic.md` onaylı, `son2000-02-kasabalar-ve-yollar.md` onaylı, `son2000-03-maden-ve-zanaat.md` ve `son2000-04-denizcilik-ve-temas.md` öneri. Sonra sırayla devletler, nüfus ve orman, 17-18. yüzyıl düzeyi. Bütün dünya taranır, atlanan yer bırakılmaz (sahibinin isteği). 3.000 m üstü sıra halk sınırı ve engeldir (`engel.py`), kuş uçuşu uzaklık kullanılmaz.
- **Tarih kayması:** buradaki belgelerde "bugün" dönem 12'nin sonudur; atlasta 1,65 milyon yıl önce.
- Atlasın iklimi, bitkisi ya da arazisi değişirse yerler burada yeniden hesaplanır, atlasa oradaki `tur_al.py`, `deniz_al.py`, `gol_al.py`,
  `insan.py --kaynak` ve `ilk_tarim.py --kaynak` ile alınır. Hepsi atlasta yayında.

---

## MUTLAK KURALLAR

### 1. Tür isimleri = vücut şablonu, tarih DEĞİL

Kaynak dosyalardaki tür isimleri (*Homotherium*, *Sarkastodon*, *Palaeocastor*, *Mammuthus*, *Toxodon*...) **sadece örnek vücutlar ve tarifler**. Gerçek fosil tarihleri, gerçek coğrafyaları, gerçek jeolojik dönemleri **tamamen alakasız**.

- Sarkastodon'un Eosen, Homotherium'un Pleyistosen olması bir çelişki DEĞİL.
- "Bu tür o dönemde yaşamıyordu" itirazı bu projede geçersiz.
- Sorulacak soru: *bu vücut bu işi yapar mı?*
- Sorulmayacak soru: *bu tür o zaman var mıydı?*

Bu kural kullanıcı tarafından açıkça ve vurgulayarak konuldu. Asla unutma.

### 2. Fonksiyon-önce tasarım

Önce bölgenin iklim/arazi baskısından hayvanın vücut mantığı çıkarılır (kaçış stratejisi, beslenme, termoregülasyon, sosyal yapı). Sonra bu tarife uyan gerçek (tercihen soyu tükenmiş) bir fosil form aranıp uyarlanır. Ters sırada değil.

### 3. Göze yabancılık

Bugünkü hayvanlara çok benzeyen formlardan kaçınılır (düz kurt, düz kahverengi ayı). Tercih: farklı aileden ama benzer nişi dolduran, ya da aynı ailenin tanınmayan atasal/yan formu.

### 4. Aile çeşitliliği

Aynı hayvan ailesi (özellikle Felidae) art arda tekrar kullanılmaz.

### 5. Ölçek tutarlılığı

Bir kademe için önerilen tür gerçekten o kademenin av/avcı oranına uymalı. Tür başka bölgeye göç ettiğinde bu oran bozulmamalı.

### 6. Yırtıcı sistemi kuralı

Yüksek biyokütle + katmanlı arazi (orman) → çoklu yırtıcı. Düşük biyokütle + düz arazi (step, tundra, çöl) → tek dominant yırtıcı.

- Çoklu: 7, 8, 14, 15 (sınırlı: 13)
- Tek dominant: 3, 4, 5, 6, 9, 10, 11, 12, 16
- Bölge içi bölünmüş: 1, 2 (kıyı çoklu, iç kesim tek)

---

## KİLİTLENEN KARARLAR

| # | Karar | Sonuç |
|---|---|---|
| 1 | **~4 milyon yıl, 12 faz** | Coğrafya sabit, sadece iklim salınır. Haritalar ve Ansiklopedi sonuna kadar geçerli. **Faz ≈ 330 bin yıl = ~3 buzul-buzularası çevrimi** (Milankovitch ~100 kyr). Faz kimliği tek çevrimden değil, çevrimlerin ortalama karakterinden gelir. *(Bölüm 4'te düzeltildi — önce hatalı olarak "bir buzul + bir buzularası" yazılmıştı.)* |
| 2 | **Küçük Kıta kendi atasal soyunu alır** | Göç öncesi Bölge 11-16'ya bağımsız fauna kurulur. Göç = iki soy hattının çarpışması, tek yönlü doldurma değil. |
| 3 | **Bölge 6 = alıcı bölge (kuyu)** | Kendi kara faunası kurulmaz, göçle dolar. Kıyı kademeleri Bölge 4 üzerinden DENİZ YOLUYLA gelir — karadan gelemez, o hat açık tutulmalı. |
| 4 | **Kural kitabı gerçek literatüre dayanır, kaynaklı** | Web araştırması yapılacak. Her kuralın arkasında gerçek bir vaka ve kaynağı olacak. |
| 5 | **Bölüm bölüm, onayla ilerle** | Toplu üretim YASAK — önceki denemenin batma sebebi buydu. |
| 6 | **Sürüngen katmanı: soyut taban + 4 adlandırılmış istisna** | Taban katman (omurgasız, küçük sürüngen, balık) tür olarak tasarlanmaz, sadece kaynak seviyesi. İstisnalar: Bölge 7 dev nehir timsahı, Bölge 8/15 tuz bezeli haliç timsahı, Bölge 16 karasal ada timsahı, Bölge 12 dev varanid. |
| 7 | **Bitki örtüsü ayrı katman değil** | Faz ikliminin türevi. Tek istisna: **refugia haritası** her buzul fazı için gerçek çıktı olarak üretilir. |
| 8 | **Dorcatherium torpor yapmaz** | Chevrotain hattı sal kapısını kullanamaz, Büyük Kıta'da kalır. |
| 9 | **İki bağımsız primat hattı** | Büyük Kıta = katarrin ızgarası (dar burun, kavrayıcı olmayan kuyruk). Küçük Kıta = platirin paraleli (geniş burun, kavrayıcı kuyruk, fazla premolar). 6 primat tasarlandı. |
| 10 | **Bölge 6 kuyu olarak kalıyor** | Karar 3 ayakta. Delta koridoru ana rota olduğu için Bölge 6 **ikincil doğu rotası** — delta step/ova formlarını, Bölge 6 nemli-soğuk kıyı formlarını taşır. |
| 11 | **Bölge 4 = faza bağlı örtü** | Buzulda **mamut stepi** (EE ~12-15), buzularasında **tundra** (EE ~4), Perde I'de boreal-ılıman (~10-12). **Dünyanın tek ters yönlü bölgesi** — buzulda zenginleşir, tam köprünün açık olduğu anda. ⚠️ Ansiklopedi'nin Bölge 4 bitki örtüsü tanımı güncellenmeli. |
| 12 | **Küçük Kıta yırtıcı hattı = METATERYAN** | Sparassodont ızgarası. Karar 2'nin tek görünür ifadesi (otoburlar iki kıtada da perissodaktil/artiodaktil). Köprü açıldığında gerçek GABI draması. Bölge 14 apex'i: 70-90 kg pusucu-tırmanıcı metateryan. |
| 13 | **Bölge 14'ün orman fili silindi** | Yerine bağımsız evrimleşmiş **perissodaktil megaherbivor** (1,5-2,5 t, hortumsuz, kavrayan üst dudak). Hortumlu boğazdan (9→15→14) gelebilir — sonraki fazların olayı. |
| 14 | **İnsan katmanı = tür değil, EKOLOJİK OLAY** | Fauna kayıtlarında insan için tür kaydı (konum/tetikleyici/evrim satırı) **açılmıyor**; bulunduğu bölgede diğer türlerin kaydına bir **baskı kalemi** olarak giriyor. İnsanın kendi evrimi ve göçü `resources/insan_oncesi_ve_fiziksel_tipler.md`'nin işi. Gerekçe: insan göçünü iklim kapıları değil kültür/teknoloji yönetiyor, aynı kural kitabına sokulamaz. Başlangıç: **Bölge 10, ~2 My (Faz 7)** |

---

## COĞRAFİ KAPI SİSTEMİ

Dünya, biyocoğrafyanın klasik üçlüsünü barındırıyor (Simpson):

| Geçiş | Tip | Ne geçer |
|---|---|---|
| **Bölge 2 ↔ 13** kuzeybatı köprüsü | Filtre köprü, **periyodik** | Sadece buzul maksimumunda açık. Filtre **"soğuk" değil "soğuk-NEMLİ"** — köprü alçak, sisli, ağaçsız, tuzlu-bataklık sahanlık. Kuru step uzmanları da geçemez (yünlü gergedan Beringia'yı geçemedi, mamut geçti). Tropikal tür ASLA kullanamaz. |
| **Bölge 9 ↔ 15** güney boğazı | **Sweepstakes** rotası, hep açık | Yüzücüler, sal sürüklenenler, uçanlar. Sonuç rastgele ve **asimetrik** — A→B ile B→A eşit olmak zorunda değil. |
| **Bölge 10** iç kuru vadi | Filtre koridor (kıta içi) | Kuru-step toleransı olan geçer, orman türü geçemez. Bölge 9'u yarı-izole tutan şey bu. |
| **Bölge 12** iç çöl | Filtre koridor (Küçük Kıta içi) | Aynı mantık, daha sert. Yerli faunası yok denecek kadar az; asıl işlevi kimin GEÇEMEDİĞİNİ belirlemek. |
| **Bölge 16** volkanik ada | Kapalı | Sadece uçan/yüzen. Girene ada kuralı: büyük cüceleşir, küçük devleşir. |

**İKİ AYRI DEĞİŞİM SİSTEMİ (kesişmiyorlar):**

| | Su kapısı (9↔15) | Kara köprüsü (2↔13) |
|---|---|---|
| Büyük memeli | KAPALI | AÇIK (soğuğa dayanıklıysa) |
| Timsah / ektoterm | AÇIK (rutin) | KAPALI (mutlak — köprü sadece buzulda açık) |

Ayrıca Bölge 12 çölü **ters filtre**: memeli için elek, sürüngen için otoyol.

**İKİ SAAT, ZIT FAZDA (Bölüm 4):**

| | Kara köprüsü (2↔13) | Çöl kapısı (Bölge 12) |
|---|---|---|
| Periyot | ~100 kyr (eksantriklik) | ~21 kyr (presesyon) |
| Buzulda | **AÇIK** | KAPALI |
| Buzularasında | KAPALI | **AÇIK** |

İkisi neredeyse hiç aynı anda açık değil → göçmen buzulda gelir, Bölge 13'te birikir, buzularasında (evinden kopmuş halde) güneye akar.

**KİLİTLİ PARAMETRELER:** Köprü eşiği **−100 m**, tek nabız **~15.000 yıl**, boğaz eşiği **−200 m**, boğaz akıntısı **çift yönlü/mevsimsel** (asimetri arz farkından gelir: Bölge 15 verimli ve kalabalık, Bölge 9 çorak).

**ONAYLI KOMŞULUKLAR:** 2↔3 var · **2↔5 YOK** (arada Bölge 3) · 6↔7 sadece dar kıyı geçidi · 8↔9 var (filtre: nem) · **13↔14 YOK** (Bölge 12 ayırıyor) · **11↔14 VAR** — duvarın batı ucunda ~90 km kıyı koridoru (3/5/7 delta yapısı). **Fiziksel olarak AÇIK, K1 ile KAPALI:** 200-400 mm → 1.500-3.000 mm, dünyanın en büyük tek adımlık nem sıçraması (`denetim-11-14-kapisi.md`).

## DAĞ YÜKSEKLİKLERİ VE GEÇİTLER (kritik)

`resources/insan_oncesi_ve_fiziksel_tipler.md` dosyasından geldi; Bölüm 4'ün matrisini üç yerde bozdu. Tam analiz: `cografya-guncellemesi-dag-ve-gecitler.md`.

| Sınır | Yükseklik | Geçit | Sonuç |
|---|---|---|---|
| **5 ↔ 7** | 7.000-8.000 m | duvar geçitsiz **AMA** | ✅ **AÇIK — 3/5/7 DELTA KORİDORU üzerinden.** Duvar batı ucunda bitiyor, orada alçak/nehirli filtresiz koridor. Akış kanalize |
| **3 ↔ 7** | — | delta koridoru | ✅ **YENİ KOMŞULUK** — üçü düğümde buluşuyor |
| **3 ↔ 5** | 6.000-8.000 m | var, segmentli + delta | Filtre (yükseklik), ama delta ucundan da bağlı |
| **12 ↔ 15** | 6.000-7.000 m | — | **GEÇİLEMEZ.** Çöl pompası 15'e dokunmuyor |
| 12 ↔ 14 | 5.000 m | küçük kütle | Çift kilit (dağ + çöl) |
| 10 çevresi | 3.300 m çift sıra | vadi | Doğrulandı |
| 11/12/13 | 3.000-4.000 m | — | Doğrulandı |
| 1 ↔ 4 | 2.500-4.000 m | — | Doğrulandı |
| 15 ↔ 9 hattı | 2.500 m | — | — |
| **5 ↔ 6** | **1.000 m yuvarlak** | aşınmış | **Kıtanın en geçirgen sınırı** |
| 1/2 içi | 1.000-2.000 m | yuvarlak | — |
| 8 ↔ 9 | 900-1.000 m tepe | — | Fiziksel engel zayıf, **asıl filtre nem** ✓ |

**3/5/7 DELTA DÜĞÜMÜ = KITANIN KALBİ.** Kuzeyi Bölge 5, batısı Bölge 3, doğusu Bölge 7. İki dağ duvarının (3/5 ve 5/7) batı ucunda bittiği alçak nehir koridoru. Filtresiz ama dar → kanalize akış. Dünyanın 1., 2. ve 4. enerji bölgeleri burada buluşuyor. İnsan dosyasındaki "delta düğümü" ile aynı yer; en yüksek karışım noktası.

**İKİ KUZEY–GÜNEY ROTASI:**
- **Ana:** `Bölge 5 → [DELTA KORİDORU] → Bölge 7` (ve → Bölge 3). Step/ova formlarını taşır
- **İkincil:** `Bölge 5 → [1.000 m] → Bölge 6 → [dar kıyı geçidi] → Bölge 7`. Nemli-soğuk kıyı formlarını taşır

**BÖLGE 16 = KITA PARÇASI**, volkanik okyanus adası değil. Ayrılık anında (50-80 My) üzerinde fauna vardı → **relikt fauna / yaşayan müze** (Madagaskar-Yeni Zelanda modeli), sadece sürüklenenler değil.

**BOĞAZLAR (kaynakla doğrulandı):** 9'daki boğaz = derin **yitim hattı**, sürekli açık, kara faunasını hiç bağlamıyor ✓ · 2↔13 = **sığ kıta sahanlığı**, buzulda köprü, şu an (buzularası) açık su ✓

**İKİ DÖNÜŞÜM ODASI:** Bölge 3 (kuru step → nemli ova; köprüye *girmek* için) ve Bölge 13 (soğuk-nemli göçmen → Akdeniz formu; güneye *inmek* için). Köprüyü kullanan her tür ikisinden de geçer → Bölge 14'e ulaşan tür, yola çıkandan ≥3 evrim katmanı uzakta.

**Dağlar çift işlevli:** Bölge 5/7 duvarı bir ova hayvanı için mutlak bariyer, ama bir dağ türü için kuzey-güney otoyolu. Aynı çizgi birine duvar, birine yol. Heightmap tam da bunun için kullanılır.

**Buzul saati:** Milankovitch (100k eksantriklik + 41k eğiklik + 23k presesyon).

- Buzul maksimumu → deniz seviyesi düşer, köprü AÇILIR, kuşaklar güneye kayar, orman parçalanıp refugia'ya çekilir, step genişler.
- Buzularası → köprü KAPANIR, orman geri yayılır, refugia'da ayrışmış popülasyonlar artık farklı türler olarak yeniden buluşur.

Fazların "ne zaman"ı uydurulmaz, gökmekaniği verir.

---

## KÜÇÜK KITA'NIN SOY YAPISI (kesinleşti)

| Kademe | Küçük Kıta | Büyük Kıta |
|---|---|---|
| Otobur | Bağımsız **perissodaktil + artiodaktil** | Perissodaktil + artiodaktil |
| Kemirgen | **Caviomorph ızgarası** (büyük gövdeli) | Sciuromorph/myomorph |
| **Yırtıcı** | **METATERYAN** (sparassodont) — Karar 12 | Plasental etobur |
| Primat | **Platirin paraleli** — Karar 9 | Katarrin ızgarası |
| Uçamayan avcı kuş | **Phorusrhacid** | **Bathornithid** (*Bathornis* — Büyük Kıta **yerlisi**, göçmen değil) |

**Ektoterm kuralı (Bölüm 6'ya ek):** EE düşükse yırtıcı kademesi ektoterme kayar — ektotermin bakım maliyeti aynı kütledeki endotermin ~onda biri, yani aynı av havuzundan ~10 kat fazla biyokütle taşır. Bölge 12 (EE 1,5) ve 16 (EE 4) bu yüzden sürüngen-dominant.

## İKİ SOY HATTI (verideki gizli yapı)

Mevcut envanterde farkında olmadan kurulmuş bir GABI senaryosu var:

Bölge 9'un faunası tamamen Güney Amerika kokulu (Toxodon, Palaeolama, Protocyon, Arctotherium, Prodolichotis, Lycalopex). Bölge 2'de de bir notoungulate var (Pachyrukhos) ve Bathornis. Bunlar Büyük Kıta'nın yerli hattı değil — **Küçük Kıta stoğu**. Yani Bölge 9 (boğazdan sızmış) ve Bölge 2 (köprüden geçmiş) iki temas noktası. Simülasyonun bel kemiği bu olabilir.

---

## KAYNAK DOSYALAR

Hepsi `resources/` klasöründe:

| Dosya | Ne |
|---|---|
| `resources/gocler-oncesi-durum.md` | Her bölgenin göç öncesi (izole gelişim sonu) fauna envanteri, yöntem ilkeleri, bilinen kısıtlar |
| `resources/Regional_Encyclopedia_EN.md` | 16 bölgenin iklim/arazi/bitki örtüsü künyesi |
| `resources/REGION MAP.png` | Numaralı bölge sınırları — komşuluk matrisinin kaynağı |
| `resources/Heightmap-Rough.png` | Yükseklik (beyaz = yüksek). **Deniz tamamen siyah → sahanlık derinliği okunamıyor**, o yüzden köprü/boğaz eşikleri parametre olarak seçildi |
| `resources/Boş Map.png` | Fiziksel harita — kıyı, dağ, orman, nehir, göl |
| `resources/insan_oncesi_ve_fiziksel_tipler.md` | **Jeolojik/tektonik zemin (dağ yaşları ve YÜKSEKLİKLERİ, geçit durumları, boğaz tipleri), fauna zemini kuralları, insan göç ağacı, 16 bölgenin fiziksel antropoloji profilleri.** Fauna için kritik bölüm: §1 Jeolojik Zemin ve §2 Fauna Zemini |

**Heightmap'in bekleyen iki işi:** (1) refugia konumlarının çıkarılması, (2) 5↔7 duvarındaki geçitlerin yüksekliği.

---

## KAYNAKLARDAKİ BİLİNEN ÇELİŞKİLER

- **Bölge 5 bitki örtüsü:** Ansiklopedi "tallgrass steppe" diyor. ESKİ/YANLIŞ. Doğrusu kısa/orta boy step (`gocler-oncesi` bunu düzeltmiş, Ansiklopedi güncellenmemiş).
- **Heightmap denizi tamamen siyah:** kıta sahanlığı derinliği okunamıyor. Deniz seviyesi 120 m düştüğünde köprünün tam nerede/ne kadar geniş açıldığı haritadan HESAPLANAMAZ — varsayım olarak sabitlenmeli.
- **Boş bölgeler:** 11, 12, 13, 15, 16 için hiç yerli fauna yok. 14 sadece onaylanmamış taslak. Bölge 4'ün büyük kuşu belirsiz (Plotopterid önerildi, kesinleşmedi).

## BÖLÜM 6'NIN AÇTIĞI DÜZELTME LİSTESİ (öncelik sırası)

Enerji denetimi mevcut envanterde üç somut sorun buldu:

| # | Bölge | Sorun |
|---|---|---|
| 1 | **5** | EE 100 (dünyanın %40'ı) ama sadece **2 büyük otobur**. Ciddi az dolu — kaynak olduğu kadar **hedef** de |
| 2 | **1** | **Sarkastodon avsız.** 200-600 kg, avı >90-270 kg olmalı; bölgenin tek otoburu 10-15 kg Leptomeryx. Büyük otobur gelmezse Sarkastodon var olamaz |
| 3 | **14** | ***Machairodus kabir* geçersiz** — hem kütle (EE 5'te 400 kg apex barınmaz) hem vücut planı (koşucu, kapalı ormana uymaz). Doğrusu 60-90 kg pusucu-tırmanıcı |
| 4 | 7, 15 | EE 40 ve 21 — kapasite yüksek, envanter ince (15'in envanteri hiç yok) |
| 5 | 11, 12, 13, 16 | Envanter yok, ama EE düşük → az tür yeter |

**Enerji Endeksi (EE) tablosu tam haliyle Bölüm 6.2'de.** Kısa hali: 5→100, 7→40, 15→21, 3/8/2→13, 1/13→10, 11/10/6/14→5, 4/16→4, 9→2, 12→1,5.

---

## ÇALIŞMA TARZI

Kullanıcının baştan beri tercih ettiği tarz: **yavaş, sıra sıra, bir konuyu bitirmeden diğerine geçmemek.** Önceki göç denemesi tam da bu ihlal edildiği için başarısız oldu (6 faz + HTML harita toplu üretildi, kullanıcı "aklıma yatmadı" dedi).

- Toplu üretme. Bölüm bölüm sun, onay al, sonra ilerle.
- Onaylanmamış şeyi "karar verilmiş" gibi kullanma.
- Kararlar netleşmeden koda geçme.

---

## YOL HARİTASI

1. **Göç kural kitabı** ← ŞU AN BURADAYIZ
   1. ✅ Kim göç eder — `kural-kitabi-01-kim-goc-eder.md`
   2. ✅ Neden göç eder — `kural-kitabi-02-neden-goc-eder.md`
   3. ✅ Nasıl ve ne hızda gider — `kural-kitabi-03-nasil-ve-ne-hizda-gider.md`
   4. ✅ Nereden geçebilir — `kural-kitabi-04-nereden-gecebilir.md` *(3 parametre + 5 komşuluk onaylandı)*
   5. ✅ Vardıktan sonra ne olur — `kural-kitabi-05-vardiktan-sonra-ne-olur.md`
   6. ✅ Besin zinciri denetimi — `kural-kitabi-06-besin-zinciri-denetimi.md`
   - Ek: `fauna-ekleri-primatlar-ve-sürüngenler.md` (6 primat, 4 sürüngen, Karar 6-9)

   **KURAL KİTABI TAMAMLANDI.**

2. ✅ **Coğrafi geçirgenlik matrisi** — Bölüm 4 + `cografya-guncellemesi-dag-ve-gecitler.md`. Yükseklikler ve geçitler kaynak belgeden geldi. Kalan: refugia konumları (heightmap'ten)
3. ✅ **Faz takvimi** — `faz-takvimi.md`. 12 faz, üç perde, gerçek Plio-Pleyistosen kronolojisine oturtuldu
4. ✅ **Boşlukları kapat — TAMAMLANDI.** 16 bölgenin tamamı kapalı.
   - `fauna-kucuk-kita-atasal-stok.md` — Bölge 11, 12, 13, 15, 16 sıfırdan + Bölge 7'nin 2 eksiği
   - `fauna-duzeltmeleri-bolum6-sonrasi.md` — Bölge 5, 1, 14
   - `fauna-son-kalemler.md` — Bölge 4'ün kuşu, Bölge 2/3 denetimi, **taban katman tablosu (16×5)**, Bölge 16 primatı
   - `kararlar-10-13.md` — Karar 10-13
5. ✅ **Faz faz simülasyon** — TAMAMLANDI (12 faz)
   - ✅ **Faz 1** — `faz-01.md` (−4,00 → −3,67 My). 3 olay, 8 tür evrim aldı, 60+ tür duraklamada
   - ✅ **Faz 2** — `faz-02.md` (−3,67 → −3,34 My). 6 olay, 9 tür evrim aldı. Bölge 3 tıkaç oluyor
   - ✅ **Faz 3** — `faz-03.md` (−3,34 → −3,01 My). 7 olay, 10 tür. Bölge 3 ayrıştı, Bölge 6 tamamlandı
   - ✅ **Faz 4** — `faz-04.md` (−3,01 → −2,68 My). **PERDE I KAPANDI.** T1 ilk kez gerçek. İlk yerel yok oluş, ilk refugia, *Homotherium*'un dönüşü. Dosyada **Perde I kapanış değerlendirmesi** var
   - ✅ **Faz 5** — `faz-05.md` (−2,68 → −2,35 My). **PERDE II AÇILDI** (NHG ~2,7 My, 41 kyr ritmi). **İLK KITALARARASI TEMAS** — köprüden değil, hortumlu yüzerek (K3). Kolonizasyon tuttu**ma**dı
   - ✅ **Faz 6** — `faz-06.md` (−2,35 → −2,02 My). Köprü sorusu **temelli kapandı** (§1). Başarısız koloniler **üst üste bindi**. *Stegodon* 8→7→**16**: beş fazlık ada müzesi kırıldı, **cüce hortumlu**. 41 kyr rejiminin ürünü: **esneklik**
   - ✅ **Faz 7** — `faz-07.md` (−2,02 → −1,69 My). *Stegodon* zinciri tamamlandı: *Megantereon* sürgün, *Pachycrocuta* büyüdü, *Huracan* 8→7. Bölge 8 kapan değil **tek kapılı odaymış**. Bölge 16'da bir otobur **hiçbir şey yemeden iki türü yarıya indirdi**. **Karar 14: insan katmanı**
   - ✅ **Faz 8** — `faz-08.md` (−1,69 → −1,36 My). **SU PERDESİ KAPANDI** (dosyada Perde II/su kapanış değerlendirmesi var). 🔴 **İLK KALICI KITALARARASI YERLEŞİM** — 9↓15 boğazından sal ile gece primatı (15→9), ve **simülasyonun ilk gerçek türleşme sayaçı** (1/3). 16-C söndü (hiperpredasyon). Bölge 8→7 gradyanı kapandı
   - ✅ **Faz 9** — `faz-09.md` (−1,36 → −1,03 My). 🔴 **KARA KÖPRÜSÜ AÇILDI** (2,64 My sonra) + MPT başladı. Üç tür geçti (*Chasmaporthetes*, mamut, *Euceratherium*) — hepsi kuzeyden; asimetri üstünlükten değil **kapının kendi fiziğinden**. Mamut dört fazlık sıfırdan sonra **ilk evrim satırını** aldı. 🔴 **SÜRÜ ŞOKU**: Küçük Kıta’da 4 My’dır sürü avcısı yok
   - ✅ **Faz 10** — `faz-10.md` (−1,03 → −0,70 My). **PERDE II KAPANDI** (dosyada kapanış değerlendirmesi var). Bekleme odası **ateşlendi** → `13→11`, Küçük Kıta’nın ikinci bölgesi düştü. Köprü genişledi (15 m) → ikinci dalga: *Homotherium*, dev leporid, Bölge 3 atı. 🔴 **SİMÜLASYONUN İLK TÜRLEŞMESİ** (Bölge 9 gece primatı, 3/3) — ve onu buzullar değil **bir piyango bileti** yaptı
   - ✅ **Faz 11** — `faz-11.md` (−0,70 → −0,37 My). **PERDE III AÇILDI** (100 kyr, buzul çevrimin %85-90’ı). 🔴 **TÜRLEŞME PATLAMASI** — ama sayaç **nesille** işliyor, patlama **boy sınıfına göre asimetrik** (5 yeni tür, hepsi <15 kg; megafauna hiç bölünmedi). Bölge 5 ilk kez **kendi içinden** tür üretti (*Palaeocastor* üçe — K4 engelken **motor** oldu). Köprüyü, onu eleyen özelliğin kendisi olan hayvan geçti (bataklık geyiği). 2 yok oluş: 11-E, 13-C
   - ✅ **Faz 12** — `faz-12.md` (−0,37 My → bugün). 🔒 **SİMÜLASYON KAPANDI.** Köprünün son nabzı ~15 kyr önce kapandı; üç doğrulama noktası da tuttu. Son göçmen (*Eomellivora*) **yarım kalmış uyarlanmayla** kaldı. Bölge 9 ikinci kez bölündü — **türleşme merkezi dünyanın en fakir bölgesi çıktı**. 11-D söndü (beşinci yok oluş). Dosyada **bölge bölge son envanter** + **kapanış değerlendirmesi** + **veri modeli gereksinimleri** var

   **YOL HARİTASI ADIM 5 TAMAMLANDI.** 12 faz · 4 My · ~65 tür · **8 yeni tür** · **5 yok oluş** · net +3

   **FAZ YAZIM KURALI:** Her faz (a) önceki fazın "izlenmesi gerekenler" listesinden başlar, (b) sonunda **genel değerlendirme** yapar, (c) bir sonraki faz için izleme listesi bırakır. Faz dosyaları birbirinin üstüne kurulur, bağımsız değildir.

   **Kural kitabına faz sırasında eklenenler:**
   - **Faz 2** → Bölüm 5'e *kaynak-kuyu popülasyonları evrimleşmez* · Bölüm 6'ya *D1'in 4. ekseni: avın farklı parçası* · Bölüm 1'e *yırtıcı sistemi kuralı yerleşik faunayı öngörür, kapı komşusunda geçici fazlalık normaldir*
   - **Faz 3** → Bölüm 6'ya *D5 tutabilirlik denetimi* (av havuzu yetse de avını tutamayan yırtıcı yaşayamaz; belirleyici: sosyal yapı, yeme hızı, örtü) · Bölüm 1'e *D-skoru hayatta kalma şansı değildir — "endemikleşir" hücresi bir zırh olabilir* · Bölüm 5'e *gevşemiş seçilim: işlev kaybı → yeniden kullanım → körelme (3-5 faz)*
   - **Faz 4** → Bölüm 5'e *dışlanma geri döndürülebilir* (dışlanan tür başka bölgede dışlanma sebebini ortadan kaldıran uyarlanma geliştirirse döner; hem tür hem hedef değişmeli) · **Bölüm 5.12'nin açık kalemi kapandı — TÜR BÖLÜNMESİ EŞİĞİ: 3 faz kesintisiz izolasyon = ayrı tür, 2 faz = alt tür, 1 faz = yerel form. İzolasyon kırılırsa sayaç sıfırlanır**

   - **Faz 5** → Bölüm 3'e **M5, nabızlı yayılım** (tür girer, çevrimin diğer yarısında çekilir, her çevrimde tekrarlar; yerleşik sayılmaz, hedefte hiç ayrışamaz. Sadece güçlü periyodik salınımlı bölgeler: **Bölge 4**, **Bölge 12**)

   - **Faz 12** → 🔒 **DÜZELTME — CLAUDE.md’nin “iki soy hattı” notu:** Bölge 9 = boğazdan sızıntı ✅ (mekanizması Faz 8’de canlı gözlendi), ama **Bölge 2’nin *Pachyrukhos*’u köprüden GELMİŞ OLAMAZ** — köprü ilk kez Faz 9’da açıldı ve %100 tek yönlü (kuzey→güney). Doğru açıklama **VİKARYANS**: kıtalar 50-80 My önce ayrıldı, hat ayrılık anında her iki parçada da vardı. *Bathornis* için aynı sonuç zaten alınmıştı; Bölge 16 da aynı jeolojik olayın ürünü. **Üç bölge, tek olay.**

   - **Faz 11** → Bölüm 5.12’ye **düzeltme: türleşme sayacı YILLA değil NESİLLE işler** (eşik ~20.000-30.000 nesil kesintisiz izolasyon; “3 faz” kuralı 41 kyr rejimine ait kaba yaklaşımdı. **<1 kg: 80.000 nesil/buzul → tür · 10-50 kg: eşikte · >1 t: 3-4.000 nesil → sadece yerel form.** Perde III patlaması boy sınıfına göre asimetrik: tür sayısı artar, **manzaranın silueti değişmez**) · Bölüm 3’e **bir cephe, üreyebildiği arazide ilerler** (bireyin yürüyebilmesi cephenin ilerlemesi değildir → **köprünün nem filtresi hiçbir zaman tamamen kalkmaz**; merkezi kurusa da iki eşiği kalıcı ıslak) · Bölüm 5.6’ya **düzeltme: tabana dayanan türün ÜÇ seçeneği var — diren, sön, GİT** (üçüncüsü komşuda boşalmış kademe varsa; **bir bölgedeki yok oluş komşudaki bir türü kurtarabilir**)

   - **Faz 10** → Bölüm 5.6’ya **kademe düşüşünün bir TABANI var, ve taban başka bir türdür** (yerli sonsuza kadar geri çekilemez; geri çekilme yolu başka bir yerli tarafından tıkanır → ya diren ya sön, ve tabandaki tür de riske girer) · Bölüm 4.3’e **dönüşüm odaları ZİNCİRLİDİR** (bir oda türü yalnızca **bir sonraki** bölgeye hazırlar; Küçük Kıta zinciri 3 → 13 → 11 → 14 → 15 = **dört oda** *(Faz 10'da beş yazılmıştı, düzeltildi)*, her biri 1-2 faz. 🔒 **Bölge 14 ve 15’e kara yoluyla ulaşılamadı — sebebi mesafe değil, `11↔14`’teki YAĞMUR DUVARI** (kapı açık; K1+K2+D5 kapalı). Tek başarılı yol 9↓15 boğazı) · Bölüm 4’e **basınç ile izin BAĞIMSIZDIR** (kapıyı açan koşul kimin geçeceğini belirler ama kimin **itildiğini** belirlemez; göç ancak itme + izin üst üste geldiğinde olur, biri eksikse tür yerinde kalıp **evrimleşir**)

   - **Faz 9** → Bölüm 4.2’ye **köprünün filtre sertliği deniz seviyesiyle TERS orantılı** (5 m eşik üstü = ıslak tuzlu bataklık = en sert; 30 m = geniş, drenajlı, otlaklı = en gevşek. **Faz 9, 10 ve 11-12’de farklı fauna geçer**; kuru otlak türleri ancak Faz 11’de) · Bölüm 5’e **kapı tipi değişince kuyu yerleşiğe döner ve evrim sayacı o an başlar** (kaynak-kuyu evrimsizliği popülasyonun değil **kapının** özelliği) · Bölüm 5.6’ya **yerli kaybı bir EKSEN meselesidir** (“birlikte evrimleşmemiş olmak” = belirli bir eksende hiç karşılaşmamış olmak; savunma çoğu zaman **başka bir eksende** bulunur → sonuç yok oluş değil **kademe düşüşü**)

   - **Faz 8** → Bölüm 6’ya **düzeltme: EE KAPASİTEYİ ÖLÇER, ÇEŞİTLİLİĞİ DEĞİL** (tür/EE ancak benzer heterojenlikteki bölgeler arasında karşılaştırılabilir; geniş-düz-tek tip bölgede düşük oran normaldir — **Bölge 5: 0,11 bir açık değil, bir step için doğru değer**. Çeşitliliği habitat heterojenliği, biyokütleyi enerji belirler. Bölüm 6’nın orman paradoksunun diğer yarısı) · Bölüm 5’e **görünür rekabet zinciri** (aşırı büyüme → av savunması bir faz gecikmeli → yırtıcı kaynağını kaybeder → en zayıf alternatife biner → söner. İki tür ortak bir yırtıcı üzerinden birbirini öldürebilir, hiç karşılaşmadan) · **Bölüm 5.12’ye: türleşme sayacı İKİ AYRI kaynaktan beslenir** — iklimsel izolasyon buzul uzunluğuna bağlıdır ve 41 kyr’de sıfırlanır, **coğrafi izolasyon (kalıcı su bariyeri) buzul takvimini dinlemez ve sayacı kesintisiz işletir.** Bir sweepstakes rotası kolonileşmeyi zorlaştırdığı ölçüde türleşmeyi kolaylaştırır

   - **Faz 7** → **Mutlak Kural 6'ya: yırtıcı sistemi kuralı STATİK BİR BÖLGE ETİKETİ DEĞİL** (değişken EE değil **biyokütle**, ve biyokütle faz içinde değişir; megaherbivorunu kaybeden bölge için kural artık daha az yırtıcı öngörür. **Listedeki üç sapmanın — Bölge 3, 5, 8 — üçü de aynı sebepten: liste Faz 0'ın fotoğrafı, yasa değil**) · Bölüm 4.3'e **bekleme odası kendi kendine yeten popülasyon gerektirir** (*bir kuyu taşmaz* — kaynak-kuyu popülasyonu tam güneye akması gereken buzularasında en zayıf. Bekleme odası ancak köprü açıldıktan sonra, **Faz 9'da** ateşlenir)

   - **Faz 6** → Bölüm 4'e **kilitli: kara köprüsü ilk kez FAZ 9'da açılır** (Faz 1-8 boyunca DS hiç −100 m eşiğine ulaşmıyor; takvimin Faz 5-8 nesri geçersiz, Faz 9 satırı geçerli). **Perde II ikiye bölünüyor: su perdesi (5-8), kara perdesi (9-10)** · Bölüm 5'e **deniz aşırı kaynak-kuyu** (koşul: *sönme süresi > varış aralığı* → başarısız kolonizasyon dalgaları örtüşür → kalıcı ama hiçbir zaman bağımsız olmayan popülasyon; yerleşik sayılmaz, ayrışamaz, **sıfır evrim**. M5'ten farkı: M5 tek popülasyonun salınımı, bu tekrarlanan kuruculuk) · Bölüm 5.8'e **ada kuralında son kütleyi EE belirler** (cüceleşme, adanın EE'sinin MVP'yi sağlayan popülasyonu taşıyabildiği kütlede durur — hesaplanabilir; devleşme yönünde de aynı)

   ⚠️ **KARAR 2’Yİ KORUYAN ŞEY KÖPRÜ DEĞİL, KÖPRÜNÜN ARDINDAKİ İÇ DUVARLAR.** Faz 9’da köprü açıldı ve Bölge 11, 12, 14, 15 hâlâ dokunulmadı: Bölge 13’te dönüşüm gerekiyor, `13→14` YOK, `12→15` GEÇİLEMEZ, çöl kapısı göçmenle ters fazda. **Bölge 15 göçmenden dört adım uzakta.**

   ⚠️ **KAPI KOMŞULUĞU ≠ KAPI ERİŞİMİ.** *Stegodon* beş faz Bölge 16'ya gidemedi çünkü yanlış denizin kıyısındaydı (Bölge 8 = doğu okyanusu, Bölge 7 = iç deniz). Bölüm 4'ün geçirgenlik matrisi bunu ölçmüyor. **İç deniz rimi: 2, 7, 13, 15, 16.**

   ⚠️ **DARALMA İLE DOLULUK AYNI ŞEY DEĞİL.** Bölüm 6 denetimi yüzey daralmasıyla değil **tür/EE oranıyla** yapılır. (Bölge 7: 0,23 = dünyanın en boş kapasitesi; Bölge 9: 3,0 = en dolusu.)

   ⚠️ **TÜRLEŞME, BUZULUN VARLIĞINA DEĞİL UZUNLUĞUNA BAĞLI.** 41 kyr rejiminde (Faz 5-8) izolasyon ~20-25 kyr sürüyor ve her çevrimde kırılıyor → sayaç sıfırlanıyor → **tür oluşmuyor**, sadece form ayrışması birikiyor. Gerçek türleşme 100 kyr rejiminde (Faz 11-12, buzullar 70-90 kyr) başlar. Faz takviminin "türleşme patlaması" öngörüsünün mekanizması bu.

   ⚠️ **41 KYR REJİMİ TÜR DEĞİL, ESNEKLİK ÜRETİYOR** (Faz 6 §6). Sekiz çevrim/faz boyunca seçilim belirli bir ortama uyumu değil **ortam değişimine dayanıklılığı** ödüllendiriyor: geniş iklim nişi, esnek diyet, oynak sürü boyu, üremeyi erteleyebilme. Bu Perde III için bir **ön eleme** — Faz 11-12'de türleşecek stok, dar uzmanları elenmiş bir stok olacak.

   **KANITLANMIŞ YAPI (Perde I, 5 kez doğrulandı):** **Nem, bu dünyanın gizli ana filtresi** — sıcaklıktan çok daha fazla tür eliyor. Ve **otobur/etobur farklı filtrelere tabi**: otobur habitatı takip eder (nem filtresi sert), etobur avı takip eder (nem filtresi geçersiz).

   ⚠️ **Bölüm 1'in yırtıcı sistemi LİSTESİ iki kez hatalı çıktı** (Bölge 3 ve 5 "tek dominant" yazıyordu, ikisi de çoklu oldu). Kural doğru, liste yanlış: EE 100'de "düşük biyokütle" koşulu sağlanmıyor; kapı komşusu bölgelerde "yerleşik fauna" varsayımı geçmiyor.
6. **Veri modeli + mobil uygulama** ✅ **TAMAMLANDI.** Gereksinim tablosu `faz-12.md` sonunda (durum alanı, ayrılma düğümü, heterojenlik sınıfı, nesil süresi, faz/kapı alanları). ⚠️ ~780 hücrenin ~90’ı dolu — **seyreklik hata değil, veri**

   **Uygulama:** HTML/CSS/JS, bağımlılıksız, PWA. `baslat.bat` → `http://localhost:8777`. Telefona tam çevrimdışı PWA olarak kurulu (service worker `goc-sim-v11`, kurulumda tam önbellekleme).
   **GitHub:** private repo olarak push edildi — `github.com/athinker24/goc-ve-evrim-simulasyonu` (main branch, 22.08.2026).
   **Doğrulama:** `python tools/dogrula.py` — tür/görünüm/faz dosyalarının çapraz bütünlüğünü denetler. Her faz dosyasından sonra çalıştırılmalı.
   **Veri doldurma durumu: TAMAMLANDI.** Tüm 12 faz veriye geçti (`data/phases/01.json` … `12.json`). Tür kataloğu 107, görünüm anlığı 159 — **107 türün tamamı en az bir anlığa sahip**, evrim/görünüm eşleşmezliği kapatıldı (22.08.2026 denetimi). `python tools/dogrula.py` temiz.
   **Uygulama denetimi (22.08.2026):** `app.js` baştan sona okunup üç gerçek hata bulunup düzeltildi — tür listesinde faz değiştirince haritaya fırlama, `popstate` hata durumunda geçmiş yazımının kalıcı bozulması, telefon döndürülünce haritanın yeniden ortalanmaması. Ayrıca harita zoom performansı (bölge vurgusu önbellekleme + etkileşimde düşük kalite çizim) ve telefonun geri tuşu (SPA `history.pushState` entegrasyonu) düzeltildi.
   Simülasyonun kapanış bilançosu (kaynak: `faz-12.md`, veriyle yeniden sayıldı): 4 milyon yıl · 16 bölge · **107 tür** · **8 yeni tür** (Proailurus, Leptomeryx, Palaeocastor ×2, dev leporid, Vulpes-13, Bölge 9 primatı ×2) · **5 sönme olayı** — bunların **4'ü tür düzeyinde** (16-C, 11-E, 13-C, 11-D); *Vishnuonyx* yalnızca **B6 kolunu** kaybetti, Bölge 7'de yaşıyor · **net +4 tür** (99 → 103 canlı). **Yol haritası TAMAMLANDI** — proje bu haliyle kapalı, kalan iş varsa yeni bir konu olarak ele alınmalı.
   ⚠️ **İki sayı düzeltildi (denetim, 22.08.2026):** (a) anlatının "~65 tür"ü erken bir tahmindi, katalog **107**; (b) "5 yok oluş" bir **yerel** sönmeyi tür düzeyi yok oluşla aynı kefeye koyuyordu. `sondu` kaydı **bölge düzeyindedir** — tür düzeyi yok oluş, türün *hiçbir* bölgede kalmamasından türetilir. `faz-12.md` zaten "(B6 kolu)" diye niteliyordu; sayı o niteliği yutmuştu.
   ⚠️ Bölge 9'un türleşmesi (`b9-primat`, Faz 10) veride canlı işlendi: `cikis` ile atasal form (`15-primat-gece`) Bölge 9 rosterinden çıktı, `ilk_faz`/`ayrilma_bolgesi` mekanizması `b9-primat`'ı otomatik ekledi. Görünüm anlığı morfolojik olarak aynı kaldı (kimlik değişti, görünüş değişmedi) — `dogrula.py` bunu bir hata olarak görmüyor, kasıtlı.
   ⚠️ **Türleşme ürünlerinin `ilk_faz`'ı sıfır değil.** `vulpes-13` (Faz 12), `dev-leporid-guney`, `palaeocastor-kuzey/guney` (Faz 11) gibi türler erken faz dosyalarında KULLANILAMAZ. `dogrula.py` bunu yakalıyor.
