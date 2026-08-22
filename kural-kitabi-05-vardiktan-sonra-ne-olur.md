# Göç Kural Kitabı — Bölüm 5: Vardıktan Sonra Ne Olur

**Durum:** taslak, onay bekliyor
**Önkoşul:** Bölüm 1-4
**Bu bölüm kullanıcının asıl istediği şeyi üretiyor:** *"hayvan o bölgeye uyum sağlamak için nasıl evrimleşti"* ve *"ikinci fazda bu ilk evriminin üstüne birkaç evrim daha geliştirdi"*.

---

## 5.0 ÜÇÜNCÜ ÖLÇEK SÜRPRİZİ: ZAMAN DA KISIT DEĞİL

Bölüm 1 mesafenin kısıt olmadığını buldu. Bölüm 3 bunu doğruladı. Bölüm 5 aynı testi **evrim hızı** için yapıyor ve sonuç aynı yönde çıkıyor — ama sonucu çok daha önemli.

### Rakamlar

**Sicilya cücе fili:** Kıtasal atasından geldi ve **kütlesinin %85'ini kaybetti** — orijinal kütlesinin %20'sinin altına indi. Süre: **yaklaşık 40 nesil.** Nesil başına ortalama ~200 kg ve ~4 cm kayıp. Bir fil için nesil ~20-25 yıl; yani **800-1.000 yıl.**

Karşılaştır: bir faz **330.000 yıl.** Sicilya fili dönüşümünü faz süresinin **binde üçünde** tamamladı.

**Kamış kurbağası (Bölüm 3):** Günlük menzil 20 m'den 200 m'ye, morfoloji değişti — **80 yılda.**

### Ve tam ters yönde ikinci bir bulgu

**Duraklama (stasis) normdur.** Tür soyları milyonlarca yıl hiçbir belirgin morfolojik değişim göstermeden devam ediyor. At nalı yengeci 200 milyon yıldır neredeyse değişmemiş. Değişimin gerçekleştiği anlar ise "birkaç bin yıl" — jeolojik zamanda göz kırpması.

### İkisini birleştiren şey: Gingerich'in ölçek yasası

Gingerich 1983'te evrim hızlarını ölçüm aralığına karşı çizdiğinde **negatif bir ilişki** buldu: ölçüm aralığı uzadıkça ölçülen hız düşüyor. İlişki, üssü **eksi bir** olan bir güç yasası. Bunun anlamı şu:

> **Ölçüm aralığı ne olursa olsun, toplam değişim miktarı yaklaşık aynı çıkıyor.**

Yani evrim sabit hızda ilerlemiyor. **Kısa patlamalar + uzun duraklamalar** halinde ilerliyor, ve uzun bir pencereye baktığında gördüğün şey birkaç patlamanın toplamı — sürekli bir birikim değil.

### Simülasyonun temel kuralı buradan çıkıyor

> **EVRİM ZAMANA DEĞİL, OLAYA BAĞLIDIR.**
>
> Bir faz 330.000 yıl sürüyor diye "330.000 yıllık evrim" üretmez. Bir faz, o faz boyunca türün karşılaştığı **her yeni baskı için bir epizot** üretir.
>
> - Baskı yok → **evrim yok.** Duraklama. Ve bu bir eksiklik değil, normal durum.
> - Bir baskı → bir epizot.
> - Üç baskı → üç epizot.
>
> Epizodun **büyüklüğü**, fazın uzunluğuna değil, **yeni ortamın ne kadar farklı olduğuna** bağlıdır.

**Bunun uygulamaya doğrudan yansıması:** Her `Tür × Faz` kaydında 0 ile N arası evrim satırı olur. Sıfır tamamen geçerlidir ve sık olur. Kullanıcının istediği *"bazı türler göç etmeyebilir"* durumu böylece veri modelinde temiz karşılık buluyor: **göç etmeyen tür, o fazda boş bir evrim listesine sahiptir ve bu doğrudur.**

---

## 5.1 BASKI KAYNAKLARI — evrim epizodunu ne başlatır

Dört kaynak var. Her biri bir epizot açar.

