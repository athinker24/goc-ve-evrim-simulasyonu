# Göç Kural Kitabı — Bölüm 6: Besin Zinciri Denetimi

**Durum:** taslak, onay bekliyor. **Kural kitabının son bölümü.**
**Önkoşul:** Bölüm 1-5
**İşlevi:** Her fazın sonunda çalıştırılacak denetim. Bir bölgenin fauna listesi ne zaman "geçerli" sayılır — ve ne zaman sayılmaz.

---

## 6.0 BU BÖLÜM NEDEN VAR

Bölüm 1-5 türlerin nereye gittiğini ve nasıl değiştiğini üretiyor. Ama hiçbiri şunu sormuyor: **bu bölge bu kadar hayvanı besleyebilir mi?**

Bu soru sorulmazsa simülasyon kaçınılmaz olarak şişer. Her fazda birkaç tür daha gelir, hiçbiri çıkmaz, ve 12 faz sonra her bölgede otuz tür olur — hiçbiri gerçekte yaşayamayacak yoğunlukta. Kullanıcının istediği *"gerçek çalışan sağlam bir besin zinciri"* tam olarak bunun panzehiri.

Bölüm 6 bir üretici değil, bir **denetçi.** Faz sonunda çalışır ve şunları söyler: bu bölge dolu mu, boş mu, aşırı mı dolu; hangi tür burada yaşayamaz; hangi niş açık ve bir sonraki fazın hedefi.

---

## 6.1 ENERJİ ZİNCİRİ — dört adım

Her şey bitkiden çıkan enerjiye bağlı. Zincir şu:

```
NET BİRİNCİL ÜRETİM (NPP)
   ↓ × erişilebilirlik
BÜYÜK OTOBURA AÇIK YEM
   ↓ × alan
BÖLGENİN ENERJİ BÜTÇESİ
   ↓ ~%0,9
YIRTICI KADEMESİNİN TAŞIMA KAPASİTESİ
```

### Adım 1 — NPP, örtü tipine göre

Gerçek dünya değerleri (g kuru madde / m² / yıl):

| Örtü | NPP |
|---|---|
| Tropikal yağmur ormanı | ~2.200 |
| Subtropikal / ılıman yaprak döken orman | ~1.200-1.500 |
| Savan | ~900 |
| Tayga / boreal orman | ~500-1.000 |
| Ilıman çayır / step | ~500-1.000 |
| Akdeniz maki | ~700 |
| Tundra | ~140 |
| Çöl | ~90 |

### Adım 2 — erişilebilirlik: bölümün en önemli tek bulgusu

NPP tek başına yanıltıcı. Kritik bulgu şu:

> **Eşdeğer birincil üretime sahip bir çayır ile bir orman karşılaştırıldığında, toplam otobur tüketimi çayırda yaklaşık BİR BÜYÜKLÜK MERTEBESİ daha yüksek.**
>
> Sebep: orman biyokütlesinin çoğu **odun** — sindirilemez. Ve geri kalanı **yukarıda** — büyük bir otobur için erişilemez.

Bunu bir katsayıya çeviriyorum (tasarım aracı, kalibrasyonu yukarıdaki "bir mertebe" bulgusundan):

| Örtü | Erişilebilirlik |
|---|---|
| Step / çayır | **1,0** (referans) |
| Sıcak step / akasya-dikenlik | 0,9 |
| Savan | 0,8 |
| Orman-step ekotonu | 0,5-0,6 |
| Çöl (seyrek ama erişilebilir) | 0,5 |
| Tundra (düşük ama erişilebilir — yosun, liken, cüce çalı) | 0,6 |
| Akdeniz maki | 0,4-0,6 |
| Subtropikal karışık orman | 0,35-0,4 |
| Tayga (kapalı) | 0,2 |
| **Kapalı tropikal yağmur ormanı** | **0,1** |

### Adım 3 — Enerji Endeksi

**EE = NPP × erişilebilirlik × alan**, Bölge 5 = 100 olacak şekilde normalize.

### Adım 4 — yırtıcı kademesi

