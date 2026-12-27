# İnsan 26: iki kıtanın atası ayrı tür mü

**Dönem 8, 1,69 → 1,36 MYÖ. Durum: öneri, onay bekliyor (27 Aralık).** Sahibinin isteği: "Onaylıyorum, sekizinci döneme geç". Dönem 7'nin izleme listesindeki ilk soru.

## Ölçüm

| | |
|---|---|
| Kapı bu dönemde | 9 kez açılıyor, en uzun kapanış yaklaşık 29 bin yıl, 1200 kuşak |
| İlk geçişten (2,23 MYÖ) dönem sonuna | 870 bin yıl, 35 bin kuşak |
| Açılışlar hiç sayılmasa 25 bin kuşak | 1,6 MYÖ'de dolar |
| 2,12 MYÖ'den dönem sonuna 21 açılışta karşıya evden geçen soy | %0,6 (komşu 10 km), %1,5 (komşu 20 km) |
| Kapı dibinde (5 ile 16° D) aynı pay | %20 ile 22 |
| Evin batı kenarında karşıdan gelen soy | %6 ile 14 |

Tam kopukluk da yok, gerçek karışma da. Kapının iki yanında bir karışma kuşağı oluşuyor, uçlar birbirinden habersiz.

## Kural ne diyor

Kilitli kural: **kesintisiz** 25 bin kuşak kopukluk. En uzun kapanış bunun yirmide biri. Kural aynen uygulanırsa **tek tür**. Ata bu kapıyla hiçbir zaman bölünmez: 25 bin kuşak 625 bin yıl eder, 12 dönemin en uzun kapanışları bunun çok altında.

**Hayvanlarda da böyle uygulandı.** Aynı kapıdan geçen hepçil primat 15'in kuşağı 2 yıl. Açılışlar sayılmasaydı 2,60 MYÖ'deki geçişinden 50 bin yıl sonra ayrı tür olurdu. Oysa her açılış kopukluğu bitirdi sayıldı ve ancak dönem 10'da, 56 bin yıllık bir kapanışta ayrıldı. Ata için kuralı gevşetmek, *Pachycrocuta*, *Protocyon* ve yer maymununu da yeniden açtırır.

**Yeryüzü'nden:**
- Şempanze ile bonobo yaklaşık [1,5 milyon yıl önce ayrıldı](https://pmc.ncbi.nlm.nih.gov/articles/PMC5546212), sonra da gen alışverişi yaptı; iki tür sayılıyorlar.
- Altı babun türü ayrıldıktan sonra [defalarca karıştı](https://pmc.ncbi.nlm.nih.gov/articles/PMC6401983). Tek türün alt türleri mi, ayrı türler mi oldukları [tartışmalı](https://link.springer.com/article/10.1186/1471-2148-9-83).

Atanın 870 bin yılı bu gri bölgede. Biyoloji burada tek doğru cevap vermiyor; bu bir **tanım kararı**.

## İki yerin farkı (nüfus ağırlıklı, ılık / serin)

| | Evinde, yontan doğu | Evinde, batı | Karşı kıta |
|---|---|---|---|
| En sıcak ay, °C | 24,7 / 22,8 | 26,2 / 23,4 | 26,0 / 24,3 |
| Kurak ay | 3,5 / 3,1 | 7,8 / 7,5 | 5,6 / 5,4 |
| Kuru savanda yaşayan | %55 / 49 | %99 / 70 | %78 / 80 |
| Yoksul mevsimde kök ve sert tohum | **%32 / 29** | %48 / 50 | **%50 / 50** |
| Taşla kesme ve ezme | var | yok | yok |

En belirgin fark yemekte. Dönem 4'te azı dişinin büyümesi durmuştu; gerekçesi yontan yarının kökü ve eti taşla kesmesiydi. Karşıda bu gerekçe yok: orada yiyeceğin yarısı kök, ve hepsi dişle öğütülüyor.

## Öneri

1. **Tek tür, iki yerel biçim.** Kural değişmez. Dönem 12'de Spirocerus'un adadaki topluluğuna verilen kararın aynısı.
2. **Karşı kıta biçimi:** azı dişi yüzeyi yüzde 10 daha büyür (başlangıca göre toplam yaklaşık %25), alt çene biraz daha kalın. Baskı dönem 6 ve 7'de sürdü, gecikme kuralına uyuyor. Yüzde 10, kilitli bütçenin (yüzde 10 ile 25) alt ucu ve **VARSAYIM**.
3. Boy, ağırlık, beyin, el, renk aynı. Sıcaklık farkı 1,5 °C'yi geçmiyor, ayrı bir beden istemiyor. Yeni künye ve resim gerekmez.
4. **Kapı dibinde** ikisinin arası, karışık bir kuşak yaşar.

**Seçenek: ayrı tür.** Ata için kurala istisna konur, ayrılma 1,6 MYÖ'ye yazılır. O zaman ayrı ad, künye ve resim gerekir; aynı ölçünün aynı kapıdan geçen hayvanlara neden uygulanmadığı da açıklanmalı.

## Sınırlar

- Karışma hesabı bir eşin 10 ya da 20 km uzağa gitmesine dayanıyor (VARSAYIM) ve yalnız ayrım gözetmeyen genleri izliyor. İki yerde de işe yarayan bir gen çok daha hızlı yayılır; bu hesaplanmadı.
- Hesap 21 açılışın hepsinde dönem 8'in yerlerini ve nüfusunu kullandı; açılışların süresi 7 bin yıl alındı.
- Kök payı, komşu maymunların yediği meyve düşülmeden önceki paydır; kök verimi VARSAYIM.

Yeniden üretim: `insan_donem.py` (`FAZ=8 ADIM_A=29.1 SU=1.165`), `insan_kapi.py` (`DAV=1 ACIK=8 NABIZ=2 BATI=kapi7_d7 EK_AD=_on`), `insan_karisma.py _on 10|20` (`FAZ=8 ACILIS=21`, `CIZ`), `insan_fark.py 8 _on`.
