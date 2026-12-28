# Dönem verisi

12 dönemin iklimi, bitki örtüsü ve hayvan yerleri. Oturumun geçici diskindeki 1,8 GB'lık ince hesaptan (3,3 km) küçültüldü; insan konusu bunu kullanır.

| Dosya | İçerik |
|---|---|
| `f<dönem>_ilik.npz`, `f<dönem>_serin.npz` | dönemin iki ucu, 678 x 888 hücre, yaklaşık 11 km |
| `f7_orta`, `f11_orta25`, `f11_orta45`, `f12_orta30` ... `f12_orta75` | ara deniz düzeyleri (sayı: bugünden kaç m alçak) |
| `f12_bugun.npz` | bugünkü atlas |
| `sabit.npz` | boylam, enlem, hücre alanı (`A`, milyon km²), yükseklik, eğim, debi kodu (`Q`, 10 x log10 m³/s, hücredeki en büyük ırmak), görünüm, yer şekli, toprak |
| `yer/f<dönem>_yayilim.npz, .json` | her türün yeri: `i_` ılık, `c_` serin, `n_` bugün; `gi`, `gc`, `gn` kara kodu (1 büyük kıta, 2 güneybatı, 3 ada, 4 kıstak, 5 ara ada) |
| `aday/<ad>.npz, .json` | insansı ata adaylarının yeri (`insan-01-ata-adaylari.md`) |
| `sinama/<ad>.json, .npz` | adayların etken sınaması (`insan-02-ata-sinamasi.md`): `m_` aday yeri, `k_` koşul, `BM` av kg/km², `yr` iri yırtıcı sayısı |
| `insan_sabit.npz` | volkanik ve kuvarslı kayaya uzaklık (km), kaya türü, volkan ve yangın sınıfı, en kurak ayın debisi, ırmak çakılının yolu (km) |
| `insan/f<dönem>.npz, .json` | ata (`A`) ve orman insansısının (`C`) yeri: `b_` başlangıç, `i_` ılık, `c_` serin, `ilk_` varış (bin yıl) |
| `insan/d17-dunya.npz` | insanın yeri ve sayısı, yeni soğuk kuralıyla (`insan-49`); `bin_birey` ortanca yoğunluğa ölçekli, toplam 1,65 milyon |
| `insan/insan-cagi.json` | atlasın bugününün, yani insan çağının hayvan listesi: 147 tür, hepsi yaşıyor (`insan-48-insan-cagi-listesi.md`) |
| `insan/insan-cagi-hesap.json` | insanın av baskısı hesabı, 147 tür (`insan-50`). KULLANILMIYOR |
| `insan/d17-etki.json` | insanın av baskısının ham sonucu, dört deneme. KULLANILMIYOR |
| `insan/ayrilma_<ad>.npz` | ayrılma sınaması, güneyde orman (`C`) ve ağaçlık (`A`): `e75` +7,5 °C, `e60` +6 °C, `ilik1` dönem 1 ılık |

Her dönem dosyasında `su` ve `kiyi`: 10 m³/s üstü ırmağa ya da göle, ve denize uzaklık (km, en çok 255), ince ızgaradan ölçülü. Irmak yakınlığı için `Q` değil `su` kullanılır: küçültme ince ırmakları kaybeder.

Okumak: `tools/atlas/donem_paket.py` içindeki `oku("f1_ilik")`; sıcaklık °C, yağış mm döner. Yuvarlama payı en çok 0,25 °C ve 5 mm.
Dönem 12'nin iki ucu dönem 11 ile aynıdır. Dönem 10'un ara düzeyleri de dönem 11 dosyalarıyla aynıdır.

**Pakette olmayan:** aylık sıcaklık ve yağış, 3,3 km'lik ince ızgara, deniz sıcaklığı ve deniz türlerinin dönem yerleri. Bunlar gerekirse `tools/atlas/faz_ortam.py` ve deniz betikleriyle yeniden hesaplanır; o hesap atlasın iklim motorunu ister.