> **Carbone & Gittleman kuralı:** 10.000 kg av biyokütlesi, belirli bir etobur türünden **~90 kg** taşır — ve bu **etoburun kendi kütlesinden bağımsızdır.** Etobur sayısı / av üretkenliği, etobur kütlesinin **−0,75** üssüyle ölçekleniyor. Kural üç büyüklük mertebesi boyunca yoğunluğu öngörüyor.

Pratik hali: **bir etobur türünün taşınabilir biyokütlesi ≈ kendi av havuzunun %0,9'u.**

Ve trofik verimlilik: kademeler arası aktarım karada **%1-15, ortalama %10** (suda daha yüksek, %15-20). Bu, üçüncü bir yırtıcı kademesinin karada neden bu kadar nadir olduğunu açıklıyor.

---

## 6.2 ORMAN PARADOKSU — dünyanın haritası değişiyor

Erişilebilirlik katsayısı uygulandığında beklenmedik bir tablo çıkıyor.

### 16 bölgenin enerji bütçesi

| Bölge | Alan (M km²) | Baskın örtü | NPP | Erişil. | **EE (5=100)** |
|---|---|---|---|---|---|
| **5** | 10,40 | Kısa/orta step | 700 | 1,0 | **100** |
| **7** | 5,24 | Subtropikal orman + alüvyal ova | 1400 | 0,4 | **40** |
| **15** | 2,90 | Subtropikal orman + savan + ova | 1500 | 0,35 | **21** |
| 3 | 1,68 | Orman-step ekotonu + çayır | 700 | 0,8 | 13 |
| 8 | 1,75 | Tropikal orman + savan + mangrov | 1800 | 0,3 | 13 |
| 2 | 2,58 | Akdeniz maki + iç step | 600 | 0,6 | 13 |
| 1 | 2,78 | Nemli orman + turba/heath | 900 | 0,3 | 10 |
| 13 | 1,76 | Akdeniz maki + ova | 700 | 0,6 | 10 |
| 11 | 1,11 | Maki + kurak step | 500 | 0,7 | 5 |
| 10 | 1,03 | Sıcak step + akasya | 400 | 0,9 | 5 |
| 6 | 3,10 | Tayga + tundra geçişi | 600 | 0,2 | 5 |
| **14** | 1,68 | **Tropikal yağmur ormanı** | **2200** | **0,1** | **5** |
| 4 | 2,34 | Tundra + seyrek iğne yapraklı | 200 | 0,6 | 4 |
| 16 | 1,01 | Maki + dağ ormanı | 700 | 0,4 | 4 |
| 9 | 2,01 | Çöl + lomas | 120 | 0,5 | 2 |
| 12 | 2,39 | Çöl | 90 | 0,5 | 1,5 |

### Tablonun söylediği üç şey

**1. Bölge 5 tek başına dünyanın büyük-otobur enerjisinin ~%40'ı.**

Toplam endeks ~252; Bölge 5 tek başına 100. Bu, şimdiye kadar dört bölümde ayrı ayrı bulduğumuz her şeyi tek bir sayıya indiriyor:

- Bölüm 1: en geniş yayılım alanı → en iyi dağılımcı
- Bölüm 1: en geniş iklim nişi (Rapoport)
- Bölüm 2: yapısal ihracatçı (T6 yoğunluk taşması)
- Bölüm 3: her deglasiyasyonda zamanlama avantajı (açık arazi)
- Bölüm 4: 3↔5 sınırı kıtanın en geçirgen sınırı
- **Bölüm 6: dünyanın büyük otobur enerjisinin %40'ı burada**

Altı bağımsız sebep, aynı sonuç. Bölge 5'in "projenin merkezi" olması bir tercih değil, **coğrafyanın dayattığı bir şey.**

**2. Bölge 14, dünyanın en yağışlı ve en üretken bölgesi — ve büyük otobur kapasitesi Bölge 6'nın taygasıyla AYNI.**

NPP'si Bölge 5'in üç katı. Erişilebilirliği onda biri. Sonuç: eşit.