| # | Baskı | Nereden gelir | Bölüm |
|---|---|---|---|
| **B1** | **Yeni fiziksel ortam** | Tür yeni bir bölgeye girdi: farklı iklim, arazi, örtü | Bölüm 4 kapıları |
| **B2** | **Yeni rakip** | Bir tür geldi ve aynı nişi hedefliyor | Bölüm 2, T3 |
| **B3** | **Yeni yırtıcı / yırtıcı kaybı** | Apex değişti | Bölüm 2, T4 |
| **B4** | **Baskı kalkması (serbestleşme)** | Rakip ya da yırtıcı **yok**; kaynak serbest | Bölüm 2, T5 |

**Ve bir de baskı olmayan bir kaynak var:**

| **B5** | **Sürüklenme + kurucu etkisi** | Küçük kurucu grup, rastgele örneklem | Bölüm 1, propagül |

B5 önemli çünkü **uyum değildir.** Küçük bir grup adaya ya da köprübaşına vardığında, taşıdığı varyasyon rastgeledir. Ortaya çıkan farklılık bir işlev görmez — sadece kurucu grubun kim olduğuyla ilgilidir. Simülasyonda **her değişimin bir gerekçesi olması gerekmez**; bazı değişimler "sadece o grupta öyleydi" olarak yazılmalıdır. Bu, dünyayı gerçekçi yapan ayrıntı.

---

## 5.2 DEĞİŞİM BÜTÇESİ — bir epizotta ne kadar

Sicilya fili tavanı veriyor: uç koşulda, tek epizotta **%85 kütle kaybı.** O koşullar neydi? Ada + yırtıcı yok + kaynak sınırlı — yani üç baskı aynı anda ve hepsi aynı yöne itiyor. Kıtasal bir bölge değişiminde baskılar bu kadar hizalı olmaz.

Bunu bir bütçeye çeviriyorum:

| Baskı şiddeti | Ne zaman | Kütle değişimi | Oran/uzuv değişimi | Örnek |
|---|---|---|---|---|
| **Uç** | Ada; tam izolasyon; yırtıcısız + kaynak kıtlığı birlikte | **%40-85** | Belirgin | Bölge 16'ya varan her şey |
| **Güçlü** | Farklı iklim kuşağına geçiş (Köppen tipi değişti) | **%20-40** | Orta-belirgin | Kuru step → nemli ova (Bölge 5→3) |
| **Orta** | Aynı kuşak, farklı arazi/örtü; ya da karakter yer değiştirmesi | **%10-25** | Küçük-orta | Ova → dağ eteği; yeni rakiple ayrışma |
| **Zayıf** | Aynı bölgede iklim kayması; yol formu | **%5-15** | Küçük | Bölüm 3'ün mekânsal ayıklanma formu |

> **Kullanım kuralı:** Bir fazda bir türe birden fazla epizot düşüyorsa bütçeler **toplanır ama sönümlenir** — üç "orta" epizot %75 değil, ~%35-45 verir. Sebep: baskılar genelde farklı yönlere iter ve birbirini kısmen iptal eder.

**Ve tavanın tavanı:** Bir tür bir faz içinde kimliğini kaybetmez. %85'lik Sicilya vakası bile hâlâ tanınabilir bir fildi. **Yeni bir vücut planı, yeni bir organ, yeni bir hareket biçimi tek fazda olmaz** — bunlar 3-5 faz gerektirir (bkz. 5.3 merdiveni).

---

## 5.3 TEPKİ MERDİVENİ — ne önce değişir

Bu merdiven, kullanıcının istediği **çok fazlı kümülatif evrimin** iskeletidir. Baskı geldiğinde tür yukarıdan aşağıya doğru sırayla cevap verir; her basamak bir öncekinden yavaştır.

