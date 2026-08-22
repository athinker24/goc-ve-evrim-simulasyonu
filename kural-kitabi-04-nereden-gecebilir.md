# Göç Kural Kitabı — Bölüm 4: Nereden Geçebilir

**Durum:** taslak, onay bekliyor. **İçinde kullanıcı onayı gereken 3 parametre ve 1 düzeltme var.**
**Önkoşul:** Bölüm 1 (kapılar), Bölüm 2 (tetikleyiciler), Bölüm 3 (modlar, hızlar)

---

## 4.0 ÖNCE BİR DÜZELTME: KENDİ HATAM

Bölüm 1'de ve CLAUDE.md'de şunu yazmıştım:

> *"Faz ≈ 330 bin yıl = bir buzul + bir buzularası."*

**Bu yanlış.** Milankovitch çevrimi ~100.000 yıl. 330.000 yıllık bir faz **~3,3 tam çevrim** içerir, bir tane değil.

Düzeltilmiş tanım:

> **Bir faz = ~3 buzul-buzularası çevrimi içeren bir iklim çağı.**
>
> Fazın kimliği tek bir buzul durumundan gelmez; **çevrimlerin ortalama karakterinden** gelir: bu 330 bin yıl genel olarak soğuyor mu ısınıyor mu, kurak mı nemli mi, salınım genliği artıyor mu azalıyor mu.
>
> Tek tek çevrimler fazın **iç dokusu**. Her fazda kapı ~3 kez açılıp kapanıyor.

Bu aslında daha iyi. 12 faz × ~3 çevrim = **~36 kapı açılma olayı** — bol fırsat, ama her biri ayrı bir nabız.

### Ve buradan bedava bir anlatı yayı çıkıyor

Gerçek dünyada çevrim periyodu sabit değildi. ~1 milyon yıl öncesine kadar baskın periyot **41.000 yıl** (eğiklik), sonra **100.000 yıla** (eksantriklik) geçti — buna Orta Pleyistosen Geçişi deniyor. Ve 100 kyr çevrimleri hem daha uzun hem **daha şiddetli.**

Bunu 12 faza yayarsak, dünyanın ritmi kendisi evrimleşir:

| | Erken fazlar (1-5) | Geç fazlar (8-12) |
|---|---|---|
| Çevrim periyodu | ~41 bin yıl | ~100 bin yıl |
| Faz başına çevrim | ~8 | ~3,3 |
| Salınım şiddeti | Zayıf | **Güçlü** |
| Kapı açılışları | Sık ama **kısa ve sığ** | Seyrek ama **uzun ve derin** |
| Sonuç | Sürekli sızıntı, karışık fauna | **Uzun izolasyon + ani büyük dalgalar** |

Yani simülasyonun ilk yarısı yumuşak ve karışık, ikinci yarısı sert ve dramatik olur. Bu bir tasarım tercihi değil, gerçek Dünya'nın kendi tarihi — ve kullanıcının "gerçek dünya kuralları" isteğine birebir uyuyor.

**Bu, faz takvimine (Yol Haritası adım 3) doğrudan girdi.**

---

## 4.1 İKİNCİ DÜZELTME: KÖPRÜ SANDIĞIMIZDAN ÇOK DAHA SIK AÇIK — VE BU BİR SORUN

`gocler-oncesi-durum.md` köprüyü şöyle tanımlıyor: *"periyodik kara köprüsü. Buzul çağı deniz seviyesi düşüşlerinde açılır."* Bu, açılmanın nadir olduğunu ima ediyor.

**Rakamlar tersini söylüyor.** Buzullar 70-90 bin yıl sürüyor, buzularası dönemler 10-30 bin yıl. Yani **buzullar çevrimin %85-90'ı.** Deniz seviyesi son çevrimin büyük kısmında -60 ila -130 m arasındaydı; son buzul maksimumunda **-125/-130 m**.

Eğer köprünün eşik derinliği sığsa, köprü **neredeyse sürekli açık** demektir. Ve bu, projenin temel varsayımını yıkar: iki kıta 50-80 milyon yıldır ayrı ve **bağımsız faunalar** geliştirmiş olmalı (Karar 2). Köprü %85 açıksa Bölge 2 ile Bölge 13'ün faunası neredeyse aynı olurdu.

### Çözüm: eşik derinliği bir tasarım parametresidir

