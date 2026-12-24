# Atlas varsayımları: kesinleştirme

**Durum: kilitlendi (23 Aralık), ek kural da onaylandı.** Kesin demek "doğru olduğu kanıtlandı" demek değil: değer kilitlenir, dayanağı yazılır, sonraki fazlarda değişmez. Kurgusal bir dünyada bazı değerlerin ölçümü olamaz; onlar sahibin kararıdır.

## Sınama

Faz 1 ile 3, her seferinde bir varsayım değiştirilerek yeniden koşuldu: sıçrama yarım ve iki kat, tür sınırları 2 °C sıcak ve soğuk, yağış yüzde 15 az ve çok, kaynaklı sıcaklık eğrisi.

- **Yedi koşunun hepsinde tutan:** Stegodon güneybatıya geçer (2,4 ile 2,7 milyon km²), gece primatı ara adaya yerleşir, Sarkastodon'un alanının yüzde 86'sından çoğunda Synthetoceras var, yok oluş yok.
- **Bozulabilen:** Elasmotherium'un güneyde kalıcılığı (2 °C sıcakta kaybolur); kıstak kapısında kimin beklediği (Toxodon üç koşuda uzaklaşır).
- **Sınır:** altı koşu eski sıcaklıklarla, yedisi de aşağıdaki yırtıcı başlangıç ekinden önce yapıldı. Tutan dört sonuç yenilenen üç fazda da tutuyor, ama değişiklikler yeni ayarla tek tek yinelenmedi.
- **Sınanmayan:** besin katları, davranış ve kütle değişimleri. Bunlar tasarım kararıdır.

## Kaynakla kilitlenenler

