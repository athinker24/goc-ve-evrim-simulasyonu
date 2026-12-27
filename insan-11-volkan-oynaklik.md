# İnsan 11: volkan ve iklim oynaklığı

**Dönem 1. Durum: onaylandı (27 Aralık).** Sahibinin isteği: "Onaylıyorum, volkanlara ve iklim oynaklığına geç". Yedi maddenin sonuncusu.

## 1. Volkanlar

Atlasın tehlike kuralı, Yeryüzü'nün volkanlarına ayarlı. Atanın ve orman insansısının yöresinde (5 ile 25° D, 0 ile 24° K) yaklaşık **48 etkin volkan** bekletiyor; Yeryüzü'ndeki 1209 volkanın yüzde 4'ü. Yarısı kuzeydoğuda.

| Yüksek ya da çok yüksek tehlikede | Alanın payı |
|---|---|
| Atanın bütün yeri | yüzde 25 |
| Atanın güneydoğusu | yüzde 51 |
| Atanın kuzeydoğusu | yüzde 74 |
| Orman insansısının kuzeydoğu ormanı | yüzde 78 |

Yeryüzü'nün patlama sıklığı bu paya bölünürse, dönem boyunca (330 bin yıl):

| Patlama | Bütün yörede | Kuzeydoğuda | Yok ettiği alan (VARSAYIM) |
|---|---|---|---|
| Büyüklük 6 | 2.800 yılda bir | 5.500 yılda bir | bin km² |
| Büyüklük 7 | 11 kez (5 ile 36) | 6 kez | 10 ile 20 bin km² |
| Büyüklük 8 | yaklaşık 1 kez (0,3 ile 2,5) | 0,4 kez | 100 ile 300 bin km² |

