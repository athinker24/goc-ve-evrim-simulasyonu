# İnsan 4: iki soyun ayrılması

**Düzeltme (27 Aralık):** küçük dereler hesaba girince kuru şerit kapanıyor; ayrılmanın sebebi için geçerli sebep yaşayış farkı (`insan-10-orman-seridi.md`, onaylandı). Yer ve tarih aynı.

**Yaklaşık 7 → 5,4 MYÖ. Durum: onaylandı (27 Aralık); ayrılma VARSAYIM olarak.** Sahibinin isteği: "Yavaş yavaş gideceğiz acele yok", "Teker teker bakalım". `insan-03-donem-01.md`'nin sayıları bu ve sonraki maddeler bitene kadar geçicidir.

## Öneri

Ortak kök, güneydeki yağışlı ormanda yaşayan bir ağaç insansısı. Orman kuru bir şeritle ikiye bölününce güneydoğudaki yarı kuruyup açıldı, oradakiler **ata** oldu. Kuzeydoğudaki yarı ıslak kaldı, oradakiler **orman insansısı** olarak az değişti.

**Ortak kök (şablon *Danuvius*, 20 ile 35 kg):** meyve ve yumuşak yaprak yer, dala asılır, dal üstünde dik durabilir. Orman insansısı ona en yakın kalan koldur. Dik durmanın ağaçta başlaması [Issa Vadisi şempanzeleri çalışmasına](https://pmc.ncbi.nlm.nih.gov/articles/PMC9750136/) dayanır: açık ağaçlıkta yaşadıkları halde ağaçtan inmiyor, dik duruşu en çok ağaçta kullanıyorlar.

## Hesap

Motor, karalar bugünkü yerinde tutularak 4 ile 9 °C arasında koşturuldu (deniz +20 ya da +25 m). İki orman arasında aşılması gereken en büyük boşluk:

| Bugünden fark | Boşluk |
|---|---|
| +9 °C | yok |
| +7,5 °C | 26 km |
| +6 °C | 40 km |
| +5,5 ile +3 °C, Faz 1 ile 3 dahil | 46 km |
| Faz 4 ile 8, serin uç | yok |
| Bugün | yok |

**İki yarı ters yöne gidiyor.** +7,5 °C'den 4 MYÖ'nün ılık ucuna:

| | Güneydoğu | Kuzeydoğu |
|---|---|---|
| Yağmur ormanı, bin km² | 173 → 82 | 156 → 146 |
| Ormanda kurak ay | 5,0 → 4,7 | 1,7 → 1,2 |
| Kaybolan ormanın yerine gelen | çoğu kuru ağaçlık | çoğu savan |

Ağaçlar arasındaki açıklığın ve yılda beş aya yakın kuraklığın baskısı güneydoğuda. Bu fark koşuların hepsinde var.

## Zayıf nokta

**Şerit tek başına iyi bir engel değil.** 18,9 ile 19,4° D, 8,6° K dolayında, 500 ile 650 m yükseklikte, yılda 1700 mm'nin üstünde yağış alan ve 6 ay kuraklık gören bir savan. Kurala "çok yağışlı, en çok 5 ay kurak ağaçlık da ormandır" diye bir gevşeklik eklenince boşluk bütün sıcak koşularda kapanıyor. Tür kuralının ek koşulunu da geçmiyor: sıçrama iki katına (60 km) çıkınca kopukluk sürmüyor. Atlasta dere boyu ormanları yok; varsa geçit olurlardı.

Sınanan ve elenen: Sarı Sıradağları (12° B, başlangıç yerinden yaklaşık 3000 km batıda); şeritteki ırmak (en kurak ayda en çok 167 m³/s, engel eşiği 300).

Bu yüzden ayrılma **VARSAYIM** olarak kalır. Hesabın verdiği, nerede ve hangi yöne olduğuna dair dayanaktır; kopukluğun kendisini kanıtlamaz.

## Tarih

Önerilen: **6 MYÖ** (önceki öneri 5'ti). Yeryüzünde deniz yüzeyi [7 ile 5,4 MYÖ arasında soğuyup bugüne yakın değerlere indi](https://doi.org/10.1038/ngeo2813). Dönem sıcaklıkları zaten Yeryüzü eğrisinden alındığı için aynı yol izlendi. Geç Miyosen için yayımlanan fark [3 ile 7,6 °C arasında](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2020PA004054) değişiyor; şeridin açıldığı yılı bu belirsizlikle hesaplayamam. Tür sınırı (25 bin nesil, 625 bin yıl) 5,4 MYÖ dolayında dolar; 4 MYÖ'de iki soy 80 bin nesildir ayrı olur. İnsan ile şempanze ayrılması için yayımlanan tahminler de [4,7 ile 6,6 MYÖ'yü](https://en.wikipedia.org/wiki/Chimpanzee%E2%80%93human_last_common_ancestor) ve daha eskisini kapsıyor.

## Neyi değiştirir

- Ata güneydoğuda başlar: önceki kararla aynı.
- **Orman insansısı kuzeydoğu ormanında başlar.** Dönem 1 hesabında güneydoğuda başlatılmıştı; o hesap yenilenecek. "Kuzeydoğu ormanı boş kalıyor" sonucu düşer.
- Güneydoğu ormanının içinde 4 MYÖ'de kimin yaşadığı açık kalır: ata orman kenarında kalırsa içerisi boştur, orman insansısı oraya sonradan inebilir. Dönem 1 yenilenince görülür.

Yeniden üretim: atlas kopyasında `iklim_kos.py --res 0.5 --dT <4|5|5.5|6|7.5|9> --deniz <20|25>` (4 ile 6 °C'de 20), sonra `faz_ortam.py`; ardından `insan_ayrilma.py`, `insan_ayrilma_bosluk.py`, `insan_ayrilma_ciz.py`.
