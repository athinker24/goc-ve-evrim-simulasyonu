# Göç Kural Kitabı — Bölüm 1: Kim Göç Eder

**Durum:** taslak, onay bekliyor
**Kapsam:** tür özellikleri sözlüğü ve göç kapasitesi değerlendirmesi. "Neden" (Bölüm 2), "ne hızda" (Bölüm 3), "nereden geçer" (Bölüm 4), "vardıktan sonra nasıl evrimleşir" (Bölüm 5) ayrı bölümlerde.

---

## 1.0 ÖNCE BİR ÖLÇEK DÜZELTMESİ

Dağılım (dispersal) literatürünün tamamı **nesil ölçeğinde** çalışır: bir yavru doğduğu yerden ne kadar uzağa yerleşir. Ölçülen mesafeler tipik olarak 1-100 km arası.

Bizim fazımız **330.000 yıl**.

Postglasyal yayılımda en yavaş organizmalar (ağaçlar) bile 100-1000 m/yıl ilerler. 100 m/yıl gibi muhafazakâr bir hızda bile 330 bin yıl = **33.000 km**. Kıtanın en geniş yeri ~8.000 km.

**Sonuç: Faz ölçeğinde mesafe bir kısıt değildir.** Habitatı sürekli olan her tür, kendi uygun alanının tamamını faz bitmeden doldurur. Yavaş bir tür ile hızlı bir tür arasındaki fark, 330 bin yılda kaybolur.

Bu, simülasyonu hem basitleştiriyor hem de gerçek soruyu ortaya çıkarıyor. Faz ölçeğinde bir türün nerede olacağını üç şey belirler:

1. **KAPI** — geçemediği bir bariyer var mı? (mutlak, evet/hayır)
2. **HABITAT** — gittiği yerde yaşayabileceği koşul var mı? (mutlak, evet/hayır)
3. **YERLEŞME** — o koşul varsa, orada kalıcı bir popülasyon kurabiliyor mu? (dereceli)

"Ne kadar hızlı gider" değil, "geçebilir mi ve tutunabilir mi". Bölüm 1 bu üç filtreyi tür özelliklerinden türetiyor.

> **Not:** Mesafe yine de tamamen atılmıyor — Bölüm 3'te bir faz *içindeki* sıralama için (kim önce varır, kim boş nişi kapar) kullanılacak. Ama bir türün faz sonunda nerede olduğunu belirlemiyor.

---

## 1.1 TERİM AYRIMI (bu proje boyunca sabit)

Türkçede hepsine "göç" diyoruz ama üçü farklı şey ve karıştırılırsa simülasyon bozulur:

| Terim | Ne demek | Bu projede |
|---|---|---|
| **Dağılım** (dispersal) | Bireyin doğduğu yerden ayrılıp başka yere yerleşmesi. Tek yönlü, geri dönüş yok. | **Simülasyonun konusu bu.** Yayılım ve bölge değiştirme buradan gelir. |
| **Mevsimsel göç** (migration) | Sürünün her yıl gidip geri dönmesi. Yayılım DEĞİL. | Bir türün ekolojisinin parçası, ama bölge değiştirmez. Bölge 5 ↔ 7 arasında mevsimsel hareket olabilir; bu bir "göç fazı" değildir. |
| **Yayılım kayması** (range shift) | Türün yaşadığı alanın toplu olarak kayması — kuşak hareketiyle. | **Fazların ana mekanizması.** Tür "karar vermez", uygun iklim kayar, tür onunla kayar. |

Simülasyondaki olayların büyük çoğunluğu **yayılım kayması** olacak. Dramatik "A türü B bölgesine göç etti" olayları, esasen kuşak kaymasının bir bariyeri aşması demektir.

---

## 1.2 EN TEMEL KURAL: TOPLULUKLAR BİRLİKTE HAREKET ETMEZ

Bu, tüm kural kitabının en önemli maddesi ve en çok göz ardı edilen şey.

İngiltere'nin Kuvaterner memeli faunalarının **%44'ünde**, birlikte fosilleşmiş türlerin bugünkü iklim zarfları hiç örtüşmüyor. Yani o hayvanlar gerçekten yan yana yaşadılar, ama bugün hiçbiri diğeriyle aynı iklimde bulunmuyor. Buna **uyumsuz fauna** (disharmonious / no-analogue fauna) deniyor.

