# Atlas Deniz Fazı 4: deniz ikiye bölünüyor

**3,01 → 2,68 MYÖ. Durum: TASLAK, bir karar sahibin onayını bekliyor.** Türler Deniz Fazı 3'ün sonundaki yerlerinden başlar.

## Durum

Köprü Kıstağı 3,0 MYÖ'de kara olur ve bir daha su olmaz. İç denizin tek kapısı artık güney ağzı; bu fazda hep açık. Ilık uç +3,0 °C ve +13 m, serin uç +1,0 °C ve −21 m. 20 m'den sığ deniz ılıkta 1179, serinde 3792 bin km². Güney ağzı kışın 26 ile 27, yazın 33 ile 34 °C.

## Olay 1: iç denizin balinaları mahsur

Kıstak kapanınca küçük süzgeçli balina ikiye ayrılır; `deniz_kopma.py 4` iki yönde de geçiş bulmadı. Öbür beş hayvan (yunus, deniz ineği, mors dişli yunus, dişli avcı balina, dev köpekbalığı) güney ağzından iki yönde de geçiyor.

- **Yerleri:** iç denizdekiler yazın 500 ile 619, okyanustakiler 804 ile 1403 bin km². Deniz ısınması çarpanı 0,5 ve 1,0 iken iç denizdekiler 381 ile 639.
- **Sayaç:** nesil 22 yıl alındı (**VARSAYIM**; Güney Kutbu minke balinası [yaklaşık 22 yıl](https://animaldiversity.org/accounts/Balaenoptera_bonaerensis)). Faz sonunda yaklaşık 14.500 nesil, 2,60 MYÖ'de yaklaşık 18.000. Tür sınırı 25.000: iç deniz ilk kez kopup tatlılaşana kadar **ayrı tür olamaz**, alt tür kalır. Bunun için neslin 16 yıldan kısa olması gerekirdi.
- **Evrim:** Karar 1. Göç kısalır: kışlak ile yazlık artık aynı denizde.

## Olay 2: soğuk kıyının iki yerlisi sıcakta daralıyor

Kıyı ayısı ile Desmostylus batı kıyısından çıkamıyor. Deniz yükselince sığlıkları inceliyor, alçalınca genişliyor.

| Bin km² | Faz 1 | Faz 2 | Faz 3 | Faz 4 |
|---|---|---|---|---|
| Kıyı ayısı, ılık uç | 146 | 149 | 110 | 90 |
| Kıyı ayısı, serin uç | 192 | 255 | 285 | 342 |
| Desmostylus, ılık uç | 161 | 163 | 123 | 110 |
| Desmostylus, serin uç | 390 | 425 | 451 | 502 |

Kilitli yoğunluk kurallarıyla (küçük etobur ve otobur, eğim −0,75) kaba sayı, ılık uçta: 100 kg'lık kıyı ayısı yaklaşık 3 bin, 1 tonluk Desmostylus yaklaşık 29 bin birey. Kütleler **VARSAYIM**, kaynak bulunamadı; kural da kara hayvanları için. İkisi de bu fazda sönmez.

## Olay 3: mors dişli yunus iç denize giriyor

Güney ağzı serinledikçe iç denizdeki yeri 8 ile 12'den 62 ile 122 bin km²'ye çıktı. Evrim satırı yok.

## Kadro

Dolu yer, bin km².

| Tür | Serin | Ilık |
|---|---|---|
| Avcı mors | 1101 | 1078 |
| Küçük süzgeçli balina, yazın | 1423 | 1903 |
| Kıyı ayısı | 342 | 90 |
| Desmostylus | 502 | 110 |
| Uzun boyunlu fok | 298 | 338 |
| Deniz tembel hayvanı | 169 | 110 |
| Deniz ineği | 2122 | 756 |
| Mors dişli yunus | 2241 | 2020 |
| Uzun burunlu yunus | 6024 | 6262 |
| Dev mersin balığı | 114 | 140 |
| Dişli avcı balina (hesap penceresinde) | 34.286 | 34.859 |
| Dev köpekbalığı (hesap penceresinde) | 34.349 | 36.488 |

Balık grupları, uygun su: hamsi ve sardalya 1236 / 1115, ringa ve morina 1361 / 1203, orkinos 31.688 / 32.612, ırmağa giren balıklar 535 / 637. Yok oluş ve yeni tür yok.

Kıstağın kapanması gerçek dünyada akıntıları ve besini de değiştirdi. Atlasın akıntıları bugünkü (kapalı kıstaklı) denizin; açık kıstaklı akıntı hesaplanmadığı için bu etki ölçülmedi.

## Sahibin kararı (bekliyor)

1. İç denizin balinası: öneri, yüzde 15 küçülsün ve ayrı alt tür olsun. Yolu kısaldı, uzun göç için yağ deposuna gerek azaldı; yüzde 15, kuralın yüzde 10 ile 25 bütçesinde. Küçülmenin yönü tasarım kararıdır, hesaptan çıkmaz.

## Deniz Fazı 5 için izleme listesi

1. İç deniz 2,60 MYÖ'de ilk kez okyanustan kopar ve tatlılaşır. İçeride kim kalır?
2. Küçük balina alt türü dayanır mı, söner mi?
3. Kıyı ayısı ılık uçta daralmayı sürdürüyor mu?

Yeniden üretim: `tools/atlas/deniz_faz.py 4`, `deniz_kopma.py 4`, `deniz_ciz4.py`.
