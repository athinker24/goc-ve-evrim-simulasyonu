# Atlas Deniz Fazı 4: deniz ikiye bölünüyor

**3,01 → 2,68 MYÖ. Durum: onaylandı (26 Aralık).** Türler Deniz Fazı 3'ün sonundaki yerlerinden başlar.

## Durum

Köprü Kıstağı 3,0 MYÖ'de kara olur ve bir daha su olmaz. İç denizin tek kapısı artık güney ağzı; bu fazda hep açık. Ilık uç +3,0 °C ve +13 m, serin uç +1,0 °C ve −21 m. 20 m'den sığ deniz ılıkta 1179, serinde 1882 bin km². Güney ağzı kışın 26 ile 27, yazın 33 ile 34 °C.

## Olay 1: iç denizin balinaları mahsur

Kıstak kapanınca küçük süzgeçli balina ikiye ayrılır; `deniz_kopma.py 4` iki yönde de geçiş bulmadı. Öbür beş hayvan (yunus, deniz ineği, mors dişli yunus, dişli avcı balina, dev köpekbalığı) güney ağzından iki yönde de geçiyor.

- **Yerleri:** iç denizdekiler yazın 223 ile 500, okyanustakiler 627 ile 1403 bin km². Deniz ısınması çarpanı 0,5 ve 1,0 iken iç denizdekiler 381 ile 639.
- **Sayaç:** nesil 22 yıl alındı (**VARSAYIM**; Güney Kutbu minke balinası [yaklaşık 22 yıl](https://animaldiversity.org/accounts/Balaenoptera_bonaerensis)). Faz sonunda yaklaşık 14.500 nesil, 2,60 MYÖ'de yaklaşık 18.000. Tür sınırı 25.000: iç deniz ilk kez kopup tatlılaşana kadar **ayrı tür olamaz**, alt tür kalır. Bunun için neslin 16 yıldan kısa olması gerekirdi.
- **Evrim:** Karar 1. Göç kısalır: kışlak ile yazlık artık aynı denizde.

## Olay 2: soğuk kıyının iki yerlisi sıcakta daralıyor

Desmostylus batı kıyısından çıkamıyor; kıyı ayısının az bir bölümü doğuda. Deniz yükselince sığlıkları inceliyor, alçalınca genişliyor.

| Bin km² | Faz 1 | Faz 2 | Faz 3 | Faz 4 |
|---|---|---|---|---|
| Kıyı ayısı, ılık uç | 312 | 218 | 145 | 120 |
| Kıyı ayısı, serin uç | 224 | 273 | 299 | 227 |
| Desmostylus, ılık uç | 162 | 164 | 124 | 112 |
| Desmostylus, serin uç | 379 | 411 | 433 | 303 |

Kilitli yoğunluk kurallarıyla (küçük etobur ve otobur, eğim −0,75) kaba sayı, ılık uçta: 100 kg'lık kıyı ayısı yaklaşık 4 bin, 1 tonluk Desmostylus yaklaşık 29 bin birey. Kütleler **VARSAYIM**, kaynak bulunamadı; kural da kara hayvanları için. İkisi de bu fazda sönmez.

## Olay 3: mors dişli yunus iç denize giriyor

Güney ağzı serinledikçe iç denizdeki yeri 8 ile 11'den 62 ile 88 bin km²'ye çıktı. Evrim satırı yok.

## Kadro

Dolu yer, bin km².

| Tür | Serin | Ilık |
|---|---|---|
| Avcı mors | 863 | 1078 |
| Küçük süzgeçli balina, yazın | 849 | 1903 |
| Kıyı ayısı | 227 | 120 |
| Desmostylus | 303 | 112 |
| Uzun boyunlu fok | 250 | 338 |
| Deniz tembel hayvanı | 123 | 110 |
| Deniz ineği | 1136 | 768 |
| Mors dişli yunus | 1286 | 1970 |
| Uzun burunlu yunus | 4083 | 6181 |
| Dev mersin balığı | 39 | 81 |
| Dişli avcı balina (hesap penceresinde) | 34.174 | 34.859 |
| Dev köpekbalığı (hesap penceresinde) | 34.093 | 36.488 |

Balık grupları, uygun su: hamsi ve sardalya 909 / 1115, ringa ve morina 1053 / 1203, orkinos 31.612 / 32.612, ırmağa giren balıklar 222 / 362. Yok oluş ve yeni tür yok.

Kıstağın kapanması gerçek dünyada akıntıları ve besini de değiştirdi. Atlasın akıntıları bugünkü (kapalı kıstaklı) denizin; açık kıstaklı akıntı hesaplanmadığı için bu etki ölçülmedi.

## Sahibin kararı (26 Aralık)

1. İç denizin balinası: yüzde 15 küçülür ve ayrı alt tür olur. Yolu kısaldı, uzun göç için yağ deposuna gerek azaldı; yüzde 15, kuralın yüzde 10 ile 25 bütçesinde. Küçülmenin yönü tasarım kararıdır, hesaptan çıkmaz.

## Deniz Fazı 5 için izleme listesi

1. İç deniz 2,60 MYÖ'de ilk kez okyanustan kopar ve tatlılaşır. İçeride kim kalır?
2. Küçük balina alt türü dayanır mı, söner mi?
3. Kıyı ayısı ılık uçta daralmayı sürdürüyor mu?

Yeniden üretim: `tools/atlas/deniz_faz.py 4`, `deniz_kopma.py 4`, `deniz_ciz4.py`.

**Yeniden hesap (26 Aralık):** Faz 5'te üç hata düzeltildi ve sayılar yenilendi: deniz alçalınca açılan taban sığ deniz sayılmıyor; dik kıyıda kareden dar sığ şerit yüzde 10 payla sayılıyor (ince ızgarada ölçüldü: yüzde 9 ile 14); ırmak ağzı çekilen denizle birlikte taşınıyor. Olaylar aynı kaldı. 0,5 ve 1,0 ısınma çarpanlı sınamalar yinelenmedi, sayıları eski hesaptandır.