Heightmap denizi tamamen siyah gösteriyor — **kıta sahanlığı derinliği okunamıyor** (CLAUDE.md'de zaten not edilmişti). Yani bunu ölçemeyiz, seçmemiz gerekiyor. Ve seçim doğrudan dünyanın karakterini belirliyor:

| Eşik derinliği | Açık kalma oranı | Ortaya çıkan dünya |
|---|---|---|
| −30 m | ~%90 | Neredeyse sürekli koridor. İki kıta tek fauna olur. **Karar 2 çöker.** |
| −60 m | ~%70 | Uzun açık, kısa kapalı. Faunalar büyük ölçüde karışır. |
| **−100 m** | **~%20-25** | **Sadece gerçek buzul maksimumlarında, ~10-20 bin yıllık nabızlar halinde.** |
| −120 m | ~%5-10 | Neredeyse hiç açılmaz. Küçük Kıta pratikte erişilemez. |

> **ÖNERİM: −100 m.**
>
> Gerekçe: Bu, kaynak belgenin "buzul maksimumunda açılır" ifadesiyle birebir uyuşuyor, iki bağımsız fauna hattını koruyor, ve her fazda ~3 nabız veriyor — yani hem yeterince nadir hem yeterince düzenli. −120 m'de Küçük Kıta neredeyse hiç temas almaz ve Bölge 2'deki Pachyrukhos gibi mevcut kanıtlar açıklanamaz hale gelir.
>
> **Kullanıcı onayı gerekiyor. Parametre 1/3.**

### Yan sonuç: köprü açıkken hava en soğuk

Köprü sadece buzul **maksimumunda** açıksa, geçiş penceresi dünyanın en soğuk anına denk geliyor. Bu, Bölüm 1'in K1 iklim kapısını **sertleştiriyor**: köprüyü kullanabilmek için sadece "soğuğa dayanıklı" olmak yetmez, **buzul maksimumu soğuğuna** dayanmak gerekir.

---

## 4.2 KÖPRÜNÜN KENDİ BİR HABİTATI VAR — VE O DA BİR FİLTRE

En çok gözden kaçan şey bu. Bir kara köprüsü sadece "geçilecek boşluk" değil, **kendi ekolojisi olan bir yer.**

**Kanıt — Beringia:** Bering kara köprüsü ~36.000 ila ~11.000 yıl önce su üstündeydi, kuzey-güney genişliği 1.000 km'yi aşıyordu. Uzun süre "kuru step" sanıldı; yeni araştırmalar **büyük ölçüde bataklık** olduğunu gösteriyor.

**Ve filtrenin sonucu net:** Mamut, bizon ve ren geyiği geçti. **Yünlü gergedan geçmedi.**

Bu son cümle çok değerli. Yünlü gergedan, gezegenin en soğuğa uyarlanmış büyük memelilerinden biriydi. Soğuk onu durdurmadı. **Zemin durdurdu** — kuru step uzmanıydı, köprü ise bataklıktı.

### Bizim köprümüzün habitatı ne?

Köprü, Bölge 2 ile Bölge 13 arasında, iç denizin batı kolunun açığa çıkan sahanlığı. Özellikleri zorunlu olarak şunlar:

- **Alçak ve düz** — sahanlık, tanım gereği. Dağ yok, sığınak yok, dikey çeşitlilik yok.
- **Nemli ve sisli** — Bölge 2'nin batı kıyısında zaten soğuk akıntı kaynaklı adveksiyon sisi var (Ansiklopedi). Açığa çıkan sahanlık deniz seviyesindedir; sis ve nem oradadır.
- **Ağaçsız ya da çok seyrek ağaçlı** — yeni açığa çıkmış zemin, tuzlu, ve ağaçlar oraya yetişecek hızda gelemez (Bölüm 3: ağaç 0,06-0,26 km/yıl; köprü 10-20 bin yıl açık → ağaç 600-5.000 km gidebilir ama **köprünün açık kaldığı süre içinde toprak oluşumu** ayrı bir gecikme).
- **Soğuk** — buzul maksimumu.
- **Tuzlu/bataklık zeminli** — deniz altından çıkmış toprak.

> **Köprü filtresi (K1'in tam hali):**
>
> Geçmek için gereken: **soğuk-NEMLİ tolerans + açık arazi toleransı + ağaçsız ortamda beslenebilme.**
>
> Geçemeyenler:
> - **Orman türleri** — köprüde orman yok. (Beklenen.)
> - **Sıcak iklim türleri** — buzul maksimumu. (Beklenen.)
> - **KURU step uzmanları** — köprü bataklık. **(Beklenmeyen ve önemli.)**

### Bunun en büyük sonucu: Bölge 5'in zayıf noktası

Bölüm 1, 2 ve 3 boyunca Bölge 5 faunasını dünyanın şampiyon göçmeni olarak kurduk: en geniş iklim nişi, en geniş yayılım alanı, her ısınmada zamanlama avantajı. Üç ayrı sebepten üstün.

**Ve tam bu kapıda takılıyorlar.**

Bölge 5 BSk — **kuru** step. Yıllık yağış 350-500 mm, metrelerce lös toprak. Oranın hayvanları kuru-soğuk uzmanı. Köprü ise **ıslak-soğuk.** Yünlü gergedanın Beringia'da yaşadığı şeyin aynısı.

> **Kural:** Bölge 5 kaynaklı kuru step uzmanları kara köprüsünü kullanamaz. Küçük Kıta'ya Büyük Kıta'dan geçenler, **Bölge 1, 2, 3 ve 4'ün nemli-soğuk** faunası olacak — dünyanın en iyi göçmenleri değil, doğru *tipteki* göçmenler.
>
> Bu, envanterdeki mevcut durumla da uyumlu: Bölge 1 (Cfb nemli kıyı), Bölge 3 (Dfb, nehirlerle sulanan ova), Bölge 4 (kıyısı 600-900 mm) — hepsi nemli-soğuk. *Chasmaporthetes* (Bölge 4, arktik ama kıyı bölgesi), *Eomellivora* ve *Sarkastodon* (Bölge 1, nemli orman) köprünün doğal müşterileri. Bölüm 1'in testinde Chasmaporthetes'i "kara köprüsünün baş aktörü" olarak işaretlemiştik — **bu bulgu onu doğruluyor ve gerekçesini değiştiriyor:** sadece soğuğa dayandığı için değil, *nemli* soğuğa dayandığı için.

---

## 4.3 İKİNCİ SAAT: ÇÖL POMPASI — VE TERS FAZDA ÇALIŞIYOR

Bölge 12 (iç çöl) şimdiye kadar sabit bir filtre gibi ele alındı. Değil.

**Kanıt — Sahra pompası:** Son 800.000 yılda Kuzey Afrika'da düzenli nemli dönemler yaşandı; bunlar **her ~21.000 yılda bir**, Dünya'nın **presesyonuna** bağlı olarak tekrarladı. Presesyon mevsimlere düşen enerjiyi değiştiriyor, bu muson gücünü belirliyor, muson da bitki örtüsünün çöle yayılmasını. Çöl **yeşilken kapı açılıyor, çölleşince kapanıyor** — türlerin kuzey-güney dağılımını bu kontrol ediyor.

**Ve kritik olan:** Bu nemli dönemler **buzul çağlarında bastırılıyor.**

### İki saat, zıt fazda

| | Kara köprüsü (Bölge 2↔13) | Çöl kapısı (Bölge 12) |
|---|---|---|
| Periyot | ~100.000 yıl (eksantriklik) | **~21.000 yıl (presesyon)** |
| Açılma koşulu | Düşük deniz seviyesi = **BUZUL** | Güçlü muson = **NEMLİ/SICAK** |
| Buzulda | **AÇIK** | **KAPALI** (nemli dönem bastırılıyor) |
| Buzularasında | **KAPALI** | **AÇIK** |

> **İkisi neredeyse hiçbir zaman aynı anda açık değil.**

### Bunun ürettiği iki aşamalı mekanizma

Bu, dünyanın en güzel yapısal sonucu ve doğrudan bir anlatı motoru:

**Aşama 1 — Buzul (köprü açık, çöl kapalı):**
Büyük Kıta'nın nemli-soğuk faunası köprüyü geçip Bölge 13'e girer. Güneye gitmek isterler ama Bölge 12 çölü en sert halinde. **Bölge 13'te birikirler.** Orada yerli platirin faunası ve mevcut ekosistemle çarpışırlar (Bölüm 2, T3).

**Aşama 2 — Buzularası (köprü kapanır, çöl yeşerir):**
Köprü kapanır — göçmenler **kaynaklarından kalıcı olarak kopar.** Aynı anda çöl yeşerir ve güney açılır. Bölge 13'te birikmiş, artık geri dönemeyen popülasyon **güneye akar**: Bölge 14, Bölge 15, Bölge 11.

> **Yani göçmenler bir iklim modunda gelir, başka bir iklim modunda yayılır — ve yayıldıkları anda evlerinden kopmuşlardır.**
>
> Bölge 13'te geçirdikleri "bekleme dönemi" boyunca zaten değişmişlerdir (Bölüm 3'ün yol formu + Bölüm 5'in yerleşme adaptasyonları). Güneye ulaşan hayvan, köprüyü geçen hayvan değildir.

Bu ayrıca Bölüm 3'ün "fauna kapıdan uzaklaştıkça seyrelir" kuralına mekanizma veriyor: seyrelmenin sebebi mesafe değil, **arada bir bekleme odası ve ikinci bir kapı** olması.

**Ve Bölge 13'ün rolü kesinleşiyor:** Bölge 13 sadece "karaya ilk çıkış noktası" değil, **bekleme odası ve karışım kabı.** Dünyanın en karmaşık faunasına sahip olması gereken bölge burası.

### Çöl kapısının filtresi

Çöl yeşerdiğinde bile bu bir savan/step koridoru olur, orman olmaz. Yani:
- Geçer: açık arazi, kurak toleranslı, orta-büyük otobur ve onların avcıları
- Geçemez: orman uzmanları, nem bağımlıları, küçük ve düşük menzilliler (koridor 21 bin yıl açık olsa da ~2.400 km'lik bir çölü aşmak lazım)
- **Her zaman geçer:** sürüngenler (Karar 6 — çöl ektoterm için otoyol, ve nemli dönemde daha da kolay)

---

## 4.4 SU KAPISI: GENİŞLİK DEĞİL, DERİNLİK

Bölge 9 ↔ 15 boğazının "hiçbir zaman tam kapanmaması" gerekiyor (kaynak belge). Bunun tek fiziksel garantisi **derinlik.**

**Kanıt — Wallace Hattı:** Lombok Boğazı sadece ~35 km geniş. Ama derinliği ortalama **250 m**, komşu sahanlık suları ise **46 m**. Buzul maksimumunda deniz -125 m düşünce sahanlık karaya dönüştü, **Lombok Boğazı açık kaldı.** Sonuç: Lombok'un doğusunda hiçbir zaman kaplan, fil, gergedan veya geyik olmadı. Wallacea'daki memeliler sadece üç kategoriden: yarasalar, sal binebilen küçük türler, ve doğudan sızan keseliler.

> **Genişlik neredeyse alakasız. 35 km'lik bir boğaz, yeterince derinse mutlak bir bariyerdir.**

**Ve tam bizim kuralımızı doğrulayan detay:** Stegodon Wallace Hattı'nın doğusundaki Flores'e ulaştı. Yani **hortumlular geçti, diğer büyük memeliler geçmedi.** Bölüm 1'in K3 kapısı gerçek dünyada birebir gözlenmiş.

### Parametre kararı

> **ÖNERİM: Bölge 9↔15 boğazı eşik derinliği −200 m veya daha derin.**
>
> Bu, en derin buzul maksimumunda (−130 m) bile ~70 m su bırakır. Boğaz hiçbir zaman kapanmaz — kaynak belgenin gereksinimi karşılanır ve fiziksel gerekçesi olur.
>
> **Ek: akıntı.** Bölge 9'da güçlü upwelling ve soğuk akıntı var (Ansiklopedi). Hortumlu yayılımının "coğrafi genişlik kadar akıntı hızı ve yönüne" bağlı olduğu biliniyor. Güçlü ve soğuk akıntı, geçişi zorlaştırır ve **yönlü** yapar: akıntı hangi yöne gidiyorsa sürüklenme o yöne kolay, tersine neredeyse imkânsız.
>
> **Bu, boğazın asimetrik olmasını sağlıyor.** Bölüm 3'te "A→B ile B→A eşit olmak zorunda değil" demiştik; şimdi fiziksel sebebi var. Akıntının yönü **Parametre 2/3** — kullanıcı seçmeli. Öneri: **15 → 9 yönünde** (Küçük Kıta'dan Büyük Kıta'ya), çünkü Bölge 9'un mevcut faunası (Toxodon, Palaeolama, Protocyon, Arctotherium) zaten Küçük Kıta kökenli ve bu, o kanıtı açıklıyor.

---

## 4.5 DAĞ KAPILARI

Dağ duvarı bir bariyer değil, **geçitleri olan bir filtre.** Ansiklopedi Bölge 5 için açıkça "batı ve güney sınırlarında tektonik rift vadileri ve dağ geçitleri" diyor — geçitler var, hikâyenin kendisi de onlara dayanıyor (step akıncıları güney geçitlerinden iniyor).

**Kanıt:** Dağ yükselmesi habitatı parçalıyor, dağılım koridorlarını yok ediyor ve gen akışını kısıtlıyor — bu da genetik sürüklenme ve doğal seçilimle ayrışmaya zemin hazırlıyor. Ama **nehir drenaj sistemleri, vadiler ve dağ geçitleri koridor işlevi görüyor.**

**Kural — dağ kapısının üç ayrı davranışı var:**

| Tür tipi | Dağ duvarı ne demek |
|---|---|
| Ova türü | **Filtre.** Sadece geçitlerden, sadece geçidin kendi iklimine dayanabiliyorsa |
| Dağ türü | **Koridor.** Duvarın uzunluğu boyunca otoyol (Tossunnoria) |
| Nehir/vadi türü | **Kapı.** Vadiler duvarı delen tek sürekli hat |
| Uçucu | **Yok hükmünde** |

**Geçidin kendi filtresi:** Bir geçit yüksektir; yüksek demek soğuk, ince hava, kısa vejetasyon mevsimi demek. Yani geçit, **kendi mini-iklim kapısına** sahip. Bölge 7'nin subtropikal türleri, geçit 3.000 m ise oradan geçemez — Bölge 5'e giden yol iklim olarak kapalıdır, geçit fiziksel olarak açık olsa bile.

> Bu, Bölüm 1'in Sivatherium testini üçüncü kez doğruluyor: dağ duvarı + iklim kapısı + geçidin kendi soğuğu = üç kilit.

---

## 4.6 GEÇİRGENLİK NOTASYONU

Matris hücreleri tek sayı olamaz. Her sınır için **tip + filtre + faz durumu** gerekiyor.

**Sınır tipleri:**

| Kod | Anlam |
|---|---|
| **K** | Koridor — sürekli kara, filtre yok. Habitatı olan geçer. Yüksek fauna benzerliği. |
| **FD** | Filtre-duvar — dağ silsilesi, geçitli. Yükseklik + geçit iklimi filtresi. |
| **FÇ** | Filtre-çöl — kuraklık filtresi. Presesyon saatiyle açılıp kapanır. |
| **FK** | Filtre-köprü — periyodik kara bağlantısı. Buzul saatiyle. Soğuk-nem filtresi. |
| **S** | Sweepstakes — su. Atlama modu (M2), piyango. |
| **KG** | Kıyı geçidi — kara bağlantısı var ama **dar bir şerit.** Kıyı/ova türleri geçer, ama darlık yüzünden Allee tıkanması riski yüksek ve akış kesintili. |
| **KY** | Kıyı koridoru — kara bağlantısı yok; sadece deniz kıyısı ve deniz canlıları için sürekli hat. |
| **X** | Bağlantı yok. |

**Faz notasyonu:** `[B]` buzulda, `[BA]` buzularasında. Örn. `FK[B:açık, BA:kapalı]`.

**Filtre etiketleri:** `soğuk`, `soğuk-nem`, `kurak`, `yükseklik`, `derin-su`, `örtü` (habitat sürekliliği).

---

## 4.7 KOMŞULUK VE GEÇİRGENLİK MATRİSİ

> ⚠️ **Aşağıdaki komşuluklar bölge haritasından gözle okundu. Hata payı var ve bu matris sonraki her şeyin temeli. Lütfen gözden geçir — özellikle işaretlediğim şüpheli olanları.**

### Büyük Kıta içi

| Sınır | Tip | Filtre | Not |
|---|---|---|---|
| 1 ↔ 2 | K | örtü | Sürekli kara, orman-maki geçişi |
| 1 ↔ 3 | K | örtü | Dağ grupları arası vadiler; **Allee tıkanması beklenir** |
| 1 ↔ 4 | K | soğuk | 4 kuzey şerit, 1'in üstü |
| 2 ↔ 3 | K | kurak | ✅ **Komşu (onaylandı).** Bölge 5'in köprüye giden yolundaki ikinci halka |
| 2 ↔ 5 | **X** | — | ✅ **Komşu DEĞİL (onaylandı).** Aralarında Bölge 3 var. **Sonuçları büyük — bkz. 4.7.1** |
| 3 ↔ 4 | K | soğuk | |
| 3 ↔ 5 | **FD** | **yükseklik, geçit-iklimi** | ⚠️ **DÜZELTİLDİ** (`cografya-guncellemesi-dag-ve-gecitler.md`). Önce "en geçirgen sınır, filtresiz" yazılmıştı — **yanlış.** Gerçek: **6.000-8.000 m, geçitli/segmentli.** Geçiliyor ama yüksek geçitlerden, M3 koridor modunda. Bölge 5'in batı ihracat kapısı, ama dar |
| 4 ↔ 5 | FD | yükseklik, soğuk | Doğu çarpışma dağları buzul merkezi |
| 5 ↔ 6 | K | örtü | Aşınmış alçak dağlar — zayıf filtre. **Karar 3 gereği tek yönlü akış (5→6)** |
| **5 ↔ 7** | **K — DELTA KORİDORU** | yok (kanalize) | ⚠️ **İKİ KEZ DÜZELTİLDİ.** Duvarın kendisi 7.000-8.000 m ve **geçitsiz** — ama batı ucunda biterek **3/5/7 delta düğümünü** açıyor. Alçak, nehirli, filtresiz koridor. Dünyanın en zengin iki bölgesi bağlı, ama akış **kanalize** |
| **3 ↔ 7** | **K — DELTA KORİDORU** | yok | ⚠️ **YENİ KOMŞULUK.** Matriste hiç yoktu. Üçü de düğümde buluşuyor. Bölge 7'ye kuzeybatıdan ikinci kapı |
| 6 ↔ 7 | **KG** | örtü, darboğaz | ✅ Komşu, sadece dar kıyı geçidiyle. **İkincil doğu rotası** (ana yol delta koridoru). Allee tıkanması riski yüksek (Bölüm 3.6) → akış kesintili |
| 7 ↔ 8 | K | yok | Aynı ova sistemi, yüksek benzerlik beklenir |
| 7 ↔ 9 | FD | kurak | Güneydeki orta boy dağlar |
| 7 ↔ 10 | FD | kurak, yükseklik | 10'un kuzey duvarı |
| 8 ↔ 10 | FD | kurak | Doğu duvarı |
| 9 ↔ 10 | **FÇ** | **kurak** | **Bölge 9'u yarı-izole tutan dar vadi.** Kıta içi ana filtre |
| 8 ↔ 9 | **FÇ** | **nem** (yükseklik değil) | ✅ **Komşu (onaylandı).** Arazi: rolling hills + bir volkanik dağ. Tepeler zayıf fiziksel engel, volkan nokta özelliği. **Asıl filtre nem:** 8 muson-ıslak (1200-2000 mm), 9 sis-çölü (50-250 mm). Fiziksel değil, ekolojik duvar |
| 4 ↔ 6 | KY | — | ⚠️ Kuzey kıyısı boyunca deniz hattı. **Karar 3'ün kıyı kademesi buradan gelir** |

### Küçük Kıta içi

| Sınır | Tip | Filtre | Not |
|---|---|---|---|
| 11 ↔ 13 | K | örtü | |
| 11 ↔ 12 | FD | kurak, yükseklik | |
| 11 ↔ 14 | K | örtü | Batı kıyı şeridi boyunca |
| 12 ↔ 13 | **FÇ** | **kurak** | Presesyon saatiyle açılır-kapanır |
| 12 ↔ 14 | **FD + FÇ** | **kurak, yükseklik** | **Büyük kuzey dağ duvarı + çöl.** Çift kilit — en sıkı iç sınır |
| 12 ↔ 15 | **X — KAPALI** | — | ⚠️ **DÜZELTİLDİ.** Önce "çöl filtresi, presesyon saati" yazılmıştı — **yanlış.** Gerçek: **6.000-7.000 m, GEÇİLEMEZ.** Çöl pompası Bölge 15'e hiç dokunmuyor; sadece 12↔13 ve 12↔14 hatlarında çalışıyor |
| 13 ↔ 15 | K | örtü | |
| 14 ↔ 15 | K | örtü | Güney tropikal hat |
| 13 ↔ 14 | **X** | — | ✅ **Komşu DEĞİL (onaylandı).** Bölge 12 tamamen ayırıyor. **Bölge 14, dünyanın en izole kara bölgesi** — kuzeyden gelen her şey ~21 bin yılda bir açılan çöl kapısından geçmek zorunda |

### Kıtalararası ve ada

| Sınır | Tip | Filtre | Not |
|---|---|---|---|
| **2 ↔ 13** | **FK[B:açık, BA:kapalı]** | **soğuk-nem, örtü** | **Kara köprüsü.** Eşik −100 m (Parametre 1). Bataklık habitat filtresi |
| **9 ↔ 15** | **S** | **derin-su, akıntı** | **Su boğazı.** Eşik −200 m (Parametre 2). Hiç kapanmaz. Yönlü |
| 16 ↔ 2, 5, 7, 13 | S | derin-su | **Ada.** Sadece uçan/yüzen. Tüm iç deniz kıyılarından erişilebilir |

### Matrisin okuması

**Fauna karışımı en yüksek olacak bölgeler** (çok kapı komşusu): **13** (köprü + çöl kapısı + 11, 15 koridorları), **2** (köprü + iç koridorlar), **9** (boğaz + vadi kapısı), **15** (boğaz + çöl + koridorlar).

**En saf kalacak bölgeler** (az ve sıkı kapı): **4** (uçta, soğuk), **6** (Karar 3 gereği tek yönlü alıcı), **14** (çift kilitli — dağ + çöl), **16** (ada), **12** (kendi zaten filtre).

⚠️ **Bu iki paragraf `cografya-guncellemesi-dag-ve-gecitler.md` ile geçersiz kaldı, düzeltilmiş hâli:**

**En geçirgen tek sınır:** ~~3 ↔ 5~~ → **5 ↔ 6.** Aradaki dağ sadece **1.000 m, yuvarlak, aşınmış** (400-500 My yaşında). Bölge 5'in gerçek ana çıkışı burası.

**En önemli tek kapı:** **3/5/7 DELTA DÜĞÜMÜ.** Dünyanın 1., 2. ve 4. enerji bölgeleri (EE 100, 40, 13) tek bir alçak nehir koridorunda buluşuyor. Filtresiz ama dar → **kanalize akış.** Kıtanın stratejik ve ekolojik kalbi.

**İki kuzey-güney rotası:**
```
ANA:      Bölge 5 → [DELTA KORİDORU, alçak/nehirli] → Bölge 7   (ve → Bölge 3)
İKİNCİL:  Bölge 5 → [1.000 m aşınmış tepe] → Bölge 6 → [dar kıyı geçidi] → Bölge 7
```
Bölge 6 ikincil rota olarak kalıyor → **Karar 3 (alıcı bölge) ayakta.**

---

### 4.7.1 Komşuluk onayının ürettiği en büyük sonuç: Bölge 5 köprüye komşu değil

`2 ↔ 5` bağlantısının **olmadığı** onaylandı — aralarında Bölge 3 var. Bu, 4.2'de bulduğumuz "Bölge 5 ıslak köprüde takılır" sonucuna **ikinci ve bağımsız bir kilit** ekliyor.

Bölge 5'in kara köprüsüne ulaşmak için izlemesi gereken yol:

```
Bölge 5 (BSk, kuru step, 350-500 mm)
   ↓  3↔5 sınırı — kıtanın EN GEÇİRGEN sınırı, hiç filtre yok
Bölge 3 (Dfb/Dfc, NEMLİ kıta ovası, nehirlerle sulanan)
   ↓  1↔3 veya 2↔3
Bölge 1 / Bölge 2 (Cfb nemli kıyı / Csb Akdeniz)
   ↓  2↔13 köprü — ıslak, bataklık, ağaçsız, buzul maksimumu soğuğu
Bölge 13 (Küçük Kıta)
```

**İki kilit üst üste biniyor:**

1. **Fizyolojik (4.2):** Köprü ıslak-soğuk; kuru step uzmanı orada yaşayamaz.
2. **Coğrafi (yeni):** Bölge 5'in köprüye giden yolu **zaten Bölge 3'ün nemli ovasından geçiyor.** Yani hayvan köprüye varmadan önce, kilometrelerce nemli araziden geçmek zorunda.

> **Ve bu ikinci kilit, birincisinin çözümünü de içeriyor.**
>
> Bölge 5'ten çıkan bir tür, Bölge 3'te **nesiller boyunca kalır.** 3↔5 sınırı kıtanın en geçirgen sınırı olduğu için oraya sürekli akış var (Bölüm 2, T6 yoğunluk taşması). Bölge 3'te kalan popülasyon, nemli kıta ikliminin baskısı altında **kuru-step uzmanlığını kaybeder ve nem toleransı kazanır.**
>
> Ancak *o zaman* köprüyü kullanabilir hale gelir.

**Bu, kullanıcının istediği çok fazlı kümülatif evrimin tam şablonu:**

> *Faz N:* A türü Bölge 5'ten Bölge 3'e sızdı (T6). Kuru step formundan nemli ova formuna geçti — ayak yapısı yumuşak zemine, kürk yapısı ıslanmaya uyarlandı.
> *Faz N+2:* Buzul maksimumu, köprü açıldı. A türü artık nem toleranslı olduğu için köprüyü **kullanabildi** ve Bölge 13'e geçti.
> *Faz N+3:* Köprü kapandı, çöl yeşerdi, A türü güneye aktı.

Üç fazda üç ayrı evrim katmanı, ve her biri bir öncekinin üstüne biniyor. **Bölge 3, Bölge 5 ile köprü arasındaki dönüşüm odası.** Bölge 13'ün "bekleme odası" rolüne (4.3) benzer bir işlevi Büyük Kıta tarafında Bölge 3 üstleniyor.

**İki dönüşüm odası:**

| Oda | Nerede | Ne dönüştürüyor |
|---|---|---|
| **Bölge 3** | Köprünün Büyük Kıta tarafı | Kuru step → nemli ova formu. Köprüye **girmek** için gereken |
| **Bölge 13** | Köprünün Küçük Kıta tarafı | Soğuk-nemli göçmen → Akdeniz formu. Güneye **inmek** için gereken |

Köprüyü kullanan her tür bu iki odadan geçmek zorunda. Yani Bölge 14'e ulaşan bir Büyük Kıta türü, yola çıktığı hayvandan **en az üç evrim katmanı** uzakta olacak.

---

## 4.8 BÖLÜM 4'ÜN ÜRETTİĞİ YAPISAL SONUÇLAR

1. **Faz = ~3 buzul çevrimi, bir tane değil.** Kendi hatamı düzelttim. Her fazda kapı ~3 kez açılıp kapanıyor; 12 fazda ~36 olay.
2. **Dünyanın ritmi kendisi evrimleşiyor.** 41 kyr → 100 kyr geçişi, erken fazları sık-zayıf-karışık, geç fazları seyrek-güçlü-izole yapıyor. Bedava anlatı yayı.
3. **Köprü eşiği −100 m olmalı**, yoksa iki kıta tek fauna olur ve Karar 2 çöker.
4. **Köprünün kendi habitatı bir filtre: ıslak-soğuk, ağaçsız, alçak.** Yünlü gergedan Beringia'yı bu yüzden geçemedi.
5. **Bölge 5'in zayıf noktası bulundu.** Dünyanın şampiyon göçmeni, kuru step uzmanı olduğu için ıslak köprüde takılıyor. Küçük Kıta'ya geçenler Bölge 1/3/4'ün nemli-soğuk faunası olacak.
6. **İki saat zıt fazda çalışıyor.** Köprü buzulda açık (100 kyr saati), çöl buzularasında açık (21 kyr saati). Neredeyse hiç aynı anda açık değiller.
7. **Göçmen bir iklimde gelir, başka bir iklimde yayılır — ve yayılırken evinden kopmuştur.** Bölge 13 bir bekleme odası; oradan güneye ulaşan hayvan, köprüyü geçen hayvan değildir.
8. **Su bariyerinde genişlik değil derinlik belirleyici.** 35 km'lik Lombok Boğazı mutlak bir bariyer. Ve Stegodon'un onu geçmesi K3 kapısının gerçek dünya doğrulaması.
9. **Boğaz asimetrik olmalı** — akıntı yönü fiziksel gerekçe sağlıyor. Bölge 9'un Küçük Kıta kokulu faunası böylece açıklanıyor.
10. **Dağ geçidinin kendi iklim kapısı var.** Geçit fiziksel olarak açıkken iklim olarak kapalı olabilir.

---

## 4.9 KİLİTLENEN PARAMETRELER ✅

| # | Parametre | Değer | Sonucu |
|---|---|---|---|
| **1** | Kara köprüsü eşik derinliği | **−100 m** | Köprü çevrimin ~%20-25'inde açık, faz başına ~3 nabız, 12 fazda ~36 olay. İki bağımsız fauna hattı korunur (Karar 2 ayakta). |
| **2** | Boğaz akıntısı | **Çift yönlü / mevsimsel** | Akıntı asimetri üretmiyor. **Asimetri arz farkından geliyor:** Bölge 15 devasa ve verimli muson ovası (2,9 M km²), Bölge 9 çorak çöl kıyısı ("sparse desert fauna"). Piyangoya 15 binlerce bilet atar, 9 birkaç tane. Bölge 9'un Küçük Kıta kokulu faunası böyle açıklanıyor. **Bonus:** mevsimsel akıntı, muson sellerinin Bölge 15 nehirlerinden sal fırlattığı dönemle eşleşiyor — geçiş penceresi mevsimlik. |
| **3** | Köprünün tek nabızda açık süresi | **~15.000 yıl** | Memeliler için doygunluk. Ağaçlar 900-3.900 km gidebilir ama yeni açığa çıkmış tuzlu sahanlıkta toprak oluşumu ayrı gecikme → **köprüye orman gelmez**, ıslak-ağaçsız filtre karakteri korunur. |

### Onaylanan komşuluklar ✅

| Sınır | Sonuç |
|---|---|
| 2 ↔ 3 | **Komşu** |
| 2 ↔ 5 | **Komşu DEĞİL** — arada Bölge 3 var. En büyük sonuç; bkz. 4.7.1 |
| 6 ↔ 7 | **Komşu, ama sadece dar kıyı geçidiyle** → yeni tip `KG` |
| 8 ↔ 9 | **Komşu.** Rolling hills + volkanik dağ. Asıl filtre yükseklik değil **nem** (1200-2000 mm ↔ 50-250 mm) |
| 13 ↔ 14 | **Komşu DEĞİL** — Bölge 12 tamamen ayırıyor. Bölge 14 dünyanın en izole kara bölgesi |

### Hâlâ açık kalanlar (sonraki bölümlere devredildi)

- **Refugia'ların kesin konumu** — heightmap üzerinden çıkarılacak (Bölüm 3.1'de fırlatma rampası işlevi kazanmıştı).
- **Geçitlerin yüksekliği** — 5↔7 duvarındaki geçitler kaç metre? Geçidin kendi iklim kapısını (4.5) sayısallaştırmak için gerekli.
- **Allee eşiğinin sayısallaştırılması** — Bölüm 6'nın popülasyon hesaplarıyla birlikte.

---

## KAYNAKLAR

- Lambeck ve ark. (2014), *Sea level and global ice volumes from the Last Glacial Maximum to the Holocene*, PNAS — LGM −125/−130 m, deglasiyasyon ~16,5-7 ka.
- Lisiecki & Raymo hattı; *Interglacials of the last 800,000 years*, Reviews of Geophysics (2016) — buzul 70-90 kyr, buzularası 10-30 kyr, oran 7-9:1.
- NOAA NCEI, *Glacial-Interglacial Cycles* — buz tabakası 80-90 kyr'de büyüyor, buzul 10 kyr'de bitiyor.
- Orta Pleyistosen Geçişi: 41 kyr → 100 kyr periyot kayması.
- Elias ve ark.; NPS *Pleistocene Megafauna and the Bering Land Bridge* — Beringia ~36-11 ka, >1.000 km genişlik, mamut/bizon/ren geyiği geçti, **yünlü gergedan geçmedi**.
- *Ancient 'land bridge' that connected Siberia to US wasn't what it seems* — Beringia'nın kuru step değil, büyük ölçüde bataklık olduğu bulgusu.
- Larrasoaña ve ark.; *Green Sahara: African Humid Periods Paced by Earth's Orbital Changes*, Nature Education — ~21 kyr presesyon periyodu, buzullarda bastırılma.
- Helsinki Üniversitesi / Bristol Cabot Institute (2023) — son 800 kyr'de Kuzey Afrika nemli dönemleri, kapı açılma-kapanma mekanizması.
- Wallace Hattı: Lombok Boğazı ~35 km genişlik, ~250 m derinlik, komşu sahanlık ~46 m; Lombok doğusunda kaplan/fil/gergedan/geyik yok.
- *Island-hopping across the Wallace Line: A new Pleistocene Stegodon fossil skull from Luzon* — hortumluların derin su bariyerini geçmesi.
- *Stegodon SEA-crossing: Swim, shrink, and disperse* — boy-bağımlı yüzme performansı, akıntı hızı ve yönünün rolü.
- *Geological and Climatic Factors Affect the Population Genetic Connectivity... Dispersal Corridors in the Himalaya-Hengduan* — nehir drenajları, vadiler ve geçitlerin koridor işlevi.
- *Geographical Barriers and Dispersal Propensity Interact to Limit Range Expansions of Himalayan Birds*, The American Naturalist — bariyer × dağılım eğilimi etkileşimi.
