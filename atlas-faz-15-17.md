# Atlas Dönem 15, 16 ve 17: hayvanlar insanın çağına kadar

**660 → 1650 bin yıl sonra. Durum: kesin (28 Aralık).** Sahibinin isteği: "Bundan sonra insana ulaşana kadar hiç durma, sorma." Kara, deniz ve göl birlikte; dönemler neredeyse aynı olduğu için tek belge.

## Sonuç

**Üç dönemde sönen yok, yeni tür yok.** Dönem 17 bugünkü haritaya (deniz 0 m) bir ılık çağla kapanıyor. Dönem sonunda 120 kara, 23 deniz ve 6 göl hayvanı yaşıyor.

| Dönem | Buzul dipleri, m | Ne oldu |
|---|---|---|
| 15 (660 → 990) | −119, −116, −119 | her soyun yeri dönem 14 ile aynı |
| 16 (990 → 1320) | −119, −119, −114 | aynı |
| 17 (1320 → 1650) | −117, −119, **−99** | son buzul sığ: birçok yer genişliyor |

## İnsanın çağında dünya bugünden ne kadar farklı

Harita ve iklim bugünkü atlasın aynısı. Hayvanların çoğu da aynı yerde. Son buzul sığ geçtiği için fark edenler:

| Tür | Bugün, bin km² | İnsanın çağı |
|---|---|---|
| Üç parmaklı at | 90 | **205** |
| Kıyı yırtıcı kuşu (13-F) | 24 | 44; büyük kıtaya yeniden geçti |
| Haliç timsahı | 122 | 155 |
| Koşucu avcı kuş (15-F) | 832 | 920 |
| Gece primatı (15) | 2453 | 2613 |
| Protocyon | 3764 | 3902 |

Kıyı yırtıcı kuşunun büyük kıtadaki yurdu geçici sayılmalı: dönem 10 ve 14'te de geçmiş, bir sonraki derin buzulda silinmişti.

Deniz hayvanlarının ılık çağdaki yeri bugünküyle aynı. Sığ son buzulda Desmostylus 23 yerine 40, kıyı ayısı 37 yerine 58 bin km² tutuyor. Doğu ile batı balinası yine buluşamıyor.

## İzleme listesi

1. **Doğu balinası:** her derin buzulda aynı darboğaz (kabaca 470 ile 1360 hayvan). Sönmüyor, ama en kırılgan deniz hayvanı.
2. **Bölünme:** kapı ve kıstak en çok 54 ve 54 bin yıl kapalı. 13-D ile hepçil primat 13 sınırın altında kalıyor (en çok 24 bin nesil). Vishnuonyx'in bir parçası dönem 17'de 26 bin nesle varıyor, ama gereken adım 154 km, türün adımı 150; onaylı kurala göre (sıçrama iki katına çıkınca da kopuk kalmalı) tek tür.
3. **Üç parmaklı at:** kuzeydoğu topluluğu derin buzulda yaklaşık 490, son buzulda 810 hayvan.
4. **Göller:** Doğu gölü her buzulda buz altında (`atlas-deniz-gol-14.md`). Semender için iki buzul arası 110 bin yıl, 11 bin nesil: yeni tür yok.

## Bu tablonun en büyük eksiği

**İnsansıların hayvanlara etkisi sayılmadı.** Sahibinin kararı hâlâ geçerli: hiçbir hayvan kaydı değiştirilmez. Ama dönem 15'ten sonra büyük beyinli, alet kullanan ata iki kıtada yaşıyor (`insan-43`). Yeryüzü'nde iri hayvanların bir bölümünün yok oluşu insanın yayılmasıyla aynı döneme düşer. Burada "sönen yok" demek, "insansı sayılmazsa sönen yok" demektir. **Sonradan hesaplandı:** insan yayılınca 10 tür sönüyor (`insan-47`, liste `insan-48`).

## Ne kadar sağlam

- İklim uçları aynı alındığı için aynı yerler çıkıyor. Bu, dünyanın durduğunun kanıtı değil, varsayımın sonucu.
- Dönem 13'ün altı sınaması geçerli: ortam 2 °C soğuk sayılırsa dört tür söner.
- Son buzul için dönem 10'un −95 m'lik ucu kullanıldı.

Yeniden üretim: `f15`, `f16` uçları dönem 12'ye; `f17_ilik` dönem 12'ye, `f17_serin` dönem 10'a, `f17_bugun` bugüne bağlanır. `FAZ=15|16|17 faz_yayil.py`, `faz_denetim.py`, `kopukluk.py 15 16 17`, `kopukluk_buzul.py 17 67 79 54 1651`, `iki_yaka.py 17`; deniz: `SIG=1 deniz_faz.py 17`, `deniz_kol.py 17`, `BASF=17 SONF=17 EK=_17 deniz_yeni.py <tür>`.
