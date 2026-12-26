# Atlas Deniz Fazı 3: kıstağın son suyu

**3,34 → 3,01 MYÖ. Durum: onaylandı (26 Aralık).** Türler Deniz Fazı 2'nin sonundaki yerlerinden başlar.

## Durum

Kıstak son kez su; Faz 4'ün hemen başında kara olur. Ilık uç +3,5 °C ve +15 m, serin uç +2,0 °C ve −16 m. 20 m'den sığ deniz ılıkta 1251, serinde 2937 bin km². Güney ağzı kışın 27 ile 28, yazın 34 °C.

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

Süzgeçli balinanın iç denizdeki topluluğu yazın 454 ile 527 bin km² tutuyor. Güney ağzı kışın bile kışlak sınırının (24 °C) üstünde. Yunusun güney ağzı yolu Faz 2'de açıldı.

**İleriye bakış.** İç deniz okyanustan ilk kez 2,60 MYÖ'de kopar ve onaylı varsayıma göre tatlılaşır. Balina o âna kadar yaklaşık 400 bin yıl yalnız kalır. Tür sınırı 25 bin nesil: nesli 16 yıldan kısaysa ayrı tür olur, uzunsa olmaz. Nesil süresi Faz 4 belgesinde.

## Olay 2: deniz tembel hayvanı ağırlaşıyor

Onaylı ayrım: inek sığda yaprak otlar, tembel hayvan kök söker ve 35 m'ye kadar iner (**VARSAYIM**, eskisi 20 m).

- **Yeri:** serinde 102'den 146'ya, ılıkta 73'ten 77 bin km²'ye çıktı.
- **İneksiz payı:** serinde 36, ılıkta yalnız 6 bin km². Ayrımı derinlik değil, yenen parça sağlıyor.
- **Evrim:** kemikleri yoğunlaşır, dipte yürürken yüzeye kalkmaz; pençeleri kalınlaşır. Gerçek Thalassocnus'ta kemik yoğunluğu [ilk türden son türe doğru artıyor](https://pmc.ncbi.nlm.nih.gov/articles/PMC3973278).
- **Zayıf nokta:** 35 m iyimser. Deniz çayırının derinlik sınırını [ışık belirler](https://pmc.ncbi.nlm.nih.gov/articles/PMC6787196); besinli su bulanık olur, gerçek sınır daha sığ olabilir.

## Kadro

Dolu yer, bin km².

| Tür | Serin | Ilık |
|---|---|---|
| Avcı mors | 971 | 1077 |
| Küçük süzgeçli balina, yazın | 1284 | 1856 |
| Kıyı ayısı | 299 | 145 |
| Desmostylus | 433 | 124 |
| Uzun boyunlu fok | 282 | 341 |
| Deniz tembel hayvanı | 146 | 77 |
| Deniz ineği | 1645 | 814 |
| Mors dişli yunus | 1706 | 1897 |
| Uzun burunlu yunus | 5410 | 6290 |
| Dev mersin balığı | 63 | 85 |
| Dişli avcı balina (hesap penceresinde) | 34.415 | 34.971 |
| Dev köpekbalığı (hesap penceresinde) | 34.686 | 36.816 |

Balık grupları, uygun su: hamsi ve sardalya 913 / 1041, ringa ve morina 1147 / 1194, orkinos 32.029 / 32.804, ırmağa giren balıklar 281 / 372.

Kıyı ayısı ile Desmostylus ılık uçta Faz 2'dekinden dar (218'den 145'e, 164'ten 124'e). Yok oluş ve yeni tür yok.

## Deniz Fazı 4 için izleme listesi

1. Süzgeçli balina: ayrılık sayacı başlar.
2. Kıyı ayısı ile Desmostylus ılık dönemlerde daralmayı sürdürüyor mu?
3. Kıstak kapanınca batı koyu ile iç denizin batı ucu nasıl değişir?

Yeniden üretim: `tools/atlas/deniz_faz.py 3` ve `3 kapali`, `deniz_kopma.py 3`, `deniz_ciz3.py`.

**Yeniden hesap (26 Aralık):** Faz 5'te üç hata düzeltildi ve sayılar yenilendi: deniz alçalınca açılan taban sığ deniz sayılmıyor; dik kıyıda kareden dar sığ şerit yüzde 10 payla sayılıyor (ince ızgarada ölçüldü: yüzde 9 ile 14); ırmak ağzı çekilen denizle birlikte taşınıyor. Olaylar aynı kaldı. 0,5 ve 1,0 ısınma çarpanlı sınamalar yinelenmedi, sayıları eski hesaptandır.