| Basamak | Ne değişir | Hız | Kaç faz |
|---|---|---|---|
| **1. Davranış** | Aktivite saati, örtü tercihi, kaçış tepkisi, diyet kaydırma | Nesil gerektirmez | **Aynı faz, anında** |
| **2. Esneklik** | Kürk kalınlığı, yağ deposu, mevsimsel kondisyon | Yaşam içinde | **Aynı faz** |
| **3. Vücut boyu** | Kütle | En hızlı kalıtsal morfoloji | **Aynı faz** |
| **4. Oranlar** | Uzuv uzunlukları, kulak/kuyruk, kafatası biçimi | Orta | **1-2 faz** |
| **5. Diş ve sindirim** | Diş yapısı, mine kalınlığı, mide odacıkları | Yavaş | **2-3 faz** |
| **6. Üreme biyolojisi** | Yavru sayısı, gebelik, olgunlaşma yaşı | Yavaş | **2-3 faz** |
| **7. Vücut planı** | Yeni yapı, yeni hareket biçimi, organ dönüşümü | Çok yavaş | **4+ faz** |

**Kanıtla uyumu:**
- Basamak 1: Bölüm 2'nin korku manzarası bulgusu — av alanı terk etmek yerine **aktivite saatini** kaydırıyor. En ucuz cevap.
- Basamak 3: Sicilya fili — 40 nesilde kütle. Boy gerçekten en hızlı değişen morfoloji.
- Basamak 4: Kamış kurbağası — 80 yılda ön bacak genişledi, arka bacak daraldı, kafatası kompaktlaştı. Oranlar boydan sonra geliyor.

> **Anlatı şablonu — kullanıcının istediği yapı bu merdivenden doğrudan çıkıyor:**
>
> *Faz N:* A türü Bölge 3'e girdi. **Gececi oldu** (bas. 1), **kürkü kalınlaştı** (bas. 2), **%25 irileşti** (bas. 3).
> *Faz N+1:* Aynı bölgede kaldı, baskı sürdü. **Bacakları kısaldı ve kalınlaştı** (bas. 4), **kulakları küçüldü** (bas. 4).
> *Faz N+2:* Diyet nemli ova bitkisine kaydı. **Azı dişleri yükseldi, mine kalınlaştı** (bas. 5).
> *Faz N+4:* Köprüyü geçti, yeni baskı. Merdiven **baştan başlıyor** — ama önceki dört fazın kazanımları duruyor.
>
> Her faz merdivenin bir-iki basamağını işliyor, ve alt basamaklar ancak baskı **birden fazla faz sürerse** açılıyor. Kısa süreli baskılar sadece davranış ve boy üretiyor; kalıcı baskılar diş ve vücut planına iniyor.

---

## 5.4 EKOLOJİK SERBESTLEŞME (B4) — ama sanıldığı kadar otomatik değil

Bölüm 2'de T5'in ödülü olarak kurmuştuk. Şimdi mekaniği.

**Ne olur:** Kısıtlayıcı bir etkileşimden (rekabet ya da yırtıcı) kurtulan popülasyonda niş kayması ve genişlemesi olur. Üç farklı biçimde:

| Biçim | Ne genişler |
|---|---|
| **Paralel serbestleşme** | Hem bireyin hem popülasyonun niş genişliği artar |
| **Bireysel serbestleşme** | Birey genişler ama popülasyon genişlemez (bireyler arası fark azalır) |
| **Niş varyasyonu** | Popülasyon genişler ama birey genişlemez (bireyler arası fark artar → **uzmanlaşmış alt gruplar**) |

Üçüncüsü simülasyon için en değerli: popülasyon içinde **farklı kaynaklara uzmanlaşmış alt gruplar** doğuyor. Bu, adaptif radyasyonun ilk adımı — ve birkaç faz sonra tür bölünmesine götürebilir.

> ⚠️ **Dürüst uyarı:** Ekolojik serbestleşme testleri, niş genişliği ile **morfolojik varyans arasında sıklıkla korelasyon bulamamış.** Yani serbestleşme her zaman görünür bir vücut değişimi üretmez — bazen sadece davranış ve kaynak kullanımı değişir, hayvan aynı kalır.
>
> **Kural:** Serbestleşmeyi otomatik olarak "irileşti ve çeşitlendi" diye yazma. Merdivenin 1. ve 2. basamağı (davranış, esneklik) her zaman; 3. ve üstü **ancak kaynak yapısı gerçekten farklıysa.**

