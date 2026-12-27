# İnsan 9: arazi

**Dönem 1. Durum: onaylandı (27 Aralık).** Sahibinin isteği: "Onaylıyorum, araziye geç".

## Önce bir düzeltme: dereler eksikti

Atlas yalnız ortalama debisi 50 m³/s'yi geçen ırmakları tutar; harita için doğru, su içen bir hayvan için yanlış. Önceki hesaplar atayı bu büyük ırmaklara bağlamıştı. Dereler aynı araziden ve dönemin yağışından yeniden kuruldu (`insan_dere.py`). Sınama: atlasın ırmaklarının yüzde 82'si, buradaki büyük ırmakların 10 km yakınında.

| Ata, serin uç | Yalnız büyük ırmak (insan-07, insan-08) | Derelerle |
|---|---|---|
| Yaşayabildiği yer, bin km² | 250 | **660** |
| Yoğunluk, birey/km² | 0,6 | 0,5 |
| Besinin izin verdiği | 153 bin | **344 bin** |
| Yırtıcıdan sonra | 85 bin | **194 bin** (ölüm 1,5 katsa 88, yarıysa 325) |
| Güneydoğudan kuzeydoğuya en uzun boşluk | yaklaşık 95 ile 150 km | yok, kesintisiz |

Onaylanan yöntem ve oranlar değişmedi, yalnız alan büyüdü. Yırtıcının payı aynı: besinin beslediğinin yüzde 56'sı kalıyor. Ilık uç: 630 bin km², 186 bin birey. Bunlar da dönem 1 yenilenene kadar geçici.

## Yollar

| Güneydoğudan | Uzunluk | En yüksek yer | Yolun yaşanır payı | Eğim ve ormanla kaç kat zor |
|---|---|---|---|---|
| Kuzeydoğuya | 650 km | 710 m | yüzde 96 | 1,45 |
| Kuzeydoğunun ucuna | 1110 km | 920 m | yüzde 85 | 1,34 |
| Batıya | 1070 km | **2070 m**, ormanlı dağ | yüzde 77 | 1,31 |

- **Kuzeydoğu yolu kolay:** alçak ve sulu. Hikâyenin yönü (güneydoğudan kuzeydoğuya) araziyle uyuşuyor.
- **Batı yolu bir dağ geçidinden:** 16 ile 18° D arasında ormanlı dağ. Kapı değil; tek bir geçide de bağlı değil, en iyi yola yüzde 5 yakın kuşak geniş.
- **Dar boyun yok:** güneyi kuzeye bağlayan 5 ile 8° K arasında, atanın yaşayabildiği genişlik 210 km'nin altına inmiyor.
- **Soğuk ve kuraklık asıl sınır:** karanın yüzde 41'i yağışlı mevsimde bile geçilmez (susuz ya da en soğuk ayı 4 °C altında). Ulaşılamayan yaşanır yer yüzde 9; en büyüğü kuzeyde 20° K dolayında, 28 bin km².

Yavaşlatma önemsiz: 1070 km'lik batı yolu, cephe yılda 0,07 km giderse bu zorlukla yaklaşık 20 bin yıl. Dönem 330 bin yıl.

## Yöntem

- Yürüme zorluğu [Tobler'in yürüyüş kuralından](https://en.wikipedia.org/wiki/Tobler%27s_hiking_function): yüzde 20 eğim iki kat zor. Sık orman 1,3 kat, **VARSAYIM**. Şempanzenin de engebeli arazide [en az zahmetli yolu seçtiği](https://pubmed.ncbi.nlm.nih.gov/33007243/) gösterildi.
- Kurak mevsimde sudan en çok 12,5 km uzağa gider; yağışlı mevsimde (en az iki ay 50 mm üstü) su birikintileri yeter.
- Sürekli su: en kurak ayda saniyede 50 litreden çok akan dere, büyük ırmak ya da göl.
- Dere: aylık yağıştan toprağın tutamadığı su akar; yarısı yeraltına iner, 2 ayda boşalır.

## Ne kadar güvenilir

Eğim çarpanı, orman çarpanı, susuz yürüyüş ve su birikintisi sınırı sırayla değiştirildi: kuzeydoğu ve batı hep bağlı. **Zayıf nokta derenin ne kadar dayandığı.** Yeraltı suyu 2 yerine 1 ayda boşalırsa ormanı basamak sayınca 46, saymayınca 85 km'lik bir boşluk çıkıyor. Bunun için ölçüm yok; kaya türüne göre değişir.

3,3 km'lik kare küçük uçurumları ve boğazları göstermez.

## Sıraya kalan

- `insan-02` sınaması ve dönem 1'in eski yayılması büyük ırmakla yapıldı; dönem 1 yenilenirken derelerle yinelenecek.
- Orman şeridi (madde 6): "75 km uygunsuz kara" kuralının yerini susuzluk alacak.

Yeniden üretim: `insan_dere.py`, `insan_arazi.py`, `insan_adim.py`, `insan_arazi_etki.py <ilik|serin>`, `insan_arazi_ciz.py`.
