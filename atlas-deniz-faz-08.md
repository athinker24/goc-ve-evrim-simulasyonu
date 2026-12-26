# Atlas Deniz Fazı 8: sessiz dönem

**1,69 → 1,36 MYÖ. Durum: TASLAK, onay bekliyor; ayrı karar yok.** Türler Deniz Fazı 7'nin sonundaki yerlerinden başlar.

## Durum

Ilık uç +1,5 °C ve +5 m, serin uç −1,5 °C ve −58 m. İç deniz dokuz kez, her seferinde 7 ile 9 bin yıl kopuyor; tuzluluğu binde 1,2 ile 2,5'e iniyor (Faz 7'de 1,7 ile 3,7). 200 m'den sığ deniz ılıkta 7,5, serinde 2,1 milyon km². Yeni tür ve yok oluş yok.

## Faz 7'nin izleme listesi

1. **Kıyı ayısı:** ılık uçtaki daralma durdu (51'den 50 bin km²'ye), serin uçta 58'den 55'e indi. Kaba sayı 1,7 ile 1,9 bin.
2. **Doğu balinası:** serin uçta 39'dan 36 bin km²'ye indi, kabaca 360 ile 1040 hayvan. Batı balinası 250.
3. **İki yaka:** avcı mors ile mors dişli yunus hâlâ buluşuyor, süzgeçli balinalar buluşamıyor (`deniz_kol.py 8`, sıçrama iki katına çıkınca da).

## Olay 1: kıyı ayısı kapana kısıldı

Ilık uçta 125 bin km² uygun kıyının 50'sinde yaşıyor. Kalanın çoğu iç denizin kuzeyinde (71); arada kara duran kıstak var, güney ağzı ise ona çok sıcak. Yüzdüğü mesafe 100 km'den 500 km'ye çıkarılınca bile yalnız 3 bin km² kazanıyor (`deniz_yuzme.py`). Yani daha iyi yüzmesi onu kurtarmaz; evrim satırı yok.

## Olay 2: buzulda yer herkes için azalıyor

Serin uçtaki yerin Faz 5'e göre kaybı: doğu balinası yüzde 22, deniz tembel hayvanı 21, mors dişli yunus 18, deniz ineği 14, kıyı ayısı 13; Desmostylus, uzun boyunlu fok ve batı balinası 11, uzun burunlu yunus 10, avcı mors 5, iki dev avcı 1. Avcı mors ılık uçta ise genişliyor (1055'ten 1132 bin km²'ye).

## Olay 3: acı su balinası

Yazın 616, iç deniz kopukken 289 bin km². Deniz ısınması çarpanı 0,5 ve 1,0 iken 573 ile 645 ve 272 ile 310. En uzun kopuşun sonunda su neredeyse tatlı.

## Kadro

Dolu yer, bin km².

| Tür | Serin | Ilık |
|---|---|---|
| Avcı mors | 445 | 1132 |
| Batı balinası | 250 | 708 |
| Doğu balinası | 36 | 112 |
| Acı su balinası | 289 | 616 |
| Kıyı ayısı | 55 | 50 |
| Desmostylus | 83 | 320 |
| Uzun boyunlu fok | 109 | 321 |
| Deniz tembel hayvanı | 33 | 124 |
| Deniz ineği | 257 | 604 |
| Mors dişli yunus | 305 | 1857 |
| Uzun burunlu yunus | 1659 | 6117 |
| Dev mersin balığı | 37 | 70 |
| Dişli avcı balina (hesap penceresinde) | 31.436 | 34.399 |
| Dev köpekbalığı (hesap penceresinde) | 30.530 | 35.150 |

Balık grupları, uygun su: hamsi ve sardalya 295 / 1314, ringa ve morina 584 / 1354, orkinos 28.804 / 32.028, ırmağa giren balıklar 227 / 325. Dev köpekbalığının yavru sahası 5,8 / 0,7 milyon km².

## Deniz Fazı 9 için izleme listesi

1. Doğu balinası ile deniz tembel hayvanı serin uçta.
2. Kıyı ayısı.
3. Acı su balinası, 9 ile 10 bin yıllık kopuşlarda.

Yeniden üretim: `tools/atlas/deniz_faz.py 8`, `deniz_kol.py 8` (sınama `KAT=2`), `deniz_yuzme.py 8 <km>`, `deniz_ciz8.py`.
