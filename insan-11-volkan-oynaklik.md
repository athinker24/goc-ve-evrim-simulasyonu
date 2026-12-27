# İnsan 11: volkan ve iklim oynaklığı

**Dönem 1. Durum: öneri, onay bekliyor.** Sahibinin isteği: "Onaylıyorum, volkanlara ve iklim oynaklığına geç". Yedi maddenin sonuncusu.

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

Dönem 1'de iklim ılık ile serin arasında 36,7 bin yılda bir gidip gelir; 9 çevrim. 

**Düzeltme (27 Aralık).** Burada önce "Dünyam'ın yörüngesi daire" yazıyordu; yanlıştı. Geçerli gök verisi (`uretim/gok/aylar.json`) yörüngeye 0,0167 dışmerkezlik veriyor, Yeryüzü'nün bugünkü değeri. Daire olan yalnız iklim motorunun sadeleştirmesi. Yani eksen devinimiyle gelen yağış döngüsü Dünyam'da **var**, ama hesapta yok. Büyüklüğü henüz hesaplanmadı. Dışmerkezliğin milyonlarca yıldaki değişimi de tanımlı değil (komşu gezegenler tanımsız).

Ne kadar duyarlı olduğunu görmek için yağış yüzde 20 azaltılıp artırıldı:

| | Ilık | Serin | Yağış −%20 | Yağış +%20 |
|---|---|---|---|---|
| Ata alanı, bin km² | 691 | 719 | 572 | 756 |
| Atanın kuzeydoğusu | 101 | 109 | **130** | 106 |
| Kuzeydoğu ormanı | 170 | 180 | **92** | 187 |
| Kuzeydoğu yolu | açık | açık | açık | açık |

- **Ilık ile serin arasında az değişir:** iki uçta ortak yer, ata için yüzde 78, orman insansısı için yüzde 83.
- **Kuraklık ikisini ters etkiler:** kuzeydoğu ormanı yarıya iner, yerine açılan ağaçlık atanın olur.
- **Kalıcı yer:** serin uçtaki yerinin yüzde 59'unda ata dört denemede de yaşar. Orta ve batı düzlükleri, güneydoğu ve kuzeydoğunun güneyi. Kopukluk olmadığından bu dönemde iklim yüzünden yeni tür beklenmez.

**Açık:** devinim döngüsünün gerçek büyüklüğü iklim motorunda dışmerkezlikle hesaplanacak mı, sahibine soruldu. Yağış −%20 ve +%20 yalnız sınamadır.

## Ne kadar güvenilir

- Volkanların yeri bugünkü levhalardan; 4 milyon yıl aynı sayıldı.
- Kural hangi dağın etkin olduğunu bilmez, yalnız kuşağı verir. Yeryüzü'ndeki sınamada volkanlı yerlerin yüzde 56'sını en çok bir sınıf farkla tutuyor.
- Patlamanın yok ettiği alan ve toparlanma süresi benim tahminim. Kalın kül altında toprağın tam toparlanması [2000 yıldan uzun sürebiliyor](https://faculty.washington.edu/moral/publications/RDM_Grishin.pdf).
- Yıldan yıla kuraklık hesapta yok; atlas yalnız ortalama yılı tutar.

Yeniden üretim: `ik_f1_serin.npz`'nin yağışı 0,8 ve 1,2 ile çarpılır, `faz_ortam.py`, `insan_dere.py`; sonra `insan_oynak.py`, `insan_oynak_ciz.py`.
