# İnsan 43: dönem 14

**330 → 660 bin yıl sonra. Durum: kesin (28 Aralık).** Sahibinin isteği: "Onaylıyorum. Bundan sonra insana ulaşana kadar hiç durma, sorma." Buradan sonraki kararlar bu yetkiyle verildi.

## Sonuç

**Büyük beyin evin tamamına, sonra güney kapısından karşı kıtanın çoğuna yayılıyor.** Hâlâ tek tür.

| Bin birey, dönem sonu | Ilık | Buzul | Dönem 13 |
|---|---|---|---|
| Ata, evinde, etle | 151 | 235 | 144 / 225 |
| Ata, karşı kıtada | 607 | 481 | 547 / 399 |
| Orman insansısı | 650 | 600 | 642 / 600 |
| Yontan doğu | 64 | 83 | 57 / 78 |

Yontan ata taşı artık 30 km taşıyor; buzulda kopan iki doğu parçası birleşti. Batıda yontan 16 / 12 bin.

## Önce bir düzeltme

`insan-42`'de küçük ile büyük beyinli atayı eşit hızla ürüyor saymıştım. Doğru değil: batının ve karşı kıtanın küçük beyinlileri daha hızlı ürüyor (yılda yüzde 2,0; doğuda 1,6). Yeniden hesaplandı.

| Büyük beynin yayılması için gereken doğum aralığı, yıl | Ilık | Buzul |
|---|---|---|
| Evin batısı | 3,9 | 5,2 |
| Evin kuzeyi | 4,7 | 4,1 |
| Karşı kıta, bütün | 4,0 | 3,9 |
| Karşı kıta, batı ucu | 3,9 | 3,8 |

Onaylanan aralık 3,75 ile 4,1 yıldı (`insan-41`). **3,75 her yerde yetiyor, 4,1 batıda ve karşı kıtada yetmiyor.** Bu yüzden 3,75 geçerli: yavru ortalama yaklaşık 1,6 yıl erken paylaşıma geçer. Karar aynı, payı daha dar. Kazma değneği olmadan gereken aralık karşı kıtada 3,3; o zaman yayılma yok.

Bu sayılar bugünkü insana ayarlı ölçüyle. Karekök ölçüsüyle batıda 3,4, karşı kıtada 3,5 gerekirdi; yayılma orada durur.

## Karşı kıta ne kadar değişti

| Büyük beyinli pay, % | 1. açılış sonu | 2. | 3. | Dönem sonu |
|---|---|---|---|---|
| Evin batısı | 98 | 100 | 100 | 100 |
| Kapı ile 5° B arası | 4 | 80 | 80 | 94 |
| 5 ile 20° B arası | 0 | 67 | 69 | 78 |
| Batı ucu | 0 | 6 | 33 | 83 |

- **Bir cep kalıyor:** 5 ile 12° B arasında, keseli kılıç dişlinin en çok öldürdüğü yerde yavaş üreyen büyük beyinli ata tutunamıyor. Orada beyin 360 ile 400 cm³.
- **Eski soy silinmiyor.** Karışma hesabında karşıdakilerin genel soyunun yalnız yüzde 1,0 ile 1,3'ü evden. İşe yarayan özellikler geçiyor, geri kalanı yerli kalıyor: kış kürkü, iri azı dişi, yüksek yuva sürüyor. Bu hesap yayılan biçimle birlikte gelen soyu saymadığı için bir alt sınır.
- Kazanç yarıya inerse batı ucunda pay yüzde 58; kökten yararlanma yüzde 10 artarsa yayılma kapının çevresinde kalıyor.

## Tek tür mü

Evet. En uzun kapanış 54 bin yıl, yaklaşık 2200 kuşak; sınır 25 bin. Dönem başındaki iki katlık beyin farkı da yayılmayla kapandı.

## Dişler, taş, kıstak

- **Diş:** kökün payı arttığı için azı dişi küçülmüyor. Batıda da değişmiyor.
- **Yontma üçüncü kez bulunuyor mu:** karşı kıtada bu dönem yüzde 8, dönem 6'dan beri birikmiş yüzde 49. **Bulunmuyor**, ama eşikte. Kapının dibindeki 1,6 bin yontandan sonraki taş 2190 km ötede.
- **Kıstak:** 1430 / 1680 km uzakta; yol yok.

## Ne kadar sağlam

- Karşı kıtanın yırtıcıları iki kat öldürürse 375 / 231 bin.
- Sonuç üç varsayımın birlikte tutmasına bağlı: kökten yüzde 25 fazla yararlanma, 3,75 yıllık aralık, insana ayarlı ölçü. Biri düşerse büyük beyin evin doğusunda kalır.

## Dönem 15 için izleme listesi

1. Ateş: 690 ile 750 cm³'ten sonra kullanabiliyor mu?
2. Beden: 36 kg'lık beden daha büyük beyni ve yavruyu taşır mı?
3. Yontma karşı kıtada bulunuyor mu (birikmiş olasılık yüzde 50'yi geçiyor)?
4. 5 ile 12° B arasındaki küçük beyinli cep.

Yeniden üretim: `insan_donem.py` ve `insan_kapi.py` (`ILK=15.4 ARA=3.98 KOK=1.25 ACIK_BESIN=.963`, öbür ayarlar `insan-41`), `insan_secilim.py 14 ev|karsi 688 380`, `YAZ=3.75 SEK=_a insan_secilim.py 14 karsi 688 380 1.25`, `insan_dalga_kapi.py _kurk _a` (`TAKVIM=36:59,54:56,45:66`), `insan_pay_ciz.py`, `insan_karisma.py`, `insan_bati.py`, `insan_et.py 14` (`TASI=30`). Sonuç `veri-donem/insan/d14*`.
