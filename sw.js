/* Ag-once, onbellek-yedek + kurulumda TAM ON-BELLEKLEME.
   Kod ve veri her zaman taze; agri yoksa onbellekten. Buyuk harita gorselleri
   istisna: onbellek-once (degismiyorlar, agri yormasin).

   Kurulumda (install) butun veri dosyalarini (world/species/appearance,
   her fazin JSON + anlati .md'si, harita katmanlari) BIR KEREYE MAHSUS
   onceden cekip onbelleğe yaziyor -- boylece telefona kurulduktan sonra
   internet/PC hic gerekmez, tek bir ziyaret her seyi tohumluyor.
   Faz listesi world.json'dan dinamik okunuyor; yeni faz eklendiginde bu
   dosyada degisiklik gerekmez. */
const AD = 'goc-sim-v13';  // v13: kod/veri fetch'i artik tarayicinin sezgisel HTTP onbellegini atlayip sunucuyla dogruluyor
const ONBELLEK_ONCE = /\.(webp|png|jpg|woff2?)$/i;
const KABUK = [
  './', 'index.html', 'app.js', 'style.css', 'manifest.webmanifest',
  'icons/icon-192.png', 'icons/icon-512.png',
  'icons/icon-maskable-192.png', 'icons/icon-maskable-512.png', 'icons/apple-touch-icon.png',
];

async function tamOnbellekle(c) {
  await Promise.allSettled(KABUK.map(u => fetch(u).then(r => r.ok && c.put(u, r))));

  let dunya;
  try { dunya = await (await fetch('data/world.json')).json(); c.put('data/world.json', new Response(JSON.stringify(dunya))); }
  catch (e) { return; }                                    // dunya olmadan faz/harita listesi cikarilamaz

  const yollar = ['data/species.json', 'data/appearance.json'];
  for (const f of dunya.fazlar || []) {
    yollar.push('data/phases/' + String(f.no).padStart(2, '0') + '.json');
    if (f.anlati) yollar.push(f.anlati);
  }
  const katmanlar = (dunya.harita && dunya.harita.katmanlar) || {};
  for (const k of Object.values(katmanlar)) yollar.push(k.src.replace('{res}', 2048));
  if (dunya.harita && dunya.harita.maske) yollar.push(dunya.harita.maske.src);

  await Promise.allSettled(yollar.map(u => fetch(u).then(r => { if (r.ok) c.put(u, r); })));
}

self.addEventListener('install', e => {
  self.skipWaiting();
  e.waitUntil(caches.open(AD).then(tamOnbellekle));
});
self.addEventListener('activate', e => e.waitUntil(
  caches.keys()
    .then(k => Promise.all(k.filter(x => x !== AD).map(x => caches.delete(x))))
    .then(() => self.clients.claim())
));

/* Kaynak (ör. gecici tunel) olebilir -- o zaman ag isteği ne temiz hata verir ne de
   zamaninda doner, DNS/edge seviyesinde asilip kalabilir. Boyle bir durumda sayfa
   sonsuza dek "yukleniyor" da kalmasin diye ag isteği bir sure sonra iptal edilip
   onbellege dusuluyor. */
const AG_ZAMAN_ASIMI_MS = 4000;
function zamanAsimliFetch(istek, ms, sunucuylaDogrula) {
  const denetci = new AbortController();
  const zt = setTimeout(() => denetci.abort(), ms);
  // sunucu Cache-Control gondermiyorsa tarayici sezgisel bir sure onbellekleyip
  // ayni URL'e tekrar fetch() cagrilsa bile ag'a hic cikmayabiliyor -- "her zaman taze"
  // sozunu tutmak icin kod/veri katmaninda her seferinde sunucuyla dogrulat (304 ise ucuz)
  const secenek = { signal: denetci.signal };
  if (sunucuylaDogrula) secenek.cache = 'no-cache';
  return fetch(istek, secenek).finally(() => clearTimeout(zt));
}

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const onbellekOnce = ONBELLEK_ONCE.test(new URL(e.request.url).pathname);
  e.respondWith(caches.open(AD).then(async c => {
    const hit = await c.match(e.request);
    if (onbellekOnce && hit) return hit;
    try {
      const r = await zamanAsimliFetch(e.request, AG_ZAMAN_ASIMI_MS, !onbellekOnce);
      if (r.ok) { c.put(e.request, r.clone()); return r; }
      return hit || r;               // sunucu hata dondu (ör. olu tunel) ama onbellek varsa ondan devam
    } catch (err) {
      if (hit) return hit;
      throw err;
    }
  }));
});

/* Sayfa tarafi "ne kadari onbellekte" diye sorabilsin (kurulum ilerlemesi icin). */
self.addEventListener('message', e => {
  if (e.data === 'onbellek-durumu') {
    caches.open(AD).then(c => c.keys()).then(ks =>
      e.source.postMessage({ tip: 'onbellek-durumu', adet: ks.length }));
  }
});
