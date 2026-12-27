# İnsan 21: daha uzun bacak, daha az su

**Dönem 6, 2,35 → 2,02 MYÖ. Durum: öneri, onay bekliyor (27 Aralık).** Sahibinin isteği: "Onaylıyorum, altıncı döneme geç". Bu belge yalnız bedeni ve kapının açılıp açılmadığını ele alır; karşı kıtada ne olduğu sıradaki konu.

## Ne kadar değişsin

Baskı dönem 5'ten geliyor: ata her buzulda yeni araziye yayılıp geri çekiliyor, susuz savanı aşabilen daha çok yer buluyor. Bir dönemde değişimin sınırı yüzde 10 ile 25 (kural 5.5).

| | Az | **Orta (öneri)** | Çok |
|---|---|---|---|
| Bacak, bedene göre | +%10 | **+%10** | +%25 |
| Aynı sürede su kaybı | aynı | **−%10** | −%25 |
| Susuz geçilen açık arazi (şimdi 25 km) | 26 | **29** | 37 |
| Kalıcı sudan uzaklık (şimdi 10 km) | 10,5 | **11,7** | 14,9 |

Hesap: yürüyüş hızı bacak boyunun kareköküyle artar (+%5); aynı suyla gidilen yol, hız bölü su kaybıdır. "Az" sütununda yalnız hız işler.

"Orta" seçildi, çünkü ikisi de bütçenin alt ucu ve susuz savan ikisini birden zorluyor.

**Dayanaklar.** Yürümenin enerji maliyeti [bacak boyuyla ters orantılı](https://pmc.ncbi.nlm.nih.gov/articles/PMC1941460) (Pontzer 2007). Bugünkü insan, öbür büyük maymunlardan [yüzde 30 ile 50 daha az su harcıyor](https://today.duke.edu/2021/03/humans-evolved-be-water-saving-ape); ne zaman başladığı bilinmiyor. *Australopithecus*'un bacağı *Homo*'nunkinden kısaydı. Yüzde 10'luk pay ve bunların 2,3 MYÖ'ye konması **VARSAYIM**.

## Bedende ne değişir

- Bacak uzar, kol aynı kalır; ağaca çıkma sürer. Boy yaklaşık 5 cm artar: dişi 110 ile 120, erkek 145 ile 155 cm. Yürüyüş saatte 3,5'ten 3,7 km'ye çıkar.
- Su: gövdede kıl seyrelir, burun hafif öne çıkar ve soluktaki nemin bir kısmını tutar; idrar yoğunlaşır. Hangisinin ne kadar pay tuttuğu bilinmiyor.
- Beyin, diş, el aynı.

## Evde ne getirir (ılık / serin, rekabetten ve etten önce)

| | Alan, bin km² | Nüfus, bin |
|---|---|---|
| Aynı beden | 688 / 824 | 214 / 322 |
| Az | 712 / 858 | 220 / 332 |
| **Orta** | **735 / 891** | **226 / 341** |
| Çok | 755 / 920 | 231 / 349 |

Kazanç evde yüzde 6. Asıl fark kapıda.

## Kapı açılıyor mu

**Evet.** Kapı bu dönemde 9 kez, her seferinde 5 ile 7 bin yıl kara oluyor. Beden dönem boyunca düzgün değişirse:

| | Değişimin ne kadarı yetiyor | İlk geçiş |
|---|---|---|
| Aynı beden | geçemiyor | yok |
| Az | yüzde 80'i | 2,08 MYÖ |
| **Orta** | **yüzde 30'u** | **2,23 MYÖ, dördüncü açılış** |

Yani öneri ile "az" arasında kapı bakımından yalnız tarih değişiyor.

## Ne kadar sağlam

- **Zayıf: sayıyı kapının eşiğini bilerek seçtim.** Dönem 5'te geçiş için 11 km gerektiğini hesaplamıştım. Yüzdeleri eşiğe göre değil bütçenin alt ucundan aldım, ama en küçük seçenek bile açtığı için sonuç seçimden bağımsız.
- **Zayıf: eşik çok yakın.** Kapı 10,4 km dolayında açılıyor (`insan-19`'daki 11 km yuvarlaktı), haritanın karesi 3,7 km. Önerideki 11,7 km eşiği aşıyor ama payı bir karenin yarısı bile değil.
- **En zayıf: dereler.** Yağmur kesilince iki yerine bir ay dayanırlarsa kapı "çok" sütunuyla bile kapalı. O durumda ata evinde de küçük: 139 / 222 bin.

Yeniden üretim: `insan_donem.py` (`FAZ=6 BAS=d5 ADIM_A=29.1 SU=1.165 EK_AD=_orta`), `insan_kapi_esik.py` (`BEDEN=29.1,1.165`), `insan_kapi.py` (`BASLA=_orta ACIK=5.5`), `insan_bacak_ciz.py`.
