# İnsan 18: deniz çekilince ata kuzeye çıkıyor

**Dönem 5, 2,68 → 2,35 MYÖ. Durum: onaylandı (27 Aralık).** Sahibinin isteği: "Onaylıyorum, beşinci döneme geç". Sıradaki konu güney kapısı; dönemin kalanı ondan sonra.

**Düzeltme (`insan-22`):** yer primatının rekabeti ve karşının iki yırtıcısı hesapta yoktu; 284 ve 182 bin yerine 233 ve 150 bin. Yerler ve yollar aynı.

## Sıçramanın sebebi

Ön koşudaki 216 bin gerçekti, üstelik eksikti: o hesap 18° K'nin kuzeyini saymıyordu. Tamamı 284 bin. Sebep yeni bir beceri değil, **deniz**. İlk büyük buzullarda deniz 51 m alçalıyor, sığ taban kara oluyor.

Serin uç, orman insansısıyla rekabetten önce, taban ne kadar açılırsa:

| Kara olan taban | Ata alanı, bin km² | Nüfus, bin | Kuzey kıyısına ulaşıyor mu |
|---|---|---|---|
| Hiç | 591 | 183 | hayır |
| 20 m'ye kadar | 628 | 200 | hayır |
| 25 m'ye kadar | 733 | 269 | **evet** |
| 35 m'ye kadar | 772 | 289 | evet |
| Tamamı (51 m) | 831 | 320 | evet |

Rekabetten sonra: buzul doruğunda **284 bin**, ılık çağda **182 bin**. Orman insansısı 868 / 613 bin; o da tabana yayılıyor. Etin katkısı eklenmedi.

## İki ayrı olay

**1. Geçici genişleme.** Güney ve doğu kıyılarında açılan düzlük her buzulda dolar, deniz yükselince boşalır.

**2. Kalıcı yeni yer.** 17 ile 22° K arasında, 21° D dolayındaki kıyı atanın hep yaşayabileceği yerdi ama arada kurak kara vardı. Deniz 20 ile 25 m arasında bir düzeye inince kıyı boyunca yol açılıyor. Deniz yükselince orada 33 bin km²'de **22 bin ata kalıyor**.

| | |
|---|---|
| Yolun ilk açılışı | 2,61 MYÖ |
| Bu dönemde açılış sayısı | 7 tam, 1 yarım |
| Her açılışın süresi | yaklaşık 17 bin yıl |
| Atanın kuzeye varması | 2 ile 11 bin yıl |
| Kapalı kaldığı süre | yaklaşık 20 bin yıl, 800 nesil |

Kopukluk her seferinde 25 bin nesil sınırının çok altında bitiyor: **ayrı tür olmaz.**

## Kopuk orman topluluğu birleşiyor

Kuzeydoğudaki 40 bin orman insansısı (`insan-12`), taban açılınca ana ormana ilk kez kendiliğinden bağlanıyor. Tür sayılmaması doğru çıktı.

## Bulduğum hatalar

- **Açılan tabanın aylık yağışı ve sıcaklığı denizinkiydi** (yıllık değerler doğruydu). Düzeltildi; ata nüfusu 322'den 320 bine indi. `faz_ortam.py`'yi kullanan hayvan hesapları yıllık katmanla çalıştı; aylık katmanı okuyan göl hayvanı betikleri ayrıca denetlenmedi, fark yağışta yüzde 1.
- **Rekabet hesabının penceresi** 18° K'de bitiyordu, 24'e çıkarıldı. Dönem 4 yeniden sınandı, aynı; önceki dönemlerde kuzeyde ata yok.

## Ne kadar sağlam

- **Güçlü:** kuzey yolu yalnız 25 m'lik alçalma istiyor; bu dönemin buzulları 50 m iniyor.
- **Zayıf: tabanın kendisi.** İklimi ve bitkisi en yakın karadan kopyalandı (kilitli **VARSAYIM**). Haritadaki düz çizgili ve üçgen biçimler bunun izi. Taban tuzlu ya da bataklık kalırsa geçici genişleme küçülür.
- **Zayıf: tabanda *Megantereon* yok**, bu yüzden ata orada eski karanın iki katına yakın sık (0,56'ya 0,32). Eski karadaki sıklık alınırsa serin uçtaki 320 bin yaklaşık 270 bine iner.
- Dereler kurakta bir ay dayanırsa (serin / ılık, rekabetten önce): 202 / 123 bin; kuzey yine tutuluyor.

## Öneri

1. Geçici genişleme ve kuzey kıyısındaki kalıcı topluluk tarihe girsin.
2. Nüfus iki sayıyla yazılsın: ılıkta 182, buzul doruğunda 284 bin.
3. Beden değişimi yok.

Yeniden üretim: `taban_ay.py f5_serin …`, `insan_donem.py` (`FAZ=5`; `TABAN_EN=0` ile `35`, `BAS=d4`), `insan_rekabet.py`, `insan_taban_ciz.py`. Deniz eğrisi `ritim.py`.
