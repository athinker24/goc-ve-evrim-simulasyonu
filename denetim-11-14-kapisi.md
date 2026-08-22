# DENETİM — Bölge 11 ↔ Bölge 14 kapısı

**Tetikleyen:** Harita katmanı tasarlanırken `REGION MAP.png` üzerinde 11↔14 komşuluğunun görülmesi.
**Etkilediği:** `faz-10.md` §4.2 ve `faz-12.md` §4.3'ün "Bölge 14 ve 15'e kara yoluyla asla ulaşılamayacak" kilidi.

---

## 1. Hata

Faz 10 §4.2'de Küçük Kıta'nın derinliğine giden dönüşüm zincirini şöyle kurmuştum:

```
3 → 13 → 11 güney → 12 → 14 → 15      (BEŞ oda)
```

**Bu yanlış.** `11↔14` komşuluğu var:

| Kaynak | Kanıt |
|---|---|
| `REGION MAP.png` | Bölge 11'in güney ucu ile Bölge 14'ün kuzey kenarı ~450 km boyunca sınırdaş |
| `gocler-oncesi-durum.md` | *"[Bölge 11] coğrafi olarak Bölge 13 ve 14'e komşu"* — açıkça yazıyor |

**Doğru zincir:**

```
3 → 13 → 11 → 14 → 15                  (DÖRT oda)
```

CLAUDE.md'nin onaylı komşuluk listesinde `13↔14 YOK` yazıyordu ve ben bunu "14 sadece 12 üzerinden erişilebilir" diye okumuştum. Liste 11↔14 hakkında hiçbir şey söylemiyordu; varsaymamalıydım.

---

## 2. Kapının fiziği

**Sınırda bir dağ var** — üç kaynak da aynı şeyi söylüyor:

| Kaynak | İfade |
|---|---|
| Ansiklopedi, Bölge 11 | *"Mid-size mountains to the east **and south**"* |
| Ansiklopedi, Bölge 14 | *"A peninsula: west and south ocean coast, **a great northern mountain wall**, east inland-sea coast"* |
| `insan_oncesi_ve_fiziksel_tipler.md` | Region 12/14 arası **5.000 m, küçük kütle**, genç-aktif (15-50 My) |

**Ama duvarın batı ucu okyanusta bitiyor.** Fiziksel haritada duvarın kuzeybatı ucu ile kıyı çizgisi arasında **~90 km genişliğinde bir kıyı ovası** var.

> ### Bu, 3/5/7 delta koridorunun birebir aynı yapısı
>
> Faz 1'de Bölge 5 ↔ Bölge 7 duvarını "geçitsiz" diye kapalı ilan etmiştim; kullanıcı düzeltti — duvar uzunluğu boyunca geçilmez ama **batı ucunda bitiyor** ve orada alçak, nehirli, filtresiz bir koridor var.
>
> **`11↔14` tam olarak aynı:** duvar geçilmez, ucu açık.
>
> 🔓 **Kapı fiziksel olarak AÇIK.** Yeni komşuluk: `11 ↔ 14` — **kıyı koridoru (dar, ~90 km).**

---

## 3. Peki neden kimse geçmedi?

Fiziksel engel kalktı. Geriye kural kitabının filtreleri kalıyor — ve üçü birden kapatıyor.

### 3.1 K1 — dünyanın en büyük tek adımlık nem sıçraması

| | Bölge 11 güney | Bölge 14 |
|---|---|---|
| İklim | **BSh sıcak step** | **Af/Am tropikal** |
| Yağış | **200-400 mm** | **1.500-3.000 mm** |
| Ek | Soğuk akıntı, adveksiyon sisi, upwelling | ITCZ, yıl boyu sıcak-nemli |
| Örtü | Kurak çalı ve step | Kapalı tropikal yağmur ormanı |

**5-10 kat nem farkı.** Ve koridor **kıyıda** — yani Bölge 14'ün en ıslak yüzünde (*"the western ocean coast is very wet"*).

> **Nem, bu simülasyonda sekiz kez ölçüldü ve sekizinde de eledi.** Faz 1'de Bölge 5'in altı otoburundan beşini, Faz 4 ve 9-12'de *Elasmotherium* ile üç parmaklı atı dört kez. Bu, o sekizinin hepsinden daha büyük bir sıçrama.

### 3.2 K2 — habitat sürekliliği yok

Açık kurak step → kapalı yağmur ormanı. Aradaki koridor boyunca **sürekli açık habitat yok**; koridorun kendisi Bölge 14'ün orman kenarına açılıyor.

