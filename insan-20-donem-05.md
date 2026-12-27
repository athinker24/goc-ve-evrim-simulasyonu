# İnsan 20: dönem 5, denizle büyüyüp küçülen ata

**2,68 → 2,35 MYÖ. Durum: öneri, onay bekliyor (27 Aralık).** Sahibinin isteği: "Onaylıyorum, beşinci dönemin kalanını hesapla". Deniz genişlemesi `insan-18`, güney kapısı `insan-19`; ikisi de onaylı.

## Sonuç

| Ilık / serin | Ata | Orman insansısı |
|---|---|---|
| Alan, bin km² | 683 / 831 | 427 / 527 |
| Nüfus, rekabetle, etsiz, bin | 182 / 284 | 613 / 868 |
| **Etle, bin** | **186 / 289** | değişmiyor |
| Yontan, bin | 77 / 92 | yok |

Dönem 4'te etle 162 / 157 bindi. Ilıktaki artışın çoğu kuzey kıyısındaki yeni yurttan. Yeni tür yok, kıtadan çıkış yok.

## Dönem 4'ün izleme listesi

1. **Güney kapısı:** geçemedi (`insan-19`).
2. **Nüfus sıçraması:** gerçek (`insan-18`).
3. **Yontma batıya ulaşıyor mu:** hayır. Taşsız kuşak ılıkta 142, serinde 146 km; daralmadı. Taş taşıma uzaklığı 13, 26 ve 50 km denendi, ulaşmıyor.
4. **Kopuk orman topluluğu:** her buzulda ana ormana bağlanıyor.

## Olay: kuzey kıyısı yontmayı yitiriyor

Kuzeye çıkanlar kuzeydoğudan, yani yontan yöreden geliyor. Yol açılan deniz tabanından geçiyor ve tabanda taş yok sayılıyor; nesiller boyu taşsız yerde yaşayan topluluk beceriyi sürdüremez (`insan-16` kuralı). Oysa kuzey kıyısının kendi volkanik taşı var. Yani orada iyi taşın üstünde, aletsiz yaşayan **ikinci bir topluluk** oluşuyor. Birincisi batıda, güney kapısının dibinde.

Kuzey kıyısı iyi bir yurt: kurak mevsim 3 ay, yılda yaklaşık 1100 mm yağış, *Megantereon* yok. Sırtlan yerin yüzde 84'ünde var.

## Evrim

- **Ata:** el değişimi yontan yörelerde yerleşir, buzulda genlerle kuzeye ve batıya da gider. Boy, ağırlık, beyin, diş aynı.
- **Yeni baskı, sonucu dönem 6'da:** ata her 37 bin yılda yarı yarıya büyüyüp küçülüyor; susuz savanı geçebilen daha çok yer buluyor. Aday kazanım **daha uzun bacak ve suya daha az bağımlılık**. Değişim baskıyı bir dönem gecikmeyle izler (kural 5.5), bu yüzden burada verilmedi.
- **Orman insansısı:** değişim yok.

## Besin zinciri (serin uç, yerinin yüzdesi)

| | Ata | Orman insansısı |
|---|---|---|
| Yer maymunu | 97 | 71 |
| *Pachycrocuta* | 81 | 34 |
| *Protocyon* | 46 | 3 |
| *Megantereon* | 28 | 41 |
| *Pithecophaga* | 20 | 83 |

*Megantereon* dönem 4'te atanın yerinin yüzde 39'undaydı, şimdi 28'inde. Azalma açılan tabandan geliyor; orada *Megantereon* yok.

## Ne kadar sağlam (ılık / serin, rekabetten ve etten önce; ana koşu 212 / 320 bin)

| Değişen | Ata, bin |
|---|---|
| Yırtıcı kaybı bir buçuk kat | 99 / 176 |
| Yırtıcı kaybı yarı | 351 / 445 |
| Dereler kurakta iki yerine bir ay dayanır | 123 / 202 |

Buzulda çoğalma her denemede var; mutlak sayı ise üç kat oynuyor.

**En zayıf sonuç yontmanın yeri.** Açılan tabanın taşı bilinmiyor. Orada ırmakların taşıdığı kuvars çakılı varsa bilgi güney kıyısından batıya, doğu kıyısından kuzeye geçiyor: yontan 92 yerine 225 bin (batıda 31, kuzeyde 77 bin). Taban genellikle ince çökeltiyle örtülü sayıldığı için "taş yok" seçildi (**VARSAYIM**).

## Genel değerlendirme

Deniz atanın nabzı oldu. Ata artık üç yerde: aletli doğu, aletsiz batı, aletsiz kuzey. Üçü her buzulda birleştiği için tek tür. Kuzey kıyısı bir yedek yurt: kuzeydoğu kurur ya da yanardağla kapanırsa soy oradan sürebilir.

## Dönem 6 için izleme

1. Daha uzun bacak ve suya daha az bağımlılık: verilirse ne kadar? Güney kapısını açar mı (eşik 31 km ya da 11 km)?
2. Kuzey kıyısından öteye yol var mı?
3. Yontma kuzeye ya da batıya ulaşıyor mu, yoksa kuzeyde yeniden mi bulunuyor?
4. Buzul doruğunda 80 bine yaklaşan kuzey topluluğu deniz yükselirken nereye çekiliyor?

Yeniden üretim: `insan_donem.py` (`FAZ=5`; `OLUM`, `DERE_EK=_t1`), `insan_rekabet.py`, `insan_et.py 5` (`TASI`, `TABAN_TAS=1`, `CIZ`). Sonuç `veri-donem/insan/d5.*` (nüfus rekabetten ve etten öncedir).
