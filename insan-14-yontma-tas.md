# İnsan 14: yontulmuş taş nerede ve ne zaman başlar

**Dönem 3, 3,34 → 3,01 MYÖ. Durum: öneri, onay bekliyor (27 Aralık).** Sahibinin isteği: "Onaylıyorum, üçüncü döneme geç". Dönemin kalanı bu karardan sonra sunulacak.

## Nerede: iki aday başa baş

Serin uç, bin ata, orman insansısıyla rekabetten sonra. "Leş": iri otobur en az 1500 kg/km².

| | Kuzeydoğu | Batı | Güneydoğu | Orta |
|---|---|---|---|---|
| Nüfus | 24 | 45 | 8 | 66 |
| Yontulabilen volkanik taşa ulaşan | 12 | **16** | 6 | 0,5 |
| Taş ve leş birlikte | 11 | **16** | 4 | 0,5 |
| Taş ve leş var, sırtlan yok | **1,3** | 0,1 | 0,9 | 0,1 |
| Taş, leş ve kılıç dişli (*Megantereon*) | **2,2** | 0 | 0,5 | 0,1 |

- **Batının lehine:** daha çok ata taşa ve leşe ulaşıyor. Taş uzaklığı (5 km), çakıl yolu (0, 50, 300 km) ve otobur eşiği (4000 kg/km²) değiştirilince sıra bozulmuyor.
- **Kuzeydoğunun lehine:** batıda neredeyse her leşin başında sırtlan var ve *Megantereon* yok. Kuzeydoğuda kılıç dişlinin bıraktığı leş var, sırtlansız köşeler var. Yeryüzünde erken insanın [kılıç dişlilerin terk ettiği leş için dev sırtlanla yarıştığı](https://www.nature.com/articles/s41598-023-39776-1.pdf) savunuluyor; bu yorum tartışmalı.
- **Kuzeydoğunun sayısı küçük:** taşa ve leşe ulaşanların yüzde 88'i orada da sırtlanla birlikte.
- **Orta:** volkanik taş yok. Taşla kırma burada en işe yarar; keskin taş burada başlayamaz. Kuvars yüzde 61'ine ulaşılır.

Aradaki fark (11'e 16) rekabet hesabının belirsizliğinden küçük: orman insansısı atayı hiç itmeseydi kuzeydoğuda 21 bin ata taşa ulaşırdı.

## Ne zaman: atlas söylemiyor

Bu sayılar dönem 2, 3 ve 4'te neredeyse aynı. İklim ya da hayvan bir başlangıç anı göstermiyor. Tek belirgin sıçrama dönem 5'in serin ucunda: kuzeydoğuda taşa ulaşan 20 bine çıkıyor, batı 17 bin.

Zaman bu yüzden kuraldan ve Yeryüzü'nden seçilir. Yeryüzünde [Lomekwi 3,3 MYÖ](https://www.wikipedia.org/wiki/Lomekwi) (tartışmalı), düzenli yontma ise [Nyayanga'da 2,6 ile 2,9 ve Gona ile Ledi-Geraru'da 2,6 MYÖ](https://ddd.uab.cat/pub/artpub/2025/322193/NatCom_a2025v16n9401.pdf).

## Öneri

| Dönem | Olay |
|---|---|
| 2 | işlenmemiş taşla kırma (onaylı) |
| **3 (3,34 ile 3,01)** | **kuzeydoğuda** kırarken kopan keskin parça ara sıra kullanılır: deri keser, eti kemikten ayırır. Bilerek yontma yok |
| **4 (3,01 ile 2,68)** | düzenli yontma; el buna uyar (kural 5.5: beden bir dönem gecikir) |

**Yer için gerekçe:** ölçüm iki yeri ayırmaya yetmiyor, batı sayıca biraz önde. Onaylı hikâyeyi değiştirecek kadar güçlü değil; kuzeydoğunun leş koşulu daha uygun. Bu bir hesap sonucu değil, **tercih**.

**Açık kalan:** kuzeydoğu ile batı arasındaki orta savanda volkanik taş yok. Bilginin batıya ulaşması için kuvarsla yontulması gerekir; yoksa batı aynı şeyi ayrıca bulur. Dönem 4'te bakılacak.

## Sınırlar

- Sırtlan ve kılıç dişli yerleri 11 km'lik ızgarada "var ya da yok"; sayıları ve leşin gerçek bolluğu hesaplanmadı.
- Taşın yontulmaya uygunluğu yalnız kaya cinsinden (volkanik) çıkarıldı.
- Buluşun nerede olduğu bir olasılıktır; tablo yalnız fırsatı ölçer.

Yeniden üretim: `insan_donem.py` (`FAZ=3`; `FAZ=4` ve `5` için `BAS=d2`), `insan_alet.py 2 3 4 5` (ortam: `CAKIL_KM`, `TAS_KM`, `UZAN`, `ESIK`, `CIZ`). Dönem 4 ve 5 burada yalnız bu soru için koşuldu, geçicidir.
