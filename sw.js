/* Ag-once, onbellek-yedek. Kod ve veri her zaman taze; agri yoksa onbellekten.
   Buyuk harita gorselleri istisna: onbellek-once (degismiyorlar, agri yormasin). */
const AD = 'goc-sim-v2';
const ONBELLEK_ONCE = /\.(webp|png|jpg|woff2?)$/i;

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(
  caches.keys()
    .then(k => Promise.all(k.filter(x => x !== AD).map(x => caches.delete(x))))
    .then(() => self.clients.claim())
));

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const onbellekOnce = ONBELLEK_ONCE.test(new URL(e.request.url).pathname);
  e.respondWith(caches.open(AD).then(async c => {
    const hit = await c.match(e.request);
    if (onbellekOnce && hit) return hit;
    try {
      const r = await fetch(e.request);
      if (r.ok) c.put(e.request, r.clone());
      return r;
    } catch (err) {
      if (hit) return hit;
      throw err;
    }
  }));
});