| Varsayım | Kesin değer | Dayanak |
|---|---|---|
| Faz sıcaklığı | aşağıdaki kural | [Clark vd. 2024](https://www.science.org/doi/10.1126/science.adi1908), [Tierney vd. 2020](https://ideas.repec.org/a/nat/nature/v584y2020i7822d10.1038_s41586-020-2617-x.html) |
| Etobur sayısı | av kütlesinin binde 9'u | Carbone ve Gittleman: [10.000 kg av, yaklaşık 90 kg etobur besler](https://doi.org/10.1126/science.1067994) |
| Açık arazide otobur kütlesi | yağıştan, besince fakir toprak çizgisi: log B = 1,96 log P − 2,04, P en çok 1000 mm | [Fritz ve Duncan 1994](https://www.cebc.cnrs.fr/wp-content/uploads/publipdf/1994/FPRSL256.pdf). Eski savan değeri (2160 kg/km²) bunun üçte biriydi |
| Küçük otobur yoğunluğu | 11 kg'da 7,7 birey/km², eğim −0,75 | [su şevroteni](https://animaldiversity.org/accounts/Hyemoschus_aquaticus), [Damuth 1981](https://doi.org/10.1038/290699a0) |
| Küçük etobur yoğunluğu | 0,26 birey/km² (eskisi 0,05) | [Madagaskar fosası, 6 ile 7 kg](https://www.cambridge.org/core/product/512A2C71E777C42B9E60691DD88DF008/core-reader) |
| Kuş sayısı | hiç yazılmaz | ortak bir ölçü bulunamadı |

**Sıcaklık kuralı.** 0,9 MYÖ'den önce ortalama 4 MYÖ'de +4,0 °C; 1,5 MYÖ'ye kadar bin yılda 0,0015 °C, sonra 0,005 °C soğur. Deniz ortalamadan her metre ayrıldıkça 0,05 °C eklenir (−6,1 °C / −120 m oranından). 0,9 MYÖ'den sonra doğrudan bugünden: her metre 0,05 °C; −120 m'de −6 °C, atlasın kapı koşusuyla aynı. Son 0,9 milyon yılın ortalaması böyle, Clark'ın −3,8 °C'sinden yaklaşık 1 °C sıcak kalır; bugünün 0 olması için bu fark kabul edilir. Clark'ın 4 MYÖ hatası ±1,4 °C.

| Faz | 1 | 2 | 3 |
|---|---|---|---|
| Kullanılan, ılık / serin | 3,0 / 1,0 | 2,7 / 0,5 | 2,4 / 0,0 |
| Kurala göre | 4,5 / 3,0 | 4,0 / 2,5 | 3,5 / 2,0 |

Faz 1 ile 3 bu kuralla yenilendi (`tools/atlas/sicaklik.py`, yarım dereceye yuvarlar). Göç olayları aynı kaldı; mamut, Elasmotherium ve Procapra'nın alanı yarının altına indi, Faz 2'deki "mamut güneye nabız atıyor" olayı düştü, kıstakta Hyaenodon ile Bathornis artık beklemiyor.

## Sınamayla kilitlenenler

| Varsayım | Kesin değer | Neden yeter |
|---|---|---|
| Karadan sıçrama | D 0 ile 3: 30 km, 4 ile 6: 75, 7 ile 9: 150, 10 üstü: 300 | yarısı da iki katı da ana olayları değiştirmiyor. Gerçek ölçek: [İskandinavya vaşağı ortalama 47 ile 148, en çok 428 km](https://www.researchgate.net/profile/John_Odden/publication/230447482_Spatial_and_temporal_variation_in_natal_dispersal_by_Eurasian_lynx_in_Scandinavia/links/00b7d5162e189f3409000000.pdf) |
| Kıyıda yüzme | dalgıç kuş 150 km, mangrov geyiği 75 km | tasarım |
| Mangrov | denizden en çok 13 m yüksek, kıyıya 35 km | toplam alan bugünkü mangrova eşit |
| Yörünge düzlemi gerilemesi | yılda 18,85 yay saniyesi | 15 ile 22 arası kapı paylarını en çok 6 puan oynatır |
| 2,6 MYÖ'den önceki dipler | −8'den −22 m'ye | hiçbir kapının eşiğine ulaşmıyor; ada kapısı yalnız 2,71 MYÖ'de tam eşikte |

## Sahibin kararları (23 Aralık)

1. **Sıcaklık:** kural kabul edildi, Faz 1 ile 3 yenilendi.
2. **−120 m'lik buz:** atlasın dışındaki bir kutup karasında. Atlasa kara çizilmez, kapı takvimi değişmez.
3. **Tür sınırları:** `tools/atlas/esle.py` içindeki değerler tasarım değeri olarak kilitli. Yalnız evrim ya da sahibin kararı değiştirir.
4. **Başlangıç:** boğaz hep vardı; Stegodon büyük kıtanın güney kıyısına ancak 4 MYÖ dolayında vardı.

## Yenileme sırasında eklenen (onaylandı, 23 Aralık)

**Büyük yırtıcının başlangıç yeri.** Kural "en büyük uygun parça"ydı. Yeni iklimde bu, Panthera blytheae'yi alanının yalnız yüzde 15'inde av olan bir parçaya koyuyordu. Artık 21,5 kg'dan ağır yırtıcı, avının en çok bulunduğu parçadan başlar. Değişenler: Panthera'nın avlı alanı yüzde 53 ile 71'e çıktı ama yeri 480'den 339 bin km²'ye indi (Faz 2); Plesiogulo 293'ten 63'e, Huracan 730'dan 565'e daraldı.

## İstisna (sahibin kararı, 23 Aralık)

Pachycrocuta, Faz 4'ten başlayarak göçebe artiodaktilin yaşadığı çölden 300 km'ye kadar geçebilir. Başka tür ve boşlukta 150 km kuralı geçerli.

## Tür sınırı (sahibin kararı, 23 Aralık, Faz 10)

Kesintisiz 25 bin nesil kopuk kalan topluluk ayrı türdür. Kopukluk hem kapılarda hem kıta içinde ölçülür (`tools/atlas/kopukluk.py`) ve sıçrama mesafesi iki katına çıkınca da sürmesi gerekir.

**VARSAYIM:** kardeş türlerin yerleri birbirine değdiğinde her yer yakındaki sığınağın türüne verilir.

## Soğukta tropik orman (sahibin kararı, 23 Aralık, Faz 11)

Ilık uçta tropik orman (biyom 1, 2) olan yer, serin uçta hep yeşil (biyom 4) kalıyor ve en soğuk ayı 15,5 °C'nin altına inmiyorsa tropik orman sayılır. 15,5 °C, atlasın bitki yönteminin (BIOME1) özgün tropik eşiği; atlas haritada 18 °C kullanıyor. Atlas değişmez, kural yalnız tür alanlarında ve Faz 10'dan başlayarak uygulanır. Faz 7 ile 9'da denendi: orman türlerinin serin yeri yüzde 5 ile 35 büyüyor, sönme ve yerleşme sonuçları değişmiyor; o belgeler yenilenmedi.

Soğumanın büyüklüğü ayrıca denetlendi: alçak enlem karaları son buzulda [5,8 ± 0,6 °C soğudu](https://www.nature.com/articles/s41586-021-03467-6.pdf), modelde ekvator karası 5,8 °C soğuyor.

## Buzul sığınağı (sahibin kararı, 24 Aralık)

**VARSAYIM:** sekiz tür (Hexaprotodon, dev nehir timsahı, Euceratherium, 13-C, Hyaenodon, Dorcatherium, doğu Sivatherium'u, doğu kolobini) her soğuk dönemi haritanın göstermediği küçük bir sığınakta atlatır. Sığınak, hesabın yetersiz kaldığı fazdan bir önceki fazın serin yerinde sayılır (`faz_yayil.py`, `SIG`); hayvanlar orada seyrektir, sayıları bilinmiyor.

Hesap bunu desteklemiyor: serin uçta timsaha 2 ile 7, Hyaenodon'a 6 ile 7, Euceratherium ile 13-C'ye 1 bin km²'den az, öbür dördüne hiç yer bırakmıyor. Genel kural değildir; dev ada kemirgeni ile Plesiogulo sönmüş kalır.

## Hâlâ varsayım

Türlerin 4 MYÖ'deki başlangıç yerleri; ada kaplumbağasının otobur payı; haliç timsahının okyanusu geçmediği; aynı yerde yaşayan benzer çiftlerin besinle ya da mekânla ayrıştığı; kıstağın deniz hâlindeki biçimi. Son dördü hiçbir sınamaya girmedi.
