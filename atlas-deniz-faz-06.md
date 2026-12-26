# Atlas Deniz Fazı 6: acı su balinası

**2,35 → 2,02 MYÖ. Durum: TASLAK, iki karar sahibin onayını bekliyor.** Türler Deniz Fazı 5'in sonundaki yerlerinden başlar.

## Durum

Ilık uç +2,5 °C ve +6 m, serin uç −0,5 °C ve −53 m. İç deniz dokuz kez kopuyor, her seferinde 5 ile 7 bin yıl; tuzluluğu binde 2,5 ile 5,3'e iniyor (Faz 5'te 5 ile 8). 200 m'den sığ deniz ılıkta 7,6, serinde 2,3 milyon km².

## Olay 1: iç denizin acı su balinası

Sahibin kararıyla 2,45 MYÖ'de ayrı tür oldu; bu, ilk tam fazı.

- **Yeri:** yazın 550, iç deniz kopukken 237 bin km². Deniz ısınması çarpanı 0,5 ve 1,0 iken 429 ile 605 ve 224 ile 253. Okyanusa çıkamıyor.
- **Sayı:** km²'de 0,01 ile 0,029 balina alınırsa (üst değer minke balinasının [en yüksek yoğunluğu](https://septentrio.uit.no/index.php/NAMMCOSP/article/download/2707/2557/10368), alt değer **VARSAYIM**) kopukken 2 ile 7 bin.
- **Besin:** kopukken acı su kabukluları ve ırmağa giren balıklar; açıkken ringa.
- **Zayıf nokta:** fazın sonunda su, bugünkü Baltık'tan (yüzeyi binde 6 ile 8) tatlı.

## Olay 2: dev köpekbalığının yavru sahası

Yavruları sayılan yer: kışı 12 °C üstü, 200 m'den sığ deniz (**VARSAYIM**). Ilıkta 6,0, serinde 0,8 milyon km²; ılıktaki yerin 2,6'sı iç denizde ve her buzulda kayboluyor. Gerçek megalodonun yavru sahaları [sığ kıyılardaydı](https://pmc.ncbi.nlm.nih.gov/articles/PMC2866656) ve [Herraiz vd. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7728678) bu sahaların sonunda payı olabileceğini yazıyor. Gerçek tür yaklaşık [3,5 MYÖ'de](https://peerj.com/blog/post/115284881293/early-pliocene-extinction-of-the-mega-toothed-shark-otodus-megalodon-boessenecker) söndü; bu projede tarih ölçü değil. Karar 1.

## Olay 3: kuzey soğuyunca kollar kopuyor

Bir kol silinip öbürünün oraya varıp varmadığına bakıldı (`deniz_kol.py`).

| Tür | Batı ile doğu buluşuyor mu | Kopuşun başı |
|---|---|---|
| Avcı mors | evet, kuzeyden | |
| Mors dişli yunus | evet, güneyden | |
| Küçük süzgeçli balina (okyanus) | hayır | Faz 6 |
| Kıyı ayısı | hayır | Faz 2 |

Sıçrama iki katına çıkınca da kopuk kalma kuralı arandı. Balina bu kuralı ancak Faz 6'da sağlıyor; nesli 22 yılla 25 bin nesil 1,80 MYÖ'de, Faz 7'de dolar. Kıyı ayısının kopuşu Faz 1'den sonra başlamış ve önceki fazlarda gözden kaçmıştı. Doğu kolu serin uçta Faz 4'te 22, Faz 5 ve 6'da yalnız 7 bin km²'de, kaba sayıyla 250 hayvan. Karar 2.

## Kadro

Dolu yer, bin km².

| Tür | Serin | Ilık |
|---|---|---|
| Avcı mors | 462 | 1065 |
| Küçük süzgeçli balina | 315 | 830 |
| Acı su balinası | 237 | 550 |
| Kıyı ayısı (iki kol) | 68 | 83 |
| Desmostylus | 92 | 297 |
| Uzun boyunlu fok | 119 | 325 |
| Deniz tembel hayvanı | 41 | 124 |
| Deniz ineği | 285 | 641 |
| Mors dişli yunus | 351 | 1870 |
| Uzun burunlu yunus | 1794 | 6080 |
| Dev mersin balığı | 37 | 74 |
| Dişli avcı balina (hesap penceresinde) | 31.670 | 34.574 |
| Dev köpekbalığı (hesap penceresinde) | 30.757 | 35.561 |

Balık grupları, uygun su: hamsi ve sardalya 307 / 1193, ringa ve morina 613 / 1216, orkinos 29.188 / 32.396, ırmağa giren balıklar 223 / 331.

## Sahibin kararları (bekliyor)

1. Dev köpekbalığı: öneri, sönmesin, yüzde 25 hafiflesin. Kuralın tek fazdaki üst sınırı bu. Küçük gövde daha az av ve daha küçük yavru sahası ister. Gerçek türde böyle bir küçülme için kaynak bulunamadı; tasarım kararıdır.
2. Kıyı ayısının doğu kolu: öneri, Faz 5'in ilk uzun buzulunda sönsün, tür batıda sürsün. 250 hayvan 5 bin yıllık buzula dayanmaz sayılır. Dayansaydı ayrı tür olmuştu.

## Deniz Fazı 7 için izleme listesi

1. Okyanustaki süzgeçli balinanın iki kolu ayrı tür olur mu? Doğu kolu serin uçta 42 bin km².
2. Acı su balinası tatlılaşan suda.
3. Batıdaki kıyı ayısı: serin uçta kabaca 2 bin hayvan.

Yeniden üretim: `tools/atlas/deniz_faz.py 6`, `deniz_kol.py 6` (sınama `KAT=2`), `deniz_ciz6.py`.
