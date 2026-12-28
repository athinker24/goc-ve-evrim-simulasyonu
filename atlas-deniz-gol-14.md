# Atlas Dönem 14: deniz ve göl hayvanları

**330 → 660 bin yıl sonra. Durum: onay bekliyor (28 Aralık).** Sahibinin isteği: "Evet" (dönem 14 kara hayvanlarının onayı, ardından deniz ve göl). Kara hayvanları `atlas-faz-14.md`.

## Sonuç

**Sönen yok, yeni tür yok.** 23 deniz hayvanı önce sığ, sonra derin buzuldan geçirildi. Dönem sonunda hepsinin yeri dönem 13 ile birebir aynı. Altı göl hayvanı da yerinde.

## Deniz: ferahlık var, küçük

| Buzuldaki yeri, bin km² | Derin | Sığ |
|---|---|---|
| Desmostylus | 23 | **40** |
| Kıyı ayısı | 37 | **58** |
| Deniz tembel hayvanı | 15 | 18 |
| Deniz ineği | 149 | 176 |
| Mors dişli yunus | 141 | 169 |
| Doğu balinası (yazlık) | 47 | 50 |
| Deniz akrebi | 20 | 20 |
| Dev mersin balığı | 37 | 37 |

- **Desmostylus ile kıyı ayısı** toparlanıyor, sonra derin buzulda eski darlığına dönüyor.
- **Doğu balinası toparlanmıyor.** En kırılgan deniz hayvanı olmayı sürdürüyor (derin buzulda kabaca 470 ile 1360 hayvan, dönem 11 hesabı). Batı balinasıyla buluşamıyor.
- **Tersine giden:** kıyı ahtapotunun uygun yeri sığ buzulda daha dar (114 yerine 67). Deniz daha az çekildiği için açılan sığlık daha küçük.
- **İç deniz** 59, 56 ve 66 bin yıl kopuk ve tatlı. İki yakada da yaşayan yunus ve deniz ineği için bu, dönem 11'deki en uzun kopuştan (67 bin yıl) kısa; bölünen yok.

## Göller

**Asıl soru Doğu gölüydü.** Sığ buzulun buzu gölü örtmeseydi göl iki derin buzul arasında (310 → 640) 330 bin yıl yaşardı. 10 yıllık nesille bu 33 bin nesil eder ve sınır 25 bindir: semenderin göle özgü bir türü çıkardı.

Atlasın buz modeli sığ buzulun iklimiyle koşuldu:

| | Son buzul (sınama) | Derin | Sığ |
|---|---|---|---|
| Kuzeydeki kıta buzu, milyon km² | 2,9 | 2,6 | 1,9 |
| Doğu gölünün buz altında kalan payı | %100 | %100 | **%100** |
| Kuzeydoğu gölünün payı | %47 | %15 | %0 |

**Göl her buzulda buz altında kalıyor**, buz yalnız 12 bin yıl büyüse bile. Bu, dağ buzulu; kıta buzunun küçülmesi onu etkilemiyor. En uzun aralık 110 bin yıl, yani 11 bin nesil. **Göle özgü tür çıkmıyor.** Semender buzulda ırmağın buzsuz aşağısında yaşıyor.

- **Tuz gölü** sığ buzulda 14,8 bin km², kapalı ve tuzlu. **Tatlı göl** 13,7 bin km², çıkışlı ve tatlı. Flamingo, keseli su avcısı, dalgıç kuş ve kaplumbağa evinde.
- **Boynuz kabuklu kaplumbağa:** en sıcak ay 17,2 °C (derinde 16,1), sınırı 18. Sığ buzulda da yumurtasını çürüyen sazla ısıtmak zorunda.
- **Dev kuğu** sığ buzulda da kuzeyde yavru büyütecek yaz bulamıyor, ada gölünde yuvalıyor. Göl buzsuz.

## Ne kadar sağlam

- **Buz modeli** son buzulda atlasın yayımladığı örtüyle alanca yüzde 87 örtüşüyor, yüzde 8 büyük. Yalnız 30. enlemin kuzeyi koşuldu.
- **Doğu gölü** buz modelinin ızgarasında birkaç hücre: gölün kendisi örtülü, ama 5 km çevresinin yalnız üçte biri. Sonuç ince bir vadi buzuluna dayanıyor.
- Dipteki −93 ile −99 m için dönem 10'un −95 m'lik ucu kullanıldı.
- Dönem sonu dönem 13 ile aynı olduğu için onun deniz soğuması ve yağış sınamaları geçerli.
- Gölün tortuyla dolması hesaplanmadı.

## Dönem 15 için izleme listesi

1. Doğu balinası.
2. İç deniz ne kadar kopuk?
3. Desmostylus ve deniz tembel hayvanı.

Yeniden üretim: `SIG=1 deniz_faz.py 14` (sığ), ardından onun yerlerinden `deniz_faz.py 14` (derin); `deniz_kol.py 14`; `BASF=14 SONF=14 EK=_14 deniz_yeni.py <tür>`; `buz_ortusu.py <ad> <iklim> <deniz>`, `buz_gol.py <ad>`; göller `gol_tarih.py`'nin dönem 10 ve 11 çıktıları.
