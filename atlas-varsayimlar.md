# Atlas varsayımları: kesinleştirme

**Durum: öneri, sahibin kararını bekliyor (23 Aralık).** Kesin demek "doğru olduğu kanıtlandı" demek değil: değer kilitlenir, dayanağı yazılır, sonraki fazlarda değişmez. Kurgusal bir dünyada bazı değerlerin ölçümü olamaz; onlar sahibin kararıdır.

## Sınama

Faz 1 ile 3, her seferinde bir varsayım değiştirilerek yeniden koşuldu: sıçrama yarım ve iki kat, tür sınırları 2 °C sıcak ve soğuk, yağış yüzde 15 az ve çok, kaynaklı sıcaklık eğrisi.

- **Yedi koşunun hepsinde tutan:** Stegodon güneybatıya geçer (2,4 ile 2,7 milyon km²), gece primatı ara adaya yerleşir, Sarkastodon'un alanının yüzde 86'sından çoğunda Synthetoceras var, yok oluş yok.
- **Bozulabilen:** Elasmotherium'un güneyde kalıcılığı (2 °C sıcakta kaybolur); kıstak kapısında kimin beklediği (Toxodon üç koşuda uzaklaşır).
- **Sınanmayan:** besin katları, davranış ve kütle değişimleri. Bunlar tasarım kararıdır.

## Kaynakla kilitlenenler

| Varsayım | Kesin değer | Dayanak |
|---|---|---|
| Faz sıcaklığı | aşağıdaki kural | [Clark vd. 2024](https://www.science.org/doi/10.1126/science.adi1908), [Tierney vd. 2020](https://ideas.repec.org/a/nat/nature/v584y2020i7822d10.1038_s41586-020-2617-x.html) |
| Etobur sayısı | av kütlesinin binde 9'u | Carbone ve Gittleman: [10.000 kg av, yaklaşık 90 kg etobur besler](https://doi.org/10.1126/science.1067994) |
| Açık arazide otobur kütlesi | yağıştan, besince fakir toprak çizgisi: log B = 1,96 log P − 2,04, P en çok 1000 mm | [Fritz ve Duncan 1994](https://www.cebc.cnrs.fr/wp-content/uploads/publipdf/1994/FPRSL256.pdf). Şimdiki savan değeri (2160 kg/km²) bunun üçte biriydi |
| Küçük otobur yoğunluğu | 11 kg'da 7,7 birey/km², eğim −0,75 | [su şevroteni](https://animaldiversity.org/accounts/Hyemoschus_aquaticus), [Damuth 1981](https://doi.org/10.1038/290699a0) |
| Küçük etobur yoğunluğu | 0,26 birey/km² (eskisi 0,05) | [Madagaskar fosası, 6 ile 7 kg](https://www.cambridge.org/core/product/512A2C71E777C42B9E60691DD88DF008/core-reader) |
| Kuş sayısı | hiç yazılmaz | ortak bir ölçü bulunamadı |

**Sıcaklık kuralı.** 0,9 MYÖ'den önce ortalama 4 MYÖ'de +4,0 °C; 1,5 MYÖ'ye kadar bin yılda 0,0015 °C, sonra 0,005 °C soğur. Deniz ortalamadan her metre ayrıldıkça 0,05 °C eklenir (−6,1 °C / −120 m oranından). 0,9 MYÖ'den sonra doğrudan bugünden: her metre 0,05 °C; −120 m'de −6 °C, atlasın kapı koşusuyla aynı. Son 0,9 milyon yılın ortalaması böyle, Clark'ın −3,8 °C'sinden yaklaşık 1 °C sıcak kalır; bugünün 0 olması için bu fark kabul edilir. Clark'ın 4 MYÖ hatası ±1,4 °C.

| Faz | 1 | 2 | 3 |
|---|---|---|---|
| Kullanılan, ılık / serin | 3,0 / 1,0 | 2,7 / 0,5 | 2,4 / 0,0 |
| Kurala göre | 4,5 / 3,0 | 4,0 / 2,5 | 3,5 / 2,0 |

Kural kabul edilirse Faz 1 ile 3'ün sayıları yenilenir. Olaylar aynı kalır; mamut, Elasmotherium ve Procapra'nın alanı yarının altına iner, kıstakta Hyaenodon ile Bathornis artık beklemez.

## Sınamayla kilitlenenler

| Varsayım | Kesin değer | Neden yeter |
|---|---|---|
| Karadan sıçrama | D 0 ile 3: 30 km, 4 ile 6: 75, 7 ile 9: 150, 10 üstü: 300 | yarısı da iki katı da ana olayları değiştirmiyor. Gerçek ölçek: [İskandinavya vaşağı ortalama 47 ile 148, en çok 428 km](https://www.researchgate.net/profile/John_Odden/publication/230447482_Spatial_and_temporal_variation_in_natal_dispersal_by_Eurasian_lynx_in_Scandinavia/links/00b7d5162e189f3409000000.pdf) |
| Kıyıda yüzme | dalgıç kuş 150 km, mangrov geyiği 75 km | tasarım |
| Mangrov | denizden en çok 13 m yüksek, kıyıya 35 km | toplam alan bugünkü mangrova eşit |
| Yörünge düzlemi gerilemesi | yılda 18,85 yay saniyesi | 15 ile 22 arası kapı paylarını en çok 6 puan oynatır |
| 2,6 MYÖ'den önceki dipler | −8'den −22 m'ye | hiçbir kapının eşiğine ulaşmıyor; ada kapısı yalnız 2,71 MYÖ'de tam eşikte |

## Sahibin kararı gerekenler

1. Sıcaklık kuralı kabul edilip üç faz yenilensin mi?
2. −120 m'lik buz nerede? Atlasın buzu yalnız yaklaşık 8 m'yi açıklıyor.
3. Tür sınırları (`tools/atlas/esle.py`) tasarım değeri olarak kilitlensin mi?
4. Üç kara 4 MYÖ'de neden ayrı başlıyor, Stegodon neden daha önce geçmedi?