Sebep: her tür kendi tolerans sınırlarına göre, **bağımsız olarak** hareket eder. Bir orman ekosistemi kuzeye kaymaz — o ormandaki 40 tür, 40 farklı hızda ve 40 farklı yöne dağılır, ve varış yerinde daha önce hiç bir arada bulunmamış bir karışım oluşur.

**Simülasyon kuralı:**
- Asla "Bölge 7 faunası Bölge 5'e göç etti" yazma.
- Her tür ayrı ayrı değerlendirilir. Aynı bölgeden çıkan iki tür farklı yerlere gidebilir, biri gidip biri kalabilir.
- Bir fazın en ilginç çıktısı, **daha önce hiç karşılaşmamış türlerin bir araya gelmesi** olmalı. Uyumsuz fauna bir hata değil, hedeftir.
- Bu aynı zamanda veri modelini belirliyor: kayıt birimi **tür**, topluluk değil. Besin zinciri, türlerin buluşmasından *sonra* hesaplanan bir çıktıdır, taşınan bir girdi değil.

---

## 1.3 TÜR ÖZELLİKLERİ SÖZLÜĞÜ

Her tür için doldurulacak alanlar. Sıralama önem sırasına göre.

### A. İklim niş genişliği — EN ÖNEMLİ TEK ÖZELLİK

Türün tolere ettiği sıcaklık/yağış aralığının genişliği.

**Kanıt:** Niş genişliği yayılım alanı büyüklüğünü öngörür; bu ekolojinin en genel örüntülerinden biri (tolerans genişliği, habitat genişliği ve diyet genişliği ile yayılım alanı arasında anlamlı pozitif ilişki). Endotermlerde termal tolerans doğrudan coğrafi yayılımı belirliyor. MacLean & Beissinger'in meta-analizinde çarpıcı olan şu: **vücut boyu, doğurganlık ve diyet genişliği yayılım kaymasını öngörmedi; habitat genişliği ve iklim nişi öngördü.** Yani sezgisel "büyük ve hızlı üreyen daha çok yayılır" beklentisi verilerde çıkmıyor; niş genişliği çıkıyor.

**Rapoport kuralı:** Yayılım alanı ekvatordan kutuplara doğru büyür. Sebebi, yüksek enlemde yaşamanın zaten geniş bir mevsimsel tolerans gerektirmesi — kışın -30°C, yazın +25°C gören bir hayvan zaten geniş toleranslıdır.

**Bu dünya için doğrudan sonucu — asimetri kuralı:**
> Kuzey bölgelerinin (3, 4, 5, 6, 1) türleri, tropikal bölgelerin (14, 8, 15) türlerinden **doğuştan daha iyi göçmendir.** Bölge 5'te yaşayan bir hayvan zaten 60°C'lik yıllık salınıma dayanıyor; onu yeni bir bölgede şaşırtacak koşul azdır. Bölge 14'te yaşayan bir hayvan 6°C'lik salınıma göre kurulmuştur; 20 km kuzeydeki dağ eteği bile onun için yaşanmaz olabilir.
>
> Bu, simülasyonun **kuzey→güney yönlü baskın akış** üretmesi gerektiği anlamına gelir. Tersi göç olur ama nadir, yavaş ve genelde kıyı/nem koridorları boyunca olur.

**Değerler:** Dar (tek Köppen tipi) / Orta (2-3 komşu tip) / Geniş (4+ tip veya güçlü mevsimsel salınım toleransı)

---

### B. Habitat bağımlılığı (uzman ↔ genelci)

Türün belirli bir örtü/zemin/yapıya ne kadar mecbur olduğu.

**Kanıt:** Habitat genelcileri, uzmanlardan daha hızlı yayılır. Ama dikkat: bu etki, **habitat mevcudiyeti** kadar güçlü değil. Yayılım kaymalarındaki varyasyonun yarısına kadarını, türün iç özellikleri değil, sınırda uygun habitatın var olup olmaması açıklıyor. Orman türleri için belirleyici olan şey ormanın "geçirgenliği" — yani süreklilik.

**Simülasyon kuralı:**
- Habitat uzmanı bir tür, habitatı süreksizse hareket edemez — ne kadar iyi yürürse yürüsün.
- Bu yüzden **habitat sürekliliği, türün kendi özelliklerinden daha belirleyicidir.** Bölüm 4'teki geçirgenlik matrisi bunu bölge çiftleri için sabitleyecek.
- Buzul döngüsü burada devreye giriyor: buzul döneminde orman parçalanır → orman uzmanları refugia'ya hapsolur ve ayrışır; step genişler → step türleri kıtayı boydan boya kat eder. **Aynı olay bir gruba hapishane, diğerine otoyoldur.**

