# İnsan 36: ata buzula nasıl uyuyor

**Dönem 12, 0,37 MYÖ → bugün. Durum: öneri, onay bekliyor (27 Aralık).** Sahibinin isteği: "Devam" (dönem 11'in onayı). Dönem 12'nin iki iklim ucu dönem 11'le aynı; dört buzul doruğu var, sonuncusu 21 bin yıl önce.

## Baskı

Karşı kıtadaki ata her buzulda 535 binden 266 bine iniyor. İki sebep: soğuk ve keseli kılıç dişli (`insan-35`). Evinde ikisi de yok sayılır: soğuğa dayanmak evde buzulda yalnız 5 bin ata kazandırıyor. **Uyum karşı kıtada aranır.**

## Yollar

Karşı kıta, bin birey:

| Ata neye uyarsa | Ilık | Buzul | Kazanç neye dayanıyor |
|---|---|---|---|
| Hiçbir şey değişmez | 535 | 266 | |
| **Kış kürkü yüzde 10 daha yalıtkan (sınır 10 → 7 °C)** | **547** | **399** | ısı hesabı |
| Beden yüzde 25 iri (42 → 52 kg) | 610 | 454 | gündüz ölümünün dörtte bir azalacağı VARSAYIMI |
| Aynı iri beden, ölüm azalmazsa | 463 | 273 | |
| Kürk ve yüzde 10 iri beden | 568 | 444 | kısmen varsayım |
| Ateş (gece ölümü yarıya, sınır 5 °C) | 924 | 981 | ikisi de VARSAYIM |

**Isı hesabı** (`insan_isi.py`; memelilerin ortalama ısı üretimi ve kaybı): kürkün yalıtımı yüzde 10 artınca atanın ısı üretimini artırmadan dayandığı sıcaklık 3,3 °C düşüyor. Bedenin yüzde 25 irileşmesi yalnız 1,2 °C düşürüyor. Soğuk için en ucuz yol kürk.

**İri beden:** daha çok yiyor (yüzde 15, VARSAYIM). Kazancının tamamı "iri hayvan daha az avlanır" kabulünden geliyor. Avcı 120 ile 150 kg; 10 kg fazlanın onu ne kadar durduracağını hesap vermiyor.

**Ateş:** kazancı hepsinden büyük, ama önermiyorum. Karşı kıtadaki ata, kapının dibi dışında, taş yontmuyor; beyni 360 ile 400 cm³. Yeryüzü'nde ateş *yakmanın* en eski kanıtı [Barnham'da yaklaşık 400 bin yıllık](https://www.ucl.ac.uk/news/2025/dec/british-discovery-shows-humans-made-fire-350000-earlier-thought); onu yakanların beyni atanınkinin birkaç katıydı. Ateşi *kullanmanın* izleri daha eski, ama yorumu tartışmalı.

## Öneri

**Karşı kıtadaki ata soğuk mevsimde daha sık ve uzun kıllanır; dayandığı en soğuk ay 10'dan 7 °C'ye iner.** Yalıtım yüzde 10 artar, onaylı bütçenin (yüzde 10 ile 25) alt ucunda.

- Buzulda yaşadığı yer 1999'dan 2470 bin km²'ye çıkıyor. Haritada 10° B dolayındaki boşluk doluyor.
- Kılıç dişlinin olmadığı yerde yaşayan ata 122'den 223 bine çıkıyor: kürk, dolaylı olarak yırtıcıdan da kurtarıyor.
- **Yeryüzü'nden:** Japon makağının kürkü [yaşadığı yer soğudukça kalınlaşıyor](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-japanese-macaque/).
- **Evinde değişmez.** Kapı çevresinin ötesinde soy karışmıyor (`insan-35`), özellik karşıda kalabilir.
- Boy, ağırlık, beyin, diş ve davranış aynı.

Karşı kıtanın biçimi artık evdekinden üç şeyle ayrılıyor: iri azı dişi, yüksek yuva ve kalabalık topluluk, kış kürkü. Bu, dışarıdan görülen ilk fark.

## Sınırlar

- 10 °C sınırının kendisi VARSAYIM. Isı hesabı yalnız kaymayı veriyor.
- Kürk ılık çağda fazla ısı demek. Hesapta bedeli yok; mevsimlik olduğu için küçük saydım (VARSAYIM). 10° enlemde gün uzunluğu yıl içinde az değişir; kürkün hangi işaretle uzayacağı açık soru.
- Karşıdaki yırtıcılar iki kat öldürürse kürkle 346 / 225 bin, kürksüz (dönem 11) 339 / 123 bin. Kürkün kazancı bu denemede de sürüyor.

Yeniden üretim: `insan_donem.py` (`FAZ=12 BAS=d11`; önce `EK_AD=_deg`, sonra `ORMAN_A=10 ORMAN_RAK=.5 ORMAN_DISI=d12_deg`; `SOGUK_A=7 EK_AD=_s7`), `insan_kapi.py` (`DAV=1 ACIK=22 NABIZ=2 BATI=kapi11_son`; `SOGUK_A`, `GUN_C`, `GECE_C`, `ACIK_BESIN`, `BASLA`), `insan_isi.py`, `insan_kurk_ciz.py`.
