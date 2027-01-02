# Son 2.000 yıl 2: kasabalar ve yollar

**Durum: onaylandı (2 Ocak 2027).** Sahibi: "Onaylıyorum, maden ve zanaat adımına geç". Başlangıç anı: 2.000 yıl önce. Kasaba yerleri elle seçilmedi.

**1 Ocak 2027: güncel halk sınırlarıyla baştan koşuldu.** Sahibi: "güncellenmiş halklarla birlikte baştan bir daha yap". Halk bölüşümü, tarım, nüfus, kasaba hepsi yeniden; sayılar o koşudan. Değişen: 4 yalnız ada (karşı kıyı 2'ye ve 3'e), dağ içindeki kapalı hücreler artık 1'e yazılmıyor. Kasabaların yeri ve büyüklüğü aynı, ikisi 4'ten 2'ye geçti. Ayrıntı: `son2000-01`, "Güncel halk sınırı".

## Yöntem

- **Fazla.** Sürekli tarımla yaşayan her 100 kişi 5 kasabalıyı besler (VARSAYIM). Dünyanın %4,6'sı kentli çıkıyor. Roma için yaklaşık %20 (Hanson 2023), Han Çin'i için yaklaşık %10 deniyor; ikisi de devletli ve daha geç. Pay değişirse kasaba büyüklüğü aynı oranda değişir, yerleri değişmez.
- **Pazar.** [Harris ve Wilson 1978](https://ideas.repec.org/a/sae/envira/v10y1978i4p371-388.html) modeli, eski yerleşimler için [Bevan ve Wilson 2013](https://www.aegeussociety.org/new_article/models-of-settlement-hierarchy-based-on-partial-evidence/) (künye ve özetleri doğrulandı, tam metinleri okunmadı; denklem bellekten): fazla, ucuz yoldan gidilen ve büyük olan kasabaya akar; kasaba gelen kadar büyür. 5.500 yıl öncesinden 500 yıllık adımlarla, her kasaba önceki büyüklüğünden başlar.
- **Taşıma bedeli** atlasın ulaşım ızgarasından (`son_ag.py`): eğim, örtü, bataklık; nehirde akıntı yönünde karadakinin 1/10'u, karşı 1/5'i (fiyat fermanı, ORBIS), yalnız yılda en az 6 ay açık kol (220 bin km'nin 110 bini: sığ, çağlayanlı ya da donuk olan çıkar). Kıyı kayığı 1/10, yalnız tarım yapılan yere 300 km'den yakın kıyıda (VARSAYIM). 3.000 m üstü kapalı.
- **Yollar.** Kasabalar arası gidiş geliş: iki büyüklüğün çarpımı / bedelin karesi, en ucuz yoldan; çok kullanılan kara yolu kolaylaşır, üç tur (VARSAYIM).

## Sonuç

1.500 kişiden büyük 185 kasaba; 58'i 5 binden, 18'i 20 binden büyük. En büyüğü 56 bin. 20 binden büyük 18 kasabanın 17'si nehir, biri kıyı kenarında. Sıra büyüklük eğimi -0,95; gerçek kent sistemlerinde -1 dolayında, modele konmadı.

| Halk | Kasaba | En büyüğü, bin | Kentli % |
|---|---|---|---|
| 1 | 9 | 22 | 4,1 |
| 2 | 36 | 40 | 4,9 |
| 3 | 34 | 56 | 5,2 |
| 4 | 0 | | |
| 5 | 0 | | |
| 6 | 17 | 23 | 4,5 |
| 7 | 4 | 17 | 2,9 |
| 8 | 7 | 18 | 3,5 |
| 9 | 0 | | |
| 10 | 61 | 45 | 5,0 |
| 11 | 14 | 30 | 4,6 |
| 12 | 3 | 11 | 2,1 |

En büyükler: 23,5° B 4,9° K (3; 56 bin), 32,8° B 47,7° K (10; 45), 16,5° B 10,3° K (2; 40), 19,1° B 3,3° K (2; 38), 19,1° B 43,5° K (10; 37).

- **Sıra:** ilk kasaba 7'nin nehrinde (18,7° D 33,4° K), 5.500 yıl önce; 4.500'e kadar dünyanın en büyüğü. 4.000'de 3 ve 2 geçiyor, 3.000'de 10, 11 ve 6.
- **6'nın erken kasaba adayı düştü.** `tarim-06/07`de 5.800 yıl önceki ilk eşik 6'daydı; o hesap sulanan vadinin çevresindeki kişiyi sayıyordu, bu model fazlanın birikmesini arıyor.
- **İki çekirdek:** 2 ile 3 (halklar arası gidiş gelişin en büyüğü, %16) ve 10, 11, 6 (%10). Gidiş gelişin %64'ü halkın kendi içinde.
- **Taşıma:** yükün yolunun %42'si nehirde, %54'ü kıyı ve gölde, %5'i karada. Kara yolu sık olan yer 10'un nehirleri arası.
- **Dağ:** 7 ile 12 arasında sırayı aşan yol yok. 7 ile 8 batı ucundan bağlı (düz karada 115 km'ye denk), 12'nin en yakın komşusu 8 (280).
- **Uzak kalanlar:** 4, 5 ve 9'da kasaba yok. Adaya ilk tekne 3.300 yıl önce varıyor ama 2.000 yıl önce orada yalnız 43 bin kişi var; büyük ölçeğe 1.400 yıl önce geçiyor. 12'nin doğu kıyısındaki kasaba iç kesimden kopuk.

## Ne kadar sağlam

- Menzil 40 yerine 25 alınırsa en büyüğü 48 bin; büyük kasabalar aynı yöreler, sıraları değişiyor. Büyüklük üstünlüğü 1,1 yerine 1,05: 62 bin.
- Deniz Roma gemisine yakın ucuz (1/25) alınırsa 3'ün limanı 176 bine çıkıyor: gemicilik ucuzladıkça büyüyecek yer orası (5. adım).
- Çizgiler güzergâh değil yöndür; düz ovadaki düz çizgiler ızgaranın izi. Maden, savunma, din ve yönetim yok: 3. ve 4. adım.

Betikler (`tools/atlas/`): `son_fazla`, `son_ag`, `son_bedel`, `son_kasaba`, `son_yol`, `son_kasaba_olc`, `son_kasaba_ciz`.