**Değerler:** Katı uzman / Orta / Genelci

---

### C. Lokomosyon modu ve ortam

Türün nasıl hareket ettiği — bariyer tanımını doğrudan değiştirir.

| Mod | Etki | Kanıt / not |
|---|---|---|
| **Fosoryal (kazıcı)** | **Çok güçlü olumsuz.** Yeraltı yaşamı; düşük dağılım, küçük yaşam alanı, parçalı popülasyon, belirli toprak tipine bağımlılık. Yüzeyde ~20 km'lik bir topografik engel bile genetik olarak popülasyonu böler. | Yeraltı kemirgenlerinde kısıtlı gen akışı ve küçük ölçekli popülasyon bölünmesi standart bulgu. |
| **Karasal koşucu** | Baz durum. Açık arazide en yüksek yayılım. | — |
| **Ağaçsıl** | Orman örtüsüne mecbur; orman boşluğu = bariyer. | Habitat sürekliliği kuralı (B) katmerlenir. |
| **Dağ tırmanıcısı** | **Dağ silsilesi bariyer değil, koridordur.** Ova onun için bariyerdir — tam ters çalışır. | Bu dünyada kritik: Bölge 5/7 duvarı bir caprine için kuzey-güney otoyolu. |
| **Yarı-sucul / nehir** | Nehir ağını takip eder; su havzası sınırı bariyerdir. | Vishnuonyx tipi. |
| **Yüzücü — hortumlu** | **Özel durum, aşağıda ayrı başlık.** | — |
| **Uçucu** | Kara bariyerleri geçersiz. Kanat şekli belirleyici. | El-kanat indeksi (hand-wing index) kuş dağılım yeteneğinin standart göstergesi; uzak ada varlığını öngörüyor. |
| **Uçamayan kuş** | Karasal koşucu kuralları uygulanır. | Bathornis burada. |

---

### D. Vücut kütlesi — üç farklı yönde çalışır

Bu özelliğin tuzağı: bağlama göre işareti değişiyor. Tek bir "büyük = iyi göçmen" kuralı yok.

**1. Karada: büyük olan avantajlı.**
Whitmee & Orme'un filogeni-kontrollü analizinde vücut kütlesi maksimum dağılım mesafesinin +0,315 katsayılı öngörücüsü (log-log). Sebep enerjetik: birim kütle başına lokomosyon maliyeti, boy büyüdükçe düşer.

**2. Su üzerinde (sürüklenme/sal): büyük olan felaket.**
Belgelenmiş okyanus aşırı memeli kolonizasyonlarının **hepsi küçük gövdeli** türlerle olmuş. 20 olayın 11'i kemirgen, 4'ü böcekçil, 2'si primat, 2'si küçük viverrid, 1'i Afrosoricida. Ortak nokta: hepsi düşük su/enerji ihtiyacı olan ve **torpor/hibernasyon** yapabilen gruplar. Uzak adaların memeli toplulukları bu yüzden her zaman "dengesiz" — kaynak faunanın çoğu grubu hiç yok.

**3. Hortumlular: kuralı delen tek büyük grup.**
Proboscidea okyanus aşırı kolonizasyonda istisnai derecede başarılı. Sebepleri somut: hortum şnorkel işlevi görüyor, sindirim sistemi gaz üreterek yüzdürme sağlıyor, koku alma duyusu uzaktaki bitki örtüsünü tespit ediyor. Stegodon, Pleyistosen'de derin su bariyerleriyle ayrılmış Flores, Timor ve Luzon'a kara köprüsü olmadan ulaşmış. Yayılım örüntüsü **boy-bağımlı yüzme performansına** uyuyor.

**Simülasyon kuralı — su bariyeri için iki ayrı kapı:**
> **Kapı 1 (sal/sürüklenme):** ≤ ~5 kg **ve** torpor/hibernasyon yeteneği. Nadir, rastgele, öngörülemez.
> **Kapı 2 (aktif yüzme):** yalnızca hortumlular. Öngörülebilir, tekrarlanabilir, hatta düzenli.
> Arada kalan her şey — 5 kg ile fil arası tüm memeliler — **geçemez.** Bölge 9 ↔ 15 boğazının eleği tam olarak budur.

