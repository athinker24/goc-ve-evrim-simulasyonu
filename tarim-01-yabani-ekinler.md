# Tarım 1: yabani ekinlerin yerleri

**Durum: onaylandı (1 Ocak 2027).** Sahibi: "Onaylıyorum, evcilleşebilecek hayvanlara geç". Çerçeve (sahibi onayladı): son buzul 10 bin yıl önce bitti, tarım onun içinde doğar, büyük ölçekli tarım 3.000 ile 2.000 yıl önce tamamlanır, atlasın bugünü 17-18. yüzyıl düzeyi ("hikaye o dönemde geçecek"). Atlastaki 1,65 milyon kişi ve on halk tarımdan önceki hal olur. Ara tarihler VARSAYIM.

## Yöntem

Ekinlerin yabani atalarının Yeryüzü'nde kaydedildiği yerler (GBIF), o yerlerin iklimi (WorldClim 2.1), aynı iklim Dünyam'da. Altı ölçü: en soğuk ay, en sıcak ay, yıllık yağış, yağışın sıcak yarıyıldaki payı, kurak ay sayısı, en yağışlı üç ay. Yerin altısı da kayıtların %5 ile %95'i arasındaysa uygun. Tropik ekinlerde yağış payına bakılmaz.

Betikler: `tools/atlas/tarim_yabani_indir.py`, `tarim_yabani.py`, `tarim_yabani_kume.py`, `tarim_yabani_ciz.py`.

## Sonuç

Bin km². Dar: %10 ile %90; geniş: %2,5 ile %97,5. Yurt: önerilen halkın yakınındaki payı.

| Ekin | Dar | Orta | Geniş | Önerilen yurt | Yurtta (orta) |
|---|---|---|---|---|---|
| Buğday | 132 | 369 | 734 | Kuzeybatı kıyısı (6) | 238 |
| Arpa | 0 | 25 | 453 | Kuzeybatı kıyısı (6) | 16 |
| Nohut, mercimek | 167 | 325 | 951 | Kuzeybatı kıyısı (6) | 258 |
| Bezelye, bakla | 315 | 814 | 1353 | Kuzeybatı kıyısı (6) | 465 |
| Keten | 98 | 240 | 580 | Kuzeybatı kıyısı (6) | 164 |
| Zeytin | 42 | 143 | 297 | Kuzeybatı kıyısı (6) | 141 |
| Üzüm | 161 | 303 | 459 | Kuzeybatı kıyısı (6) | 280 |
| Yulaf | 120 | 402 | 953 | Kuzeybatı kıyısı (6) | 241 |
| Çavdar | 153 | 920 | 1997 | Kuzeybatı kıyısı (6) | 380 |
| Mısır | 731 | 1784 | 2339 | Güneybatı (3) | 546 |
| Manyok | 147 | 406 | 670 | Güneybatı (3) | 165 |
| Muz | 890 | 1777 | 2101 | Güneybatı (3) | 761 |
| Şeker kamışı | 1029 | 2311 | 3783 | Güneybatı (3) | 967 |
| Çeltik | 383 | 602 | 811 | Güney ortası (2) | 351 |
| Yam | 146 | 700 | 1625 | Güney ortası (2) | 249 |
| Tatlı patates | 1395 | 2431 | 3464 | Güney ortası (2) | 913 |
| Pamuk | 1129 | 3083 | 4845 | Güney ortası (2) | 1080 |
| Sorgum | 599 | 2095 | 3280 | Güneydoğu (1) | 775 |
| Patates | 99 | 589 | 1473 | Güneydoğu (1) | 178 |
| Börülce | 1914 | 3911 | 5599 | Güneydoğu (1) | 620 |
| Hurma | 103 | 217 | 599 | İç deniz kıyıları (4) | 165 |
| Darı | 5 | 47 | 86 | İç deniz kıyıları (4) | 45 |

Kuzeybatıda aynı noktada en çok 8 ekin; 144 bin km² yerde en az altısı bir arada, bunun 144 bini halk 6'nın yanında.

- **Kuzeybatı kıyısı hesaptan çıktı.** Buğday, nohut, bezelye, keten, zeytin, üzüm ve yulafın en büyük kümesi üç genişlikte de burada. Arpa zayıf: orta ölçüyle 16 bin km², dar ölçüyle yok.
- **Güneydeki ekinlerin yurdu seçimdir.** Mısır, muz, şeker, pamuk, tatlı patates, börülce güneyde birkaç halkın yanında birden yetişebilir. Öneri her halka ayrı bir takım verir.
- **Darı ve hurma zayıf:** dağınık küçük parçalar. Çok sıcak ve kurak yer az.
- **5, 7, 8, 9, 10'un önerilen yurdu yok.** (10 için düzeltme: `tarim-07`, soğuğa dayanan ekinler eksikti.) 7'nin yanında küçük buğday, bezelye ve yulaf alanları, 8'in yanında yabani çavdar alanı var.
- Yulaf ve çavdar Yeryüzü'nde tarla otuyken ekin olmuş sayılır; burada da sonradan evcilleşir.

## Ne kadar sağlam

- Kutu, Yeryüzü'nde kendi kayıtlarının %62 ile 78'ini içine alıyor, karanın %0,6 ile 15'ini uygun buluyor. Yani seçici, ama eksik de bırakıyor.
- GBIF kayıtları çok araştırılan yerlere yığılı (buğday ve arpada Yakın Doğu). Arpanın darlığı bundan olabilir.
- Yabani ve ekili kayıtlar her türde ayrılamadı; hurma, muz ve pamukta ekilenler karışmış olabilir. Çavdar, yam, bakla ve mercimekte ata ya da yakın akraba kullanıldı; baklanın yabani atası bilinmiyor.
- 10 bin yıl öncesinin iklimi bugünkü sayıldı (VARSAYIM). Toprak, otlayan hayvan ve bitkinin oraya ulaşıp ulaşmadığı hesapta yok.
- Atanın doğal alanı için çizilen kutular ve tek yurt kuralı seçimdir (VARSAYIM).
