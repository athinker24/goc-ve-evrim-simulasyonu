# İnsan 34: orman kenarı atanın bedenini değiştiriyor mu

**Dönem 11, 0,70 → 0,37 MYÖ. Durum: öneri, onay bekliyor (27 Aralık).** Sahibinin isteği: "Onaylıyorum, on birinci döneme geç". Ata dönem 10'da orman kenarına yerleşti (`insan-31`); bedendeki sonucu kural 5.5'e göre bu dönemde aranır.

## Orman kenarındakiler ayrı bir topluluk değil

Karşı kıta, orman kenarının asıl yeri. Ilık / buzul:

| | Dönem 10 | Dönem 11 |
|---|---|---|
| Ata, etsiz, bin | 535 / 449 | 535 / **266** |
| Orman kenarında yaşayan payı | %11 / 13 | %11 / **23** |
| Kenardakinin en yakın savana uzaklığı | 6 km | 6 km |

Şerit en çok 10 km derin. Aynı topluluk sabah savanda, öğlen ormanda beslenir. Bir özelliğin yalnız şeritte yerleşmesi için şeridin, o özelliğin gen akışına karşı tutunabildiği genişlikte olması gerekir. Eşler 10 ile 20 km uzağa gidiyor ve özellik kuşakta yüzde 1 kazandırıyorsa bu yaklaşık 50 ile 100 km. **Ayrı bir "orman kenarı biçimi" çıkamaz;** değişen bir şey olursa bütün karşı kıtada değişir.

## Tırmanmaya dönüş kazandırıyor mu

Daha uzun kol ve daha iyi tırmanma ormanda yiyeceği artırır, savanda yürüyüşü pahalılaştırır. İkisi de aynı bedende.

| Karşı kıta, bin birey | Ilık | Buzul |
|---|---|---|
| Ormanda yüzde 10 çok yiyecek | +6 | +6 |
| Savanda yüzde 3 az yiyecek | −14 | −6 |
| Kazancı sıfırlayan savan kaybı | yaklaşık %1,3 | yaklaşık %3 |

Atanın onda dokuzu ılıkta, dörtte üçünden çoğu buzulda savanda yaşıyor. Tırmanma lehine bir değişim ancak yürüyüşü neredeyse hiç bozmuyorsa kazandırır. **Önermiyorum.** Bugünkü beden (yuvaya çıkan güçlü omuz, kıvrık parmak) ormandaki işi zaten görüyor.

## Diş

Yoksul mevsimde kökün payı:

| Karşı kıta | Ilık | Buzul |
|---|---|---|
| Ata yalnız savanda yaşasaydı | %42 | %39 |
| Orman kenarıyla | %39 | **%32** |
| Yalnız orman kenarında | %9 | %9 |

Karşıdaki ata azı dişini kök yüzünden büyütmüştü (başlangıca göre yaklaşık yüzde 25, `insan-26`). Kökün payı artık azalıyor; dişi daha da büyütecek baskı kalmadı. Küçültecek kadar da azalmadı: ılıkta beşte ikiye yakını hâlâ kök.

## Öneri

- **Beden değişmez.** Boy, ağırlık, kol, bacak ve beyin aynı.
- **Karşı kıtada azı dişinin büyümesi durur,** yaklaşık yüzde 25'te kalır.
- **Evinde** orman kenarı daha da küçük (nüfusun birkaç yüzdesi); orada da değişmez.
- Yeni resim ve künye gerekmez.

**Yeryüzü'nden:** Tanzanya'nın Issa vadisindeki şempanzeler açık ağaçlıkta da [ormandakiler kadar ağaçta kalıyor](https://pmc.ncbi.nlm.nih.gov/articles/PMC9750136). Yani karışık örtüde yaşamak kendi başına bedeni değiştirmeye zorlamıyor. Savan ve orman şempanzelerinin iskeletini karşılaştıran bir çalışma bulamadım.

## Asıl haber: buzul

Karşı kıtadaki ata buzul doruğunda 449'dan 266 bine iniyor. Orman kenarı olmasaydı 200 bin olurdu. Bu daralma, dönem 11'in geri kalanının ana konusu.

## Sınırlar

- Yüzde 10 yiyecek ve yüzde 3 yürüyüş kaybı deneme değerleridir; bir kolun kaç santim uzayınca ne kazandırdığını hesap vermiyor.
- Orman kenarının besininin yarısını başka hayvanların yemesi VARSAYIM. Hiç yemeseler karşıda ata 595 / 329 bin olur.

Yeniden üretim: `insan_dere.py`, `insan_donem.py` (`FAZ=11 BAS=d10 ADIM_A=29.1 SU=1.165`; önce `EK_AD=_deg`, sonra `ORMAN_A=10 ORMAN_RAK=.5 ORMAN_DISI=d11_deg`), `insan_kapi.py` (aynı orman ayarları, `DAV=1 ACIK=22 NABIZ=2 BATI=kapi10_son`; `ORMAN_RAK=.45`, `ACIK_BESIN=.97`), `insan_kenar_beden.py 11 _son|_on`.