---

### E. Yaşam alanı ve mevcut yayılım genişliği

**Kanıt:** Whitmee & Orme'da maksimum dağılım mesafesinin en güçlü öngörücüsü **coğrafi yayılım alanı** (∑Aw = 0,925), sonra vücut kütlesi (0,873), sonra yaşam alanı (0,794). Medyan dağılım için sıra değişiyor: yaşam alanı (0,949) başa geçiyor. Bowman ve arkadaşları maksimum dağılım mesafesinin yaşam alanı **alanının karekökü** ile orantılı olduğunu, kabaca 7 katı civarında olduğunu bulmuş; yaşam alanı varyansın %74'ünü, vücut boyu ise %50'sini açıklıyor.

**Buradaki döngü önemli:** geniş yayılımlı tür daha uzağa dağılır, uzağa dağılan tür daha geniş yayılır. Kendini besleyen bir çark.

**Bu dünya için sonucu — kaynak/kuyu asimetrisi:**
> Zaten büyük bir bölgeyi tutan tür, doğuştan daha iyi göçmendir. **Bölge 5 (10,4 milyon km²) yapısal olarak baskın kaynak bölgedir** — sadece iklimi sert olduğu için değil, orada yaşayan her türün yayılım alanı zaten devasa olduğu için. Bölge 11 (1,1 milyon km²) veya Bölge 10 (1,03 milyon km²) yapısal olarak kuyudur.
>
> Bölge 10'un istisnası: küçük ama **kapı üstünde** oturuyor. Küçük alan + stratejik konum = az tür üretir ama ürettiği her tür kritik yayılır.

---

### F. Üreme hızı ve kurucu popülasyon

Bu özellik **mesafeyi değil, yerleşmeyi** belirler.