---

## 5.5 KARAKTER YER DEĞİŞTİRMESİ (B2) — ve bir faz gecikmesi

İki tür bir arada yaşamaya başladığında ikisi de birbirinden **uzaklaşır**. Rekabeti azaltmanın evrimsel yolu budur.

**Kanıt:** Bir arada yaşayan yakın akraba tür çiftlerinde abartılı özellik farkları görülüyor; ayrışma, tek başına yaşayan popülasyonlara göre belirgin şekilde daha fazla. Yeni temas kuran iki *Anolis* kertenkelesinde, birlikteliğin başlangıcında **yönlü seçilim** ölçülmüş ve bu, yerleşik topluluklarda tekrar tekrar aynı ayrışmayı üretmiş. Ayrışmanın büyüklüğü, karşılaşma olasılığı arttıkça artıyor.

**Ve kritik zamanlama detayı:** Yeni Dünya kara kuşlarında, tür çiftleri **önce bir arada yaşamaya başlamış, ayrışma sonra gelmiş** — birliktelik kurulduktan sonra ayrıştırıcı seçilim belirgin şekilde artmış ve gaga biçimi farkı ondan sonra evrimleşmiş.

> **Simülasyon kuralı — bir faz gecikmesi:**
>
> *Faz N:* A türü B bölgesine girdi. Yerli C türüyle **aynı nişi paylaşıyor.** Bu fazda ayrışma **yok** — sadece gerilim, düşük yoğunluk, iki tarafta da baskı.
> *Faz N+1:* Ayrışma başlar. İkisi de kayar.
>
> Yani göçün ilk fazı **çatışma**, ikinci fazı **çözüm**. Bu, anlatıya doğal bir gerilim yayı veriyor ve iki fazı birbirine bağlıyor.

**Ayrışma hangi eksende olur — Bölüm 2'nin sırası burada uygulanır:**

1. **Av/kaynak boyu** — biri irileşir, diğeri küçülür. (Merdiven bas. 3, en hızlı.)
2. **Zaman** — biri gececi olur. (Merdiven bas. 1, aslında en hızlı ama boy ekseni tükenmeden denenmez, çünkü aktivite saati değiştirmenin kendi maliyeti var.)
3. **Mekân** — biri kenara, farklı örtüye ya da farklı yüksekliğe iter.

Üçü de tükenirse → 5.6.

---

## 5.6 KAZANAN VE KAYBEDEN — yerli neden ölür

Bir bölgeye yeni bir tür girdiğinde yerlilerden biri yok olabilir. **Ama sebebi genelde sanıldığı gibi değil.**

**GABI'nin dersi:** Kuzey Amerika kökenli türlerin Güney Amerika'da baskın hale gelmesinin sebebi, uzun süre "daha üstün rakipler oldukları" sanıldı. Yeni analizler tersini gösteriyor: asimetri, **yerli Güney Amerika memelilerinin orantısız yok oluşundan** kaynaklandı — göçmenlerin üstünlüğünden değil. Alternatif bir açıklama da şu: Güney Amerika'da GABI öncesi etkin memeli yırtıcı yoktu; yerli fauna memeli yırtıcıyla **birlikte evrimleşmemişti**, dolayısıyla kuzeye geçebilenler sadece memeli yırtıcıya karşı doğal olarak dayanıklı olanlardı.

> **Kural — yerli çöküşü yazarken:**
>
> "Göçmen daha iyiydi" **yazma.** Bunun yerine yerlinin **neden zaten kırılgan olduğunu** göster:
> - Dar niş / az sayıda kaynağa bağımlıydı
> - Küçük popülasyondu (küçük bölge, parçalı arazi)
> - Yavaş üreyendi
> - **Bu tip bir baskıyla hiç karşılaşmamıştı** (yeni bir avlanma stratejisi, yeni bir hastalık, yeni bir rekabet biçimi)
>
> En güçlü ve en gerçekçi versiyonu sonuncusu: **birlikte evrimleşmemiş olmak.** Bu dünyada karşılığı doğrudan var — iki kıta 50-80 milyon yıldır ayrı, dolayısıyla Küçük Kıta faunası Büyük Kıta'nın avlanma stratejilerini hiç görmemiş, ve tersi.