Bölüm 3'ün Faz 11'de eklenen kuralı: *bir cephe, ancak üreyebildiği arazide ilerler.* Bir kurak step türü orman içinde üreyen popülasyon kuramaz — cephe koridorun ucunda durur.

### 3.3 D5 — ve bu kapı zaten bir kez kapatılmıştı

**Kapıya varan adaylar** (Faz 11 §6.1 ve Faz 10 §2.2):

| Aday | Faz 11 sonundaki hâli | Bölge 14 denetimi |
|---|---|---|
| ***Chasmaporthetes*** (Bölge 11 güney kolu) | Su bağımsız, büyük kulaklı, açık renk kürklü, gece aktif — **kurak uzman** | ❌ Üç filtre birden |
| ***Euceratherium*** | ~480 kg Akdeniz çalı tarayıcısı | ❌ K1 + K2 |
| Mamut (marjinal kol) | EE 5'te zaten MVP altında | ❌ Kaynak yok |

Ve *Chasmaporthetes* için üçüncü bir gerekçe var, **projede zaten kilitli olan bir gerekçe:**

> Bölüm 6'nın düzeltme listesi, Bölge 14'ten ***Machairodus kabir*'i sildi** — çünkü *"hem kütle hem vücut planı: **koşucu, kapalı ormana uymaz**"*. Yerine 70-90 kg pusucu-tırmanıcı metateryan kondu.
>
> ***Chasmaporthetes* de bir koşucu.** Aynı gerekçe, aynı bölge, aynı sonuç. Bu kapıyı kapatan kural dört faz önce yazılmıştı.

---

## 4. Sonuç

> ## 🔒 KİLİT AYAKTA — AMA GEREKÇE DEĞİŞTİ
>
> **Eski (yanlış) gerekçe:** *Zincir beş oda uzunluğunda, her oda 1-2 faz, on iki faz yetmiyor.*
>
> **Doğru gerekçe:** *Zincir dört oda ve kapı fiziksel olarak açık. Geçilmeyen şey mesafe değil, **tek bir duvar** — ve o duvar taş değil, **yağmur.***

**Ve bu, sonucu zayıflatmıyor — sertleştiriyor:**

| | Eski gerekçe | Yeni gerekçe |
|---|---|---|
| Dayanağı | Zamanın yetmemesi (12 faz sınırı) | **Fizik** (nem + örtü + vücut planı) |
| 13. faz olsaydı? | Geçilebilirdi | **Yine geçilemezdi** |
| Test edilebilir mi? | Hayır | ✅ Evet — hangi türün geçebileceği hesaplanabilir |

**Bölge 14, Bölge 6'nın tam tersi.** Bölge 6 bir kuyu: kendi faunası yok, dört ayrı bölgeden doldu. Bölge 14 bir kale: kapısı açık, kimse giremedi.

### Geçebilecek profil (öngörü, test edilebilir)

`11 → 14` koridorunu ancak şu profildeki bir tür kullanabilir:
- Nem toleransı **geniş** (kurak uzman değil, genelci)
- **Kapalı örtüde** çalışabilen vücut planı (pusucu ya da tırmanıcı, koşucu değil)
- Küçük ya da orta gövde (kapalı orman megaherbivor taşımıyor — Bölüm 6'nın orman paradoksu)

Bölge 11'in kendi faunasında böyle bir tür **var**: **11-C küçük metateryan** (2-3 kg, gececi, kıyıda leş/yengeç/yumurta, iç kesimde böcek — genelci). Ve Bölge 13'ün **13-D**'si (2-4 kg, maki içi gececi hepçil).

⚠️ **Bu, Faz 11-12 için denetlenmemiş bir olasılık.** Ama ikisi de **yerli Küçük Kıta türü** — yani geçseler bile Karar 2 bozulmaz, sadece Küçük Kıta kendi içinde karışır. **Kıtalararası bilanço değişmiyor.**

---

## 5. Uygulanan düzeltmeler

| Dosya | Değişiklik |
|---|---|
| `faz-10.md` §4.2 | Zincir beş odadan dörde indirildi; kilidin gerekçesi nem duvarıyla değiştirildi |
| `faz-12.md` §4.3 | Karar 2 bilançosunun gerekçesi güncellendi |
| `CLAUDE.md` | Onaylı komşuluklara **`11↔14` VAR (kıyı koridoru, K1 duvarı)** eklendi |

**Değişmeyen:** Bölge 14 ve 15'in "hiç göçmen almadı" sonucu, Karar 2'nin yarı yarıya korunması, on iki fazın hiçbir olayı.
