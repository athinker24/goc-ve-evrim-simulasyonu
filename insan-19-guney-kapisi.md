# İnsan 19: ata güney kapısından geçer mi

**Dönem 5, 2,68 → 2,35 MYÖ. Durum: onaylandı, ata bu dönemde geçmiyor (27 Aralık).** Sahibinin isteği: "Onaylıyorum, güney kapısına geç".

**Düzeltme (`insan-22`):** yer primatının rekabeti ve karşının iki yırtıcısı hesapta yoktu; karşıdaki 811 bin yerine yaklaşık 440 bin. Yerler ve yollar aynı.

## Sonuç

**Onaylı kurallarla geçemiyor, ama kıl payı.** Kapı bu dönemde 7 kez, her seferinde 4 ile 5 bin yıl kara oluyor. Batıdaki ata kapının ağzında yaşıyor; engel uzaklık ya da süre değil, geçidin ortasındaki **susuz savan**. Kurak mevsim 7 ay sürüyor ve kalıcı su seyrek.

| Kural | Onaylı değer | Kapının açıldığı değer |
|---|---|---|
| Yaşam alanları arasında geçilen açık arazi | en çok 25 km (TAHMİN) | 31 km |
| Yaşam yerinin kalıcı suya uzaklığı | en çok 10 km | 11 km (ince ölçümle 10,4; `insan-21`) |
| Kurak ayda "su" sayılan dere | 50 l/s | 25 l/s (30'da kapalı) |

Tek satırın değişmesi yetiyor. Deniz −46, −48 ya da −51 m olunca eşikler aynı kalıyor.

Ters yönde: dereler yağmur kesildikten sonra bir ay dayanırsa kapı 100 km'lik adımla bile kapalı. Yani sonuç iki yana da oynuyor; bunu harita çözünürlüğü (bir kare 3,7 km) ayıramaz.

## Geçseydi

Karşıda uygun yer çok (ılıkta 2,65 milyon km², evindekinin yaklaşık 4 katı) ve orman insansısı yok.

| Açılıştan sonra | Alan, bin km² | Nüfus, bin |
|---|---|---|
| 1. açılışın sonu | 10 | 4 |
| Aynı çevrimin ılık çağı | 725 | 255 |
| 2. çevrim | 1918 | 514 |
| 3. çevrim (yaklaşık 110 bin yıl) | 2646 | 811 |

Kapı yalnız 2 bin yıl açık kalsa da sonuç aynı (3. çevrimde 811 bin). Bu bir **üst sınır**: karşıdaki meyve yiyen primatların rekabeti hesapta yok. Yırtıcılardan kılıç dişli metateryan (15-G) ve pusucu metateryan (14-D), *Megantereon* gibi sayıldı (VARSAYIM). Belirleyici olan yer değil, geçişin kendisi.

İki yaka yaklaşık 32 bin yıl, yani 1300 nesil ayrı kalırdı: ayrı tür olmazdı.

## Orman insansısı

Geçemez. Kapıda orman yok; 120 km'lik açık arazi adımı gerekir, onun sınırı 5 km.

## Öneri: bu dönemde geçmesin

1. Onaylı kural bunu söylüyor. Kuralı sonucu gördükten sonra 25'ten 31 km'ye çekmek, istenen sonucu seçmek olur.
2. Kapı 0,9 MYÖ'ye kadar 40 kez daha açılıyor. Her dönemde yeniden sınanır.
3. Sınır, ata değişince değişir: daha uzun yürüyen bacak, su taşıma, kökten su alma. Kıtadan çıkış böylece bir kazanıma bağlanır. Kazanım henüz kararlaştırılmadı.

Seçenek: sınır 31 km'ye çıkarılırsa ata dönem 5'te aletsiz çıkar. O zaman dönem 1 ile 5 aynı sınırla yeniden hesaplanmalı.

## Dayanak ve eksikler

- 25 km bir TAHMİN; ata için doğrudan ölçü bulamadım. Savan şempanzesinde Fongoli topluluğunun yurdu 63 km² ([derleme](https://pmc.ncbi.nlm.nih.gov/articles/PMC6612355)), yani çapı kabaca 9 km (daire varsayımıyla benim hesabım).
- Kaynak suları hesapta yok. Doğu Afrika'da 450'den çok kaynak haritalandı, çoğu yıl boyu tatlı su veriyor ([Cuthbert ve arkadaşları 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5460002)). Kapıda tek bir kaynak geçişi açabilir; atlasın kaynak verisi yok.
- `insan-01` güneybatıda 344 ile 660 bin km² uygun yer yazıyordu. O ilk kaba elemeydi; buradaki sayı bugünkü yaşama kurallarıyla ve 3,3 km ızgarayla.

Yeniden üretim: `KITA=gb insan_dere.py <uç> 5`, `insan_kapi_esik.py` (`TABAN_EN`, `DERE_EK=_t1`), `insan_kapi.py` (`ADIM_A=35 EK_AD=_a35`), `insan_kapi_ciz.py`.
