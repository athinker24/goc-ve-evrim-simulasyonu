# İnsan 20: dönem 5, denizle büyüyüp küçülen ata

**2,68 → 2,35 MYÖ. Durum: onaylandı (27 Aralık).** Sahibinin isteği: "Onaylıyorum, beşinci dönemin kalanını hesapla". Deniz genişlemesi `insan-18`, güney kapısı `insan-19`; ikisi de onaylı.

## Sonuç

| Ilık / serin | Ata | Orman insansısı |
|---|---|---|
| Alan, bin km² | 683 / 831 | 427 / 527 |
| Nüfus, rekabetle, etsiz, bin | 128 / 211 | 613 / 868 |
| **Etle, bin** | **131 / 215** | değişmiyor |
| Yontan, bin | 55 / 67 | yok |

Dönem 4'te etle 162 / 157 bindi. Ilıkta kuzey kıyısının kazandırdığını yeni gelen yer primatı geri alıyor.

**Düzeltme (`insan-22`):** nüfuslar, 2,60 MYÖ'de büyük kıtaya geçen yer primatı (`15-primat`) unutulduğu için ılıkta 186, serinde 289 bin yazılmıştı. **İkinci düzeltme (`insan-24`):** adadan 2,60 MYÖ'de geçen kara timsahı da atanın evinde ve ölüm hesabında yoktu; etle 154 / 238 yerine 131 / 215 bin. Yer değişmedi. Aşağıdaki sağlamlık çizelgesi iki düzeltmeden de öncedir, ana değer için ılıkta 0,73, serinde 0,75 ile çarpılmalı. Yeni tür yok, kıtadan çıkış yok.

## Dönem 4'ün izleme listesi

1. **Güney kapısı:** geçemedi (`insan-19`).
2. **Nüfus sıçraması:** gerçek (`insan-18`).
3. **Yontma batıya ulaşıyor mu:** hayır. Taşsız kuşak ılıkta 142, serinde 146 km; daralmadı. Taş taşıma uzaklığı 13, 26 ve 50 km denendi, ulaşmıyor.
4. **Kopuk orman topluluğu:** her buzulda ana ormana bağlanıyor.

## Olay: kuzey kıyısı yontmayı yitiriyor

Kuzeye çıkanlar kuzeydoğudan, yani yontan yöreden geliyor. Yol açılan deniz tabanından geçiyor ve tabanda yontulacak taş yok (aşağıda hesaplandı); nesiller boyu taşsız yerde yaşayan topluluk beceriyi sürdüremez (`insan-16` kuralı). Oysa kuzey kıyısının kendi volkanik taşı var. Yani orada iyi taşın üstünde, aletsiz yaşayan **ikinci bir topluluk** oluşuyor. Birincisi batıda, güney kapısının dibinde.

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

## Açılan tabanda taş olabilir mi

Sahibinin sorusu: "Olabilir mi olamaz mı bilgiler elimizde değil mi". İlk taslakta "taş yok" bir varsayımdı; atlasın kayası, ırmakları ve 16k haritanın deniz derinliğiyle hesaplandı (`insan_cakil.py`). Bir ırmağın taşkında kaldırabildiği en iri taş, eğimiyle ve su derinliğiyle bulunur; taş, yolun hiçbir yerinde takılmıyorsa ilerler.

**Olamaz, en azından bilgiyi taşıyacak kadar.** Büyük ırmaklar tabanda ortancada 4 mm, en güçlü onda biri 43 mm taş kaldırabiliyor; yontmak için en az 60 mm alındı (**VARSAYIM**). Taban çok düz, iri taş karada kalıyor. Atanın tabandaki yerinde çakıl hesaba katılınca taşa ulaşan pay değişmiyor: güney kıyısında yüzde 26, kuzeyde yüzde 4; ikisi de kıyıdaki kayadan.

Aynı hesap batıyı kesen düzlükte de yapıldı, çünkü `insan-16` oradaki ırmak çakılını saymıyordu. Orada da değişmiyor.

| Deneme | Batıya kuşak, km (ılık / serin) | Yontma batıya | Kuzeye |
|---|---|---|---|
| Taş en az 20, 30, 40, 60 ya da 100 mm | 142 / 146 | hayır | hayır |
| Taşkın on kat, menzil 500 km, 60 mm | 142 / 146 | hayır | hayır |
| Taşkın on kat, menzil 500 km, **20 mm** | 2 / 2 | **evet** | hayır |

Tek başına küçük taş da, tek başına güçlü taşkınla uzun menzil de yetmiyor; ikisi bir arada gerekiyor. 20 mm'lik taş, elde tutup yontmak için çok küçük (TAHMİN). Dönem 4'ün sonucu da aynı kalıyor.

Hesabın görmediği: eski kıyı çizgilerinde dalganın yığdığı çakıl ve tabanda yüzeye çıkan kaya. Atlasta bunların verisi yok.

## Genel değerlendirme

Deniz atanın nabzı oldu. Ata artık üç yerde: aletli doğu, aletsiz batı, aletsiz kuzey. Üçü her buzulda birleştiği için tek tür. *(Düzeltme, `insan-42`: dönem 10'dan beri kuzey buzulun dibinde değil, deniz −45 ile −55 m arasındayken bağlanıyor; yine tek tür.)* Kuzey kıyısı bir yedek yurt: kuzeydoğu kurur ya da yanardağla kapanırsa soy oradan sürebilir.

## Dönem 6 için izleme

1. Daha uzun bacak ve suya daha az bağımlılık: verilirse ne kadar? Güney kapısını açar mı (eşik 31 km ya da 11 km)?
2. Kuzey kıyısından öteye yol var mı?
3. Yontma kuzeye ya da batıya ulaşıyor mu, yoksa kuzeyde yeniden mi bulunuyor?
4. Buzul doruğunda 80 bine yaklaşan kuzey topluluğu deniz yükselirken nereye çekiliyor?

Yeniden üretim: `insan_donem.py` (`FAZ=5`; `OLUM`, `DERE_EK=_t1`), `insan_rekabet.py`, `insan_et.py 5` (`CAKIL_MM=60`, `TASI`, `CIZ`), `insan_cakil.py <uç> 5` (`TASKIN`, `YOL`). Sonuç `veri-donem/insan/d5.*` (nüfus rekabetten ve etten öncedir).
