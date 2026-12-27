# İnsan 31: ata daralmaya nasıl uyuyor

**Dönem 10, 1,03 → 0,70 MYÖ. Durum: öneri, onay bekliyor (27 Aralık).** Sahibinin isteği: "Onaylıyorum, onuncu döneme geç".

## Dönemin baskısı

Buzullar derinleşiyor: deniz −95 m, serin uç −5 °C, karada yağış yüzde 28 az. Güney kapısı altı kez, toplam 138 bin yıl açık; ikisi uzun (58 ve 40 bin yıl). Ata hiç değişmezse:

| Bin birey, buzul doruğu | Dönem 9 | Dönem 10 |
|---|---|---|
| Karşı kıta | 549 | **385** |
| Evinde (rekabetle, etsiz) | 198 | 223 |

Ilık çağda ikisi de neredeyse aynı kalıyor (karşı 482 → 469, evinde 126 → 126). Baskı buzulda ve karşı kıtada.

## Üç yol

Kazanç, bin birey, ılık / buzul. Evinde orman insansısıyla rekabet sayıldı; orman satırlarında ata onunla aynı ormana da giriyor.

| Ata neye dayanırsa | Karşı kıta | Evinde |
|---|---|---|
| Soğuk: en soğuk ay sınırı 10'dan 8 °C'ye | +5 / +43 | +2 / +1 |
| Soğuk: 5 °C'ye | +12 / +98 | +2 / +10 |
| Kuraklık: yağış sınırı 700'den 600 mm'ye | +19 / +28 | +7 / +11 |
| Kuraklık: 500 mm'ye | +20 / +37 | +8 / +12 |
| Orman kenarı: 5 km içeride yaşar | +26 / +26 | +7 / +5 |
| **Orman kenarı: 10 km içeride yaşar** | **+66 / +65** | +12 / +12 |

Karşı kıtadaki orman satırlarında yiyeceğin yarısını başka hayvanlar yiyor sayıldı (VARSAYIM). Rakipsiz sayılırsa 10 km'nin kazancı +130 / +127.

- **Kuraklık** az kazandırıyor ve 600 mm'den sonra duruyor.
- **Soğuk** yalnız buzulda işe yarıyor. 5 °C'ye dayanan bir ata buzulda orman kenarını geçiyor, ama ılık çağda kazancı küçük. 42 kg'lık, ateşi ve örtüsü olmayan bir bedenin buna ulaşacağını gösteren bir hesabım yok.
- **Orman kenarı** her iki çağda da işe yarıyor. Yitirilen savanın üçte biri ile yarısı zaten ormana dönmüştü (`insan-30`).

Üç adım aynı ölçüyle kıyaslanamaz: 2 °C, 100 mm ve 10 km'nin bedence hangisinin daha kolay olduğunu hesap söylemiyor.

## Neden karşı kıta

Evinde ormanın sahibi var. Atanın girebileceği orman kenarının ılıkta yüzde 83'ünde, buzulda yüzde 60'ında orman insansısı yaşıyor. Karşı kıtada o tür yok.

| Yeni orman kenarı, ılık / buzul | Yer, bin km² | Birey, bin |
|---|---|---|
| Karşı kıta | 239 / 251 | 66 / 65 |
| Evinde, orman insansısının olmadığı yer | 20 / 42 | 5 / 5 |

## Öneri

**Ata, orman insansısının yaşamadığı ormanlarda kenardan 10 km içeriye yerleşir (VARSAYIM).** Şimdiye kadar oradan yalnız geçiyordu. Kural her yerde aynı; sonucu karşı kıtada büyük, evinde küçük.

- **Davranış:** gündüz iki örtüden de yer, savanda kök, ormanda meyve. Yuvasını orman kenarındaki ağaçlara yapar (karşı kıtada zaten yüksek yuva kuruyor, `insan-24`).
- **Beden değişmez.** Tırmanabiliyor; ağaçta yuva yapıyor. Orman besininin dişe ve ele etkisi olursa kural 5.5'e göre sonraki döneme kalır.
- **Kapatmadığı açık:** karşı kıta buzulda 449 bine çıkar, yine de dönem 9'un 549 bininin altında.

**Yeryüzü'nden:** Zeller ve arkadaşlarına göre erken *Homo* [önce açık yerlerde yaşıyor, sonra ormanlara da yayılıyor](https://www.pubmed.gov/37167387/) ve çeşitli ortamların yan yana olduğu yerleri seçiyor. Kapalı ormana tam bu zamanda yerleştiğine dair doğrudan bir kanıt bulamadım.

## Hesaba eklenen iki hayvan

Karşı kıtanın orman kartalı (`14-G`) atanın avcıları arasında yoktu. Ata şimdiye kadar savanda yaşadığı için etkisi küçük: 472 yerine 469 bin. Dönem 6 ile 9'un karşı kıta sayıları benzer ölçüde, yüzde 1'den az yüksek; değiştirmedim. İri orman kemirgeni (`15-A`) yere düşen meyveyi yer; yukarıdaki yarı paya bu yüzden gerek var.

## Sınırlar

- Yarı pay ve 10 km varsayımdır. 5 km ile kazanç yarıdan aza iner, soğuk o zaman buzulda öne geçer.
- Orman kenarı haritada ince şeritler; ölçüm karesi 3,7 km.

Yeniden üretim: `insan_dere.py`, `insan_donem.py` (`FAZ=10 BAS=d9 ADIM_A=29.1 SU=1.165`; `SOGUK_A`, `YAGIS_A`, `ORMAN_A`, `EK_AD`), `insan_kapi.py` (`DAV=1 ACIK=14 NABIZ=2 BATI=kapi9_on`; aynı ayarlar, `ORMAN_RAK=.5`, `BASLA`), `insan_rekabet.py` (`GIR`), `insan_kenar.py 10 _or10r _on` (`CIZ`).