**Bunun somut uygulaması:** Kara köprüsünden Bölge 13'e giren ilk Büyük Kıta yırtıcısı, orada **hiç görülmemiş bir avlanma biçimi** getiriyor. Yerli platirin ve otoburların ona karşı davranışsal savunması yok. İlk temas fazında yerli kayıpları ağır olur — göçmen üstün olduğu için değil, **yerli hazırlıksız** olduğu için. Ve birkaç faz sonra yerliler uyum sağlayınca denge kurulur.

---

## 5.7 MORFOLOJİK KURALLAR — dürüst değerlendirme

Bergmann (soğukta irileşme), Allen (soğukta uzuv kısalması), Gloger (nemde koyulaşma) genelde yasa gibi kullanılıyor. **Kanıt bunu desteklemiyor.**

**Gerçek durum:** 22 memeli familyası incelendiğinde Bergmann kuralına **sadece BİR familyada** (Canidae) zayıf destek bulunmuş. Allen kuralı, incelenen beş familyanın **birinde** (Pteropodidae, meyve yarasaları) desteklenmiş — o da sadece belirli bir ölçüm tanımıyla. Bazı kaynaklar memeli ve kuşlarda "geçerli ekolojik genellemeler" diyor, ama aile düzeyinde bakıldığında destek zayıflıyor.

> **Kural:**
>
> Bergmann/Allen/Gloger **yasa değil, eğilimdir.** Simülasyonda şu şekilde kullanılacaklar:
>
> - ✅ Bir tasarım kararını **desteklemek** için: "soğuk bölgeye geçti, irileşti — Bergmann eğilimiyle uyumlu"
> - ✅ İki eşit derecede makul seçenek arasında **tercih** için
> - ❌ Bir kararı **dayatmak** için ASLA. Fonksiyon-önce tasarım (CLAUDE.md, mutlak kural 2) her zaman üstündür.
> - ❌ Otomatik uygulanmaz. Kuzeye giden her tür irileşmez.
>
> **Karşı örnek her zaman meşru:** Soğuk bölgeye giden bir tür **küçülebilir** — eğer kaynak kıtlığı ısı korumasından baskınsa. Gerçek dünyada bu sık görülür ve simülasyonda da görülmeli.

---

## 5.8 ADA KURALI — Bölge 16

**Kural:** Küçük türlerde devleşme, büyük türlerde cüceleşme yönünde **kademeli bir eğilim.** Foster'ın 116 ada türü karşılaştırmasından çıkmış.

**Ama modern eleştiri önemli:** Büyük memeliler adalarda tutarlı biçimde cüceleşmiyor, küçükler de tutarlı biçimde büyümüyor. **Sivri fareler, sincaplar ve yarasalar devleşme eğilimi göstermiyor.** Bazı gruplar klanına özgü tepki veriyor; "küçük vs büyük" ikiliği, farklı tepki veren grupları karşılaştırmanın yarattığı bir yapaylık olabilir.

**Gerçekten desteklenen klan-düzeyi örüntü:**

| Grup | Adada eğilim |
|---|---|
| Kemirgenler | **Devleşme** |
| Etoburlar | **Cüceleşme** |
| Çift toynaklılar (geyik, domuz vb.) | **Cüceleşme** |
| Tavşangiller | **Cüceleşme** |
| Sivri fare, sincap, yarasa | **Değişim yok** |
| Hortumlular | **Cüceleşme** (Sicilya vakası — en uç örnek) |

**Mekanizma:** Azalmış yırtıcı baskısı, gevşemiş rekabet, ve sınırlı kaynak. Küçükler serbestleşmeyle büyüyor, büyükler kaynak kıtlığından küçülüyor.

**Bölge 16 için uygulama:**