> **Bu bir hata değil, gerçek dünyanın kendisi.** Amazon'un megafaunası Serengeti'ninkinin yanında hiç kalır. Orman, biyokütlesini odunda ve yukarıda tutar.

**Ve tasarımı doğruluyor:** Bölge 14'e 20-25 kg'lık ağaçsıl bir primat ve ağaç hyraxı yerleştirilmişti — küçük gövdeli, ağaçsıl. Enerji yapısı tam olarak bunu talep ediyor. Tasarım zaten doğruydu.

⚠️ **Önemli sınırlama:** Bu endeks **büyük otobur kapasitesini** ölçüyor, biyoçeşitliliği değil. Bölge 14 tür sayısı bakımından dünyanın en zengin bölgesi olmaya devam ediyor — sadece o zenginlik küçük gövdeli, ağaçsıl, böcekçil ve kuş kademelerinde. Endeks düşük, çeşitlilik yüksek. İkisi farklı şeyler.

**3. Enerji dağılımı aşırı dengesiz.** İlk üç bölge (5, 7, 15) toplamın **%64'ü.** Son beş bölge (4, 16, 9, 12 ve 14) toplamın **%7'si.** Bu, göç akışının yönünü otomatik belirliyor: enerji yüksek bölgeler ihracatçı, düşük bölgeler ithalatçı. Bölüm 1'in kaynak-kuyu kuralına sayısal temel.

---

## 6.3 ÖLÇEK KURALI — 21,5 kg eşiği

Kullanıcının yöntem ilkelerinden biri "ölçek tutarlılığı"ydı: *"tilki büyüklüğünde bir avcı gazal-boyu bir avı avlayamaz."* Bunun kesin bir sayısal karşılığı var.

> **Carbone eşiği:** Karasal etoburlarda av seçiminde **~21,5 kg** kütlede keskin bir geçiş var.
>
> - **21,5 kg ALTINDA:** avı kendi kütlesinin **<%45'i.** Omurgasız ve küçük omurgalı yiyebilir — ve genelde yer, çünkü omurgasız aşırı bol bir kaynak.
> - **21,5 kg ÜSTÜNDE:** avı kendi kütlesinin **>%45'i OLMAK ZORUNDA.** Omurgasızla beslenmek bu kütlede **enerjetik olarak sürdürülemez.**
>
> Eşiğin üstündeki tüm canid ve felid türleri **saf omurgalı avcısı.** Altındakiler hepçil olabilir ya da hem omurgasız hem omurgalı avlayabilir.
>
> Ve eşik keyfi değil: basit bir enerjetik modelle omurgasız alım hızlarından hesaplanan **maksimum sürdürülebilir kütle 21,5 kg** çıkıyor — yani geçiş noktası teoriden de aynı yerde.

### Denetim kuralı

Her etobur için:

1. Kütlesi 21,5 kg'ın **altında** mı? → Avı <%45'i olmalı. Taban katman (omurgasız, küçük sürüngen) meşru besin. ✓
2. Kütlesi 21,5 kg'ın **üstünde** mi? → Avı **>%45'i olmak zorunda.** Bölgede o boyutta av var mı? **Yoksa bu tür orada yaşayamaz.**

**Bu, envanterin en sık kırılacağı kural olacak.** 200-600 kg'lık bir Sarkastodon, avının **en az 90-270 kg** olmasını gerektiriyor. Bölge 1'in bilinen tek otoburu 10-15 kg'lık *Leptomeryx* — yani **Sarkastodon Leptomeryx ile beslenemez.** `gocler-oncesi-durum.md` zaten "Bölge 1'in büyük otoburu boştu, dışarıdan gelecek" diyor. Bölüm 6 bunu bir tercih olmaktan çıkarıp **zorunluluk** yapıyor: Bölge 1'e büyük otobur gelmezse Sarkastodon orada var olamaz.

---

## 6.4 POPÜLASYON DENETİMİ

Bir tür bölgede "var" sayılabilmesi için yaşayabilir bir popülasyonu olmalı.

