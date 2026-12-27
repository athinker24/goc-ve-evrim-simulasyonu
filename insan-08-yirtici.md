# İnsan 8: yırtıcı baskısı

**Düzeltme (27 Aralık):** küçük dereler eklenince ata alanı 250 yerine yaklaşık 660 bin km² çıktı; aşağıdaki toplam nüfuslar eski alana göredir. Yenisi `insan-09-arazi.md`.

**Dönem 1. Durum: onaylandı (27 Aralık).** Sahibinin isteği: "Onaylıyorum, yırtıcı baskısına geç". Alan geçici (`insan-03`), besin tavanı `insan-07`'den.

## Sonuç

| Serin uç | Ata | Orman insansısı |
|---|---|---|
| Besinin izin verdiği | 153 bin | 364 bin |
| Yırtıcıdan sonra | **85 bin** | **360 bin** |
| Aralık (denemelerin yüzde 10 ile 90'ı) | 18 ile 130 bin | denemelerin çoğunda değişmiyor; beşte birinde yarıya ve altına iniyor |
| Yırtıcıya ölüm, yılda | yüzde 3,2 | yüzde 1,6 |
| En çok artış hızı, yılda | yüzde 1,8 | yüzde 1,7 |

Ilık uçta ata 76, orman insansısı 330 bin.

**Atanın sınırı besin değil, yırtıcı.** Yavaş ürediği için kaybı çabuk kapatamıyor. Yeri üçe ayrılıyor:

| | Besinin payı | Nüfusun payı |
|---|---|---|
| Kendini sürdürür (iri yırtıcı yok) | yüzde 22 | yüzde 40 |
| Azalır ama tutunur | yüzde 36 | yüzde 55 |
| Yalnız komşudan gelenlerle yaşar (kedi ve sırtlan birlikte) | yüzde 41 | yüzde 5 |

**Yöreye göre yoğunluk, birey/km²:** kuzeydoğu 0,46 · batı 0,39 · orta 0,28 · güneydoğu 0,24. Kuzeydoğunun besin üstünlüğü yarıya iniyor ama ilk sırada kalıyor. Batıda yiyecek az, yırtıcı da az.

**Atayı ayakta tutan savunması.** Ölüm iki katına çıksa (geceyi ağaçta geçirmese ya da topluca savunmasa) nüfus besin tavanının yüzde 17'sine, yarıya inse yüzde 94'üne gidiyor. Sonraki dönemlerde daha iyi savunma, daha çok yiyecekten daha çok birey kazandırır.

## Yılda ölüm payı

Yırtıcının bulunduğu yerde, hepsi toplanır:

| Yırtıcı | Ata | Atanın yerindeki payı | Orman insansısı | Yerindeki payı |
|---|---|---|---|---|
| Megantereon, gece pusudan | yüzde 3 | yüzde 41 | yüzde 0,6 | yüzde 14 |
| Pachycrocuta | yüzde 1,5 | yüzde 71 | yok | |
| Protocyon, yavruyu alır | yüzde 0,7 | yüzde 55 | yok | |
| Maymun kartalı, yavruyu alır | yüzde 0,6 | yüzde 35 | yüzde 1,2 | yüzde 96 |
| Dev civet, bebeği alır | yüzde 0,3 | yüzde 100 | yüzde 0,4 | yüzde 98 |

Bu oranlar **VARSAYIM**; ölçekleri gerçek: leoparın bol olduğu Taï'de şempanze için [yılda yüzde 5,5](https://www.eva.mpg.de/fileadmin/content_files/staff/boesch/pdf/behav_leopard_predation.pdf), 24 maymun topluluğunda [ortanca yüzde 3](https://laisbell.faculty.ucdavis.edu/wp-content/uploads/sites/741/2022/04/isbell_1994_evol_anthro.pdf). Atanın en tehlikeli yerlerinde toplam yüzde 5,5 çıkıyor.

## Yöntem

- **İki kez düşmemek için:** besin ayarındaki şempanzeler zaten yırtıcıyla yaşıyor. Onların kaybı yılda yüzde 2 sayıldı (yüzde 1 ile 3 sınandı), yalnız fazlası düşüldü.
- **Artış hızı** künyeden: ilk doğum 13 yaş, bol yiyecekte 4,5 yılda bir yavru, yavruların yüzde 70'i büyür, erişkinin yılda yüzde 2,5'i yırtıcı dışı sebeple ölür. Yılda yüzde 1,8. Yayımlanmış karşılaştırma: avcı toplayıcılar [yılda yüzde 1'den çok](https://pmc.ncbi.nlm.nih.gov/articles/PMC6600907) artıyor.
- Topluluklar komşu yere geçer; on yılda bireylerin yüzde 2'si (yüzde 0,5 ile 5 sınandı).

## Ne kadar güvenilir

Ölüm oranı 1,5 katına çıkınca ata 85 binden 40 bine iniyor; sonuç bu sayıya çok duyarlı. **85 bin tek başına güvenilir değil**, 18 ile 130 bin aralığı okunmalı. Dayanıklı olan: ata için yırtıcının belirleyici, orman insansısı için çoğunlukla önemsiz olması ve en büyük payı Megantereon'un alması (oranı da en yüksek verildi).

Hesaba girmeyen: atanın yırtıcıların bol olduğu yerden bilerek kaçması, sürünün büyümesi, hastalık. Atanın yırtıcı sayısına etkisi yok sayıldı; av kütlesinin yüzde 1'inden azı.

Yeniden üretim: `insan_yirtici.py <ilik|serin> 60`, `insan_yirtici_ciz.py`.
