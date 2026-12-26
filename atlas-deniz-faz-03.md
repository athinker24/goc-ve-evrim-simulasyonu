# Atlas Deniz Fazı 3: kıstağın son suyu

**3,34 → 3,01 MYÖ. Durum: TASLAK, sahibin onayını bekliyor.** Türler Deniz Fazı 2'nin sonundaki yerlerinden başlar.

## Durum

Kıstak son kez su; Faz 4'ün hemen başında kara olur. Ilık uç +3,5 °C ve +15 m, serin uç +2,0 °C ve −16 m. 20 m'den sığ deniz ılıkta 1251, serinde 3525 bin km². Güney ağzı kışın 27 ile 28, yazın 34 °C.

## Olay 1: kıstak kapanınca yalnız süzgeçli balina bölünür

Kıstak kara sayıldı, bir yakadaki hayvanlar silindi, kalanlar 9 iklim çevrimi yayıldı (`deniz_kopma.py`). Soru: boşalan yakaya güney ağzından varabiliyorlar mı?

| Tür | İçten dışa | Dıştan içe |
|---|---|---|
| Küçük süzgeçli balina | hayır | hayır |
| Uzun burunlu yunus | evet | evet |
| Deniz ineği | evet | evet |
| Mors dişli yunus | evet | evet |
| Dişli avcı balina | evet | evet |
| Dev köpekbalığı | evet | evet |

Süzgeçli balinanın iç denizdeki topluluğu yazın 454 ile 548 bin km² tutuyor. Güney ağzı kışın bile kışlak sınırının (24 °C) üstünde. Yunusun güney ağzı yolu Faz 2'de açıldı.

**İleriye bakış.** İç deniz okyanustan ilk kez 2,60 MYÖ'de kopar ve onaylı varsayıma göre tatlılaşır. Balina o âna kadar yaklaşık 400 bin yıl yalnız kalır. Tür sınırı 25 bin nesil: nesli 16 yıldan kısaysa ayrı tür olur, uzunsa olmaz. Küçük süzgeçli balinanın nesil süresini bilmiyorum; Faz 5'te karar ister.

## Olay 2: deniz tembel hayvanı ağırlaşıyor

Onaylı ayrım: inek sığda yaprak otlar, tembel hayvan kök söker ve 35 m'ye kadar iner (**VARSAYIM**, eskisi 20 m).

- **Yeri:** serinde 102'den 159'a, ılıkta 71'den 76 bin km²'ye çıktı.
- **İneksiz payı:** serinde 46, ılıkta yalnız 8 bin km². Ayrımı derinlik değil, yenen parça sağlıyor.
- **Evrim:** kemikleri yoğunlaşır, dipte yürürken yüzeye kalkmaz; pençeleri kalınlaşır. Gerçek Thalassocnus'ta kemik yoğunluğu [ilk türden son türe doğru artıyor](https://pmc.ncbi.nlm.nih.gov/articles/PMC3973278).
- **Zayıf nokta:** 35 m iyimser. Deniz çayırının derinlik sınırını [ışık belirler](https://pmc.ncbi.nlm.nih.gov/articles/PMC6787196); besinli su bulanık olur, gerçek sınır daha sığ olabilir.

## Kadro

Dolu yer, bin km².

| Tür | Serin | Ilık |
|---|---|---|
| Avcı mors | 1035 | 1077 |
| Küçük süzgeçli balina, yazın | 1338 | 1856 |
| Kıyı ayısı | 285 | 110 |
| Desmostylus | 451 | 123 |
| Uzun boyunlu fok | 296 | 341 |
| Deniz tembel hayvanı | 159 | 76 |
| Deniz ineği | 2060 | 803 |
| Mors dişli yunus | 2097 | 1948 |
| Uzun burunlu yunus | 6056 | 6372 |
| Dev mersin balığı | 114 | 143 |
| Dişli avcı balina (hesap penceresinde) | 34.484 | 34.971 |
| Dev köpekbalığı (hesap penceresinde) | 34.829 | 36.816 |

Balık grupları, uygun su: hamsi ve sardalya 1161 / 1041, ringa ve morina 1214 / 1194, orkinos 32.098 / 32.804, ırmağa giren balıklar 530 / 650.

Kıyı ayısı ile Desmostylus ılık uçta Faz 2'dekinden dar (149'dan 110'a, 163'ten 123'e). Yok oluş ve yeni tür yok.

## Deniz Fazı 4 için izleme listesi

1. Süzgeçli balina: ayrılık sayacı başlar.
2. Kıyı ayısı ile Desmostylus ılık dönemlerde daralmayı sürdürüyor mu?
3. Kıstak kapanınca batı koyu ile iç denizin batı ucu nasıl değişir?

Yeniden üretim: `tools/atlas/deniz_faz.py 3` ve `3 kapali`, `deniz_kopma.py 3`, `deniz_ciz3.py`.