```
1. Türün av havuzu biyokütlesi belirlenir
2. Taşınabilir tür biyokütlesi = av havuzu × 0,009
3. Birey sayısı = taşınabilir biyokütle / bireysel kütle
4. Kontrol: birey sayısı ≥ MVP mi?
```

**MVP eşikleri (Bölüm 1'den):** Etkin popülasyon Ne ≥ 100 alt sınır. Gerçek birey sayısı Ne'nin tipik olarak 2-5 katı → **N ≥ 300-500.** Yavaş üreyen büyük memelilerde **N > 1.000.**

**Sonuç:** Büyük bir apex için taşınabilir biyokütle = 1.000 birey × bireysel kütle. 400 kg'lık bir apex için bu **400.000 kg** — ve o da 400.000/0,009 = **44 milyon kg av havuzu** demek.

> Yani: **çok büyük apex'ler sadece çok büyük ve çok verimli bölgelerde olabilir.** Bölge 5, 7, 15 dışında 400 kg üstü bir apex şüpheyle karşılanmalı.

---

## 6.5 NİŞ PAKETLEME — kaç tür sığar

Aynı bölgede kaç yırtıcı bir arada yaşayabilir? Sabit bir üst sınır yok — dünyanın en zengin etobur topluluklarından biri 21 tür barındırıyor. Ama **her ek tür bir bölüşme ekseni harcıyor.**

Bir arada yaşayan etoburlar üç boyutta bölüşüyor: **mekân, zaman, av boyu.** (Bölüm 2, T3 ve Bölüm 5.5'te bu sıra kurulmuştu.)

**Denetim kuralı:** Aynı bölgedeki her etobur çifti için üç ekseni kontrol et. **En az birinde ayrışmalılar.** Üçünde de örtüşüyorlarsa, biri gitmek zorunda (Bölüm 5.6).

Ve Bölüm 1'in "yırtıcı sistemi kuralı" burada sayısal karşılık buluyor: çoklu yırtıcı sistemi ancak **hem yüksek EE hem katmanlı arazi** varsa mümkün. Katmanlı arazi mekân eksenini açar; yüksek EE her türe yeterli av havuzu bırakır. İkisi olmadan tek dominant yırtıcı zorunludur.

**Kontrol:** Bölüm 1'in listesi (çoklu: 7, 8, 14, 15; tek dominant: 3, 4, 5, 6, 9, 10, 11, 12, 16) EE tablosuyla uyumlu mu?
- 7 (EE 40) ve 15 (EE 21) → yüksek enerji + katmanlı. ✓
- 8 (EE 13) → orta enerji ama çok katmanlı (delta, mangrov, orman, savan). ✓ sınırda
- **14 (EE 5) → çoklu yırtıcı listesinde ama enerjisi Bölge 6'nın taygası kadar.** ⚠️ Aşağıda ele alınıyor.
- 5 (EE 100) → en yüksek enerji ama **düz arazi**, mekân ekseni kapalı → tek dominant doğru. ✓ (Mevcut tasarımda ikili dominant var ama dağ/step ayrımıyla — yani mekân ekseni dağlar sayesinde kısmen açık. Sınırda geçerli.)

---

## 6.6 DENETİM LİSTESİ

Her fazın sonunda, her bölge için sırayla:

**A — ENERJİ**
- [ ] A1. Bölgenin EE'si hesaplandı mı? (Örtü faz iklimine göre değişmiş olabilir.)
- [ ] A2. Büyük otobur toplam biyokütlesi EE ile uyumlu mu? (Aşırı doluluk → bir tür çıkmalı. Boşluk → T5 hedefi.)
- [ ] A3. Yırtıcı toplamı ≤ otobur biyokütlesi × 0,009 mu?

**B — ÖLÇEK (21,5 kg)**
- [ ] B1. Her etobur eşiğe göre sınıflandı mı?
- [ ] B2. Eşik üstündekilerin her biri için, bölgede kütlesinin >%45'i olan bir av var mı?
- [ ] B3. Eşik altındakiler taban katmandan besleniyor mu? (Taban katman seviyesi tanımlı mı?)

**C — POPÜLASYON**
- [ ] C1. Her tür için birey sayısı hesaplandı mı?
- [ ] C2. Her tür MVP eşiğini geçiyor mu? (N ≥ 300-500; yavaş üreyende >1.000)
- [ ] C3. Eşiği geçemeyen tür → **bölgeden silinir** ya da "marjinal/geçici" işaretlenir (Bölüm 1'in D-yüksek/E-düşük profili)

**D — NİŞ**
- [ ] D1. Her etobur çifti mekân/zaman/av-boyu eksenlerinden en az birinde ayrışıyor mu?
- [ ] D2. Çoklu yırtıcı sistemi varsa, EE ve arazi katmanlılığı bunu destekliyor mu?
- [ ] D3. Boş kademe varsa gerekçesi yazıldı mı? (Bölüm 1'in "kasıtlı boşluk" kavramı)

**E — TARİHSEL TUTARLILIK**
- [ ] E1. Her türün oraya nasıl geldiği kayıtlı mı? (kapı, mod, faz)
- [ ] E2. Göç etmeyen her tür, Bölüm 2.4'ün beş sebebinden biriyle işaretli mi?
- [ ] E3. Bu faz sıfır evrim üreten türler var mı? (Olmalı — Bölüm 5.0, duraklama normdur)

---

## 6.7 UYGULAMALI DENETİM

Sistemi iki uç bölgeye uyguluyorum. **Bunlar gerçek bulgular** — sonraki adımlarda düzeltilmesi gerekiyor.

### Bölge 5 — EE 100, dünyanın en zengin bölgesi

**Mevcut fauna:** Palaeocastor (küçük otobur), Tossunnoria + at (büyük otobur), Zodiolestes (küçük etobur), Lynx issiodorensis + Panthera blytheae (ikili dominant), hibrit büyük kuş.

| Denetim | Sonuç |
|---|---|
| B — Zodiolestes | Eşik altı, Palaeocastor uzmanı + taban katman. ✓ |
| B — Lynx issiodorensis (~30-40 kg) | Eşik üstü → av >%45 = >13-18 kg gerekli. Tossunnoria ve genç at bu aralıkta. ✓ |
| B — Panthera blytheae (~30-50 kg) | Aynı kütle sınıfı, aynı av havuzu. **D1 riski.** Mevcut tasarım mekân ekseniyle ayırıyor (step tabanı / dağlık kesim). Bölüm 5.5'e göre mekân **en son denenen** eksen — yani bu ayrışma kırılgan. ⚠️ Sınırda geçerli, izlenmeli. |
| **A2 — büyük otobur doluluğu** | ❌ **BAŞARISIZ.** 10,4 milyon km², dünyanın büyük-otobur enerjisinin %40'ı — ve sadece **iki** büyük otobur türü var. Bu bölge çok daha fazlasını taşır. |

> **Bulgu: Bölge 5 enerjisine göre ciddi biçimde AZ DOLU.** Ansiklopedi zaten "deve-benzeri" den bahsediyor. Gerçek stepler at, bizon, saiga, deve, geyik gibi 5-8 büyük otobur taşır.
>
> **Sonuç:** Bölge 5, göç simülasyonunun sadece kaynağı değil, aynı zamanda **ilk hedeflerinden biri.** Boş büyük-otobur nişleri var ve bunlar T5 (ekolojik fırsat) çekim noktaları. Bu, "en güçlü bölge sadece ihraç eder" beklentisini kırıyor — ithal de eder.

### Bölge 14 — EE 5, en yağışlı ama en düşük kapasiteli

**Mevcut (onaylanmamış) paket:** ağaç hyraxı, orman fili, genet, *Machairodus kabir*, dev atelid primat, iki büyük kuş.

| Denetim | Sonuç |
|---|---|
| A1 — EE 5 | Bölge 6'nın taygasıyla aynı. Kapalı orman erişilebilirliği 0,1. |
| D2 — "çoklu yırtıcı bölgesi" | ⚠️ Bölüm 1 bu bölgeyi çoklu yırtıcı listesine koymuş. Arazi katmanlı ✓ ama enerji çok düşük. **Sınırda.** İki yırtıcı olabilir ama ikisi de küçük olmalı. |
| **B2/C2 — *Machairodus kabir*** | ❌ **BAŞARISIZ, iki ayrı sebepten.** |

> **Bulgu 1 — kütle:** *Machairodus kabir* bilinen en büyük machairodontlardan biri, ~350-500 kg. Eşik üstü olduğu için avının **>160-225 kg** olması gerekiyor. EE 5'lik kapalı bir ormanda o boyutta yeterli av havuzu yok. C2 hesabı: 400 kg × 1.000 birey (yavaş üreyen) = 400.000 kg tür biyokütlesi → 44 milyon kg av havuzu gerekiyor. Bölge 14'ün bütçesi bunu vermiyor.
>
> **Bulgu 2 — vücut planı:** Machairodus koşucu, açık arazi avcısıydı. Kapalı yağmur ormanı ona uygun ortam değil. Bu sadece ölçek değil, **fonksiyon-önce tasarım** ihlali (CLAUDE.md mutlak kural 2).
>
> **Düzeltme yönü:** Kapalı tropikal ormanın doğru apex'i **60-90 kg aralığında, pusucu, tırmanabilen** bir avcıdır — gerçek dünyada leopar/jaguar ölçeği, aslan ölçeği değil. `gocler-oncesi-durum.md` zaten Bölge 14'ün paketini "hızlı paket, kullanıcı onaylamadı" diye işaretlemiş. Bu bölüm o şüpheyi doğruluyor ve yönü veriyor.

**Ve orman fili sorusu:** Orman fili (Elephas recki benzeri) da önerilmişti. EE 5'te bir fil sürüsü barınabilir mi? Filler otobur, yani yırtıcı hesabına girmiyorlar — doğrudan yem bütçesinden yiyorlar. Kapalı ormanda erişilebilirlik düşük ama filler **ağaç deviren ve dal kıran** hayvanlar; erişilemez biyokütleyi kendileri erişilebilir yapıyorlar. Yani fil, erişilebilirlik katsayısını kendi lehine değiştiren bir istisna. ✓ **Geçerli** — ama düşük yoğunlukta.

---

## 6.8 BÖLÜM 6'NIN ÜRETTİĞİ YAPISAL SONUÇLAR

1. **Bölge 5, dünyanın büyük-otobur enerjisinin ~%40'ı.** Altı bağımsız bölümün bulgusu tek sayıda birleşiyor. Merkeziyeti tasarım tercihi değil, coğrafyanın dayatması.
2. **Orman paradoksu.** Bölge 14 en yağışlı ve en üretken bölge, ama büyük otobur kapasitesi Bölge 6'nın taygasıyla eşit. Odun sindirilemez, yapraklar yukarıda. Amazon-Serengeti karşıtlığının aynısı.
3. **Enerji dağılımı aşırı dengesiz.** İlk üç bölge toplamın %64'ü, son beş bölge %7'si. Göç akışının yönünü bu belirliyor.
4. **21,5 kg eşiği ölçek tutarlılığına kesin sayı veriyor.** Üstündeki her etobur, kütlesinin >%45'i bir av bulmak zorunda. Envanterin en sık kırılacağı kural bu.
5. **Sarkastodon şu an geçersiz.** Bölge 1'in tek otoburu 10-15 kg; 200-600 kg'lık bir creodont 90-270 kg av gerektiriyor. Bölge 1'e büyük otobur gelmezse Sarkastodon var olamaz. Bu artık bir tercih değil, **zorunluluk.**
6. **Bölge 5 az dolu.** En zengin bölge, sadece iki büyük otobur türüyle. **Kaynak olduğu kadar hedef de.** "En güçlü bölge sadece ihraç eder" beklentisi yanlış.
7. **Machairodus kabir Bölge 14 için geçersiz** — hem kütle hem vücut planı. Doğru apex 60-90 kg pusucu-tırmanıcı.
8. **Çok büyük apex sadece çok büyük bölgede olur.** 400 kg üstü bir apex 44 milyon kg av havuzu gerektiriyor; bu Bölge 5, 7, 15 dışında şüpheli.
9. **Üç yırtıcı kademesi karada neredeyse imkânsız.** Trofik verimlilik %10; ikinci yırtıcı kademesi zaten marjinal, üçüncüsü yok.

---

## 6.9 KURAL KİTABI TAMAMLANDI — ne var elimizde

| Bölüm | Ne cevaplıyor | Ana bulgu |
|---|---|---|
| **1** | Kim göç eder | Mesafe kısıt değil; kapılar ve yerleşme belirleyici. Topluluklar birlikte hareket etmez |
| **2** | Neden göç eder | Büyük olaylar T5'e (fırsat) kilitli; T5 ise kapı açılışına ya da yerel yok oluşa |
| **3** | Nasıl ve ne hızda | Orman hayvanından 10-30 kat yavaş; ilk gelen ile kalıcı olan farklı; hayvan yolda değişir |
| **4** | Nereden geçebilir | İki saat zıt fazda; köprü ıslak-soğuk filtresi; iki dönüşüm odası (3 ve 13) |
| **5** | Vardıktan sonra ne olur | Evrim zamana değil olaya bağlı; duraklama normdur; tepki merdiveni |
| **6** | Geçerli mi | Enerji bütçesi; 21,5 kg eşiği; %0,9 yırtıcı kuralı; MVP |

**Yol haritasının 1. adımı bitti.** Sıradaki: 16×16 geçirgenlik matrisinin heightmap'ten kesinleştirilmesi (adım 2), faz takvimi (adım 3), boşlukların doldurulması (adım 4).

**Ve Bölüm 6 adım 4 için bir öncelik listesi üretti** — hangi bölgelerin ne kadar boş olduğu artık sayısal:

| Öncelik | Bölge | Sorun |
|---|---|---|
| 1 | **Bölge 5** | EE 100 ama 2 büyük otobur. Ciddi az dolu |
| 2 | **Bölge 1** | Sarkastodon avsız — büyük otobur zorunlu |
| 3 | **Bölge 14** | Apex geçersiz, yeniden tasarım |
| 4 | **Bölge 7, 15** | EE 40 ve 21 — kapasite yüksek, envanter ince (15'in envanteri hiç yok) |
| 5 | 11, 12, 13, 16 | Envanter yok, ama EE düşük olduğu için az tür yeter |

---

## KAYNAKLAR

- Carbone, Mace, Roberts & Macdonald (1999), *Energetic constraints on the diet of terrestrial carnivores*, Nature 402:286 — 21,5 kg eşiği, %45 av kütlesi geçişi, enerjetik modelden bağımsız doğrulama.
- Carbone & Gittleman (2002), *A Common Rule for the Scaling of Carnivore Density*, Science 295:2273 — 10.000 kg av → ~90 kg etobur; yoğunluk M^−0,75.
- Carbone ve ark., *The costs of carnivory*, PLOS Biology.
- *Large predators and their prey in a southern African savanna: a predator's size determines its prey size range*, Journal of Animal Ecology (2004).
- *Energetically relevant predator–prey body mass ratios and their relationship with predator body size* (2019).
- Whittaker hattı; *Global estimates of net primary production and biomass* — biyom NPP değerleri.
- *Impacts of large herbivores on terrestrial ecosystems*, Current Biology (2023) — **çayırda otobur tüketimi eşdeğer NPP'li ormandan bir mertebe yüksek**; odunun sindirilemezliği ve erişilemezliği.
- East (1984), *Biomass and production of large African herbivores in relation to rainfall and primary production*, Oecologia.
- Trofik aktarım verimliliği: karada %1-15, ortalama %10; suda %15-20.
- Frankham, Bradshaw & Brook (2014) — Ne ≥ 100; yavaş üreyen memelide N > 1.000.
- *Prey partitioning in the world's richest large carnivore assemblage*, Current Biology (2021); Qilian Dağları etobur topluluğu çalışmaları — mekân/zaman/diyet üçlü bölüşmesi.