Sıklık: büyüklük 6 için 110, 7 için 1200 yılda bir (yayımlanan aralık [370](https://uwe-repository.worktribe.com/output/1437385/analysis-of-the-lameve-database-on-global-quaternary-large-magnitude-explosive-volcanism) ile [2.900](https://ueaeprints.uea.ac.uk/id/eprint/70192/1/Published_Version.pdf) yıl), 8 için [17 bin yılda bir (5 ile 48 bin)](https://ui.adsabs.harvard.edu/abs/2018E&PSL.482..621R/abstract).

- **Volkan nüfusu sürekli baskılamaz.** Bir anda küllü olan yer, birkaç yüzyılda otlak ve ağaçlık geri geldiği sayılırsa, alanın yüzde birinden az.
- **Ama kuzeydoğuyu tek seferde boşaltabilir.** Büyüklük 8 atanın kuzeydoğudaki 109 bin km²'sini ve ormanın çoğunu kaplar. Ata güneydoğudan ve batıdan geri gelir. Orman insansısının başka yeri yoksa **soyu biter**; bu yüzden güneydoğu ormanına inmesi (madde 6) onun sigortasıdır.
- **Volkanın getirisi:** alet taşı. Atanın yerinin yüzde 29'u volkanik kayaya 13 km'den yakın.

**Öneri:** dönemlere patlama olayı rastgele konmaz. Yalnız kuzeydoğuya hapsolmuş bir soy çıkarsa bu risk değerlendirmeye yazılır.

## 2. İklim oynaklığı

Dönem 1'de iklim ılık ile serin arasında 36,7 bin yılda bir gidip gelir; 9 çevrim. Üstüne bir döngü daha var: eksen yaklaşık 24 bin yılda bir döner ve Güneş'e en yakın gün mevsimler arasında kayar. Dünyam'ın yörüngesinin dışmerkezliği 0,0167 (`uretim/gok/aylar.json`). Atlasın iklim motoru daire yörünge kullandığı için bu döngü ayrıca koşturuldu (`iklim_yorunge.py`; atlas değişmedi).

**Sınama:** dışmerkezlik sıfırken betik, dönemin geçerli serin koşusunu aynen veriyor (en büyük fark 0,000004 mm).

| Daire yörüngeye göre | En yakın gün yazda | En yakın gün kışta |
|---|---|---|
| Yazın gelen ışık (10° K) | +%3,4 | −%3,3 |
| Yıllık yağış, bütün yöre | −%0,2 | +%0,2 |
| Yıllık yağış, kuzeydoğu | −%1,1 | +%1,1 |
| Yıllık yağış, batı | −%1,2 | +%0,7 |
| Batıda eylül yağışı | 139 → 107 mm | 139 → 167 mm |
| Ata alanı, bin km² (daire 719) | 715 | 722 |
| Kuzeydoğu ormanı, bin km² (daire 180) | 177 | 181 |

**Bu döngü atanın yerini oynatmıyor.** Yağışın toplamı değil, yağmur mevsiminin bitişi kayıyor: en yakın gün yazda iken yaz yağmuru biraz artıyor, eylül ve ekim yağmuru azalıyor.

**Motor bu etkiyi az gösteriyor olabilir.** Yeryüzü için yayımlanan bir model sonucunda [yaz ışığındaki yüzde 7 artış muson yağmurunu en az yüzde 17 artırıyor](https://www.nature.com/scitable/knowledge/library/green-sahara-african-humid-periods-paced-by-82884405/). Aynı oran burada yaklaşık yüzde 8 eder; motor yaz aylarında yüzde 2 veriyor. Motorun Yeryüzü'nün geçmiş yağmurlu çağlarında sınanması yapılmadı. Bu yüzden daha büyük bir oynama ayrıca denendi:

| | Ilık | Serin | Yağış −%20 | Yağış +%20 |
|---|---|---|---|---|
| Ata alanı, bin km² | 691 | 719 | 628 | 792 |
| Atanın kuzeydoğusu | 101 | 109 | **131** | 108 |
| Kuzeydoğu ormanı | 170 | 180 | **117** | 194 |
| Kuzeydoğu yolu | açık | açık | açık | açık |

- **Ilık ile serin arasında az değişir:** iki uçta ortak yer, ata için yüzde 78, orman insansısı için yüzde 83.
- **Kuraklık ikisini ters etkiler:** yağış yüzde 20 azalınca kuzeydoğu ormanı üçte bir küçülür, atanın oradaki yeri büyür.
- **Kalıcı yer:** serin uçtaki yerinin yüzde 67'sinde ata dört denemede de yaşar: orta ve batı düzlükleri, güneydoğu, kuzeydoğunun güneyi. Bu dönemde iklim yüzünden yeni tür beklenmez.

**Düzeltme (27 Aralık).** Bu bölümün ilk hâlinde iki yanlış vardı. Yörünge için "daire" yazıyordu. Yağış denemesi de dönem 1'in yenilenmeden önceki, 2 °C soğuk koşusundan üretilmişti ("orman yarıya iner", kalıcı yer yüzde 59). Asıl hesaplar doğru koşuyu kullanıyordu, değişmedi.

**Öneri:** eksen döngüsü dönemlere ayrı bir uç olarak girmez. Dışmerkezlik bütün dönemlerde 0,0167 sayılır, **VARSAYIM** (Yeryüzü'nde [0 ile 0,07 arasında değişiyor](https://science.nasa.gov/science-research/earth-science/milankovitch-orbital-cycles-and-their-role-in-earths-climate/); Dünyam'ınki tanımlı değil).

## Ne kadar güvenilir

- Volkanların yeri bugünkü levhalardan; 4 milyon yıl aynı sayıldı.
- Kural hangi dağın etkin olduğunu bilmez, yalnız kuşağı verir. Yeryüzü'ndeki sınamada volkanlı yerlerin yüzde 56'sını en çok bir sınıf farkla tutuyor.
- Patlamanın yok ettiği alan ve toparlanma süresi benim tahminim. Kalın kül altında toprağın tam toparlanması [2000 yıldan uzun sürebiliyor](https://faculty.washington.edu/moral/publications/RDM_Grishin.pdf).
- Yıldan yıla kuraklık hesapta yok; atlas yalnız ortalama yılı tutar.

Yeniden üretim: `iklim_yorunge.py` (`DIS=0.0167 GUNBERI=90` ve `270`, `--res 0.5 --dT 3 --deniz -8 --egiklik 22.3`); yağış denemesi için aynı koşunun yağışı 0,8 ve 1,2 ile çarpılır, `faz_ortam.py`, `insan_dere.py`; sonra `insan_oynak.py`, `insan_oynak_ciz.py`.
