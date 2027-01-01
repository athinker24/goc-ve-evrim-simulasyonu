# Tarım 4: yayılma

**Durum: öneri, sahibinin onayını bekliyor (1 Ocak 2027).**

## Yöntem

Ekinlerin nerede yetiştiği atlasın kendi ekin modelinden, sulama olmadan, 11 km ızgarada yeniden hesaplandı (`tarim_ilkel.py`; atlasın yayındaki yağmur haritasıyla r = 0,98, ortalama 4 puan yüksek). Model 16-17. yüzyıl tekniğini varsayar; ilk çiftçi için eşikler bu yüzden sınandı. Dört merkezin cephesi 22 km ızgarada yürür (`tarim_yayil.py`). Hepsi VARSAYIM:

- Temel ekinin puanı 40 ve üstüyse yılda 1 km, 20 ile 40 arasıysa yarısı, daha kötüyse 0,2 km ve tarla yok.
- Yaklaşık 60 km'ye kadar deniz tekneyle geçilir.
- Çobanlık, ekin yetişmeyen otlakta yılda 2,4 km. Yalnız kuzeybatı ve güneydoğu takımıyla.
- Karışma: cephe ilerledikçe yerli soy çiftçiye karışır; yerli ne kadar kalabalık, ekin ne kadar kötüyse o kadar çok.

## Sonuç

"Yarısı": ekin yetişen yerin yarısına tarımın vardığı zaman (yıl önce). Aralık hız 0,7 ve 1,3 km/yıl, eşik 30 ve 50, tekne 0, 30 ve 120 km denemelerinin uçları.

| Halk | Yarısı | Aralık | Ekini nereden | Tarım / çoban / avcı, yerdeki eski nüfusa göre % |
|---|---|---|---|---|
| 6 Kuzeybatı kıyısı | 8.500 | 8.500 | kendi | 99 / 1 / 0 |
| 10 Batı ormanı | 7.800 | 8.000 ile 7.400 | 6'dan | 79 / 12 / 9 |
| 3 Güneybatı | 7.000 | 7.000 | kendi | 99 / 0 / 1 |
| 2 Güney ortası | 5.100 | 5.500 ile 5.100 | batısı 3'ten, doğusu kendi | 89 / 10 / 1 |
| 8 İç kuşak | 4.600 | 5.500 ile 2.900 | 6'dan | 81 / 16 / 3 |
| 1 Güneydoğu | 3.500 | 3.600 ile 3.400 | kendi, batısı 2'den | 89 / 10 / 1 |
| 9 Uzak kuzey | 3.100 | 4.400 ile 800 | 6'dan | 20 / 44 / 36 |
| 7 Dağların güneyi | 2.400 | 3.900 ile yarıya varmıyor | 6'dan | 90 / 7 / 3 |
| 4 Büyük ada | 2.100 | 3.500 ile yarıya varmıyor | 6 ve 2'den, denizle | 85 / 12 / 3 |
| 5 Batı cebi | 300 | 2.200 ile yarıya varmıyor | 6'dan, denizle | 34 / 46 / 20 |

Tarım yapılan kara: 7.000 yıl önce %14, 5.000'de %30, 3.000'de %46, 2.000'de %52.

- **Güney kapısı geçiliyor.** Çeltik 1'in batısına yaklaşık 4.000 yıl önce, sorgumdan önce varıyor ve ekin yerinin %29'unu alıyor. Tekne 30 km olsa da sonuç aynı. Sorgum 1.700 yıl erken evcilleşirse çeltiğin payı %5'e iniyor.
- **4 ve 5 tekneye bağlı.** Tekne 60 km'den az geçebiliyorsa bugüne kadar yarıya varmıyor.
- **3'ün 2'deki payı üst sınır.** Mısır 2'nin batısına 6.700 yıl önce giriyor, ama 2 yabani çeltiği 8.300'den beri ekiyor. Model bu ilk ekicileri çiftçi saymıyor.

## Kim yer değiştirdi, kim karıştı

Çiftçi takımını getirenlerin soyunun payı, %. 6, 3 ve 1'de bunun çoğu kendi soyu.

| Karışma | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Az | 92 | 89 | 99 | 81 | 93 | 97 | 45 | 71 | 72 | 92 |
| **Orta (öneri)** | 79 | 72 | 96 | 58 | 80 | 90 | 9 | 35 | 34 | 77 |
| Çok | 59 | 52 | 90 | 33 | 55 | 77 | 0 | 7 | 5 | 49 |

Karışma hızı hesaplanamıyor. Yeryüzü'nde iki uç da var: Britanya'nın ilk çiftçileri çoğunlukla Ege kökenli ve yerli payı küçük (Brace 2019); Aşağı Ren ve Maas'ta yerli payı yaklaşık yarı, 3.000 yıl sürüyor (Olalde 2025, ön baskı). Kıtanın başka yerlerinde yerli payı zamanla artıyor (Lipson 2017). Orta değer bu yüzden seçildi; sayısı ölçülmedi.

**Halkların görünüşüne etkisi:** orta ve çok karışmada 7, 8 ve 9 çoğunlukla kendi soyu kalıyor; az karışmada 8 ve 9 kalmıyor. **10 her denemede yarı ya da daha çok 6'nın soyu.** `insan-51`'deki görünüş tarımdan önceki hal; bugünkü 10, tarlalarda 6'ya yaklaşır, kuzey ormanında eski hali sürer. 5 de aynı, ama tarım oraya çok geç vardığı için değişim yeni.

Dosyalar: `tarim_ilkel.py`, `tarim_yayil.py`, `tarim_yayil_ciz.py` (`tools/atlas/`).
