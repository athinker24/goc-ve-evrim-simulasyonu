# Atlas Deniz Fazı 7: tek balinadan üç tür

**2,02 → 1,69 MYÖ. Durum: TASLAK, bir karar sahibin onayını bekliyor.** Türler Deniz Fazı 6'nın sonundaki yerlerinden başlar.

## Durum

Ilık uç +2,0 °C ve +5 m, serin uç −1,0 °C ve −55 m. İç deniz dokuz kez, her seferinde 6 ile 8 bin yıl kopuyor; tuzluluğu binde 1,7 ile 3,7'ye iniyor (Faz 6'da 2,5 ile 5,3). 200 m'den sığ deniz ılıkta 7,5, serinde 2,2 milyon km².

## Olay 1: okyanus balinası ikiye ayrılıyor

Batı ile doğu Faz 6'nın başından beri buluşamıyor; bu fazda da, sıçrama iki katına çıkınca da buluşamadılar (`deniz_kol.py 7`). Nesil 22 yıl alınınca (**VARSAYIM**) 25 bin nesil 1,80 MYÖ'de doluyor.

| | Batı balinası | Doğu balinası |
|---|---|---|
| Yazlık, ılık / serin, bin km² | 692 / 263 | 118 / 39 |
| Kışlık, ılık / serin, bin km² | 498 / 363 | 902 / 398 |
| Kaba sayı, serin uç | 2,6 ile 7,6 bin | 390 ile 1130 |
| Yazlığında ringa, serin uç | yüzde 79 | yüzde 97 |

Sayılar Deniz Fazı 6'nın yoğunluğuyla (km²'de 0,01 ile 0,029). Gerçek dünyada benzeri var: kuzey Atlantik, kuzey Pasifik ve güney denizlerinin sağ balinaları [üç ayrı tür](https://pmc.ncbi.nlm.nih.gov/articles/PMC5490463) sayılıyor.

**Zayıf nokta:** doğunun serin uçtaki sayısı düşük. İleriye bakıldı: Faz 10 ve 11'in daha sert buzullarında doğunun uygun yazlığı 50 ve 47 bin km², yani daha fazla daralmıyor. Karar 1.

## Olay 2: kıyı ayısı daralıyor

Yalnız batıda. Ilık uçta 80 (Faz 5), 61 (Faz 6), 51 bin km²; serin uçta 63, 61, 58. Kaba sayı 1,7 ile 2 bin. Bu fazda sönmez.

## Olay 3: acı su balinası

Yazın 582, iç deniz kopukken 272 bin km² (Faz 6'da 550 ve 237). Deniz ısınması çarpanı 0,5 ve 1,0 iken 497 ile 621 ve 250 ile 290. Su her kopuşta biraz daha tatlı. Sahibin acı suya dayanma kararı sürer; tam tatlı su Faz 10'da.

## Kadro

Dolu yer, bin km².

| Tür | Serin | Ilık |
|---|---|---|
| Avcı mors | 452 | 1091 |
| Batı balinası | 263 | 692 |
| Doğu balinası | 39 | 118 |
| Acı su balinası | 272 | 582 |
| Kıyı ayısı | 58 | 51 |
| Desmostylus | 90 | 313 |
| Uzun boyunlu fok | 116 | 321 |
| Deniz tembel hayvanı | 39 | 124 |
| Deniz ineği | 274 | 611 |
| Mors dişli yunus | 331 | 1861 |
| Uzun burunlu yunus | 1753 | 6081 |
| Dev mersin balığı | 34 | 70 |
| Dişli avcı balina (hesap penceresinde) | 31.553 | 34.485 |
| Dev köpekbalığı (hesap penceresinde) | 30.645 | 35.324 |

Balık grupları, uygun su: hamsi ve sardalya 304 / 1244, ringa ve morina 604 / 1276, orkinos 29.000 / 32.216, ırmağa giren balıklar 229 / 323. Yok oluş yok; dev köpekbalığının yavru sahası 5,9 / 0,7 milyon km².

## Sahibin kararı (bekliyor)

1. Doğu balinası: öneri, yaşasın ve ayrı tür olsun. Ringa sürüsü avlamaya uzmanlaşsın; batıdaki kabukluyla beslenmeyi sürdürsün. Uzmanlaşma yönü tasarım kararıdır.

## Deniz Fazı 8 için izleme listesi

1. Kıyı ayısının ılık uçtaki yeri daralmayı sürdürüyor mu?
2. Doğu balinası serin uçta.
3. Avcı mors ile mors dişli yunus hâlâ iki yakayı birleştiriyor mu?

Yeniden üretim: `tools/atlas/deniz_faz.py 7`, `deniz_kol.py 7` (sınama `KAT=2`), `deniz_ciz7.py`.
