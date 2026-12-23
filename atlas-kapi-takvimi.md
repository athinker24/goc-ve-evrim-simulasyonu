# Atlas kapı takvimi

**Durum: sahibin onayını bekliyor (23 Aralık).** Ritim atlasın kesinleşen aylarından (`dunyam-atlas-mobil`, main, `uretim/gok/aylar.json`). `uc-ay` reposuna ve Dünya'nın LR04 kaydına dayanan önceki takvimler geçersiz.

**Sabit noktalar (atlasın tarihi):** 2,6 MYÖ buzullaşma, 0,9 MYÖ'den sonra yaklaşık 100 bin yıllık döngü, 130 bin yıl önce +6 m, 20 bin yıl önce −120 m, bugün 0.

**Ritim:** Eksen presesyonu 23.920 yıl, yani yılda 54,2 yay saniyesi (ayların 1,113 katlık gelgit gücünden bağımsız hesap 54,3 veriyor). Eğikliğin salınım dönemi bundan **36,7 bin yıl**, genliği yaklaşık 2,1 derece çıkar. 0,9 MYÖ'den önce her salınımda bir buzul, sonra üç salınımda bir (110 bin yıl); son aralık atlasın 130 bin yıl noktasına uysun diye 120 bin yıl.

**VARSAYIM:** Gezegenin yörünge düzlemi Güneş Sistemi'ndeki gibi yılda 18,85 yay saniyesi geriler (komşu gezegenler tanımsız; 15 ile 22 arasında dönem 33 ile 40 bin yıl). Buzul diplerinin gidişi (2,6 MYÖ'de yaklaşık −55 m, 1,0'da −90 m).

Eşikler sahibin 16k haritasındaki deniz tabanından.

| Kapı | Koşul | İlk açılış | Buzul doruğunda iklim |
|---|---|---|---|
| Köprü Kıstağı | kara, 3 MYÖ'den beri sürekli | 3,0 MYÖ | soğuk çöl, 111 mm, en soğuk ay 5 °C |
| Ada | deniz ≤ −21 m (güneybatıya ≤ −25 m) | 2,71 MYÖ | güneybatı ucu soğuk çöl, 175 mm; kuzey sahanlığı bozkır ve çalılık, 417 mm, en soğuk ay 0 °C |
| Güney kapısı | deniz ≤ −45 m | 2,61 MYÖ | serin kuru orman ve savan, 730 ile 1080 mm, en soğuk ay 13 ile 15 °C |

Fazın yüzde kaçında açık:

| Faz | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kıstak | 0 | 0 | 0 | 97 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| Ada | 0 | 0 | 0 | 0 | 53 | 58 | 58 | 64 | 67 | 70 | 74 | 74 |
| Güney | 0 | 0 | 0 | 0 | 26 | 31 | 27 | 43 | 47 | 52 | 59 | 61 |

0,9 MYÖ'ye kadar güney kapısı 47 kez açılır: ortalama 14 bin yıl açık, 23 bin yıl kapalı, en uzun kapalı süre 30 bin yıl. Sonra 8 kez: ortalama 64 bin yıl açık, 47 bin yıl kapalı. Türleşme eşiği 20 ile 30 bin nesil olduğundan, yılda bir nesil veren 1 kg altı hayvanlar güney kapısının iki yakasında önce sınırda, 0,9 MYÖ'den sonra açıkça bölünebilir; büyükler bölünmez.

**Duyarlılık:** Dönem 33 ya da 40 bin yıl olursa faz payları en çok 9 puan oynar. Dipler ya da eşikler daha belirleyici: güney eşiği 10 m derin olursa ya da dipler yüzde 20 sığ kalırsa Faz 5 ile 7'de pay yüzde 10 ile 15'e iner ve 2 MYÖ dolayında kapı 145 bin yıl kapalı kalır. Ada eşiği 10 m sığ olursa ada Faz 1'den başlayarak kısa süreler bağlanır.

**Ada kararı:** tarih sınayacak. Ada 18 MYÖ'de koptu, ilk bağlantıya kadar yalnız; köprü açılınca türleri kıtadan gelenlerle karşılaşır, bir kısmı sönebilir.

**Sınırlar:** Kapı iklimi 0,5° koşudur (−6 °C, −120 m, 22° eğiklik; 22° bu ayların verdiği salınımın alt ucuna yakındır). Motorun kara maskesi sahanlığın çoğunu açmaz; değerler komşu bugünkü karadan okundu.

Betikler: `tools/atlas/ritim.py`, `esik16.py`, `gecit.py`; reddedilen LR04 takvimi `takvim.py`, `tciz.py`.
