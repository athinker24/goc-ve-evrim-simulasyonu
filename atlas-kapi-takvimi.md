# Atlas kapı takvimi

**Durum: sahibin onayını bekliyor.** Sahibi Dünya kaydına (LR04) dayanan ilk takvimi reddetti, Dünyam'a özgü takvim istedi ve ritmi `uc-ay` reposundaki üç aydan türetmemi söyledi.

**Sabit noktalar (atlasın tarihi):** 2,6 MYÖ buzullaşma, 0,9 MYÖ'den sonra yaklaşık 100 bin yıllık döngü (burada 120 bin), 130 bin yıl önce +6 m, 20 bin yıl önce −120 m, bugün 0.

**Ritim (üç ay):** Bir ayın ekseni döndürme gücü yoğunluğu ile görünür çapının küpünün çarpımına bağlı; uzaklık gerekmez. Dünya'nın ayına göre A 1,21, B 0,32, C 0,02; toplam 1,56. Eksen devinimi 18,6 bin yıl, eğiklik salınımının dönemi **25,5 bin yıl**, genliği yaklaşık 1,5 derece. 0,9 MYÖ'den önce her salınımda bir buzul var. VARSAYIM: aylar Dünya'nın ayının yoğunluğunda (3,34; 3,0 olursa dönem 28,6, 3,6 olursa 23,6 bin yıl), komşu gezegenlerin etkisi Güneş Sistemi'ndeki gibi. Dip derinliklerinin zaman içindeki gidişi (2,6 MYÖ'de yaklaşık −55 m, 1,0'da −90 m) VARSAYIM.

Eşikler sahibin 16k haritasındaki deniz tabanından.

| Kapı | Koşul | İlk açılış | Buzul doruğunda iklim |
|---|---|---|---|
| Köprü Kıstağı | kara, 3 MYÖ'den beri sürekli | 3,0 MYÖ | soğuk çöl, 111 mm, en soğuk ay 5 °C |
| Ada | deniz ≤ −21 m (güneybatıya ≤ −25 m) | 2,69 MYÖ | güneybatı ucu soğuk çöl, 175 mm; kuzey sahanlığı bozkır ve çalılık, 417 mm, en soğuk ay 0 °C |
| Güney kapısı | deniz ≤ −45 m | 2,62 MYÖ | serin kuru orman ve savan, 730 ile 1080 mm, en soğuk ay 13 ile 15 °C |

Fazın yüzde kaçında açık:

| Faz | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kıstak | 0 | 0 | 0 | 97 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| Ada | 0 | 0 | 0 | 0 | 53 | 58 | 57 | 64 | 67 | 62 | 80 | 73 |
| Güney | 0 | 0 | 0 | 0 | 27 | 31 | 27 | 42 | 47 | 45 | 64 | 60 |

2,6 ile 0,9 MYÖ arasında güney kapısı 67 kez açılır: ortalama 9 bin yıl açık, 16 bin yıl kapalı, en uzun kapalı süre 22 bin yıl. Bu, 20 ile 30 bin nesillik türleşme eşiğinin alt ucudur; 1 kg altı hayvanlarda bölünme en fazla sınırda kalır.

**Ada kararı:** tarih sınayacak. Ada 18 MYÖ'de koptu, ilk bağlantıya kadar yalnız; köprü açılınca türleri kıtadan gelenlerle karşılaşır, bir kısmı sönebilir.

**Sınırlar:** Kapı iklimi 0,5° koşudur (−6 °C, −120 m, 22° eğiklik). Üç ayla eğiklik yalnız 1,5 derece kadar salındığı için 22° biraz fazla düşüktür. Motorun kara maskesi sahanlığın çoğunu açmaz; değerler komşu bugünkü karadan okundu.

**`uc-ay` kanonunda çelişki:** en yakın ay A en uzun dönemli (42 gün), en uzak ay C en kısa dönemli (14 gün). Kepler'in üçüncü yasası tersini ister. Dünya kütlesinde bu dönemlerin uzaklıkları A 1,33, B 0,84, C 0,64 olur. Takvim uzaklık kullanmadığı için etkilenmez.

Betikler: `tools/atlas/ritim.py` (`UC_AY=1`), `esik16.py`, `gecit.py`; reddedilen LR04 takvimi `takvim.py`, `tciz.py`.
