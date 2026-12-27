# İnsan 7: besine göre nüfus

**Düzeltme (27 Aralık):** küçük dereler eklenince ata alanı 250 yerine yaklaşık 660 bin km² çıktı; aşağıdaki toplam nüfuslar eski alana göredir. Yenisi `insan-09-arazi.md`.

**Dönem 1 iklimi. Durum: onaylandı (27 Aralık).** Sahibinin isteği: "Onaylıyorum, besine göre nüfusa geç". Yayılma alanı henüz geçici (`insan-03`); burada onaya sunulan, yerin kaç birey beslediğini bulan yöntem ve yoğunluklardır.

## Sonuç

| Serin uç | Ata | Orman insansısı (kuzeydoğu) |
|---|---|---|
| Alan, bin km² | 250 (geçici) | 188 |
| Yoğunluk, birey/km² | **0,6** (0,4 ile 1,0) | **2,0** (1,3 ile 2,9) |
| Nüfus | **150 bin** (100 ile 250 bin) | **370 bin** (250 ile 540 bin) |
| Önceki düz sayı | 0,3 | 2 |

Ayraç içi, 300 rastgele denemenin yüzde 10 ile 90 arası. Ilık uç bunlardan yüzde 10'dan az farklı.

**Atanın yoğunluğu yere göre:** güneydoğu 0,53 · orta 0,52 · batı 0,45 · kuzeydoğu 0,91. Kuzeydoğu güneydoğudan yaklaşık 1,7 kat besleyici (1,3 ile 2,6); bu sıralama denemelerde duruyor. Sebep kısa kurak mevsim.

**Dar boğaz ocak ile nisan arası.** Meyve ve filiz, yağışlı dönemin üçte birine düşüyor. Kök ve sert tohum bu aylarda yiyeceğin beşte birine yakın.

## Yöntem

1. Her 3,3 km'lik yerde aylık yağış ve sıcaklıktan toprağın suyu, ondan bitkinin o ayki verimi.
2. Meyve ve filiz: verim × ağaç örtüsü. Su başındaki dar orman hep yeşil sayılır.
3. Kök ve sert tohum: açık alanda, yağışlı mevsimin verimiyle orantılı, bütün aylarda bulunur.
4. Nüfusu art arda en yoksul üç ay belirler. Dayanak: Kibale'de 11 km arayla iki toplulukta [km² başına 1,5 ve 5,1 şempanze](https://deepblue.lib.umich.edu/bitstream/2027.42/90124/1/ajp21015.pdf); kalabalık olanda yiyecek yıl içinde ve yıldan yıla daha düzenli.
5. Yiyecekten yoğunluğa geçiş 12 şempanze yeriyle ayarlandı ([Chitayat vd. 2021, çizelge 1](https://doi.org/10.1371/journal.pone.0246628); 1600 m üstündeki dağ ormanları dışarıda). Beden farkı kütle^−0,75.
6. Yer maymunu yoksul mevsimin yiyeceğinden dörtte bir alır (sınanan aralık 0 ile yarı).

## Ne kadar güvenilir

**Zayıf.** Model, şempanze yerleri arasındaki farkın yalnız üçte birini (0,34) açıklıyor; tek bir yerde 2,6 kat yanılabiliyor. Örnek: Gombe'de 2,5 gözlenmiş, model 0,6 veriyor; Odzala'da 0,35 gözlenmiş, model 1,4 veriyor. Orman ile savan farkını tutuyor, orman içindeki farkı tutmuyor. Ayraç içindeki aralık bu yerel yanılmayı değil, büyük alandaki ortalamanın belirsizliğini gösterir.

Ata için bağımsız sınama yok: yaşayan bir ata yok, kökün payının ölçümü bulunamadı.

En çok etkileyen iki sayı: yer maymununun payı, sonra kökün bolluğu (az kökte 133, bol kökte 178 bin). İkisi de **VARSAYIM**.

Öbür varsayımlar: ağaç örtüsü payları, su başı ormanının genişliği, toprağın 150 mm su tutması (100 ile 200 sınandı), çizelgede yazmayan kurak ay sayıları (Assirik 7; öbürleri [çoğunlukla 4](https://www.researchgate.net/publication/265284844_Chimpanzees_in_the_dry_habitats_at_Assirik_Senegal_and_at_Semliki_Wildlife_Reserve_Uganda), kalanı yaklaşık). Leş ve küçük hayvan yan besin olduğundan katılmadı. Kuzeydoğuda ata ile orman insansısının aynı meyveyi yemesi düşülmedi.

## Hesaba ne verir

- Dönem 1 yenilenirken her yerin kendi yoğunluğu kullanılacak, 0,3 değil.
- Künyeyle uyuyor: 25 ile 40 birey, 0,6 yoğunlukta 40 ile 70 km² yurt ister. Künyedeki 60 ile 100 km², yoksul yerlerin değeri; **40 ile 100 km²** olarak düzeltildi.
- Sıradaki madde: yırtıcıların bu nüfusu ne kadar düşürdüğü.

Yeniden üretim: `insan_besin.py`, `insan_besin_aralik.py <ilik|serin>`, `insan_besin_ciz.py`.
