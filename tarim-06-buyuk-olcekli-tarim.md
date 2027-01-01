# Tarım 6: büyük ölçekli tarım, açılan orman, ilk kasabalar

**Durum: öneri, sahibinin onayını bekliyor (1 Ocak 2027).** Tarım simülasyonunun son adımı.

## Kim ne zaman

Büyük ölçek: nüfusun yarısından çoğu sürekli ekilen yerde (sabanlı, setli ya da sulanan) yaşıyor. Dünya 3.950 yıl önce geçiyor.

| Halk | Yıl önce | 2.000 yıl önce sürekli tarımla yaşayan % |
|---|---|---|
| 2 Güney ortası | 4.400 | 99 |
| 3 Güneybatı | 4.250 | 100 |
| 4 Büyük ada çevresi | 3.950 | 87 |
| 1 Güneydoğu | 3.550 | 90 |
| 6 Kuzeybatı kıyısı | 3.450 | 84 |
| 10 Batı ormanı | 3.400 | 98 |
| 8 İç kuşak | 2.850 | 83 |
| 7 Dağların güneyi | 2.000 | 53 |
| 9 Uzak kuzey | 1.950 | 47 |
| 5 Batı cebi | geçmiyor | 1 |

- **4'ün sayısı yanıltıcı.** Halk bölgeleri en yakın merkeze göre çizildi; 4'ün payına karşıdaki anakara kıyısı da düşüyor ve çiftçilerin çoğu orada. 2.000 yıl önceki 636 bin kişinin yalnız 70 bini adada; adanın %12'si tarla, kalanı avcı toplayıcı. `tarim-04` ve `tarim-05`'teki 4 satırları da böyle okunmalı.
- **9'un oranı küçük bir kenardan geliyor:** nüfusu az, çiftçisi güney kenarında toplandığı için yüzde yüksek; toprağının çoğu avcı.
- Saban 5.300 yıl önce başlarsa dünya 4.650'de geçiyor; nüfus yılda %0,1 artarsa 3.500'de.

## Açılan orman

Nüfus x kişi başına açılan alan. Alt uç 1,8 ha (HYDE'ın tarla ve otlağı), üst uç 5,5 ha (İngiltere 1086: yaklaşık 2 milyon kişi, km²'ye 15, orman yaklaşık %15), ortası 3,2 ha. "Bugün" sütunu simülasyonun dışında: 150 milyon kişi, 2.000 yıldır sürülen ovalardaki paylarla; kaba tahmin.

| Ormanın açılan % | 2.000 yıl önce (alt ile üst) | Bugün (alt ile üst) |
|---|---|---|
| Bütün ormanlar | 5 (3 ile 9) | 25 (14 ile 44) |
| 10'un ovası (tayga dışı) | 13 (7 ile 22) | 45 (25 ile 77) |
| 10'un bütünü | 9 (5 ile 15) | 31 (17 ile 53) |
| 6 | 10 (6 ile 18) | 36 (20 ile 62) |
| 3 | 10 (6 ile 18) | 35 (19 ile 59) |
| 2 | 9 (5 ile 15) | 29 (16 ile 49) |
| 8 | 5 (3 ile 8) | 27 (15 ile 46) |
| 7 | 1 (1 ile 2) | 28 (16 ile 48) |
| 1 | 3 (2 ile 6) | 22 (12 ile 38) |
| Tayga (bütün dünya) | 2 (1 ile 3) | 8 (4 ile 13) |

Açılma yöre ortalaması; gerçekte nehir boyları ve iyi topraklar çok daha açık, araları orman. Maden, gemi ve kömür için kesim ayrıca hesaplanmadı. Hayvanlar sönmez (sahibinin varsayımı), ovadan koruya ve kuzeye çekilir. Atlasın bitki haritası doğal örtüdür.

## İlk kasaba adayları

40 km içinde 15 bin kişi toplanan yer, 400 km aralıkla (VARSAYIM). Ticaret yolu, maden ve savunma hesapta yok; bunlar kasaba değil, kasabayı besleyebilecek yerler.

1. **35,5° B 40,8° K (6):** 5.150 yıl önce. Buğday yurdunun sulanan nehri. Yedi denemenin yedisinde de ilk sırada; nüfus yavaş artarsa 2.850'ye iniyor.
2. **0,7° D 42,5° K (8):** 3.550 yıl önce. Bozkırın ortasından geçen nehir.
3. Sonrakiler 3.450 ile 2.950 yıl önce: 2 ve 3'ün çeltik ovaları (16,5° B 12,5° K; 32,6° B 12,5° K; 21,9° B 1,8° K ve on yer daha) ile 8'de 3,6° D 46,3° K. Sabanlı ya da setli tarla kişi/km²'de 4 yerine 2 beslerse güneydekiler eşiğe ulaşmıyor; 8 alırsa sayıları artıyor.

10 kalabalık ama geç: ilk uygun yeri 2.900 yıl önce. **7'nin çöl nehri (20° D 33° K) ilk şehirler arasında değil:** tarım oraya geç vardığı için eşiği 1.600 yıl önce geçiyor; `tarim-05`'teki adaylık sonraki döneme kalıyor.

Betikler: `tools/atlas/tarim_son.py`, `tarim_son_ciz.py`.

## Simülasyonun özeti

10.000 yıl önce 1,6 milyon avcı toplayıcı; 8.600 yıl önce 6'da buğday; 7.000'de 3'te mısır; 5.100'de 2'de çeltik; 3.600'de 1'de sorgum; 3.950'de dünya nüfusunun yarısı sürekli tarımda; 2.000'de 31 milyon kişi, %93'ü sürekli tarımla. Sonraki konu 2.000 yıldan bugüne: şehir, devlet, denizcilik ve 17-18. yüzyıl düzeyi.
