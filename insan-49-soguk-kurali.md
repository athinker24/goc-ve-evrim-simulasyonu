# İnsan 49: soğuk kuralı, gerçek dünyaya göre

**Dönem 17'nin sonu. Durum: soğuk kuralı geçerli; hayvan kayıpları kullanılmıyor.** Karar (28 Aralık, sahibin sözü): "o hayvanların insanların bu dönemde yok olmadığını varsayalım. Yani atlası bugünü göstersin". Sahibinin isteği: "-10 kuralını gerçek dünyaya göre düzenleyelim".

## Yeryüzü ne diyor

**Avcı toplayıcılar için −10 °C'de bir sınır yok.** Yana'da insanlar [32 bin yıl önce Kuzey Kutup Dairesi'nin ötesinde yaşadı](https://en.wikipedia.org/wiki/Yana_Rhinoceros_Horn_Site); o yörenin bugünkü ocak ortalaması [−47 °C](https://epic.awi.de/54045/1/bor12476.pdf). Soğuk insanı durdurmuyor, seyreltiyor.

Eğri [Binford'un 339 topluluğundan](https://cran.r-project.org/web/packages/binford/index.html) sayıldı. Balığa az dayananlar alındı (besinin %35'inden azı), çünkü bu hesapta deniz ürünü yok. −35 satırında öyle topluluk yok; besinin en az yarısını avdan alan iki topluluk kullanıldı.

| En soğuk ay, °C | 100 km²'ye düşen kişi | Besinde kara avının payı | Topluluk |
|---|---|---|---|
| −10 ile 0 | 5,8 | %45 | 35 |
| −20 ile −10 | 2,6 | %75 | 14 |
| −30 ile −20 | 0,9 | %68 | 14 |
| −40 ile −30 | 0,45 | %55 | 2 |

Kayıttaki en soğuk topluluk −37 °C ile Yukagirler.

## Yeni kural

1. İnsan en soğuk ayı −37 °C'ye kadar olan yerde yaşar.
2. 0 °C'nin altında yoğunluk yukarıdaki eğriyi geçemez.
3. Yöredeki av da yetmeli: yılda ölen otçulların yenebilir etinin en çok %40'ı (VARSAYIM). Bu ayrı hesap eğriye yakın çıkıyor: −30 ile −20 arasındaki ortanca av 100 km²'de 1,3 kişiyi besler, ölçülen 0,9.
4. Soğukta insan başına av baskısı, besindeki av payı kadar artar.

Bu, dikilmiş kürk giysi gerektirir. `insan-46` künyesinde dikilmiş örtü zaten var.

## İnsanda ne değişiyor

| | Eski | Yeni |
|---|---|---|
| Yaşadığı yer, milyon km² | 13,3 (%41) | **22,2 (%68)** |
| Nüfus, gerçekçi yoğunlukla | 1,69 milyon | 1,65 milyon |
| −10 °C'den soğukta | 0 | 205 bin kişi, 8,8 milyon km² |

Nüfus artmıyor: kuzeye yayılan 205 bin kişi, −10 ile 0 °C arasındaki kuşağın fazla kalabalık sayılmış olmasını ancak kapatıyor (529 binden 288 bine). Boş kalan tek büyük yer çöller: 10,5 milyon km².

## Hayvanlarda ne değişiyor

**Sönen tür 10'dan 17'ye çıkıyor.** Eskilerin hepsi yine sönüyor. Yeni yedisi:

| Tür | İnsansız | Eski kural | Yeni kural |
|---|---|---|---|
| Dev deve | 21.300 | 20.000 | 820 |
| Mızrak boynuzlu otlayıcı | 12.700 | 12.000 | 580 |
| Bataklık geyiği | 10.300 | 10.300 | 700 |
| Elasmotherium | 6.300 | 6.000 | 80 |
| Homotherium | 6.200 | 5.800 | 730 |
| Mamut | 4.300 | 4.000 | 280 |
| Kuzey Elasmotherium'u | 1.700 | 1.700 | 190 |

Kıl payı yaşayan: Euceratherium, 1.020 hayvan. Bozkır atı 12.600, Sarkastodon 2.600, tarak boynuzlu geyik 55.100 hayvanla kalıyor.

## Ne kadar sağlam

| Deneme | Sönen tür |
|---|---|
| Soğukta yoğunluk yarı | 11 |
| Av baskısı her yerde yarı | 6 |
| **Ana hesap** | **17** |
| Soğukta yoğunluk iki kat | 21 |
| Av baskısı her yerde iki kat | 22 |

- **İki Elasmotherium** beş denemede de sönüyor. Öbür beşi (mamut, dev deve, Mızrak boynuzlu otlayıcı, Bataklık geyiği, Homotherium) baskı yarıya inince yaşıyor.
- Binford'un yoğunlukları son yüzyıllardan; ateşli silah, kürk ticareti ve salgın görmüş toplulukları da içerir. Buzul insanı için en yakın ölçü, aynı şey değil.
- Kuzeyin av ayarı insanı ilk kez gören kıtalardan (Amerikalar, Avustralya). İklimin payı büyükse kayıp fazla gösteriliyor.
- Balık ve deniz ürünü yok; kuzey kıyıları ve göller olduğundan seyrek görünüyor.

## Karar

1. Yeni soğuk kuralı −10 sınırının yerine geçti.
2. "Hayvanlarda ne değişiyor" bölümü kullanılmıyor: hiçbir tür sönmüyor.

Yeniden üretim: `GERCEK=1 SOGUK=-37 EK_AD=_g GECICI=50 ADIM=100 DENIZ=30 SECIM=30 insan_dunya.py`, `insan_etki.kos('dunya17_g.npz')`, `insan_soguk_ciz.py`. Binford verisi depoya konmadı (CRAN `binford` 0.1.0, GPL-3).

## Atlasa işlendi (28 Aralık)

Sahibinin sözü: "Onaylıyorum, tarihleri kaydır ve insanı haritaya koy". Atlasın bugünü artık dönem 17'nin sonu; bu repodaki "bugün" (dönem 12'nin sonu) orada 1,65 milyon yıl önce. Hayvan tarihi atlasta 5,65 milyon yıl önce başlar. Bu repodaki belgelerin tarihleri değiştirilmedi. `veri-donem/insan/d17-dunya.npz`'ye boş yerlerin nedeni eklendi (`neden`: 1 çok kurak, 2 çok soğuk, 3 buz, 4 ulaşılmamış). Atlas dalı: `insan-cagi`, yayına girmedi.
