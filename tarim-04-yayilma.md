# Tarım 4: yayılma

**Durum: onaylandı, orta karışmayla (1 Ocak 2027).** Sahibi: "Onaylıyorum, saban, sulama ve nüfus artışına geç".

## Yöntem

Sahibi ilk sonucu düzeltti: çobanlık yalnız ekin hiç yetişmeyen yerde başlıyordu, bozkırın %86'sı tarla çıkmıştı. "İklimleri de daha genel değerlendirmen lazım", "Yayılmayı iklim ve bitki kuşaklarına göre yeniden hesapla". Geçim biçimini artık önce atlasın iklimi (Köppen, aylık veriden) ve bitki kuşağı belirliyor; ekin puanı onun içinde ikinci ölçüt (`tarim_yayil.py`, 22 km ızgara). Hepsi VARSAYIM:

| Kuşak | Geçim |
|---|---|
| Orman, savan, açık orman, maki | tarla; temel ekinin puanı 20 ve üstü (atlasın modeli, sulamasız: `tarim_ilkel.py`) |
| Bozkır; kurak iklimli (BS) bütün açık yerler; yılda 150 mm üstü yağan yarı çöl | sürü, dere boyunda küçük tarla |
| Bozkırın ormana 50 km'den yakın, kurak olmayan kenarı | tarla |
| Tayga | avcı; yalnız puanı 40 üstü yerlerde tarla |
| Tundra, buz, çöl, kimsenin yaşamadığı yer | avcı toplayıcı ya da boş |

Sürü için hayvan gerekir: yalnız kuzeybatı ve güneydoğu takımı götürür. Güneybatı ve güney ortasının iri evcil hayvanı yok; kurak yerde ancak puan 40 üstüyse tarla açar. Hız yılda 1 km (zayıf tarlada yarısı, uygun olmayan yerde 0,2); deniz tekneyle 60 km'ye kadar. Yeryüzü desteği: ilk Avrupa çiftçileri (LBK) doğuda ormanlı bozkırın kenarında yavaşlıyor (Vegetation History and Archaeobotany 2023); Kuzey Kazakistan'ın Tunç Çağı toplulukları ağırlıkla sığır, koyun, keçi ve at yetiştiriyor (Archaeological and Anthropological Sciences 2018).

Kuşakların sonucu, alanın % tarla / sürü / avcı ya da boş: serin karışık orman 96/0/4, savan 93/2/5, kuru ağaçlık 97/0/3, maki 84/1/15, kurak çalılık 46/22/32, **bozkır 36/56/8**, tayga 22/0/78, yarı çöl 0/5/95, çöl ve tundra 0/0/100. Sahibinin işaretlediği bozkır 29/58/14 (önceki sonuç 83/12/5).

## Sonuç

"Yarısı": tarlaya ya da sürüye elverişli yerin yarısına varış, yıl önce. Aralık: hız 0,7 ile 1,3, sürü hızı 0,6 ile 2,4, kenar 0 ile 100 km, eşik 30 ile 50, tekne 30 km.

| Halk | Yarısı | Aralık | Nereden | Alanın % tarla / sürü / avcı ya da boş |
|---|---|---|---|---|
| 6 Kuzeybatı kıyısı | 8.500 | 8.500 | kendi | 52 / 24 / 24 |
| 10 Batı ormanı | 7.800 | 8.000 ile 7.500 | 6'dan | 61 / 2 / 37 |
| 3 Güneybatı | 7.000 | 7.000 | kendi | 59 / 4 / 37 |
| 2 Güney ortası | 5.100 | 5.400 ile 5.100 | kendi, batısı 3'ten | 67 / 8 / 25 |
| 8 İç kuşak | 4.700 | 5.600 ile 3.000 | 6'dan | 45 / 28 / 26 |
| 1 Güneydoğu | 3.500 | 3.600 ile 3.400 | kendi, batısı 2'den | 46 / 6 / 48 |
| 7 Dağların güneyi | 2.700 | 4.100 ile 200 | 6'dan | 43 / 17 / 40 |
| 9 Uzak kuzey | 2.100 | 4.100 ile yarıya varmıyor | 6'dan | 5 / 3 / 92 |
| 4 Büyük ada | 2.000 | 3.200 ile yarıya varmıyor | 6 ve 2'den, denizle | 44 / 9 / 47 |
| 5 Batı cebi | 1.100 | 2.800 ile yarıya varmıyor | 6'dan, denizle | 13 / 5 / 82 |

Karada tarla / sürü: 7.000 yıl önce %11 / 1, 5.000'de 24 / 2, 3.000'de 37 / 6, 2.000'de 40 / 8.

- **9 avcı toplayıcı kalıyor.** Tundra ve tayga; ren gibi sürülecek hayvanı da yok (`tarim-02`).
- **Güney kapısı geçiliyor.** Çeltik 1'in batısına yaklaşık 3.900 yıl önce, sorgumdan önce varıyor; elverişli yerin %24'ü.
- **4 ve 5 tekneye bağlı.**
- **3'ün 2'deki payı üst sınır.** Mısır 2'nin batısına 6.700 yıl önce giriyor, ama 2 yabani çeltiği 8.300'den beri ekiyor; model bu ilk ekicileri çiftçi saymıyor.
- **Buğday yurdunun %43'ü sürü kuşağında.** İlk tarlalar yurdun ormana yakın, yağışlı kenarında; iç bozkırda Spirocerus sürüsü.
- **Eksik:** nehir boyu ve vaha tarımı ayrı hesaplanmadı (sulama adımında). Savan sürüleri hayvan hastalıklarına göre sınanmadı.

## Kim yer değiştirdi, kim karıştı

Tarla ya da sürüyü getirenlerin soyunun payı, %. 6, 3 ve 1'de bunun çoğu kendi soyu.

| Karışma | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Az | 93 | 87 | 98 | 81 | 89 | 97 | 43 | 68 | 66 | 93 |
| **Orta (öneri)** | 81 | 70 | 94 | 57 | 69 | 91 | 8 | 32 | 25 | 78 |
| Çok | 62 | 51 | 87 | 31 | 38 | 77 | 0 | 6 | 2 | 50 |

Karışma hızı hesaplanamıyor. Yeryüzü'nde iki uç da var: Britanya'nın ilk çiftçileri çoğunlukla Ege kökenli ve yerli payı küçük (Brace 2019); Aşağı Ren ve Maas'ta yerli payı yaklaşık yarı, 3.000 yıl sürüyor (Olalde 2025, ön baskı). Kıtanın başka yerlerinde yerli payı zamanla artıyor (Lipson 2017). Orta değer bu yüzden seçildi; sayısı ölçülmedi.

**Halkların görünüşüne etkisi:** orta ve çok karışmada 7, 8 ve 9 çoğunlukla kendi soyu kalıyor; az karışmada 8 ve 9 kalmıyor. **10 her denemede en az yarı yarıya 6'nın soyu.** `insan-51`'deki görünüş tarımdan önceki hal; bugünkü 10, tarlalarda 6'ya yaklaşır, kuzey ormanında eski hali sürer. 5 de aynı, ama tarım oraya çok geç vardığı için değişim yeni.

Dosyalar: `tarim_ilkel.py`, `tarim_yayil.py`, `tarim_yayil_ciz.py` (`tools/atlas/`).
