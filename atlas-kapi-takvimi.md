# Atlas kapı takvimi

**Durum: onaylandı (23 Aralık).** Ritim atlasın kesinleşen aylarından (`dunyam-atlas-mobil`, main, `uretim/gok/aylar.json`). `uc-ay` reposuna ve Dünya'nın LR04 kaydına dayanan önceki takvimler geçersiz.

**Sabit noktalar (atlasın tarihi):** 2,6 MYÖ buzullaşma, 0,9 MYÖ'den sonra yaklaşık 100 bin yıllık döngü, 130 bin yıl önce +6 m, bugün 0.

**Buzul dipleri:** 2,6 MYÖ −50 m ve 1,0 MYÖ −60 m sahibinin değerleridir (23 Aralık); aralarında düz çizgi. Büyük buz örtüleri 0,9 MYÖ'de başlar, oradan sonraki dipler önceki takvimle aynıdır (−87 ile −119 m).

**Ritim:** Eksen presesyonu 23.920 yıl, yani yılda 54,2 yay saniyesi (ayların 1,113 katlık gelgit gücünden bağımsız hesap 54,3 veriyor). Eğikliğin salınım dönemi bundan **36,7 bin yıl**, genliği yaklaşık 2,1 derece çıkar. 0,9 MYÖ'den önce her salınımda bir buzul, sonra üç salınımda bir (110 bin yıl); son aralık atlasın 130 bin yıl noktasına uysun diye 120 bin yıl.

**VARSAYIM:**

- 20 bin yıl önceki **−120 m**. Atlasın tarihi bu sayıyı veriyor, ama sahibinin aktardığına göre atlasın kendi buzu yalnız yaklaşık 8 m'yi açıklıyor. 0,9 MYÖ'den sonraki bütün dipler buna ölçeklidir, onlar da VARSAYIM. **Sahibin kararı (23 Aralık):** kalan buz atlasın dışındaki bir kutup karasında; atlasa kara çizilmez, −120 m ve takvim aynen kalır.
- 2,6 MYÖ'den önceki dipler (−8 ile −22 m arası).
- Gezegenin yörünge düzlemi Güneş Sistemi'ndeki gibi yılda 18,85 yay saniyesi geriler (komşu gezegenler tanımsız; 15 ile 22 arasında dönem 33 ile 40 bin yıl).

Eşikler sahibin 16k haritasındaki deniz tabanından.

| Kapı | Koşul | İlk açılış | Buzul doruğunda iklim |
|---|---|---|---|
| Köprü Kıstağı | kara, 3 MYÖ'den beri sürekli | 3,0 MYÖ | soğuk çöl, 111 mm, en soğuk ay 5 °C |
| Ada | deniz ≤ −21 m (güneybatıya ≤ −25 m) | 2,6 MYÖ (2,71'de tam eşikte) | güneybatı ucu soğuk çöl, 175 mm; kuzey sahanlığı bozkır ve çalılık, 417 mm, en soğuk ay 0 °C |
| Güney kapısı | deniz ≤ −45 m | 2,60 MYÖ | serin kuru orman ve savan, 730 ile 1080 mm, en soğuk ay 13 ile 15 °C |

Fazın yüzde kaçında açık:

| Faz | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kıstak | 0 | 0 | 0 | 97 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| Ada | 0 | 0 | 0 | 0 | 42 | 53 | 54 | 55 | 56 | 65 | 74 | 74 |
| Güney | 0 | 0 | 0 | 0 | 10 | 15 | 19 | 22 | 25 | 42 | 59 | 61 |

0,9 MYÖ'ye kadar güney kapısı 47 kez açılır: ortalama 7 bin yıl açık, 29 bin yıl kapalı, en uzun kapalı süre 33 bin yıl. Sonra 8 kez: ortalama 64 bin yıl açık, 47 bin yıl kapalı. Türleşme eşiği 20 ile 30 bin nesil olduğundan, yılda bir nesil veren 1 kg altı hayvanlar güney kapısının iki yakasında bölünebilir; büyükler bölünmez.

**Duyarlılık:** Erken dipler güney eşiğinin (−45 m) yalnız 5 ile 15 m altında, o yüzden erken güney kapısı hassastır. Faz 5 payı: eşik 3 m derin olursa yüzde 5, 3 m sığ olursa 14; 10 m derin olursa kapı 1,75 MYÖ'ye kadar hiç açılmaz. Eşik ölçümü 43 ile 46 m arasında. Erken dipler sonrakiler gibi yüzde 24'e kadar dalgalanırsa Faz 7 yüzde 8'e iner ve kapı bir kez 217 bin yıl kapalı kalır. Dönemin 33 ya da 40 bin yıl olması payları en çok 6 puan oynatır.

**Ada kararı:** tarih sınayacak. Ada 18 MYÖ'de koptu, ilk bağlantıya kadar yalnız; köprü açılınca türleri kıtadan gelenlerle karşılaşır, bir kısmı sönebilir.

**Sınırlar:** Kapı iklimi 0,5° koşudur (−6 °C, −120 m, 22° eğiklik; 22° bu ayların verdiği salınımın alt ucuna yakındır). Motorun kara maskesi sahanlığın çoğunu açmaz; değerler komşu bugünkü karadan okundu.

Betikler: `tools/atlas/ritim.py`, `esik16.py`, `gecit.py`; reddedilen LR04 takvimi `takvim.py`, `tciz.py`.