| Adaya varan | Sonuç |
|---|---|
| Dağ keçisi / büyük otobur | **Cüceleşir** — bütçe: uç (%40-85) |
| Kemirgen | **Devleşir** |
| Primat (13 veya 15'ten sürüklenen) | Orta boy → belirsiz. Kavrayıcı kuyruk **körelir** (kaçış baskısı yok), yere iner. Boy kaynak yapısına bağlı |
| Küçük böcekçil | **Değişmez** |
| Karasal ada timsahı | Zaten tasarlandı (Karar 6). Sürüngenler bu tabloya girmez — ada sürüngenleri genelde devleşir, ama bu form yırtıcı boşluğunu doldurmak için **karaya çıkmayı** seçti; boy ikincil |

**Ve ada kuralının en önemli yan etkisi:** Bölge 16 volkanik. Bölüm 2'de bulmuştuk ki VEI 6 patlamaları ada endemiklerini minimum yaşayabilir popülasyonun altına indirebilir. Yani **Bölge 16 periyodik olarak siliniyor ve yeniden kolonize ediliyor.** Her seferinde ada kuralı sıfırdan işliyor. Ada, aynı dönüşümü tekrar tekrar yapan bir **evrim laboratuvarı** — ve her tekrarda biraz farklı sonuç veriyor (5.9).

---

## 5.9 YAKINSAMA — iki kıta aynı problemi iki kez çözüyor

Karar 2 gereği iki bağımsız soy hattı var. Aynı iklim koşulu iki kıtada da mevcutsa, iki hat **bağımsız olarak benzer çözümlere** ulaşmalı.

**Kanıt:** Yakınsak evrim, benzer ortamlarda yaşayan bağımsız soylarda benzer özelliklerin tekrar tekrar evrimleşmesidir. Yakınsamanın **gücünü iki şey öngörüyor: ayrılma zamanı ve ortam benzerliği.** Evrim yakın akraba soylar arasında şaşırtıcı derecede tekrarlanabilir; ama **tarihin ayak izi derinleştikçe farklı sonuçlar daha olası** hale geliyor.

> **Kural — 50-80 milyon yıllık ayrılık derin bir ayak izidir:**
>
> İki kıtanın hatları aynı probleme **işlevsel olarak** aynı, **yapısal olarak** farklı cevap verir.
>
> - ✅ Aynı siluet, aynı boyut sınıfı, aynı avlanma/kaçış stratejisi, aynı nişteki rol
> - ❌ Aynı iskelet, aynı diş formülü, aynı uzuv mimarisi
>
> Yani uzaktan bakınca "aynı hayvan", yakından bakınca **hiç akraba değil.**

**Bu dünyadaki en net yakınsama çifti — Bölge 9 ↔ Bölge 11 güneyi:**

Her ikisi de soğuk okyanus akıntısı + adveksiyon sisi + upwelling + kurak kara. Bölge 9 BWh/BSh, "lomas" sis vahaları. Bölge 11'in güney kıyısı da soğuk akıntı kaynaklı sis ve upwelling. **Aynı problem, iki kıtada, iki bağımsız hat.**

Beklenen yakınsamalar (işlevsel):
- Dağınık ve öngörülemez sis-vaha kaynaklarını takip eden, uzun bacaklı, düşük su ihtiyaçlı küçük otobur
- Kıyı biyokütlesini (kuş kolonisi, yengeç, karaya vuran) kullanan fırsatçı orta boy etobur
- Karadaki fakirliği denizdeki bollukla telafi eden kıyı-bağımlı yapı
- Sis yoğuşmasından su alan morfoloji (kürk yapısı, davranış)

`gocler-oncesi-durum.md` zaten bunu sezmiş ("muhtemelen soğuk-akıntı+sis baskısı Bölge 9 ile paralel bir yakınsak evrim beklenir"). Bu bölüm ona kural veriyor: **evet, ama yapısal olarak değil işlevsel olarak.**

**İkinci yakınsama çifti:** Bölge 7 ↔ Bölge 15. İkisi de büyük, verimli, muson beslemeli, dağ duvarı korumalı ova. İkisi de "kendi kıtasının tahıl ambarı". İşlevsel yakınsama beklenir; yapısal olarak Bölge 7 katarrin/Büyük Kıta, Bölge 15 platirin/Küçük Kıta.

---

## 5.10 KAYIT YAPISI — bir göç olayı nasıl yazılır

Bölüm 3, göçün iki evrim katmanı ürettiğini kurmuştu (yol formu + yerleşik form). Bölüm 5 üçüncüyü ekliyor. Tam kayıt şablonu:

```
TÜR: [ad]  |  FAZ: [n]  |  BÖLGE: [a] → [b]

TETİKLEYİCİ (Böl. 2):   [T1-T6, hangisi ve neden]
KAPI (Böl. 4):          [hangi sınır, hangi filtre, hangi iklim durumunda]
MOD (Böl. 3):           [M1-M4]
SIRA (Böl. 3.4):        [ilk gelen mi, sonra gelen mi]

── EVRİM KATMANLARI ──
1. YOL FORMU (geçici):   [mekânsal ayıklanma — Böl. 3.5. Faz sonunda çözülür]
2. VARIŞ EPİZODU:        [B1 yeni ortam — merdivenin 1-3. basamağı]
3. ETKİLEŞİM EPİZODU:    [B2/B3/B4 — bu faz gerilim, sonraki faz ayrışma]
4. SÜRÜKLENME (B5):      [varsa — işlevsiz, kurucu grup kaynaklı]

── BESİN ZİNCİRİ ETKİSİ (Böl. 6) ──
KAZANAN:   [kim, neden]
KAYBEDEN:  [kim, ve neden ZATEN kırılgandı — 5.6]
BOŞALAN NİŞ: [varsa → sonraki fazın T5 tetikleyicisi]

── BİRİKİM ──
ÖNCEKİ KATMANLAR: [faz faz liste — bunlar SİLİNMEZ]
```

**"BİRİKİM" satırı kullanıcının asıl istediği şey.** Bir türün 5. fazdaki hali, 1-4. fazların tüm kalıcı katmanlarının toplamıdır. Sadece yol formları düşer (geçicidirler).

---

## 5.11 BÖLÜM 5'İN ÜRETTİĞİ YAPISAL SONUÇLAR

1. **Evrim zamana değil olaya bağlı.** Faz uzunluğu evrim miktarını belirlemiyor; o fazda karşılaşılan baskı sayısı belirliyor. **Sıfır evrim tamamen geçerli ve sık.**
2. **Duraklama normdur, değişim istisnadır.** Simülasyonun çoğu satırı "değişiklik yok" olmalı. Her faza her tür için evrim uydurmak, en büyük gerçekçilik hatası olur.
3. **Değişim bütçesi var ve tavanı Sicilya fili.** Uç koşulda %85; normal bölge değişiminde %20-40. Tek fazda yeni vücut planı olmaz.
4. **Tepki merdiveni çok fazlı evrimi kendiliğinden üretiyor.** Davranış → esneklik → boy → oranlar → diş → üreme → vücut planı. Baskı ne kadar sürerse merdivenden o kadar iniliyor.
5. **Karakter yer değiştirmesinde bir faz gecikmesi var.** Önce bir arada yaşama kurulur, ayrışma sonraki fazda gelir. Göçün ilk fazı çatışma, ikinci fazı çözüm.
6. **Yerli çöküşünün sebebi "göçmen daha iyiydi" değil.** GABI'de asimetri yerlilerin kırılganlığından çıktı. En güçlü gerekçe: **birlikte evrimleşmemiş olmak** — ve iki kıtası 50-80 My ayrı olan bu dünyada bu gerekçe hazır duruyor.
7. **Bergmann/Allen/Gloger yasa değil eğilim.** 22 familyada Bergmann'a sadece bir familyada zayıf destek. Fonksiyon-önce tasarım her zaman üstün; karşı örnek meşru.
8. **Ada kuralı klan-özgü.** Kemirgen devleşir, etobur/çift toynaklı/tavşan cüceleşir, sivri fare/sincap/yarasa değişmez. Genel "küçük büyür, büyük küçülür" fazla kaba.
9. **İki kıta aynı problemi işlevsel olarak aynı, yapısal olarak farklı çözüyor.** 50-80 My derin bir ayak izi. Uzaktan aynı hayvan, yakından hiç akraba değil.
10. **Ekolojik serbestleşme otomatik morfoloji üretmez.** Niş genişliği ile morfolojik varyans arasında korelasyon sıklıkla bulunamıyor. Davranış her zaman, vücut ancak kaynak yapısı gerçekten farklıysa.

---

## 5.12 BU BÖLÜMÜN AÇIK BIRAKTIĞI

- **Nesil süreleri.** Değişim bütçesini nesil cinsinden hesaplamak için her fonksiyonel grubun nesil süresi lazım (fil ~20-25 yıl, kemirgen ~1 yıl). Bölüm 6'nın popülasyon hesaplarıyla birlikte gelecek.
- **Tür bölünmesi eşiği.** Refugia'da ayrışan iki popülasyon **ne zaman** ayrı tür sayılır? Şimdilik nitel ("buluştuklarında melezleşiyorlar mı"). Sayısal bir kural gerekiyor mu, yoksa faz sayısı (örn. 3 faz ayrı kalırsa ayrı tür) yeterli mi?
- **Yakınsama kontrolü.** Bölge 9 ↔ 11 çifti tasarlanırken ikisinin *fazla* benzememesini denetleyecek bir kural gerekiyor — şu an sadece "işlevsel evet, yapısal hayır" var.

---

## KAYNAKLAR

- Gingerich (1983, 2009), *Rates of Evolution: Effects of Time and Temporal Scaling*, Science / Annual Review — hız-zaman ölçek yasası, üs ≈ −1.
- Herridge & Lister hattı; *Estimating the dwarfing rate of an extinct Sicilian elephant*, Current Biology (2021) — %85 kütle kaybı, ~40 nesil, nesil başına 0,74-200,95 kg ve 0,15-41,49 mm.
- *Palaeohistology reveals a slow pace of life for the dwarfed Sicilian elephant*, Scientific Reports (2021).
- Eldredge & Gould (1972) hattı; *Punctuated equilibria*, Scholarpedia — duraklama normdur, değişim birkaç bin yılda.
- *Deceleration of morphological evolution in a cryptic species complex and its link to paleontological stasis*, Evolution (2020).
- Foster (1964); Van Valen (1973); *The island rule: made to be broken?*, Proc. R. Soc. B — kademeli eğilim ve eleştirisi.
- *The island rule in large mammals: paleontology meets ecology* — büyük memelilerde tutarsızlık.
- *The island rule explains consistent patterns of body size evolution in terrestrial vertebrates* (2020) — klan-özgü tepkiler.
- *An interspecific assessment of Bergmann's rule in 22 mammalian families* — sadece Canidae'de zayıf destek.
- Allen kuralı Pteropodidae testi — beş familyanın birinde, koşullu destek.
- Bolnick ve ark. (2010), *Ecological release from interspecific competition leads to decoupled changes in population and individual niche width*, Proc. R. Soc. B — paralel/bireysel/niş-varyasyonu üçlüsü.
- *The Evolution of 'Ecological Release' into the 21st Century*, TREE (2020).
- Brown & Wilson (1956) hattı; *Character displacement drives trait divergence in a continental fauna*, PNAS (2021) — kuşlarda önce birliktelik, sonra ayrışma.
- *Observing character displacement from process to pattern in a novel vertebrate community*, Nature Communications (2024) — *Anolis* yeni temas, yönlü seçilim.
- Carrillo ve ark. (2020), *Disproportionate extinction of South American mammals drove the asymmetry of the GABI*, PNAS.
- Faurby & Svenning (2016), *The asymmetry in the GABI is consistent with differential susceptibility to mammalian predation*, Global Ecology and Biogeography.
- Blount, Lenski & Losos (2018), *Contingency and determinism in evolution: Replaying life's tape*, Science.
- *Divergence time and environmental similarity predict the strength of morphological convergence* (2023).