**Kanıt:**
- Memelilerde **üreme çıktısı** yerleşme başarısını öngörüyor; kuşlarda ve memelilerde diyet genelciliği ile birlikte en tutarlı iki öngörücüden biri.
- **Propagül baskısı:** yerleşme başarısı en kritik olarak 10-100 birey aralığında kurucu grup büyüklüğüne bağlı. Bunun altı genelde başarısız, üstü genelde başarılı.
- Ama net üreme hızı bazı vakalarda propagül baskısından daha belirleyici çıkmış — yani **az sayıda ama hızlı üreyen**, çok sayıda ama yavaş üreyenden iyi olabiliyor.
- **Minimum yaşayabilir popülasyon:** etkin popülasyon büyüklüğü Ne ≥ 100 alt sınır kabul ediliyor (eski 50/500 kuralının 50'si yetersiz bulundu); **düşük üreme hızlı memelilerde 1000'in üzerinde** gerekiyor.

**Simülasyon kuralı:**
> Bir tür bir bariyeri **küçük sayılarla** geçtiyse (sal, boğaz, dar geçit), yerleşme başarısı üreme hızına bağlıdır. Yavaş üreyen büyük memeli, tek seferlik küçük bir geçişten sonra **büyük olasılıkla tutunamaz.** Kalıcı olması için ya geçişin tekrarlanması (kara köprüsü gibi sürekli akış) ya da yüksek üreme hızı gerekir.
>
> Bu, "hortumlular boğazı geçebilir" kuralını dengeliyor: geçebilirler ama tek bir geçişte kurulan popülasyon yaşamaz. Hortumluların kalıcı kolonizasyonu **tekrarlanan geçişler** gerektirir — yani zaman içinde dağılmış birden çok olay, tek bir dramatik an değil.

---

### G. Sosyal yapı — kurucu grubun cinsiyet bileşimi

Genelde atlanan ama sonuçları büyük olan bir özellik.

**Kanıt:** Memelilerde baskın örüntü **dişi philopatry + erkek dağılımı**. Dişiler doğdukları grupta kalır, erkekler ayrılır. Etoburlarda doğal dağılım cinsel dimorfik: erkekler daha uzağa ve daha sık dağılır; yalnız yaşayan etoburlarda her iki cins de ayrılır ama dişiler anneye daha yakın yerleşir. Matrilineal etobur toplumları (sırtlan tipi) tam olarak bu mekanizmayla kuruluyor.

**Simülasyon kuralı — bu çok işe yarayacak:**
> **Dağılan cephe erkek ağırlıklıdır.** Yeni bölgeye ilk varanlar çoğunlukla erkek. Erkekler popülasyon kuramaz.
>
> Buradan üç kategori çıkıyor:
> 1. **Sürü halinde hareket eden otoburlar** (Euceratherium, Spirocerus, at, mamut) → tüm yaş/cinsiyet yapısı birlikte taşınır → **en güvenilir kolonizatörler.** Bir sürü geçtiyse popülasyon kurulmuştur.
> 2. **Grup halinde avlanan etoburlar** (Chasmaporthetes, Hyaenodon, Protocyon) → grup bölünmesi (fission) yoluyla karma gruplar ayrılabilir → **iyi kolonizatörler.**
> 3. **Yalnız yaşayanlar** (kedigiller, Zodiolestes, Plesiogulo) → cephe erkek ağırlıklı → **kolonizasyon yavaş ve kırılgan.** Dişilerin de gelmesi için habitatın sürekli ve baskının uzun süreli olması gerekir.
>
> Yani aynı D-kapasitesine sahip bir vaşak ile bir sırtlan, aynı hızda yayılmaz. Sırtlan kazanır.

---

### H. Torpor / hibernasyon

Tek başına küçük bir özellik gibi görünüyor ama **su bariyerinin anahtarı.**

Belgelenmiş okyanus aşırı memeli kolonizasyonlarını yapan tüm takımlar, besin ve su kıtlığında vücut sıcaklığını ve metabolizmasını geçici olarak düşürebilen heterotermik gruplar içeriyor. Sürüklenen bir sal üzerinde günler/haftalar süren bir yolculukta hayatta kalmanın yolu bu.

**Kural:** Torpor yeteneği yoksa, küçük gövde tek başına su geçişi için yeterli değildir.

---

### I. Beslenme kademesi ve diyet genişliği — İKİSİ FARKLI ŞEY

Burada literatürde **gerçek bir çelişki** var, dürüstçe not ediyorum:

- **Sutherland ve ark. (2000)**, 68 memeli türünde etoburların otobur ve hepçillerden daha uzağa dağıldığını buldu.
- **Whitmee & Orme (2013)**, filogeniyi kontrol edince **beslenme kademesinin önemsiz** olduğunu buldu (∑Aw < 0,26).

**Çözüm:** Etobur etkisi büyük olasılıkla gerçek ama **dolaylı** — etoburların aynı kütledeki otoburlardan çok daha geniş yaşam alanları var, ve asıl öngörücü yaşam alanı. Yani etobur olmak uzağa gitmeni sağlamıyor; etobur olmak geniş yaşam alanı gerektiriyor, geniş yaşam alanı da uzağa götürüyor.

**Simülasyon kuralı:** Beslenme kademesini D-hesabında **ayrıca sayma** — yaşam alanı üzerinden zaten hesaba giriyor. Çift saymak etoburları haksız yere şişirir.

**Diyet genişliği ise tamamen ayrı bir şey ve önemli:** Diyet genelciliği kuşlarda ve memelilerde **yerleşme başarısını** öngörüyor. Uzmanlar kötü kolonizatör çünkü esnek değiller; birçok yabancı tür uygun besin bulamadığı için yerleşemiyor.

> **Diyet genişliği mesafe değil, yerleşme özelliğidir.** D'ye değil, E'ye yazılır.

---

## 1.4 DEĞERLENDİRME SİSTEMİ

Yukarıdaki özellikler **iki ayrı skora** ve **bir kapı setine** ayrılır. Ayrılmalarının sebebi literatürün kendisi: gitme mesafesini öngören özellikler ile yerleşme başarısını öngören özellikler farklı çıkıyor.

### Önce KAPILAR (evet/hayır — skor değil)

Kapıda takılan tür, skoru ne olursa olsun geçemez. Sırayla kontrol edilir:

| Kapı | Kural |
|---|---|
| **K1 — İklim kapısı** | Hedef bölgenin iklimi türün tolerans zarfının dışındaysa: GEÇEMEZ. Periyodik kara köprüsü için özel: köprü sadece buzul maksimumunda açık. ⚠️ **Bölüm 4'te sertleştirildi:** köprünün kendi habitatı da bir filtre — alçak, sisli, ağaçsız, tuzlu-bataklık sahanlık. Gereken **"soğuk" değil, "soğuk-NEMLİ" tolerans.** Kuru step uzmanları da geçemez (gerçek dünya: yünlü gergedan Beringia'yı geçemedi, mamut geçti). Tropikal tür için köprü hiç var olmamış gibidir. |
| **K2 — Habitat sürekliliği kapısı** | Katı habitat uzmanı + hedefe kadar habitat süreksiz: GEÇEMEZ. |
| **K3 — Su kapısı** | Su bariyeri varsa üç dar kapı var: (≤5 kg **ve** torpor) **veya** hortumlu **veya** ⚠️ **tuz bezeli timsah** (Karar 6'da eklendi — okyanusu rutin kullanır, 3.000 km belgelenmiş). Başka geçen yok. |
| **K4 — Fosoryal kapısı** | Kazıcı-yeraltı uzmanı: kendi toprak/örtü tipinin sürekli olduğu alan dışına **çıkamaz.** Pratikte bölge değiştirmez; bölge sınırı ona kadar gelirse yayılır. |

### Sonra D-SKORU (Dağılım kapasitesi) — 0-12

Kapılardan geçen tür ne kadar geniş yayılır?

| Eksen | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| İklim niş genişliği | dar | orta-dar | orta-geniş | geniş |
| Mevcut yayılım alanı | <1,5M km² | 1,5-3M | 3-6M | >6M |
| Lokomosyon | fosoryal/katı ağaçsıl | yarı-sucul/dağ uzmanı | karasal koşucu | uçucu |
| Habitat bağımlılığı | katı uzman | uzman-eğilimli | orta | genelci |

### Sonra E-SKORU (Yerleşme kapasitesi) — 0-12

Vardığı yerde tutunabilir mi?

| Eksen | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Diyet genişliği | tek kaynak uzmanı | dar | orta | genelci |
| Üreme hızı | çok yavaş (uzun gebelik, tek yavru, geç olgunluk) | yavaş | orta | hızlı |
| Sosyal yapı | yalnız, dişi philopatry güçlü | yalnız, zayıf philopatry | grup avcısı / bölünebilir grup | bütün sürü hareketi |
| İklim niş genişliği (tekrar) | dar | orta-dar | orta-geniş | geniş |

> İklim niş genişliği iki skorda da var — kasıtlı. Hem gitmeyi hem kalmayı belirleyen tek özellik o; literatürde en tutarlı öngörücü de o.

### Yorumlama

- **D yüksek + E yüksek** → kıta ölçekli yayılımcı. Bunlar simülasyonun motoru, az sayıda olmalı.
- **D yüksek + E düşük** → sürekli yayılır ama tutunamaz. Sınır bölgelerinde belirir ve kaybolur. Kaynak-kuyu dinamiği.
- **D düşük + E yüksek** → gittiği yerde kalıcı olur ama nadiren gider. Bariyer açıldığında patlar. **Fazlardaki büyük olayların çoğu bu tipten çıkar.**
- **D düşük + E düşük** → yerinde kalır. Endemikleşir. İzolasyonla türleşir.

---

## 1.5 SİSTEMİN MEVCUT FAUNAYLA SINANMASI

Sistem işe yarıyor mu? Envanterden dokuz türe uyguladım. **Bunlar henüz göç kararı değil** — sadece sistemin ayırt edici sonuç verip vermediğinin testi.

| Tür (bölge) | Kapılar | D | E | Sonuç |
|---|---|---|---|---|
| **Palaeocastor** (5) | K4'te takılır | 2 | 7 | **Hiç göç etmez.** Sarmal yuva kazan, toprağa bağımlı. Bölge 5'in loess örtüsü nereye uzanıyorsa oraya kadar yayılır, bir adım fazla değil. Bölge 5 içi bir tür olarak kalır. |
| **Chasmaporthetes** (4) | hepsini geçer | 10 | 9 | **Şampiyon yayılımcı.** Koşucu sırtlan, arktik toleranslı (geniş niş), leşçil-genelci (geniş diyet), 5-10 bireylik grup (bölünebilir). Kara köprüsünü kullanabilecek nadir türlerden — soğuk kapısı onu durdurmaz. |
| **Homotherium** (3) | hepsini geçer | 10 | 6 | **Yüksek D, orta E.** Büyük etobur, devasa yaşam alanı, geniş tolerans. Ama yalnız avcı ve yavaş üreyen → yeni bölgede kurulması yavaş. Yayılır ama yoğunluğu hep düşük kalır. |
| **Sivatherium** (7) | K1'de takılır (kuzey) | 7 | 3 | **Yerinde kalır.** Devasa gövde iyi D verir ama subtropikal dar niş + çok yavaş üreme. Bölge 5/7 dağ duvarı zaten fiziksel bariyer; iklim kapısı ikinci kilit. Bölge 7-8 ekseninde sıkışır. |
| **Stegodon** (8) | K3'ü **yüzerek** geçer | 8 | 4 | **Boğazı geçebilen tek büyük hayvan.** Ama E düşük (yavaş üreme) → tek geçiş yetmez. Bölge 9↔15 kolonizasyonu ancak **tekrarlanan geçişlerle** kalıcı olur. Bu, olayı tek dramatik an olmaktan çıkarıp fazlara yayılan bir sürece dönüştürüyor. |
| **Tossunnoria** (10) | dağ koridorlarını kullanır | 7 | 8 | **Dağ otoyolu türü.** Ovalar onun bariyeri, sırtlar onun yolu. Bölge 10 → 5 hattının dağ silsilesi üzerinden olması bu yüzden mantıklı; envanterdeki mevcut kurgu doğrulanıyor. |
| **Dorcatherium** (7) | K2 riskli, K3 için sınırda | 4 | 6 | **Orman-nehir bağımlısı.** Karada galeri ormanı sürekliliğine mecbur. Küçük gövdeli olduğu için sal kapısına aday — ama torpor yapmıyorsa geçemez. **Bu türün torpor durumu karara bağlanmalı**, boğaz geçişleri buna bağlı. |
| **Leptomeryx** (1) | K2'de zayıf | 3 | 5 | **Yerel kalır.** Küçük orman otoburu, kapalı örtüye bağımlı. Bölge 1 içinde kalır, buzul dönemlerinde refugia'ya sıkışır → **izolasyonla türleşme adayı.** |
| **Pelagornis** (1, 9) | tüm kara/su kapıları geçersiz | 12 | 5 | **Bariyerler onun için yok.** Dev kanat açıklıklı deniz kuşu. Ama yuvalama kıyıya bağlı ve üreme çok yavaş → her yerde var, hiçbir yerde yoğun değil. Faz anlatılarında "her zaman oradaydı" tipi. |

**Test sonucu:** Sistem dokuz tür için dokuz farklı profil üretti ve hiçbiri keyfi değil — her biri belirli bir özellikten türedi. Ayrıca sistem, envanterdeki mevcut bir kurguyu (Tossunnoria'nın 10→5 dağ hattı) bağımsız olarak doğruladı, ki bu iyi bir işaret.

---

## 1.6 BÖLÜM 1'İN ÜRETTİĞİ YAPISAL SONUÇLAR

Bunlar tür tür değil, dünya ölçeğinde çıkan sonuçlar:

1. **Kuzey→güney baskın akış.** Rapoport kuralı gereği kuzey türleri doğuştan geniş toleranslı, güney türleri dar. Akış asimetrik olmalı.
2. **Bölge 5 yapısal kaynak.** 10,4 milyon km² = orada yaşayan her türün yayılım alanı zaten devasa = hepsi iyi dağılımcı. Bölge 5 sadece iklim baskısı yüzünden değil, **matematiksel olarak** ihracatçı.
3. **Bölge 11, 10, 16 yapısal kuyu.** Küçük alan = dar yayılım = zayıf dağılım. Bölge 10'un istisnası kapı üstünde olması.
4. **Su bariyeri iki dar kapılı.** Küçük+torpor ya da hortumlu. Arada kalan hiçbir memeli geçemez. Bölge 9 ile 15'in faunası bu yüzden **hiçbir zaman birbirine benzemeyecek** — bu bir kısıt değil, dünyanın en belirgin özelliği.
5. **Kara köprüsü soğuk-NEM filtresi.** Sadece buzulda açık. ⚠️ *Bölüm 4 düzeltmesi:* filtre "soğuk" değil **"soğuk-nemli"** — köprü bataklık bir sahanlık. Küçük Kıta ile Büyük Kıta arasındaki tüm kara alışverişi **nemli-soğuk formlardan** oluşacak (Bölge 1, 3, 4 tipi), Bölge 5'in kuru step faunasından değil. Tropikal Bölge 14 ile tropikal Bölge 8, komşu bile olsalar birbirinden habersiz kalır.
6. **Topluluklar dağılır, tür tür yeniden karışır.** Her fazın çıktısı bir "uyumsuz fauna" olmalı. Hedef bu.

---

## 1.7 BU BÖLÜMÜN KAPSAMADIĞI, KARARA BAĞLANMASI GEREKENLER

- **Dorcatherium torpor yapıyor mu?** Boğaz geçişleri buna bağlı. (Bölüm 4'te karara bağlanacak.)
- **Kuşlarda el-kanat indeksi karşılığı.** Envanterdeki büyük kuşlar için (Pelagornis, Gyps, Leptoptilos, Bathornis, kartal-sekreter hibriti) uçuş tipi ve dağılım kapasitesi ayrı ayrı belirlenmeli.
- **Sürüngen/amfibi/omurgasız katmanı yok.** Envanter tamamen memeli+kuş. Besin zinciri denetimi (Bölüm 6) için en azından bir "diğer" kademesi gerekecek mi?
- **Bitki örtüsü göçü.** Hayvanlar bitkileri takip eder ama bitkiler de göç eder ve daha yavaştır. Ayrı bir katman mı, yoksa bölge tanımının parçası olarak sabit mi kabul edilecek?

---

## KAYNAKLAR

- Sutherland, Harestad, Price & Lertzman (2000), *Scaling of Natal Dispersal Distances in Terrestrial Birds and Mammals*, Conservation Ecology 4(1):16 — vücut kütlesi ve diyet tipinin dağılım mesafesini öngörmesi.
- Whitmee & Orme (2013), *Predicting dispersal distance in mammals: a trait-based approach*, Journal of Animal Ecology — filogeni-kontrollü öngörücü sıralaması, katsayılar.
- Bowman, Jaeger & Fahrig (2002), *Dispersal distance of mammals is proportional to home range size*, Ecology 83:2049 — √alan ilişkisi, %74 vs %50 açıklayıcılık.
- MacLean & Beissinger (2017), *Species' traits as predictors of range shifts under contemporary climate change: a review and meta-analysis*, Global Change Biology — habitat genişliği öngörüyor, vücut boyu/doğurganlık/diyet genişliği öngörmüyor.
- Ali & Vences (2019), *Mammals and long-distance over-water colonization: the case for rafting dispersal*, Journal of Biogeography — 20 kolonizasyon olayının takım dağılımı, küçük gövde ve torpor koşulu.
- *Stegodon SEA-crossing: Swim, shrink, and disperse* — hortumlu yüzme fizyolojisi, boy-bağımlı yüzme performansı.
- Damuth (1987), *Interspecific allometry of population density in mammals*, Biological Journal of the Linnean Society 31:193 — yoğunluk ∝ M^-0,75, enerji eşdeğerliği.
- Khaliq ve ark. (2017), *The influence of thermal tolerances on geographical ranges of endotherms*, Global Ecology and Biogeography.
- Slatyer, Hirst & Sexton (2013), *Niche breadth predicts geographical range size: a general ecological pattern*, Ecology Letters.
- Mabry ve ark. (2013), *Social mating system and sex-biased dispersal in mammals and birds: a phylogenetic analysis*, PLOS ONE.
- Lomolino & Channell / Stewart & Lister hattı: *The progressive effect of the individualistic response of species to Quaternary climate change: British mammalian faunas*, Quaternary Science Reviews — %44 uyumsuz fauna oranı.
- Williams & Jackson (2007), *Novel climates, no-analog communities, and ecological surprises*, Frontiers in Ecology and the Environment.
- Lockwood, Cassey & Blackburn (2005), *The role of propagule pressure in explaining species invasions*, TREE — 10-100 birey kritik aralığı.
- Frankham, Bradshaw & Brook (2014), *Genetics in conservation management: revised recommendations for the 50/500 rules* — Ne ≥ 100, düşük üremeli memelilerde >1000.
- Sheard ve ark. (2020), *Ecological drivers of global gradients in avian dispersal inferred from wing morphology*, Nature Communications — el-kanat indeksi.
- Faurby & Svenning (2016), *The asymmetry in the Great American Biotic Interchange in mammals is consistent with differential susceptibility to mammalian predation*, Global Ecology and Biogeography.
- Carrillo ve ark. (2020), *Disproportionate extinction of South American mammals drove the asymmetry of the Great American Biotic Interchange*, PNAS.
