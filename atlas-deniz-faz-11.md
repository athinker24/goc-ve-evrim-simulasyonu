# Atlas Deniz Fazı 11: en alçak deniz

**0,70 → 0,37 MYÖ. Durum: TASLAK, bir karar sahibin onayını bekliyor.** Türler Deniz Fazı 10'un sonundaki yerlerinden başlar.

## Durum

Ilık uç 0 °C ve +6 m, serin uç −6,0 °C ve −119 m. 200 m'den sığ deniz ılıkta 7,6, serinde 2,0; 20 m'den sığ olan 1,0 ve 0,4 milyon km². İç deniz dört kez kopuyor: 14, 64, 67 ve 49 bin yıl, sonunda tatlı su. Yeni tür yok.

## Olay 1: kıyı ayısı tükenme sınırında

Serin uçta 35'ten 20 bin km²'ye indi, kabaca 690 hayvan. Bu düzey fazda üç kez (−109, −119, −101 m) yaklaşılıyor. Uygun kıyı var ama ince bir şerit: deniz tabanı hızla derinleşiyor. Daha derine dalabilseydi (`deniz_dalis.py`):

| Dalış sınırı | Buzulda bin km² | Hayvan | Sıcakta bin km² |
|---|---|---|---|
| 20 m (şimdi) | 20 | 690 | 67 |
| 30 m | 29 | 990 | 250 |
| 40 m | 37 | 1260 | 389 |

Karar 1.

## Olay 2: buzulda kalan yer

Faz 10'a göre kayıp, serin uç: Desmostylus yüzde 43 (23 bin km², kabaca 6 bin hayvan), deniz tembel hayvanı 17 (15 bin km², 13 bin hayvan), mors dişli yunus 17, deniz ineği 15, batı balinası 12, uzun boyunlu fok 11, avcı mors ile uzun burunlu yunus 8. Doğu balinası 50'den 47'ye, kabaca 470 ile 1360 hayvan. Hepsi dayanır sayıldı.

**Belirsizlik:** deniz soğuması çarpanı 1,0 alınırsa deniz tembel hayvanı serin uçta 8, deniz ineği 46 bin km²'ye iner. Tembel hayvan o durumda kabaca 7 bin hayvandır.

Dev köpekbalığının yavru sahası 0,46 milyon km² (Faz 10'da 0,51).

## Olay 3: iç deniz

Kopukken yunusun alt türü 932, acı su balinası 456, deniz ineği 95, dev mersin balığı 37 bin km². En uzun kopuş 67 bin yıl; yunusta 3 ile 7 bin nesil (nesil 10 ile 20 yıl, **VARSAYIM**), tür sınırının altında.

## İki yaka

Avcı mors ile mors dişli yunus iki yönde de buluşuyor. Batı ve doğu balinası buluşamıyor.

## Düzeltme

İlk koşuda kıyı ayısı sıfırlandı. Hesap kıyıyı tek sıçrayışta 125 m alçaltıyor, hayvan geniş açılan tabanın gerisinde kalıyordu. Gerçekte kıyı binlerce yılda çekilir ve hayvan onunla kayar. `deniz_faz.py` ile `deniz_kol.py` artık ara düzeylerden geçiyor. Faz 10 yeniden hesaplandı ve belgesine işlendi.

## Kadro

Dolu yer, bin km².

| Tür | Serin | Ilık |
|---|---|---|
| Avcı mors | 322 | 1234 |
| Batı balinası | 161 | 764 |
| Doğu balinası | 47 | 97 |
| Acı su balinası | 456 | 735 |
| Kıyı ayısı (20 m dalışla) | 20 | 67 |
| Desmostylus | 23 | 368 |
| Uzun boyunlu fok | 74 | 325 |
| Deniz tembel hayvanı | 15 | 124 |
| Deniz ineği | 149 | 621 |
| Mors dişli yunus | 141 | 1930 |
| Uzun burunlu yunus | 1405 | 6146 |
| Dev mersin balığı | 37 | 74 |
| Dişli avcı balina (hesap penceresinde) | 30.235 | 34.298 |
| Dev köpekbalığı (hesap penceresinde) | 29.122 | 34.969 |

Balık grupları, uygun su: hamsi ve sardalya 238 / 1331, ringa ve morina 456 / 1617, orkinos 20.223 / 31.418, ırmağa giren balıklar 284 / 361.

## Sahibin kararı (bekliyor)

1. Kıyı ayısı: öneri, 40 m'ye dalmayı öğrensin ve yaşasın. Midyeyle beslenen başka bir memeli, su samuru, [en derin avlanışlarında ortalama 61, en çok 100 m'ye](https://pubs.usgs.gov/publication/1013530) iniyor. Yönü hesaptan çıkmaz, tasarım kararıdır. Yan etkisi: sıcak dönemde yeri altı kata yakın büyür. Dalmazsa bu fazda söner.

## Deniz Fazı 12 için izleme listesi

1. Üç buzul daha (67, 67 ve 75 bin yıl) ve bugüne varış.
2. Doğu balinası ile Desmostylus.
3. Kıyı ayısı, karara göre.

Yeniden üretim: `tools/atlas/deniz_faz.py 11` (sınama `ARASIZ=1`: ara düzeysiz; `OKY`), `deniz_kol.py 11`, `deniz_dalis.py 11`, `deniz_ciz11.py`.
