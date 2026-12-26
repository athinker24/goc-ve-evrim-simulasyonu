# Atlas Deniz Fazı 9: tembel hayvan güneybatıya sıkışıyor

**1,36 → 1,03 MYÖ. Durum: TASLAK, onay bekliyor; ayrı karar yok.** Türler Deniz Fazı 8'in sonundaki yerlerinden başlar.

## Durum

Ilık uç 0 °C ve +5 m, yani bugünün sıcaklığı; serin uç −3,0 °C ve −59 m. İç deniz dokuz kez, her seferinde 9 ile 10 bin yıl kopuyor; tuzluluğu binde 0,8 ile 1,2'ye iniyor (Faz 8'de 1,2 ile 2,5). 200 m'den sığ deniz ılıkta 7,5, serinde 2,1 milyon km². Yeni tür ve yok oluş yok.

## Faz 8'in izleme listesi

1. **Doğu balinası:** serin uçta 36'dan 33 bin km²'ye indi, kabaca 330 ile 960 hayvan. Batı balinası 252. İkisi hâlâ buluşamıyor.
2. **Kıyı ayısı:** toparlanıyor. Ilıkta 50'den 57'ye, serinde 55'ten 58 bin km²'ye çıktı. Kaba sayı 1,9 ile 2 bin.
3. **Acı su balinası:** su neredeyse tatlı. Yazın 727, iç deniz kopukken 337 bin km²; soğuma ona yarıyor.

## Olay 1: deniz tembel hayvanı

Serin uçta 26 bin km² (Faz 5'te 42, Faz 8'de 33); kadronun en dar yeri. Buzulda 3,7 ile 15,6 kuzey enlemleri arasında kalıyor. Soğuğa dayanıklı bir kürk onu kurtarır mı diye sınandı (`deniz_soguk.py`): sıcaklık sınırı tümüyle kalksa bile yeri 32'yi geçmiyor. Daraltan asıl şey soğuk değil, sığ tabanın azlığı. Bu yüzden evrim satırı yok. Aynı sınama ileriye bakınca uygun yer Faz 10'da 18, Faz 11'de 15 bin km².

## Olay 2: avcı mors genişliyor

Ilıkta 1132'den 1215 bin km²'ye; serinde 443. Batı ile doğu kuzeyden hâlâ buluşuyor. Sınır burada **VARSAYIM**: deniz buzu ayrıca hesaplanmadı, mors buzun kenarında ve aralıklarında geçebilir sayıldı.

## Düzeltme

İlk koşuda avcı mors ikiye bölünüyordu. Hesap kuzey denizini −4 °C'ye soğutuyordu; deniz suyu ise yaklaşık −1,9 °C'de donar. `deniz_faz.py` artık bu sınırın altına inmiyor ve bölünme kayboldu. Faz 7 ve 8'in uygun yerleri yeniden hesaplandı, hiçbiri değişmedi; daha ılık olan önceki fazları da etkilemez.

## Kadro

Dolu yer, bin km².

| Tür | Serin | Ilık |
|---|---|---|
| Avcı mors | 443 | 1215 |
| Batı balinası | 252 | 753 |
| Doğu balinası | 33 | 95 |
| Acı su balinası | 337 | 727 |
| Kıyı ayısı | 58 | 57 |
| Desmostylus | 79 | 380 |
| Uzun boyunlu fok | 107 | 321 |
| Deniz tembel hayvanı | 26 | 124 |
| Deniz ineği | 242 | 565 |
| Mors dişli yunus | 283 | 1898 |
| Uzun burunlu yunus | 1576 | 6094 |
| Dev mersin balığı | 33 | 70 |
| Dişli avcı balina (hesap penceresinde) | 31.061 | 34.157 |
| Dev köpekbalığı (hesap penceresinde) | 30.174 | 34.644 |

Balık grupları, uygun su: hamsi ve sardalya 292 / 1316, ringa ve morina 587 / 1593, orkinos 27.864 / 31.413, ırmağa giren balıklar 247 / 349. Dev köpekbalığının yavru sahası 5,6 / 0,7 milyon km².

## Deniz Fazı 10 için izleme listesi

1. İç denizin ilk uzun kopuşları (en uzunu 58 bin yıl) ve tam tatlı su: içeride kalanlar ayrı tür olur mu?
2. Deniz −95 m'ye inince deniz tembel hayvanı.
3. Doğu balinası.

Yeniden üretim: `tools/atlas/deniz_faz.py 9`, `deniz_kol.py 9` (sınama `KAT=2`), `deniz_soguk.py <faz>`, `deniz_ciz9.py`.
