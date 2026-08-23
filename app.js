'use strict';
/* Göç ve Evrim Simülasyonu — görüntüleyici
   Veri: data/world.json, data/species.json, data/appearance.json, data/phases/NN.json
   Anlatı: faz-NN.md (değiştirilmeden gösterilir) */

let W = null, SP = null, AP = null;
const PH = {};                       // faz no -> delta dosyasi
const S = { faz: 1, katman: 'bolge', ekran: 'harita', bolge: null, tur: null, gorunumFaz: null,
            arama: '', yolculuk: null, sirala: 'bolge', suz: '', kapi: null };

const $ = s => document.querySelector(s);
const el = (t, c, h) => { const n = document.createElement(t); if (c) n.className = c; if (h != null) n.innerHTML = h; return n; };
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const num = n => String(n).replace('.', ',');
const my = n => n.toFixed(2).replace('.', ',').replace('-', '−');
/* yapisal alan etiketleri (JSON anahtarlari ASCII, gosterim Turkce) */
const ETIKET = {
  omuz_yuksekligi_cm:'omuz yüksekliği (cm)', kutle_kg:'kütle (kg)', uzunluk_cm:'uzunluk (cm)',
  govde:'gövde', kafa:'kafa', boyun:'boyun', uzuvlar:'uzuvlar', kuyruk:'kuyruk',
  kurk:'kürk', kurk_derisi:'kürk / deri', renk:'renk ve desen', renk_desen:'renk ve desen',
  boynuz:'boynuz', kulak:'kulak', gozler:'gözler', disler_boynuzlar:'dişler / boynuzlar',
  dis_boynuz:'dişler / boynuz', hortum:'hortum', ayak:'ayak', durus:'duruş',
  on_uzuv:'ön uzuv', arka_uzuv:'arka uzuv', govde_plani:'gövde planı', oranti_notu:'orantı notu'
};
const et = k => ETIKET[k] || k.replace(/_/g, ' ');
const kutle = a => !a ? '' : (a[0] === a[1] ? num(a[0]) : num(a[0]) + '-' + num(a[1])) + ' kg';

/* ============================ VERİ ============================ */
async function yukle() {
  const j = async u => (await fetch(u)).json();
  [W, SP, AP] = await Promise.all([j('data/world.json'), j('data/species.json'), j('data/appearance.json')]);
  await Promise.all(W.fazlar.map(async f => {
    try {
      const r = await fetch('data/phases/' + String(f.no).padStart(2, '0') + '.json');
      if (r.ok) PH[f.no] = await r.json();
    } catch (e) { /* faz henüz üretilmedi — boş bırak */ }
  }));
}

const faz = n => W.fazlar.find(f => f.no === (n == null ? S.faz : n));
const bolge = id => W.bolgeler.find(b => b.id === id);
const dugum = id => W.dugumler.find(d => d.id === id);
function kapi(id) {
  const k = W.kapilar.find(k => k.id === id);
  if (k) return k;
  if (id === 'ucucu') return { ad: 'kapı yok — uçucu' };
  if (id === 'yok') return { ad: 'kapı yok — bölge içi hareket' };
  const m = /^b(\d+)-b(\d+)$/.exec(id || '');            // ic sinirlar world.json'da kayitli degil
  return m ? { ad: 'Bölge ' + m[1] + ' ↔ ' + m[2] + ' sınırı' } : null;
}

/** Bir bölgede, bir fazda mevcut türler. Roster türetilir; faz dosyaları sadece delta taşır. */
function mevcut(bid, fz) {
  const set = new Set();
  for (const [id, s] of Object.entries(SP))
    if (s.koken_bolge === bid && s.ilk_faz === 0) set.add(id);
  for (let f = 1; f <= fz; f++) {
    const P = PH[f]; if (!P) continue;
    (P.giris || []).forEach(g => {
      if (g.bolge === bid) set.add(g.tur);
      if (g.kaynak_kalir === false && g.kaynak_bolge === bid) set.delete(g.tur);
    });
    (P.cikis || []).forEach(c => { if (c.bolge === bid) set.delete(c.tur); });
    (P.sondu || []).forEach(c => { if (c.bolge === bid) set.delete(c.tur); });
    for (const [id, s] of Object.entries(SP))
      if (s.ilk_faz === f && s.ayrilma_bolgesi === bid) set.add(id);
  }
  return set;
}

/** Bir türün bir fazdaki hücresi (varsa). Bölge verilmezse ilkini döndürür. */
function hucre(tur, fz, bid) {
  const P = PH[fz]; if (!P) return null;
  return (P.hucreler || []).find(h => h.tur === tur && (bid == null || h.bolge === bid)) || null;
}
/** Bir türün bir fazdaki TÜM hücreleri — aynı fazda iki bölgede kayıt olabilir. */
function hucreler(tur, fz) {
  const P = PH[fz]; if (!P) return [];
  return (P.hucreler || []).filter(h => h.tur === tur);
}

/** Görünüm anlığı: fz'den GERİYE en yakın, tercihen aynı bölgede. */
function gorunumBul(tur, fz, bid) {
  let en = null, sk = -1;
  for (const [k, v] of Object.entries(AP)) {
    if (k[0] === '_' || v.tur !== tur || v.faz > fz) continue;
    const s = v.faz * 10 + (v.bolge === bid ? 5 : 0);
    if (s > sk) { sk = s; en = [k, v]; }
  }
  return en;
}
const gorunumZinciri = tur => Object.entries(AP)
  .filter(([k, v]) => k[0] !== '_' && v.tur === tur)
  .sort((a, b) => a[1].faz - b[1].faz);

/* ============================ HARİTA ============================ */
const HB = 4096;
let ctx, tuval, katmanImg = {}, maskeCtx = null, maskeBoy = 1024;
let vw = 1, vx = 0, vy = 0, sigdirildi = false;                       // ölçek + kaydırma
let rotalarEkran = [], isaretEkran = [];          // dokunma testi için

function haritaKur() {
  tuval = $('#tuval'); ctx = tuval.getContext('2d');
  for (const [ad, k] of Object.entries(W.harita.katmanlar)) {
    const im = new Image();
    im.src = k.src.replace('{res}', 2048);
    im.onload = ciz;
    katmanImg[ad] = im;
  }
  const m = new Image();
  m.src = W.harita.maske.src;
  m.onload = () => {
    maskeBoy = W.harita.maske.boyut;
    const c = document.createElement('canvas');
    c.width = c.height = maskeBoy;
    maskeCtx = c.getContext('2d', { willReadFrequently: true });
    maskeCtx.drawImage(m, 0, 0);
  };
  boyutla(); addEventListener('resize', boyutla);
  olaylar();
}

let sonBoyut = null;
function boyutla() {
  if (!tuval) return;
  const r = tuval.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2);
  tuval.width = Math.max(1, r.width * d); tuval.height = Math.max(1, r.height * d);
  ctx.setTransform(d, 0, 0, d, 0, 0);
  // telefon dondurulup en-boy orani degisince (yatay<->dikey) haritayi yeniden ortala;
  // klavye acilip kapanmasi gibi kucuk boy degisimlerinde kullanicinin pan/zoom'unu bozma
  const donduruldu = sonBoyut && Math.sign(r.width - r.height) !== Math.sign(sonBoyut.w - sonBoyut.h);
  if ((!sigdirildi || donduruldu) && r.width > 2 && r.height > 2) { sigdir(); sigdirildi = true; }
  sonBoyut = { w: r.width, h: r.height };
  ciz();
}

function sigdir() {
  const r = tuval.getBoundingClientRect();
  if (r.width < 2 || r.height < 2) return;
  vw = Math.min(r.width / HB, r.height / HB) * 0.98;
  vx = (r.width - HB * vw) / 2; vy = (r.height - HB * vw) / 2;
}

const e2m = (px, py) => [(px - vx) / vw, (py - vy) / vw];
const m2e = (mx, my) => [mx * vw + vx, my * vw + vy];

function ciz() {
  if (!ctx) return;
  const r = tuval.getBoundingClientRect();
  ctx.clearRect(0, 0, r.width, r.height);
  ctx.fillStyle = '#101213'; ctx.fillRect(0, 0, r.width, r.height);
  const im = katmanImg[S.katman];
  if (im && im.complete) {
    // pan/zoom sirasinda yuksek kaliteli olcekleme (bicubic) her karede pahali --
    // etkilesim surerken dusuk kalite, birakinca tek seferlik yuksek kalite yeniden cizim
    ctx.imageSmoothingQuality = etkilesimde ? 'low' : 'high';
    ctx.drawImage(im, vx, vy, HB * vw, HB * vw);
  }
  if (S.bolge) bolgeVurgula(S.bolge);
  rotalariCiz();
  refugiaCiz();
  bolgeIsaretleri();
}

/** Her bölgenin merkezine bir rozet: bu fazda kayıt var mı, evrim epizodu var mı.
    Ekran pikseli sabit — yakınlaştırmadan bağımsız okunur kalır. */
/** Refugia cepleri — buzul sığınakları. Heightmap'ten çıkarıldı (Karar 7).
    Sadece refugia'nın gerçekten oluştuğu fazlarda (faz.refugia != 'yok') çizilir. */
const REFUGIA_STIL = {
  turlesme:   { renk: '#5cc4ba', dolgu: 'rgba(92,196,186,.16)' },   // tür verdi
  ayrisma:    { renk: '#bda87c', dolgu: 'rgba(189,168,124,.13)' },  // ayrıştı ama birleşti
  potansiyel: { renk: '#6d7779', dolgu: 'rgba(109,119,121,.10)' },  // hiç ateşlenmedi
};
let refugiaEkran = [];

function refugiaCiz() {
  refugiaEkran = [];
  const f = faz();
  if (!f || f.refugia === 'yok') return;
  const gucluMu = f.refugia === 'guclu' || f.refugia === 'azami';
  ctx.save();
  W.dugumler.filter(d => d.tip === 'refugia').forEach(d => {
    const r = d.refugia || {};
    // cep ancak izolasyonun basladigi fazdan itibaren anlamli
    if (r.ilk_faz && S.faz < r.ilk_faz) return;
    const st = REFUGIA_STIL[r.durum] || REFUGIA_STIL.potansiyel;
    const [x, y] = m2e(d.x, d.y);
    const yaric = 7 + Math.sqrt(d.bolge_yuzde || 3) * (gucluMu ? 2.6 : 1.9);
    refugiaEkran.push({ dugum: d, x: x, y: y, r: yaric + 6 });
    ctx.beginPath(); ctx.arc(x, y, yaric, 0, 7);
    ctx.fillStyle = st.dolgu; ctx.fill();
    ctx.setLineDash(r.durum === 'potansiyel' ? [3, 3] : []);
    ctx.strokeStyle = st.renk; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.setLineDash([]);
    if (r.durum === 'turlesme' && S.faz >= (r.son_faz || 99)) {     // tür verdi -> ic nokta
      ctx.beginPath(); ctx.arc(x, y, 2.6, 0, 7);
      ctx.fillStyle = st.renk; ctx.fill();
    }
  });
  ctx.restore();
}

function bolgeIsaretleri() {
  const P = PH[S.faz] || {}, bd = P.bolgeler || {};
  const evrimli = new Set((P.hucreler || []).filter(h => h.evrim).map(h => h.bolge));
  isaretEkran = [];
  ctx.save();
  ctx.font = '700 12px system-ui,sans-serif';
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  W.bolgeler.forEach(b => {
    const [x, y] = m2e(b.merkez[0], b.merkez[1]);
    const kayit = !!bd[String(b.id)], ev = evrimli.has(b.id), sec = S.bolge === b.id;
    const r = kayit ? 13 : 10;
    isaretEkran.push({ id: b.id, x: x, y: y, r: r + 6 });
    if (ev) {                                          // dis halka = evrim epizodu
      ctx.beginPath(); ctx.arc(x, y, r + 4, 0, 7);
      ctx.strokeStyle = 'rgba(92,196,186,.85)'; ctx.lineWidth = 1.6; ctx.stroke();
    }
    ctx.beginPath(); ctx.arc(x, y, r, 0, 7);
    ctx.fillStyle = kayit ? 'rgba(29,120,115,.92)' : 'rgba(25,29,30,.8)';
    ctx.fill();
    if (sec) { ctx.strokeStyle = '#5cc4ba'; ctx.lineWidth = 2; ctx.stroke(); }
    ctx.fillStyle = kayit ? '#eaf5f4' : '#8b9698';
    ctx.fillText(String(b.id), x, y + .5);
  });
  ctx.restore();
}

/** Seçili bölgeyi maskeden okuyup üstünü boyar. Piksel taraması pahalı —
    sadece seçim değiştiğinde bir kez yapılır, sonuç kaydedilip her karede yeniden kullanılır. */
let vurguBid = null, vurguCanvas = null;
function bolgeVurgula(bid) {
  if (!maskeCtx) return;
  if (vurguBid !== bid) {
    const im = maskeCtx.getImageData(0, 0, maskeBoy, maskeBoy), d = im.data;
    const o = document.createElement('canvas'); o.width = o.height = maskeBoy;
    const oc = o.getContext('2d'), od = oc.createImageData(maskeBoy, maskeBoy);
    for (let i = 0, p = 0; i < d.length; i += 4, p += 4) {
      const hit = renkBolge(d[i], d[i + 1], d[i + 2]) === bid;
      od.data[p] = 56; od.data[p + 1] = 164; od.data[p + 2] = 156; od.data[p + 3] = hit ? 58 : 0;
    }
    oc.putImageData(od, 0, 0);
    vurguBid = bid; vurguCanvas = o;
  }
  ctx.save(); ctx.imageSmoothingEnabled = false;
  ctx.drawImage(vurguCanvas, vx, vy, HB * vw, HB * vw);
  ctx.restore();
}

const PAL = [[230,60,60],[240,150,40],[250,220,60],[150,220,70],[70,200,120],[60,200,210],
  [70,150,240],[120,110,240],[190,100,235],[240,90,190],[200,140,110],[150,150,150],
  [110,200,170],[220,180,90],[100,180,200],[200,120,160]];
function renkBolge(r, g, b) {
  if (r + g + b < 30) return 0;
  for (let i = 0; i < PAL.length; i++)
    if (Math.abs(PAL[i][0] - r) < 12 && Math.abs(PAL[i][1] - g) < 12 && Math.abs(PAL[i][2] - b) < 12) return i + 1;
  return 0;
}
function bolgeAt(mx, my) {
  if (!maskeCtx) return 0;
  const k = maskeBoy / HB, x = Math.floor(mx * k), y = Math.floor(my * k);
  if (x < 0 || y < 0 || x >= maskeBoy || y >= maskeBoy) return 0;
  const p = maskeCtx.getImageData(x, y, 1, 1).data;
  return renkBolge(p[0], p[1], p[2]);
}

const ROTA_STIL = {
  yerlesti:      { renk: '#5cc4ba', kesik: null,       kalin: 2.6 },
  'kaynak-kuyu': { renk: '#7aa8bd', kesik: [1, 6],     kalin: 2.2 },
  nabiz:         { renk: '#bda87c', kesik: [14, 8],    kalin: 2.2 },
  sondu:         { renk: '#b8827b', kesik: [7, 7],     kalin: 2.2 },
  cekildi:       { renk: '#a494b0', kesik: [9, 6],     kalin: 2.2 },
  parcalandi:    { renk: '#8fa0a2', kesik: [1, 5],     kalin: 2 },
  durdu:         { renk: '#7d8788', kesik: [4, 6],     kalin: 1.9 },
};

/** Bir türün tüm fazlardaki rotaları, faz sırasına göre. */
function turYolculugu(tur) {
  const out = [];
  W.fazlar.forEach(f => (PH[f.no] && PH[f.no].rotalar || []).forEach(rt => {
    if (rt.tur === tur) out.push({ faz: f.no, rota: rt });
  }));
  return out;
}

/** Rota ucunu okunur etikete cevirir. Kapi disindaki her dugum bir bolgeye bagli;
    kapiya varip gecemeyen rotalarin ucu kapinin kendisi. */
function ucEtiket(id) {
  const d = dugum(id);
  if (!d) return id;
  return d.bolge != null ? 'B' + d.bolge : 'kapı';
}

function yolculukAc(tur) {
  S.yolculuk = tur;
  $('#rota-etiket').hidden = true;
  const s = SP[tur], yol = turYolculugu(tur);
  $('#yolculuk-ad').textContent = (s ? s.ad : tur) + ' — ' + yol.length + ' hareket, 12 fazın tamamı';

  // faz artik gorunumu degistirmiyor, sadece bilgi: her hareket "Faz N · B3→B5" olarak yaziliyor
  const L = $('#yolculuk-liste'); L.innerHTML = '';
  yol.forEach(({ faz: f, rota: rt }) => {
    const y = rt.yol || [], st = ROTA_STIL[rt.sonuc] || ROTA_STIL.yerlesti;
    const a = ucEtiket(y[0]), z = ucEtiket(y[y.length - 1]), sonD = dugum(y[y.length - 1]);
    // bolge ici hareket (or. B7 -> B7 dag etegi) "B7→B7" diye okunmasin
    const nereye = a === z ? a + ' içi · ' + ((sonD && sonD.ad) || '') : a + '→' + z;
    const c = el('button', 'yol-cip', '<i style="background:' + st.renk + '"></i>Faz ' + f
      + ' · ' + esc(nereye));
    c.title = (bolge(dugum(y[0]) ? dugum(y[0]).bolge : 0) || {}).ad + ' → '
      + ((bolge(dugum(y[y.length - 1]) ? dugum(y[y.length - 1]).bolge : 0) || {}).ad || (kapi(rt.kapi) || {}).ad || '')
      + ' · ' + rt.sonuc;
    c.onclick = () => {
      const r = $('#yolculuk-serit').getBoundingClientRect(), t = tuval.getBoundingClientRect();
      rotaGoster(rt, 10, r.bottom - t.top + 140, f);
    };
    L.appendChild(c);
  });

  $('#yolculuk-serit').hidden = false;
  ekran('harita'); konumIt(); ciz();
}
function yolculukKapat() {
  S.yolculuk = null;
  $('#yolculuk-serit').hidden = true;
  ciz();
}

function rotalariCiz() {
  rotalarEkran = [];
  let liste;                                    // [{faz, rota}]
  if (S.yolculuk) {
    liste = turYolculugu(S.yolculuk);
  } else {
    const P = PH[S.faz];
    liste = P && P.rotalar ? P.rotalar.map(rt => ({ faz: S.faz, rota: rt })) : [];
  }
  if (!liste.length) return;

  // ayni dugum cifti (or. 14->15 ve 15->14, ya da ayni tur farkli fazda ayni koprüyü kullanmışsa)
  // ust uste binmesin diye dik kaydirma
  const anahtar = rt => (rt.yol || []).slice().sort().join('>');
  const adet = {}, sira = {};
  liste.forEach(({ rota }) => { const k = anahtar(rota); adet[k] = (adet[k] || 0) + 1; });

  liste.forEach(({ faz: f, rota: rt }) => {
    const pts = (rt.yol || []).map(dugum).filter(Boolean).map(d => [d.x, d.y]);
    if (pts.length < 2) return;
    const k = anahtar(rt); sira[k] = (sira[k] || 0) + 1;
    // dik kaydirma yonu cizim yonunden hesaplaniyor -- ayni cifti TERS yonde kullanan
    // rota (5->3 ile 3->5) ayni tarafa dusup ust uste biniyordu; sirali anahtara gore
    // ters olanin kaydirmasi da tersleniyor
    const yl = rt.yol || [], ters = yl[0] > yl[yl.length - 1];
    const kay = (sira[k] - 1 - (adet[k] - 1) / 2) * 13 * (ters ? -1 : 1);   // ekran pikseli
    rotalarEkran.push({ rota: rt, faz: f, noktalar: pts, kay: kay });
    const st = ROTA_STIL[rt.sonuc] || ROTA_STIL.yerlesti;
    let ep = pts.map(p => m2e(p[0], p[1]));
    if (kay) {
      const dx = ep[ep.length - 1][0] - ep[0][0], dy = ep[ep.length - 1][1] - ep[0][1];
      const L = Math.hypot(dx, dy) || 1;
      ep = ep.map(q => [q[0] - dy / L * kay, q[1] + dx / L * kay]);
    }
    // yolculuk modu fazdan bagimsiz: butun hareketler ayni parlaklikta cizilir,
    // faz bilgisi rozetle ve serit listesiyle veriliyor
    ctx.save();
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.setLineDash([]); ctx.strokeStyle = 'rgba(10,12,13,.5)';
    ctx.lineWidth = st.kalin + 2.4; ctx.globalAlpha = .8; egri(ep); ctx.stroke();
    ctx.globalAlpha = .92;
    ctx.setLineDash(st.kesik || []); ctx.strokeStyle = st.renk;
    ctx.lineWidth = st.kalin; egri(ep); ctx.stroke();
    ctx.setLineDash([]); ctx.globalAlpha = 1;
    okUcu(ep[ep.length - 2], ep[ep.length - 1], st, rt.sonuc);
    if (S.yolculuk) fazRozetiCiz(ep, f);
    ctx.restore();
  });
}

/** Yolculuk modunda her segmentin ortasına küçük bir faz numarası rozeti. */
function fazRozetiCiz(ep, fazNo) {
  const orta = ep[Math.floor((ep.length - 1) / 2)];
  const sonraki = ep[Math.min(ep.length - 1, Math.floor((ep.length - 1) / 2) + 1)];
  const mx = (orta[0] + sonraki[0]) / 2, my = (orta[1] + sonraki[1]) / 2;
  ctx.save();
  ctx.beginPath(); ctx.arc(mx, my, 8, 0, 7);
  ctx.fillStyle = '#1d7873';
  ctx.fill(); ctx.strokeStyle = '#5cc4ba'; ctx.lineWidth = 1.2; ctx.stroke();
  ctx.fillStyle = '#eaf5f4'; ctx.font = '700 9.5px system-ui,sans-serif';
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(String(fazNo), mx, my + .5);
  ctx.restore();
}

/** Düğüm polyline'ını yumuşat (quadratic, orta noktalardan). */
function egri(p) {
  ctx.beginPath(); ctx.moveTo(p[0][0], p[0][1]);
  if (p.length === 2) { ctx.lineTo(p[1][0], p[1][1]); return; }
  for (let i = 1; i < p.length - 1; i++) {
    const mx = (p[i][0] + p[i + 1][0]) / 2, my = (p[i][1] + p[i + 1][1]) / 2;
    ctx.quadraticCurveTo(p[i][0], p[i][1], mx, my);
  }
  ctx.lineTo(p[p.length - 1][0], p[p.length - 1][1]);
}

function okUcu(a, b, st, sonuc) {
  const ang = Math.atan2(b[1] - a[1], b[0] - a[0]), L = 5.5 + st.kalin * 1.6;
  ctx.save(); ctx.translate(b[0], b[1]); ctx.rotate(ang);
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.strokeStyle = 'rgba(10,12,13,.5)'; ctx.lineWidth = st.kalin + 2.2; ctx.globalAlpha = .8;
  if (sonuc === 'durdu' || sonuc === 'sondu') {          // ✕ — geçemedi / söndü
    ctx.beginPath(); ctx.moveTo(-L * .55, -L * .55); ctx.lineTo(L * .55, L * .55);
    ctx.moveTo(L * .55, -L * .55); ctx.lineTo(-L * .55, L * .55); ctx.stroke();
    ctx.globalAlpha = .92; ctx.strokeStyle = st.renk; ctx.lineWidth = st.kalin; ctx.stroke();
  } else {                                               // ok ucu
    ctx.beginPath(); ctx.moveTo(-L, -L * .5); ctx.lineTo(0, 0); ctx.lineTo(-L, L * .5);
    ctx.stroke();
    ctx.globalAlpha = .92; ctx.strokeStyle = st.renk; ctx.lineWidth = st.kalin; ctx.stroke();
  }
  ctx.globalAlpha = 1; ctx.restore();
}

/* --------- dokunma / fare --------- */
function olaylar() {
  const ptr = new Map(); let bas = null, tasindi = false, pd = 0;
  tuval.addEventListener('pointerdown', e => {
    tuval.setPointerCapture(e.pointerId);
    ptr.set(e.pointerId, [e.clientX, e.clientY]);
    bas = [e.clientX, e.clientY]; tasindi = false;
    if (ptr.size === 2) pd = ikiMesafe(ptr);
  });
  tuval.addEventListener('pointermove', e => {
    if (!ptr.has(e.pointerId)) return;
    const on = ptr.get(e.pointerId); ptr.set(e.pointerId, [e.clientX, e.clientY]);
    if (ptr.size === 1) {
      vx += e.clientX - on[0]; vy += e.clientY - on[1];
      if (Math.abs(e.clientX - bas[0]) + Math.abs(e.clientY - bas[1]) > 8) tasindi = true;
      etkilesimIsaretle(); cizIste();
    } else if (ptr.size === 2) {
      const d = ikiMesafe(ptr), c = ikiOrta(ptr);
      if (pd > 0) { etkilesimIsaretle(); yakinlas(d / pd, c[0], c[1]); }
      pd = d; tasindi = true;
    }
  });
  const bitir = e => {
    const r = tuval.getBoundingClientRect();
    if (ptr.size === 1 && !tasindi && bas) dokun(bas[0] - r.left, bas[1] - r.top);
    ptr.delete(e.pointerId); if (ptr.size < 2) pd = 0;
  };
  tuval.addEventListener('pointerup', bitir);
  tuval.addEventListener('pointercancel', e => ptr.delete(e.pointerId));
  tuval.addEventListener('wheel', e => {
    e.preventDefault();
    const r = tuval.getBoundingClientRect();
    etkilesimIsaretle();
    yakinlas(Math.exp(-e.deltaY * 0.0016), e.clientX - r.left, e.clientY - r.top);
  }, { passive: false });
}
const ikiMesafe = m => { const v = [...m.values()]; return Math.hypot(v[0][0] - v[1][0], v[0][1] - v[1][1]); };
const ikiOrta = m => { const v = [...m.values()], r = tuval.getBoundingClientRect();
  return [(v[0][0] + v[1][0]) / 2 - r.left, (v[0][1] + v[1][1]) / 2 - r.top]; };

/** Sürekli pan/pinch sırasında art arda gelen ciz() çağrılarını tek kareye toplar. */
let cizBekliyor = false;
function cizIste() {
  if (cizBekliyor) return;
  cizBekliyor = true;
  requestAnimationFrame(() => { cizBekliyor = false; ciz(); });
}

/** Etkileşim (pan/pinch/tekerlek) sürerken haritayı düşük kalitede çizer, ~180ms
    sessizlikten sonra bir kez yüksek kalitede yeniden çizer. */
let etkilesimde = false, etkilesimZamanlayici = null;
function etkilesimIsaretle() {
  etkilesimde = true;
  clearTimeout(etkilesimZamanlayici);
  etkilesimZamanlayici = setTimeout(() => { etkilesimde = false; ciz(); }, 180);
}

function yakinlas(k, cx, cy) {
  const y = Math.max(0.15, Math.min(6, vw * k)); k = y / vw;
  vx = cx - (cx - vx) * k; vy = cy - (cy - vy) * k; vw = y; cizIste();
}

function dokun(px, py) {
  // bolge rozeti ve refugia cebi ust uste binebiliyor (cep bolge merkezine cok yakin olabilir)
  // -> sabit oncelik yerine EN YAKIN hedefi sec
  let en = null;
  for (const m of isaretEkran) {
    const d = Math.hypot(px - m.x, py - m.y);
    if (d < m.r && (!en || d < en.d)) en = { d: d, tip: 'bolge', m: m };
  }
  for (const m of refugiaEkran) {
    const d = Math.hypot(px - m.x, py - m.y);
    if (d < m.r && (!en || d < en.d)) en = { d: d, tip: 'refugia', m: m };
  }
  if (en && en.tip === 'refugia') return refugiaGoster(en.m.dugum, px, py);
  if (en) { $('#rota-etiket').hidden = true; S.bolge = en.m.id; ciz(); return bolgeAc(en.m.id); }
  // sonra rota mı?
  for (const r of rotalarEkran) {
    let ep = r.noktalar.map(p => m2e(p[0], p[1]));
    if (r.kay) {                                        // cizimdeki dik kaydirma ile ayni
      const dx = ep[ep.length - 1][0] - ep[0][0], dy = ep[ep.length - 1][1] - ep[0][1];
      const L = Math.hypot(dx, dy) || 1;
      ep = ep.map(q => [q[0] - dy / L * r.kay, q[1] + dx / L * r.kay]);
    }
    for (let i = 0; i < ep.length - 1; i++)
      if (nokUzak(px, py, ep[i], ep[i + 1]) < 14) return rotaGoster(r.rota, px, py, r.faz);
  }
  const [mx, my] = e2m(px, py), b = bolgeAt(mx, my);
  $('#rota-etiket').hidden = true;
  if (b) { S.bolge = b; ciz(); bolgeAc(b); }
}
function nokUzak(px, py, a, b) {
  const dx = b[0] - a[0], dy = b[1] - a[1], L = dx * dx + dy * dy;
  let t = L ? ((px - a[0]) * dx + (py - a[1]) * dy) / L : 0;
  t = Math.max(0, Math.min(1, t));
  return Math.hypot(px - (a[0] + t * dx), py - (a[1] + t * dy));
}

const REFUGIA_AD = { turlesme: 'tür verdi', ayrisma: 'ayrıştı, sonra birleşti', potansiyel: 'hiç ateşlenmedi' };

function refugiaGoster(d, px, py) {
  const r = d.refugia || {}, b = bolge(d.bolge), n = $('#rota-etiket');
  const st = REFUGIA_STIL[r.durum] || REFUGIA_STIL.potansiyel;
  const tur = (r.turler || []).map(t => SP[t] ? SP[t].ad : t).join(', ');
  n.innerHTML = '<span class="kapat">✕</span><b>' + esc(d.ad) + '</b><br>'
    + '<span style="color:var(--kag2);font-size:12px">Bölge ' + d.bolge + ' · ' + esc(b ? b.ad : '')
    + ' · bölgenin %' + esc(d.bolge_yuzde)
    + ' · <b style="color:' + st.renk + '">' + esc(REFUGIA_AD[r.durum] || r.durum) + '</b></span>'
    + (tur ? '<div style="margin-top:7px;font-size:13px"><b>İzole kalan:</b> ' + esc(tur)
        + (r.ilk_faz ? ' · Faz ' + r.ilk_faz + '-' + (r.son_faz || 12) : '') + '</div>' : '')
    + (r.urun ? '<div style="margin-top:5px;font-size:13px"><b style="color:var(--vur3)">→ '
        + esc(SP[r.urun] ? SP[r.urun].ad : r.urun) + '</b></div>' : '')
    + (r.not ? '<div style="margin-top:7px">' + md(r.not) + '</div>' : '')
    + (r.urun ? '<div style="margin-top:9px"><button class="dug" data-tur="' + esc(r.urun) + '">Tür sayfası ›</button></div>' : '');
  const rect = tuval.getBoundingClientRect();
  n.style.left = Math.max(8, Math.min(px - 60, rect.width - 300)) + 'px';
  n.style.top = Math.max(8, py - 130) + 'px';
  n.hidden = false;
  n.querySelector('.kapat').onclick = () => n.hidden = true;
  const btn = n.querySelector('button');
  if (btn) btn.onclick = () => { n.hidden = true; turAc(r.urun); };
}

function rotaGoster(rt, px, py, fazNo) {
  const s = SP[rt.tur], k = kapi(rt.kapi), n = $('#rota-etiket');
  const sonucAd = { yerlesti: 'yerleşti', 'kaynak-kuyu': 'kaynak-kuyu (yerleşik değil)',
    nabiz: 'M5 nabız', sondu: 'söndü', cekildi: 'çekildi — bölgeyi kaybetti',
    parcalandi: 'parçalandı — refugia cebine sıkıştı',
    durdu: 'geçemedi — kapıda durdu' }[rt.sonuc] || rt.sonuc;
  n.innerHTML = '<span class="kapat">✕</span><b>' + esc(s ? s.ad : rt.tur) + '</b>'
    + (fazNo ? ' <span style="color:var(--sol);font-weight:400">· Faz ' + fazNo + '</span>' : '') + '<br>'
    + '<span style="color:var(--kag2);font-size:12px">' + esc(k ? k.ad : rt.kapi) + ' · ' + esc(rt.mod || '')
    + ' · <b style="color:' + (ROTA_STIL[rt.sonuc] || {}).renk + '">' + esc(sonucAd) + '</b></span>'
    + (rt.not ? '<div style="margin-top:7px">' + esc(rt.not) + '</div>' : '')
    + '<div style="margin-top:9px"><button class="dug" data-tur="' + esc(rt.tur) + '">Tür sayfası ›</button></div>';
  const r = tuval.getBoundingClientRect();
  n.style.left = Math.max(8, Math.min(px - 60, r.width - 300)) + 'px';
  n.style.top = Math.max(8, py - 130) + 'px';
  n.hidden = false;
  n.querySelector('.kapat').onclick = () => n.hidden = true;
  const b = n.querySelector('button'); if (b) b.onclick = () => { n.hidden = true; turAc(rt.tur); };
}

/* ============================ BÖLGE KARTI ============================ */
function bolgeAc(bid) {
  S.bolge = bid; ekran('bolge'); konumIt();
  const b = bolge(bid), P = PH[S.faz] || {}, bd = (P.bolgeler || {})[String(bid)] || {};
  const f = faz();
  $('#baslik-ad').textContent = 'Bölge ' + bid + ' — ' + b.ad;
  $('#baslik-alt').textContent = 'Faz ' + S.faz + ' · ' + f.ad;

  const g = $('#bolge-govde'); g.innerHTML = '';
  const turler = [...mevcut(bid, S.faz)];
  const ee = bd.ee != null ? bd.ee : b.ee_baz;

  const rz = el('div', 'kunye');
  [['EE', ee], ['Tür', turler.length], ['Tür/EE', (turler.length / ee).toFixed(2).replace('.', ',')],
   ['Heterojenlik', b.heterojenlik], ['İklim', b.iklim], ['Yağış', b.yagis_mm[0] + '-' + b.yagis_mm[1] + ' mm'],
   ['Yırtıcı', b.yirtici_sistemi]].forEach(([k, v]) =>
    rz.appendChild(el('span', 'rozet', '<b>' + esc(k) + '</b> ' + esc(v))));
  g.appendChild(rz);
  if (bd.ortu) g.appendChild(el('div', 'not', '<p>' + md(bd.ortu) + '</p>'));

  // komşu bölgelere sıçrama
  if (b.komsular && b.komsular.length) {
    const ks = el('div', 'zincir');
    ks.appendChild(el('span', 'etiketsiz', 'komşular:'));
    b.komsular.forEach(k => {
      const n = bolge(k); if (!n) return;
      const c = el('span', null, k + ' · ' + n.ad);
      c.onclick = () => bolgeAc(k); ks.appendChild(c);
    });
    g.appendChild(ks);
  }

  // bu bolgeye degen tanimli kapilar
  const bk = W.kapilar.filter(k => k.a === bid || k.b === bid || k.ucuncu === bid);
  if (bk.length) {
    const ks = el('div', 'zincir');
    ks.appendChild(el('span', 'etiketsiz', 'kapılar:'));
    bk.forEach(k => {
      const c = el('span', null, (KAPI_KISA[k.id] || k.ad) + (kapiAcik(k, S.faz) ? '' : ' · kapalı'));
      c.title = k.ad + ' — ' + (TIP_AD[k.tip] || k.tip);
      c.onclick = () => kapilariAc(k.id); ks.appendChild(c);
    });
    g.appendChild(ks);
  }

  if (bd.notlar && bd.notlar.length) {
    g.appendChild(el('h3', null, 'Faz ' + S.faz + ' notları'));
    bd.notlar.forEach(n => g.appendChild(el('div', 'not',
      '<h4>' + esc(n.baslik) + '</h4><p>' + md(n.metin) + '</p>'
      + (n.kaynak ? '<span class="kay">' + esc(n.kaynak) + '</span>' : ''))));
  } else {
    g.appendChild(el('h3', null, 'Faz ' + S.faz + ' notları'));
    g.appendChild(el('div', 'bos', 'Bu fazda bu bölgede kayıtlı olay yok — duraklama. '
      + '(Bölüm 5.0: duraklama normdur, değişim istisnadır.)'));
  }

  // bu fazda bu bölgeye değen rotalar
  const rot = (P.rotalar || []).filter(r => (r.yol || []).includes('n-b' + bid));
  if (rot.length) {
    g.appendChild(el('h3', null, 'Bu fazdaki hareket (' + rot.length + ')'));
    rot.forEach(r => {
      const sp = SP[r.tur], son = (r.yol || []).slice(-1)[0] === 'n-b' + bid;
      const st = ROTA_STIL[r.sonuc] || ROTA_STIL.yerlesti;
      const row = el('div', 'tur-satir',
        '<span class="nokta" style="background:' + st.renk + '"></span>'
        + '<span class="ad">' + esc(sp ? sp.ad : r.tur)
        + '<small>' + (son ? 'geldi' : 'buradan çıktı') + ' · ' + esc((kapi(r.kapi) || {}).ad || r.kapi)
        + ' · ' + esc(r.mod || '') + '</small></span>'
        + '<span class="kut" style="color:' + st.renk + '">' + esc(r.sonuc) + '</span>');
      row.onclick = () => turAc(r.tur);
      g.appendChild(row);
    });
  }


  // refugia cepleri (buzul siginaklari)
  // haritayla ayni kural: cep ancak izolasyonun basladigi fazdan itibaren gosterilir
  const cepler = W.dugumler.filter(d => d.tip === 'refugia' && d.bolge === bid
    && !((d.refugia || {}).ilk_faz > S.faz));
  if (cepler.length && f.refugia !== 'yok') {
    g.appendChild(el('h3', null, 'Buzul sığınakları (' + cepler.length + ')'));
    g.appendChild(el('div', 'bos', 'Buzulda orman parçalanır, tür bu ceplere sıkışır. '
      + 'Cepler yeterince uzun ayrı kalırsa ayrı tür verir. Bu faz: refugia ' + esc(f.refugia) + '.'));
    cepler.forEach(d => {
      const r = d.refugia || {}, st = REFUGIA_STIL[r.durum] || REFUGIA_STIL.potansiyel;
      const tur = (r.turler || []).map(t => SP[t] ? SP[t].ad : t).join(', ');
      const row = el('div', 'tur-satir',
        '<span class="nokta" style="background:' + st.renk + '"></span>'
        + '<span class="ad">' + esc(d.ad)
        + '<small>' + esc(REFUGIA_AD[r.durum] || r.durum)
        + (tur ? ' · ' + esc(tur) : '')
        + (r.urun ? ' → ' + esc(SP[r.urun] ? SP[r.urun].ad : r.urun) : '') + '</small></span>'
        + '<span class="kut">%' + esc(d.bolge_yuzde) + '</span>');
      if (r.urun) row.onclick = () => turAc(r.urun);
      else row.style.cursor = 'default';
      g.appendChild(row);
    });
  }

  // besin zinciri — birikimli: en son tanımlandığı fazdan taşınır
  const tro = trofikBul(bid, S.faz);
  g.appendChild(el('h3', null, 'Besin zinciri'));
  if (tro && tro.kenarlar.length) {
    const taze = tro.kaynakFaz === S.faz;
    g.appendChild(el('div', 'trofik-bas',
      (taze ? '<b class="taze">● Bu fazda güncellendi</b>'
            : '<b class="tasindi">● Faz ' + tro.kaynakFaz + '\'ten taşındı</b> — o fazdan beri bu bölgede ağı değiştiren bir kayıt yok')
      + (tro.dusen ? '<span class="dusen">' + tro.dusen + ' bağlantı düştü (türü bölgeden ayrıldı)</span>' : '')));
    g.appendChild(trofikListe(tro.kenarlar));
    const dtl = el('details', 'graf-kutu');
    dtl.appendChild(el('summary', null, 'Şema olarak göster'));
    dtl.appendChild(grafCiz(tro.kenarlar));
    dtl.appendChild(grafAciklama());
    g.appendChild(dtl);
  } else {
    g.appendChild(el('div', 'bos', 'Bu bölge için henüz besin zinciri kaydı yok.'));
  }

  // tür listesi
  g.appendChild(el('h3', null, 'Türler (' + turler.length + ')'));
  turler.sort((a, c) => (KADEME_SIRA.indexOf(SP[a].kademe) - KADEME_SIRA.indexOf(SP[c].kademe))
    || SP[a].ad.localeCompare(SP[c].ad, 'tr'));
  turler.forEach(id => {
    const s = SP[id], h = hucre(id, S.faz, bid);
    const d = h ? (h.durum || 'yerlesik') : 'yerlesik';
    const row = el('div', 'tur-satir',
      '<span class="nokta d-' + d + '"></span>'
      + '<span class="ad">' + esc(s.ad) + (h && h.evrim ? ' <b style="color:var(--vur3)">◆</b>' : '')
      + '<small>' + esc(s.sablon) + '</small></span>'
      + '<span class="kut">' + kutle(h && h.kutle_kg ? h.kutle_kg : s.kutle_kg) + '</span>');
    row.onclick = () => turAc(id);
    g.appendChild(row);
  });

  const d = el('div', 'dugmeler');
  const b1 = el('button', 'dug ana', '⤓ Bu bölge-fazı .txt indir');
  b1.onclick = () => disaAktarBolge(bid, S.faz);
  const b2 = el('button', 'dug', '⤓ Sadece EN promptlar');
  b2.onclick = () => disaAktarBolge(bid, S.faz, true);
  d.append(b1, b2); g.appendChild(d);
  g.scrollTop = 0;
}

/* ---------- besin zinciri grafiği ---------- */
const KENAR_STIL = {
  avlanma:          { renk: '#b8827b', kesik: '',      ad: 'avlanma' },
  les:              { renk: '#bda87c', kesik: '2 6',   ad: 'leş' },
  rekabet:          { renk: '#7aa8bd', kesik: '8 6',   ad: 'rekabet' },
  'habitat-etkisi': { renk: '#7fa08c', kesik: '1 7',   ad: 'habitat etkisi' },
  kleptoparazitizm: { renk: '#a494b0', kesik: '10 5',  ad: 'kleptoparazitizm' },
};
const KADEME_KAT = {
  'dominant-etobur': 0, 'buyuk-kus': 0, surungen: 0,
  'kucuk-etobur': 1, primat: 1,
  'cok-buyuk-otobur': 2, 'buyuk-otobur': 2, 'kucuk-otobur': 2, 'taban-kus': 2,
};

const OZEL_AD = { '@ortu': 'bitki örtüsü', '@taban': 'taban katman', '@kiyi': 'kıyı kaynağı', '@deniz': 'deniz kaynağı' };
const KAT_AD = ['Dominant yırtıcılar', 'Küçük etobur · primat', 'Otoburlar', 'Ortam / taban'];

/** Besin zinciri, roster gibi BİRİKİMLİ: bir bölgenin ağı en son tanımlandığı
    fazdan taşınır. Ama taşınan kenarların uçları o fazda hâlâ orada olmalı —
    bölgeden ayrılmış bir türün kenarı düşer (ve kaç tanesinin düştüğü raporlanır). */
function trofikBul(bid, fz) {
  for (let f = fz; f >= 1; f--) {
    const t = ((PH[f] || {}).trofik || {})[String(bid)];
    if (!t || !t.length) continue;
    const rost = mevcut(bid, fz);
    const gecerli = id => id[0] === '@' || rost.has(id);
    const kenarlar = t.filter(e => gecerli(e.a) && gecerli(e.b));
    return { kenarlar: kenarlar, kaynakFaz: f, dusen: t.length - kenarlar.length };
  }
  return null;
}

function grafCiz(kenarlar) {
  const dugumSet = new Map();
  const ekle = id => {
    if (dugumSet.has(id)) return;
    if (id[0] === '@') dugumSet.set(id, { ad: OZEL_AD[id] || id, kat: 3, ozel: true });
    else if (SP[id]) dugumSet.set(id, { ad: SP[id].ad, kat: KADEME_KAT[SP[id].kademe] != null ? KADEME_KAT[SP[id].kademe] : 2, kutle: SP[id].kutle_kg });
  };
  kenarlar.forEach(k => { ekle(k.a); ekle(k.b); });

  const kat = [[], [], [], []];
  dugumSet.forEach((v, k) => kat[v.kat].push(k));

  // her kat kendi icinde satirlara bolunur -- 4'ten fazlasi tek satirda okunmuyor
  const SOL = 96, Wd = 760, SATIR = 84, PAD = 20, SUTUN_MAX = 4;
  const yer = {}, katSatir = [];
  let y = PAD + 26;
  kat.forEach((liste, ki) => {
    if (!liste.length) return;
    const satirSayi = Math.ceil(liste.length / SUTUN_MAX);
    katSatir.push({ kat: ki, y0: y - 26, yuk: satirSayi * SATIR });
    for (let s = 0; s < satirSayi; s++) {
      const dilim = liste.slice(s * SUTUN_MAX, (s + 1) * SUTUN_MAX);
      const gen = (Wd - SOL - 30) / dilim.length;
      dilim.forEach((id, i) => { yer[id] = [SOL + gen * (i + 0.5), y + s * SATIR]; });
    }
    y += satirSayi * SATIR;
  });
  const Hd = y + 14;

  let s = '<svg id="graf" viewBox="0 0 ' + Wd + ' ' + Hd + '" xmlns="http://www.w3.org/2000/svg">';
  s += '<defs>';
  Object.entries(KENAR_STIL).forEach(([t, st]) =>
    s += '<marker id="ok-' + t + '" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
       + '<path d="M0 0 L10 5 L0 10 z" fill="' + st.renk + '"/></marker>');
  s += '</defs>';

  // kat seritleri + etiketleri
  katSatir.forEach((k, i) => {
    if (i % 2 === 0) s += '<rect x="0" y="' + k.y0 + '" width="' + Wd + '" height="' + k.yuk + '" fill="#1c1f20"/>';
    s += '<text x="10" y="' + (k.y0 + 18) + '" fill="#6d7779" font-family="system-ui,sans-serif" '
       + 'font-size="10.5" font-weight="600">' + esc(KAT_AD[k.kat].toUpperCase()) + '</text>';
  });

  const ciftSira = {};
  kenarlar.forEach((k, ki) => {
    const a = yer[k.a], b = yer[k.b]; if (!a || !b) return;
    const c = [k.a, k.b].sort().join('|');
    ciftSira[c] = (ciftSira[c] || 0) + 1;
    const st = KENAR_STIL[k.tip] || KENAR_STIL.avlanma;
    const sol = k.siddet === 'yok' ? 0.3 : (k.siddet === 'zayif' ? 0.5 : 0.92);
    const kal = k.siddet === 'guclu' ? 2.6 : (k.siddet === 'orta' ? 1.8 : 1.1);
    // ayni satirdaki kenarlar disari kavislensin, farkli satirdakiler duz-ish
    const ayniSatir = Math.abs(a[1] - b[1]) < 6;
    const kavis = (ciftSira[c] - 1) * 0.18 + (ayniSatir ? 0.42 : 0.1);
    const mesafe = Math.hypot(b[0] - a[0], b[1] - a[1]) || 60;
    const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2 - mesafe * kavis;
    s += '<path class="gk" data-a="' + esc(k.a) + '" data-b="' + esc(k.b) + '"'
      + ' d="M' + a[0].toFixed(1) + ' ' + a[1].toFixed(1) + ' Q' + mx.toFixed(1) + ' ' + my.toFixed(1)
      + ' ' + b[0].toFixed(1) + ' ' + b[1].toFixed(1) + '" fill="none" stroke="' + st.renk
      + '" stroke-width="' + kal + '" stroke-dasharray="' + st.kesik + '" opacity="' + sol
      + '" marker-end="url(#ok-' + k.tip + ')"><title>' + esc(adOf(k.a) + ' → ' + adOf(k.b)
      + ' · ' + st.ad + (k.siddet ? ' (' + (SIDDET_AD[k.siddet] || k.siddet) + ')' : '')
      + (k.not ? ' · ' + k.not.replace(/\*\*/g, '') : '')) + '</title></path>';
  });

  dugumSet.forEach((v, id) => {
    const p = yer[id]; if (!p) return;
    const r = v.ozel ? 8 : Math.max(7, Math.min(18, 7 + Math.log10(1 + (v.kutle ? (v.kutle[0] + v.kutle[1]) / 2 : 10)) * 4));
    const ad = v.ad.length > 20 ? v.ad.slice(0, 19) + '…' : v.ad;
    s += '<g class="gd" data-tur="' + esc(id) + '" style="cursor:pointer">'
      + '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + r.toFixed(1) + '" fill="' + (v.ozel ? '#2b3134' : '#1d7873')
      + '" stroke="' + (v.ozel ? '#3a4245' : '#38a49c') + '" stroke-width="1.6"/>'
      + '<text x="' + p[0].toFixed(1) + '" y="' + (p[1] + r + 14).toFixed(1) + '" text-anchor="middle" fill="#c2cbcc" '
      + 'font-family="system-ui,sans-serif" font-size="11.5">' + esc(ad) + '</text>'
      + '<title>' + esc(v.ad + (v.kutle ? ' · ' + kutle(v.kutle) : '')) + '</title></g>';
  });
  s += '</svg>';

  const w = el('div', null, s);
  // dokununca: o turun baglantilarini vurgula, digerlerini soluklastir
  let secili = null;
  const temizle = () => {
    w.querySelectorAll('.gk').forEach(p => p.style.opacity = '');
    w.querySelectorAll('.gd').forEach(g => g.style.opacity = '');
    secili = null;
  };
  w.querySelectorAll('.gd').forEach(g => {
    const t = g.dataset.tur;
    g.onclick = ev => {
      ev.stopPropagation();
      if (secili === t) { temizle(); return; }
      secili = t;
      const bagli = new Set([t]);
      kenarlar.forEach(k => { if (k.a === t) bagli.add(k.b); if (k.b === t) bagli.add(k.a); });
      w.querySelectorAll('.gk').forEach(p =>
        p.style.opacity = (p.dataset.a === t || p.dataset.b === t) ? '1' : '.08');
      w.querySelectorAll('.gd').forEach(x =>
        x.style.opacity = bagli.has(x.dataset.tur) ? '1' : '.18');
    };
    g.ondblclick = () => { if (SP[t]) turAc(t); };
  });
  w.onclick = temizle;
  return w;
}

const adOf = id => id[0] === '@' ? (OZEL_AD[id] || id) : (SP[id] ? SP[id].ad : id);

/** Grafiği okumaktan daha kolay: ilişkileri düz Türkçe cümlelere döker. */
const ILISKI_METIN = {
  avlanma: ['avlıyor', 'av'],
  les: ['leşini kullanıyor', 'leş'],
  rekabet: ['aynı kaynak için yarışıyor', 'rekabet'],
  'habitat-etkisi': ['ortamı değiştiriyor', 'habitat'],
  kleptoparazitizm: ['avını elinden alıyor', 'kleptoparazitizm'],
};
const SIDDET_AD = { guclu: 'güçlü', orta: 'orta', zayif: 'zayıf', yok: 'kesildi' };

function trofikListe(kenarlar) {
  const g = el('div', 'trofik-liste');
  const grup = {};
  kenarlar.forEach(k => { (grup[k.tip] = grup[k.tip] || []).push(k); });
  ['avlanma', 'les', 'kleptoparazitizm', 'rekabet', 'habitat-etkisi'].forEach(tip => {
    const liste = grup[tip]; if (!liste) return;
    const st = KENAR_STIL[tip];
    g.appendChild(el('h5', null, '<i style="background:' + st.renk + '"></i>' + esc(st.ad)
      + ' <span>(' + liste.length + ')</span>'));
    // kaynaga gore grupla
    const kaynak = {};
    liste.forEach(k => { (kaynak[k.a] = kaynak[k.a] || []).push(k); });
    Object.entries(kaynak).forEach(([a, ks]) => {
      const hedefler = ks.map(k => esc(adOf(k.b))
        + (k.siddet && k.siddet !== 'orta' ? ' <em>(' + esc(SIDDET_AD[k.siddet] || k.siddet) + ')</em>' : '')
        + (k.not ? ' <b title="' + esc(k.not.replace(/\*\*/g, '')) + '">ⓘ</b>' : '')).join(', ');
      const satir = el('div', 'ti-sat',
        '<b data-tur="' + esc(a) + '">' + esc(adOf(a)) + '</b> '
        + ILISKI_METIN[tip][0] + ': ' + hedefler);
      const b = satir.querySelector('b[data-tur]');
      if (b && SP[a]) { b.style.cursor = 'pointer'; b.onclick = () => turAc(a); }
      g.appendChild(satir);
    });
  });
  return g;
}
function anahtarKur() {
  const g = $('#anahtar-govde'); if (!g) return;
  const sat = (renk, kesik, ad, aciklama) =>
    '<div class="an-sat"><i style="border-top-color:' + renk + ';border-top-style:'
    + (kesik ? 'dashed' : 'solid') + '"></i><b>' + ad + '</b> ' + aciklama + '</div>';
  g.innerHTML =
    sat(ROTA_STIL.yerlesti.renk, 0, 'yerleşti', 'kalıcı popülasyon kurdu')
    + sat(ROTA_STIL['kaynak-kuyu'].renk, 1, 'kaynak-kuyu', 'kalıcı ama bağımsız değil — evrim sayacı işlemez')
    + sat(ROTA_STIL.nabiz.renk, 1, 'M5 nabız', 'çevrimin bir yarısında girer, diğerinde çekilir')
    + sat(ROTA_STIL.sondu.renk, 1, 'söndü', 'vardı, tutunamadı')
    + sat(ROTA_STIL.cekildi.renk, 1, 'çekildi', 'bölgeyi kaybetti, başka bölgeye kilitlendi')
    + sat(ROTA_STIL.parcalandi.renk, 1, 'parçalandı', 'habitatı bölündü, refugia cebine sıkıştı')
    + sat(ROTA_STIL.durdu.renk, 1, 'geçemedi', 'kapıya ulaştı, filtreyi aşamadı')
    + '<div class="an-ayrac"></div>'
    + '<div class="an-sat"><u class="an-r dolu">5</u>bu fazda kayıt var</div>'
    + '<div class="an-sat"><u class="an-r">5</u>kayıt yok — duraklama</div>'
    + '<div class="an-sat"><u class="an-r dolu ev">5</u>evrim epizodu</div>'
    + '<div class="an-ayrac"></div>'
    + '<div class="an-sat"><u class="an-c" style="border-color:' + REFUGIA_STIL.turlesme.renk
      + ';background:' + REFUGIA_STIL.turlesme.dolgu + '"></u>sığınak — tür verdi</div>'
    + '<div class="an-sat"><u class="an-c" style="border-color:' + REFUGIA_STIL.ayrisma.renk
      + ';background:' + REFUGIA_STIL.ayrisma.dolgu + '"></u>sığınak — ayrıştı, birleşti</div>'
    + '<div class="an-sat"><u class="an-c kesik" style="border-color:' + REFUGIA_STIL.potansiyel.renk
      + ';background:' + REFUGIA_STIL.potansiyel.dolgu + '"></u>sığınak — ateşlenmedi</div>';
}

const grafAciklama = () => el('div', 'graf-ac', Object.values(KENAR_STIL).map(st =>
  '<span><i style="border-top-style:' + (st.kesik ? 'dashed' : 'solid') + ';border-top-color:' + st.renk + '"></i>' + st.ad + '</span>').join(''));

/* ============================ TÜR SAYFASI ============================ */
function turAc(id) {
  S.tur = id; S.gorunumFaz = null; ekran('tur'); konumIt();
  const s = SP[id];
  $('#baslik-ad').textContent = s.ad;
  $('#baslik-alt').textContent = s.sablon + ' · ' + s.aile;
  const g = $('#tur-govde'); g.innerHTML = '';

  if (s.sonuc_faz12) g.appendChild(el('div', 'not sonuc',
    '<h4>Faz 12 sonucu</h4><p>' + md(s.sonuc_faz12) + '</p>'));

  const rz = el('div', 'kunye');
  [['Kademe', s.kademe.replace(/-/g, ' ')], ['Kütle', kutle(s.kutle_kg)],
   ['Nesil', num(s.nesil_yil) + ' yıl'], ['Köken', 'Bölge ' + s.koken_bolge],
   ['D', s.d_skor], ['E', s.e_skor]].forEach(([k, v]) =>
    rz.appendChild(el('span', 'rozet', '<b>' + esc(k) + '</b> ' + esc(v))));
  if (s.ozel_kapilar) s.ozel_kapilar.forEach(k => rz.appendChild(el('span', 'rozet', '<b>kapı</b> ' + esc(k))));
  if (s.kapali_kapilar) s.kapali_kapilar.forEach(k => rz.appendChild(el('span', 'rozet', '<b>engel</b> ' + esc(k))));
  g.appendChild(rz);
  if (s.not) g.appendChild(el('div', 'not', '<p>' + md(s.not) + '</p>'));
  if (s.ata) g.appendChild(el('div', 'not',
    '<h4>Soy</h4><p>Ata: <b>' + esc(SP[s.ata] ? SP[s.ata].ad : s.ata) + '</b> · ayrılma: Faz '
    + s.ayrilma_fazi + ', Bölge ' + s.ayrilma_bolgesi + ' · sebep: ' + esc(s.ayrilma_sebebi || '—') + '</p>'));

  let gorunumSec = null;      // görünüm zinciri asagida kurulunca atanir; şerit tıklamasıyla o anlığa geçer

  // 12 fazlık şerit
  g.appendChild(el('h3', null, '12 fazlık kayıt'));
  const tl = el('div', null, '');
  tl.style.cssText = 'display:flex;gap:3px;margin:4px 0 10px';
  const aktifStil = 'outline:2px solid var(--vur3);outline-offset:1px';
  W.fazlar.forEach(f => {
    const hs = hucreler(id, f.no), sn = sonmeler(id, f.no);
    const dolu = hs.some(h => h.evrim);
    const yok = !dolu && hs.some(h => h.degisim_yok);
    const c = el('div', null, String(f.no));
    c.dataset.faz = f.no;
    c.style.cssText = 'flex:1;text-align:center;padding:7px 0;border-radius:6px;font:11px system-ui,sans-serif;cursor:pointer;'
      + (sn.length ? 'background:var(--kir);color:#f6eceb;font-weight:700'
        : dolu ? 'background:var(--vur);color:#eaf5f4;font-weight:700'
        : yok ? 'background:var(--yuz);color:var(--kag2);border:1px dashed var(--ciz)'
        : 'background:var(--alt2);color:var(--sol)')
      + (f.no === S.faz ? ';' + aktifStil : '');
    c.title = (sn.length ? 'söndü — Bölge ' + sn.map(x => x.bolge).join(', ') + (dolu ? ' · evrim epizodu' : '')
        : dolu ? 'evrim epizodu' : (yok ? 'değişim yok — gerekçeli' : 'kayıt yok'))
      + (hs.length > 1 ? ' · ' + hs.length + ' bölgede kayıt' : '');
    c.onclick = () => {
      S.faz = f.no; fazSerit();
      [...tl.children].forEach(x => x.style.outline = Number(x.dataset.faz) === f.no ? '2px solid var(--vur3)' : 'none');
      const hedef = g.querySelector('[data-epizot-faz="' + f.no + '"]');
      if (hedef) hedef.scrollIntoView({ behavior: 'auto', block: 'center' });
      if (gorunumSec) gorunumSec(f.no, !hedef);       // görünüm sekmesini her durumda o faza günceller; kart yoksa oraya kaydırır
    };
    tl.appendChild(c);
  });
  g.appendChild(tl);
  g.appendChild(el('div', 'bos', 'Dolu hücre = evrim epizodu. Boş hücreler bir eksiklik değil: '
    + 'duraklama bu simülasyonun ana bulgusu.'));

  // epizotlar + sönme kayıtları, faz sırasında iç içe
  W.fazlar.forEach(f => {
    hucreler(id, f.no).forEach(h => {
      let kart;
      if (h.evrim) kart = epizotKarti(h, f);
      else if (h.degisim_yok) kart = el('div', 'evrim',
        '<div class="bas"><span class="rozet"><b>Faz ' + f.no + '</b> Bölge ' + h.bolge + '</span>'
        + '<span class="rozet">değişim yok</span></div><p style="margin:0;font-size:14px">'
        + md(h.degisim_yok.gerekce) + '</p><span class="kay" style="display:block;margin-top:7px;font:10px system-ui;color:var(--sol)">'
        + esc(h.degisim_yok.kural) + '</span>');
      if (kart) { kart.dataset.epizotFaz = f.no; g.appendChild(kart); }
    });
    sonmeler(id, f.no).forEach(s => {
      const kart = el('div', 'evrim sonme', sonmeKartHtml(s, f.no));
      kart.dataset.epizotFaz = f.no; g.appendChild(kart);
    });
  });

  // görünüm zinciri
  const zin = gorunumZinciri(id);
  g.appendChild(el('h3', null, 'Dış görünüş' + (zin.length ? ' — ' + zin.length + ' anlık' : '')));
  if (!zin.length) g.appendChild(el('div', 'bos', 'Bu tür için görünüm metni henüz üretilmedi.'));
  else {
    const sec = el('div', 'zincir');
    const kutu = el('div', null, '');
    const goster = i => {
      [...sec.children].forEach((c, j) => c.className = j === i ? 'aktif' : '');
      kutu.innerHTML = gorunumHtml(zin[i][0], zin[i][1]);
      const b = kutu.querySelector('[data-kop]');
      if (b) b.onclick = () => { navigator.clipboard.writeText(zin[i][1].en + '\n\nNEGATIVE: ' + zin[i][1].negatif);
        b.textContent = '✓ kopyalandı'; setTimeout(() => b.textContent = '⧉ EN prompt kopyala', 1600); };
      const d = kutu.querySelector('[data-ind]');
      if (d) d.onclick = () => indir(dosyaAdi(id, zin[i][1]) + '.txt', gorunumMetni(zin[i][0], zin[i][1]));
    };
    zin.forEach(([k, v], i) => {
      const c = el('span', null, 'Faz ' + v.faz + ' · B' + v.bolge);
      c.onclick = () => goster(i); sec.appendChild(c);
    });
    g.append(sec, kutu);
    goster(zin.length - 1);
    // 12 fazlık şeridin bir hücresine tıklanınca o fazdaki en yakın görünümü göster
    gorunumSec = (fazNo, kaydir) => {
      const gb = gorunumBul(id, fazNo, null);
      if (!gb) return;
      const i = zin.findIndex(([k2]) => k2 === gb[0]);
      if (i < 0) return;
      goster(i);
      if (kaydir) sec.scrollIntoView({ behavior: 'auto', block: 'center' });
    };
  }

  const d = el('div', 'dugmeler');
  const yolAdet = turYolculugu(id).length;
  if (yolAdet) {
    const b0 = el('button', 'dug ana', '🗺 Haritada yolculuğunu göster (' + yolAdet + ')');
    b0.onclick = () => yolculukAc(id);
    d.appendChild(b0);
  }
  const b1 = el('button', 'dug' + (yolAdet ? '' : ' ana'), '⤓ Tüm fazların görünüm zinciri .txt');
  b1.onclick = () => disaAktarTur(id);
  d.appendChild(b1); g.appendChild(d);
  g.scrollTop = 0;
}

/** Bir türün bir fazdaki sönme kayıtları (bölge düzeyinde — CLAUDE.md, Faz 12 düzeltmesi). */
const sonmeler = (tur, fz) => ((PH[fz] || {}).sondu || []).filter(s => s.tur === tur);

function sonmeKartHtml(s, fazNo) {
  const kalan = roster(fazNo)[s.tur] || [];          // sönmeden SONRA nerede yaşıyor
  const b = bolge(s.bolge);
  return '<div class="bas"><span class="rozet"><b>Faz ' + fazNo + '</b> Bölge ' + s.bolge
    + ' · ' + esc(b ? b.ad : '') + '</span>'
    + '<span class="rozet olum">söndü</span>'
    + '<span class="rozet">' + (kalan.length
        ? 'yerel kayıp — kalan: B' + kalan.join(', B')
        : '<b class="olum">tür düzeyinde yok oluş</b>') + '</span></div>'
    + (s.sebep ? '<p style="margin:0;font-size:14px">' + md(s.sebep) + '</p>' : '');
}

/* Kural kitabı Bölüm 5.1'in evrim tetikleyici sınıfları — 86 epizodun tamamında kayıtlı. */
const EPIZOT_AD = {
  B1: ['B1 yeni ortam', 'B1 — yeni fiziksel ortam: farklı iklim, arazi, örtü'],
  B2: ['B2 yeni rakip', 'B2 — yeni rakip: bir tür geldi, aynı nişi hedefliyor'],
  B3: ['B3 yırtıcı değişimi', 'B3 — yeni yırtıcı ya da yırtıcı kaybı: apex değişti'],
  B4: ['B4 baskı kalktı', 'B4 — baskı kalkması: rakip ya da yırtıcı yok, kaynak serbest'],
  'türleşme': ['türleşme', 'İzolasyon sayacı doldu — ayrı tür'],
};

function epizotKarti(h, f) {
  const e = h.evrim, b = bolge(h.bolge);
  const tipler = e.epizot_tipi == null ? []
    : (Array.isArray(e.epizot_tipi) ? e.epizot_tipi : [e.epizot_tipi]);
  const devamFaz = e.devam ? (String(e.devam).match(/\d+/) || [])[0] : null;
  let s = '<div class="bas"><span class="rozet"><b>Faz ' + f.no + '</b> ' + esc(f.ad) + '</span>'
    + '<span class="rozet">Bölge ' + h.bolge + ' · ' + esc(b ? b.ad : '') + '</span>'
    + tipler.map(t => '<span class="rozet tip" title="' + esc((EPIZOT_AD[t] || [])[1] || t) + '">'
        + esc((EPIZOT_AD[t] || [])[0] || t) + '</span>').join('')
    // ek yerine duz yazim: Turkce iyelik eki sayinin okunusuna gore degisiyor (1'in, 2'nin, 3'un)
    + (devamFaz ? '<span class="rozet devam">↩ devamı — Faz ' + Number(devamFaz) + '</span>' : '')
    + (e.tetikleyici || []).map(t => '<span class="rozet"><b>' + esc(t) + '</b></span>').join('')
    + (e.mod ? '<span class="rozet">' + esc(e.mod) + '</span>' : '')
    + (e.baski ? '<span class="rozet">baskı: ' + esc(e.baski) + '</span>' : '')
    + (e.butce ? '<span class="rozet">bütçe: ' + esc(e.butce) + '</span>' : '')
    + (h.form_adi ? '<span class="rozet"><b>form</b> ' + esc(h.form_adi) + '</span>' : '')
    + (h.kutle_kg ? '<span class="rozet">' + kutle(h.kutle_kg) + '</span>' : '') + '</div>';
  (e.basamaklar || []).forEach(b2 => s += '<div class="basamak' + (b2.tamamlanmadi ? ' yarim' : '') + '">'
    + '<span class="no">' + b2.no + '</span><span><b>' + esc(b2.ad) + '</b> — ' + md(b2.metin) + '</span></div>');
  if (e.besin_zinciri_etkisi) s += '<div class="basamak"><span class="no" style="background:#4d7a68">≈</span>'
    + '<span><b>Besin zinciri</b> — ' + md(e.besin_zinciri_etkisi) + '</span></div>';
  if (e.not) s += '<div class="basamak"><span class="no" style="background:var(--ciz)">i</span><span>' + md(e.not) + '</span></div>';
  return el('div', 'evrim', s);
}

function gorunumHtml(k, v) {
  let s = '<div class="gorunum"><h4>Faz ' + v.faz + ' · Bölge ' + v.bolge
    + (v.onceki ? ' <span style="color:var(--sol);font-weight:400">← ' + esc(v.onceki) + '</span>' : '') + '</h4>';
  if (v.yapisal) {
    s += '<div class="kunye">';
    for (const [a, b] of Object.entries(v.yapisal))
      if (Array.isArray(b)) s += '<span class="rozet"><b>' + esc(et(a)) + '</b> ' + esc(num(b[0]) + '-' + num(b[1])) + '</span>';
    s += '</div>';
    for (const [a, b] of Object.entries(v.yapisal))
      if (!Array.isArray(b)) s += '<div style="font-size:13.5px;margin:3px 0"><b style="color:var(--kag2)">'
        + esc(et(a)) + ':</b> ' + md(String(b)) + '</div>';
  }
  if (v.tr) s += '<p style="margin:11px 0 0;font-size:14.5px">' + md(v.tr) + '</p>';
  if (v.ortam) s += '<p style="margin:8px 0 0;font-size:12.5px;color:var(--kag2)"><b>Ortam:</b> ' + md(v.ortam) + '</p>';
  if (v.en) s += '<div class="en">' + esc(v.en) + '</div>';
  if (v.negatif) s += '<div class="neg"><b>NEGATİF —</b> ' + esc(v.negatif) + '</div>';
  s += '<div class="dugmeler"><button class="dug" data-kop>⧉ EN prompt kopyala</button>'
    + '<button class="dug" data-ind>⤓ .txt</button></div>';
  return s + '</div>';
}

/* ============================ TÜR LİSTESİ ============================ */
const KADEME_SIRA = ['cok-buyuk-otobur','buyuk-otobur','kucuk-otobur','primat','kucuk-etobur',
                     'dominant-etobur','buyuk-kus','taban-kus','surungen'];
const KADEME_AD = {
  'cok-buyuk-otobur':'Çok büyük otoburlar', 'buyuk-otobur':'Büyük otoburlar',
  'kucuk-otobur':'Küçük otoburlar', primat:'Primatlar', 'kucuk-etobur':'Küçük etoburlar',
  'dominant-etobur':'Dominant etoburlar', 'buyuk-kus':'Büyük kuşlar',
  'taban-kus':'Taban kuşları', surungen:'Sürüngenler'
};
/* Kademe zaten sinifi tasiyor -- ayri bir taksonomi alanina gerek yok. */
const sinif = s => s.kademe === 'surungen' ? 'surungen' : (/-kus$/.test(s.kademe) ? 'kus' : 'memeli');

/** Tür başına göç (rota) ve evrim epizodu sayıları — bir kez sayılıp saklanır. */
let SAYAC = null;
function sayaclar() {
  if (SAYAC) return SAYAC;
  const goc = {}, evrim = {};
  W.fazlar.forEach(f => {
    const P = PH[f.no]; if (!P) return;
    (P.rotalar || []).forEach(r => goc[r.tur] = (goc[r.tur] || 0) + 1);
    (P.hucreler || []).forEach(h => { if (h.evrim) evrim[h.tur] = (evrim[h.tur] || 0) + 1; });
  });
  return (SAYAC = { goc: goc, evrim: evrim });
}
/** Bir fazda hangi tür hangi bölgelerde yaşıyor. mevcut() 16 bölge için pahalı — faz başına önbellek. */
const ROSTER = {};
function roster(fz) {
  if (ROSTER[fz]) return ROSTER[fz];
  const m = {};
  W.bolgeler.forEach(b => mevcut(b.id, fz).forEach(id => (m[id] = m[id] || []).push(b.id)));
  return (ROSTER[fz] = m);
}

const SUZGEC = {
  '':       ['Tümü',                      () => true],
  memeli:   ['Memeliler',                 s => sinif(s) === 'memeli'],
  kus:      ['Kuşlar',                    s => sinif(s) === 'kus'],
  surungen: ['Sürüngenler',               s => sinif(s) === 'surungen'],
  otobur:   ['Otoburlar',                 s => /otobur$/.test(s.kademe)],
  etobur:   ['Etoburlar',                 s => /etobur$/.test(s.kademe)],
  primat:   ['Primatlar',                 s => s.kademe === 'primat'],
  gocmen:   ['Göç etmiş olanlar',         (s, id) => (sayaclar().goc[id] || 0) > 0],
  evrimli:  ['Evrim geçirmiş olanlar',    (s, id) => (sayaclar().evrim[id] || 0) > 0],
  yeni:     ['Sonradan türeyenler',       s => !!s.ata],
  yasayan:  ['Bu fazda yaşayanlar',       (s, id) => !!roster(S.faz)[id]],
  yiten:    ['Bu fazda olmayanlar',       (s, id) => !roster(S.faz)[id]],
};
const SIRALAMA = {
  bolge:   'Köken bölgesine göre',
  goc:     'En çok göç eden',
  degisim: 'En çok değişim yaşayan',
  kademe:  'Kademeye göre (otobur → etobur)',
  kutle:   'Kütleye göre (ağır → hafif)',
  ad:      'Ada göre (A→Z)',
};

function turListesi() {
  S.tur = null; ekran('tur'); konumIt();
  $('#baslik-ad').textContent = 'Türler';
  const g = $('#tur-govde'); g.innerHTML = '';

  const ara = el('input', 'ara');
  ara.type = 'search'; ara.placeholder = 'tür, şablon veya aile ara…';
  ara.value = S.arama || '';

  const kutu = el('div', 'suzgec');
  const sec = (etiket, secenekler, deger) => {
    const w = el('label', null, '<span>' + etiket + '</span>');
    const s = el('select');
    for (const [k, v] of Object.entries(secenekler)) {
      const o = el('option', null, esc(Array.isArray(v) ? v[0] : v));
      o.value = k; if (k === deger) o.selected = true;
      s.appendChild(o);
    }
    w.appendChild(s); kutu.appendChild(w); return s;
  };
  const sSira = sec('sırala', SIRALAMA, S.sirala || 'bolge');
  const sSuz  = sec('süz',    SUZGEC,   S.suz || '');

  const liste = el('div', null, '');
  g.append(ara, kutu, liste);

  const adSirasi = (a, c) => SP[a].ad.localeCompare(SP[c].ad, 'tr');

  const ciz2 = () => {
    const q = (S.arama || '').toLocaleLowerCase('tr').trim();
    const sr = S.sirala || 'bolge', sz = SUZGEC[S.suz || ''] || SUZGEC[''];
    const say = sayaclar(), yer = roster(S.faz);
    liste.innerHTML = '';

    const idler = Object.keys(SP).filter(id => {
      const s = SP[id];
      if (q && !(s.ad + ' ' + s.sablon + ' ' + s.aile + ' ' + s.kademe)
        .toLocaleLowerCase('tr').includes(q)) return false;
      return sz[1](s, id);
    });

    // gruplama: sadece bolge/kademe sıralamasında başlıklı, ötekilerde tek düz liste
    let gruplar;
    if (sr === 'bolge' || sr === 'kademe') {
      const anah = sr === 'bolge' ? (id => SP[id].koken_bolge) : (id => SP[id].kademe);
      const gr = {};
      idler.forEach(id => (gr[anah(id)] = gr[anah(id)] || []).push(id));
      const sirali = sr === 'bolge'
        ? Object.keys(gr).map(Number).sort((a, b) => a - b)
        : KADEME_SIRA.filter(k => gr[k]);
      gruplar = sirali.map(k => ({
        baslik: sr === 'bolge' ? 'Bölge ' + k + ' — ' + ((bolge(k) || {}).ad || '') : KADEME_AD[k] || k,
        idler: gr[k].sort(adSirasi)
      }));
    } else {
      const puan = { goc: id => say.goc[id] || 0, degisim: id => say.evrim[id] || 0,
                     kutle: id => (SP[id].kutle_kg[0] + SP[id].kutle_kg[1]) / 2 }[sr];
      const d = idler.slice();
      d.sort(puan ? ((a, c) => (puan(c) - puan(a)) || adSirasi(a, c)) : adSirasi);
      gruplar = [{ baslik: null, idler: d }];
    }

    if (!idler.length) { liste.appendChild(el('div', 'bos', 'Eşleşen tür yok.')); }
    gruplar.forEach(gr => {
      if (gr.baslik) liste.appendChild(el('h3', null, esc(gr.baslik) + ' <span style="color:var(--sol);font-weight:400">('
        + gr.idler.length + ')</span>'));
      gr.idler.forEach(id => {
        const s = SP[id], bolgeler = yer[id], varMi = !!bolgeler;
        // saga yazilan deger siralamayi izler -- neye gore siralandigi listede gorunsun
        const kut = sr === 'goc' ? (say.goc[id] || 0) + ' göç'
          : sr === 'degisim' ? (say.evrim[id] || 0) + ' evrim'
          : kutle(s.kutle_kg);
        const alt = esc(s.sablon)
          + (sr === 'bolge' ? '' : ' · köken B' + s.koken_bolge)
          + (varMi ? ' · şimdi B' + bolgeler.join(', B') : ' · bu fazda yok');
        const r = el('div', 'tur-satir' + (varMi ? '' : ' silik'),
          '<span class="nokta ' + (varMi ? 'd-yerlesik' : 'd-sondu') + '"></span><span class="ad">'
          + esc(s.ad) + (s.ata ? ' <b style="color:var(--vur3)">✷</b>' : '')
          + '<small>' + alt + '</small></span><span class="kut">' + kut + '</span>');
        r.onclick = () => turAc(id); liste.appendChild(r);
      });
    });
    $('#baslik-alt').textContent = idler.length + ' / ' + Object.keys(SP).length + ' tür · Faz ' + S.faz
      + ' · soluk = bu fazda hiçbir bölgede yok';
  };
  ara.oninput = () => { S.arama = ara.value; ciz2(); };
  sSira.onchange = () => { S.sirala = sSira.value; ciz2(); };
  sSuz.onchange  = () => { S.suz = sSuz.value; ciz2(); };
  ciz2();
  g.scrollTop = 0;
}

/* ============================ KAPI IZGARASI ============================
   world.kapilar[]'daki 9 kapinin tip/esik/yon/filtre/acik_fazlar alanlari
   uygulamada hic gorunmuyordu; kapi sadece rota kutusunda bir ad olarak
   geciyordu. Izgara "hangi kapi ne zaman acikti VE gercekten kullanildi mi"
   sorusunu tek ekranda cevapliyor -- ikisi ayni sey degil. */
const TIP_AD = { 'filtre-kopru': 'filtre köprü', sweepstakes: 'sweepstakes rota',
  koridor: 'koridor', 'filtre-koridor': 'filtre koridor', kapali: 'kapalı' };
const YON_AD = { cift: 'çift yönlü', 'tek-yonlu-kuzey-guney': 'tek yönlü ↓ kuzey→güney',
  'asimetrik-15-9': 'asimetrik — 15→9 baskın' };
const FILTRE_AD = { soguk: 'soğuk', nemli: 'nemli', 'acik-arazi': 'açık arazi',
  'k3-torpor': 'K3 torpor', 'k3-hortumlu': 'K3 hortumlu', 'k3-timsah': 'K3 timsah',
  'k1-iklim': 'K1 iklim', 'kuru-step-toleransi': 'kuru step toleransı', nem: 'nem',
  ortu: 'örtü', d5: 'D5 tutabilirlik', yukseklik: 'yükseklik', 'ucan-yuzen': 'sadece uçan / yüzen' };
/* izgara satiri dar -- tam adlar sigmiyor */
const KAPI_KISA = { 'kara-koprusu': '2↔13 köprü', 'guney-bogazi': '9↔15 boğaz',
  delta: '3/5/7 delta', 'col-kapisi': 'çöl kapısı', 'b10-vadi': '7↔9 kuru vadi',
  'b8-b9': '8↔9 nem duvarı', 'b11-b14': '11↔14 kıyı', 'b12-b15': '12↔15 duvar', b16: '16 ada' };

const kapiAcik = (k, fz) => k.acik_fazlar === 'hepsi' ? true
  : (Array.isArray(k.acik_fazlar) ? k.acik_fazlar.indexOf(fz) >= 0 : false);

/** kapiId -> faz -> {gecti:[rota], durdu:[rota]} */
let KAPI_KUL = null;
function kapiKullanim() {
  if (KAPI_KUL) return KAPI_KUL;
  const m = {};
  W.fazlar.forEach(f => ((PH[f.no] || {}).rotalar || []).forEach(rt => {
    const g = (m[rt.kapi] = m[rt.kapi] || {});
    const c = (g[f.no] = g[f.no] || { gecti: [], durdu: [] });
    (rt.sonuc === 'durdu' ? c.durdu : c.gecti).push(rt);
  }));
  return (KAPI_KUL = m);
}

function kapilariAc(vurgula) {
  S.kapi = vurgula || null; ekran('kapilar'); konumIt();
  $('#baslik-ad').textContent = 'Kapılar';
  $('#baslik-alt').textContent = W.kapilar.length + ' tanımlı kapı · 12 faz';
  const g = $('#kapi-govde'); g.innerHTML = '';
  const kul = kapiKullanim();

  g.appendChild(el('div', 'bos', 'Bir kapının <b>açık</b> olması geçildiği anlamına gelmiyor — '
    + 'ızgaranın asıl gösterdiği şey bu fark. Boş halka: açıktı, kimse kullanmadı. '
    + 'Dolu kutu: kaç tür geçti. ✕: kapıya varıp geçemedi.'));

  // ---- ızgara ----
  const iz = el('div', 'kapi-izgara');
  const bas = el('div', 'ki-sat ki-bas');
  bas.appendChild(el('div', 'ki-ad', ''));
  W.fazlar.forEach(f => {
    const c = el('div', 'ki-h' + (f.no === S.faz ? ' simdi' : ''), String(f.no));
    c.title = 'Faz ' + f.no + ' — ' + f.ad;
    c.onclick = () => { S.faz = f.no; fazSerit(); kapilariAc(S.kapi); };
    bas.appendChild(c);
  });
  iz.appendChild(bas);

  W.kapilar.forEach(k => {
    const sat = el('div', 'ki-sat' + (S.kapi === k.id ? ' vurgu' : ''));
    const ad = el('div', 'ki-ad', esc(KAPI_KISA[k.id] || k.ad));
    ad.title = k.ad; ad.onclick = () => kapiKarti.scrollTo(k.id);
    sat.appendChild(ad);
    W.fazlar.forEach(f => {
      const acik = kapiAcik(k, f.no), u = (kul[k.id] || {})[f.no] || { gecti: [], durdu: [] };
      const n = u.gecti.length, d = u.durdu.length;
      // kapali kapida da hareket olabiliyor: mamut Faz 5-6'da kopruyu kullanmadi, YUZDU.
      // bunu 'kapali' diye yutmak simulasyonun en onemli bulgularindan birini gizlerdi
      const durum = !acik ? (n || d ? 'asti' : 'kapali') : n ? 'gecis' : d ? 'durdu' : 'bos';
      const adlar = r2 => r2.map(r => (SP[r.tur] || {}).ad || r.tur).join(', ');
      // ayni fazda hem gecen hem geçemeyen olabiliyor (Faz 1 delta: 1 gecti, 2 durdu)
      const c = el('div', 'ki-h ' + durum + (n && d ? ' karisik' : ''), n ? String(n) : d ? '✕' : '');
      c.title = 'Faz ' + f.no + ' · ' + k.ad + ' — '
        + (durum === 'kapali' ? 'kapalı'
          : durum === 'asti' ? 'KAPALIYDI ama geçildi (kapıyı kullanmadan): ' + adlar(u.gecti.concat(u.durdu))
          : !n && !d ? 'açıktı, kullanılmadı'
          : [n ? n + ' geçti: ' + adlar(u.gecti) : '', d ? d + ' geçemedi: ' + adlar(u.durdu) : '']
              .filter(Boolean).join('  ·  '));
      if (n || d) c.onclick = () => { S.faz = f.no; fazSerit(); kapilariAc(k.id); };
      sat.appendChild(c);
    });
    iz.appendChild(sat);
  });
  g.appendChild(iz);
  g.appendChild(el('div', 'kapi-anahtar',
    '<span><u class="ka gecis">2</u>geçiş oldu (tür sayısı)</span>'
    + '<span><u class="ka durdu">✕</u>kapıya vardı, geçemedi</span>'
    + '<span><u class="ka asti">1</u>kapalıydı — kapıyı kullanmadan geçildi</span>'
    + '<span><u class="ka gecis karisik">1</u>hem geçen hem geçemeyen var</span>'
    + '<span><u class="ka bos"></u>açıktı, kullanılmadı</span>'
    + '<span><u class="ka kapali"></u>kapalı</span>'));

  // ---- kapı künyeleri ----
  W.kapilar.forEach(k => {
    const kart = el('div', 'evrim kapi-kart' + (S.kapi === k.id ? ' vurgu' : ''));
    kart.id = 'kapi-' + k.id;
    const nerede = 'Bölge ' + k.a + (k.b != null ? ' ↔ ' + k.b : '')
      + (k.ucuncu != null ? ' (+ ' + k.ucuncu + ')' : '');
    const toplam = Object.values(kul[k.id] || {}).reduce((s, c) => s + c.gecti.length, 0);
    const durdu = Object.values(kul[k.id] || {}).reduce((s, c) => s + c.durdu.length, 0);
    kart.innerHTML = '<div class="bas"><span class="rozet"><b>' + esc(k.ad) + '</b></span>'
      + '<span class="rozet tip">' + esc(TIP_AD[k.tip] || k.tip) + '</span>'
      + '<span class="rozet">' + esc(nerede) + '</span>'
      + (k.yon ? '<span class="rozet">' + esc(YON_AD[k.yon] || k.yon) + '</span>' : '')
      + (k.esik_m != null ? '<span class="rozet">eşik ' + my2(k.esik_m) + ' m</span>' : '')
      + '<span class="rozet">' + (k.acik_fazlar === 'hepsi' ? '12 fazda açık'
          : k.acik_fazlar.length ? 'açık: Faz ' + k.acik_fazlar.join(', ') : 'hiç açılmadı') + '</span>'
      + '<span class="rozet' + (toplam ? ' olum' : '') + '" style="' + (toplam ? 'border-color:var(--vur2);color:var(--vur3)' : '') + '">'
          + toplam + ' geçiş' + (durdu ? ' · ' + durdu + ' başarısız' : '') + '</span>'
      + '</div>'
      + '<div class="kapi-filtre">' + (k.filtre || []).map(f =>
          '<span>' + esc(FILTRE_AD[f] || f) + '</span>').join('') + '</div>'
      + (k.not ? '<p style="margin:8px 0 0;font-size:13.5px">' + md(k.not) + '</p>' : '');
    // bu kapiyi kullanan turler
    const gecenler = [];
    Object.entries(kul[k.id] || {}).forEach(([fz, c]) => {
      c.gecti.forEach(r => gecenler.push([fz, r, false]));
      c.durdu.forEach(r => gecenler.push([fz, r, true]));
    });
    if (gecenler.length) {
      const L = el('div', 'kapi-gecen');
      gecenler.sort((a, b) => a[0] - b[0]).forEach(([fz, r, dur]) => {
        const st = ROTA_STIL[r.sonuc] || ROTA_STIL.yerlesti;
        const c = el('button', 'yol-cip' + (dur ? ' basarisiz' : ''),
          '<i style="background:' + st.renk + '"></i>Faz ' + fz + ' · '
          + esc((SP[r.tur] || {}).ad || r.tur));
        c.title = r.sonuc + (r.mod ? ' · ' + r.mod : '');
        c.onclick = () => turAc(r.tur);
        L.appendChild(c);
      });
      kart.appendChild(L);
    }
    g.appendChild(kart);
  });

  if (vurgula) {
    const t = $('#kapi-' + vurgula);
    if (t) requestAnimationFrame(() => t.scrollIntoView({ behavior: 'auto', block: 'start' }));
  }
  if (!vurgula) g.scrollTop = 0;
}
const kapiKarti = { scrollTo: id => kapilariAc(id) };

/* ============================ ANLATI ============================ */
async function anlatiAc() {
  ekran('anlati'); konumIt();
  const f = faz();
  $('#baslik-ad').textContent = 'Faz ' + f.no + ' — ' + f.ad;
  $('#baslik-alt').textContent = my(f.bas_my) + ' → ' + my(f.bit_my) + ' My · Perde ' + f.perde;
  const g = $('#anlati-govde'); g.innerHTML = '<div class="bos">yükleniyor…</div>';
  const kunye = '<div class="fk-kart">' + fazKunyeHtml(f) + '</div>';
  try {
    const r = await fetch(f.anlati);
    g.innerHTML = kunye + (r.ok ? md(await r.text(), true)
      : '<div class="bos">Anlatı dosyası bulunamadı: ' + esc(f.anlati) + '</div>');
  } catch (e) { g.innerHTML = kunye + '<div class="bos">Anlatı yüklenemedi.</div>'; }
  g.scrollTop = 0;
}

/* ---------- küçük markdown ---------- */
function md(t, blok) {
  if (!t) return '';
  let s = esc(t);
  s = s.replace(/`([^`]+)`/g, '<code>$1</code>')
       .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
       .replace(/(^|[^*])\*([^*\n]+)\*/g, '$1<em>$2</em>');
  if (!blok) return s;
  const sat = s.split('\n'), out = [];
  let tbl = null, kod = false, alinti = 0;
  const tbloKapat = () => { if (tbl) { out.push('<table>' + tbl + '</table>'); tbl = null; } };
  for (let ln of sat) {
    if (/^```/.test(ln)) { tbloKapat(); kod = !kod; out.push(kod ? '<pre>' : '</pre>'); continue; }
    if (kod) { out.push(ln); continue; }
    let d = 0; while (/^&gt;\s?/.test(ln)) { ln = ln.replace(/^&gt;\s?/, ''); d++; }
    while (alinti > d) { out.push('</blockquote>'); alinti--; }
    while (alinti < d) { out.push('<blockquote>'); alinti++; }
    if (/^\s*\|/.test(ln)) {
      const h = ln.trim().replace(/^\||\|$/g, '').split('|');
      if (h.every(c => /^[\s:-]+$/.test(c))) continue;
      const hEt = tbl === null ? 'th' : 'td';
      tbl = (tbl || '') + '<tr>' + h.map(c => '<' + hEt + '>' + c.trim() + '</' + hEt + '>').join('') + '</tr>';
      continue;
    }
    tbloKapat();
    if (/^#{1,6}\s/.test(ln)) { const n = ln.match(/^#+/)[0].length; out.push('<h' + Math.min(n, 4) + '>' + ln.replace(/^#+\s/, '') + '</h' + Math.min(n, 4) + '>'); }
    else if (/^---+$/.test(ln.trim())) out.push('<hr>');
    else if (/^\s*[-*]\s/.test(ln)) out.push('<li>' + ln.replace(/^\s*[-*]\s/, '') + '</li>');
    else if (/^\s*\d+\.\s/.test(ln)) out.push('<li>' + ln.replace(/^\s*\d+\.\s/, '') + '</li>');
    else if (ln.trim() === '') out.push('');
    else out.push('<p>' + ln + '</p>');
  }
  tbloKapat();
  while (alinti-- > 0) out.push('</blockquote>');
  return out.join('\n').replace(/(<li>[\s\S]*?<\/li>\n?)+/g, m => '<ul>' + m + '</ul>');
}

/* ============================ EXPORT ============================ */
function indir(ad, metin) {
  // BOM olmadan Notepad gibi araclar UTF-8'i ANSI sanip Turkce karakterleri bozuyor
  const b = new Blob(['﻿' + metin], { type: 'text/plain;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(b); a.download = ad;
  document.body.appendChild(a); a.click();
  setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1500);
}
const dosyaAdi = (id, v) => id.replace(/[^a-zA-Z0-9-]/g, '_') + '_faz' + String(v.faz).padStart(2, '0') + '_bolge' + v.bolge;
const CIZ = '─'.repeat(60);

function gorunumMetni(k, v, sadeceEn) {
  const s = SP[v.tur];
  if (sadeceEn) return '### ' + s.ad + ' — Faz ' + v.faz + ', Bölge ' + v.bolge + '\n' + v.en
    + '\n\nNEGATIVE PROMPT: ' + v.negatif + '\n';
  let o = CIZ + '\n' + s.ad.toUpperCase() + '  —  Faz ' + v.faz + ', Bölge ' + v.bolge + '\n'
    + 'Şablon: ' + s.sablon + '   (VÜCUT ŞABLONU, tarih değil)\n' + CIZ + '\n\n';
  if (v.yapisal) { o += '[ YAPISAL ]\n'; for (const [a, b] of Object.entries(v.yapisal))
    o += '  ' + et(a) + ': ' + (Array.isArray(b) ? b.join('-') : b) + '\n'; o += '\n'; }
  if (v.tr) o += '[ TÜRKÇE TARİF ]\n' + v.tr + '\n\n';
  if (v.ortam) o += '[ ORTAM ]\n' + v.ortam + '\n\n';
  if (v.en) o += '[ GEMINI PROMPT — EN ]\n' + v.en + '\n\n';
  if (v.negatif) o += '[ NEGATIVE PROMPT ]\n' + v.negatif + '\n\n';
  if (v.kaynak) o += 'Kaynak: ' + v.kaynak + '\n';
  return o;
}

function disaAktarBolge(bid, fz, sadeceEn) {
  const b = bolge(bid), f = faz(fz), P = PH[fz] || {}, bd = (P.bolgeler || {})[String(bid)] || {};
  const turler = [...mevcut(bid, fz)];
  let o = '';
  if (!sadeceEn) {
    o += CIZ + '\nBÖLGE ' + bid + ' — ' + b.ad + '   |   FAZ ' + fz + ' — ' + f.ad + '\n'
      + my(f.bas_my) + ' → ' + my(f.bit_my) + ' My · Perde ' + f.perde + '\n' + CIZ + '\n\n'
      + 'İklim: ' + b.iklim + '   Yağış: ' + b.yagis_mm.join('-') + ' mm\n'
      + 'EE: ' + (bd.ee != null ? bd.ee : b.ee_baz) + '   Tür: ' + turler.length
      + '   Heterojenlik: ' + b.heterojenlik + '\n';
    if (bd.ortu) o += 'Örtü: ' + bd.ortu + '\n';
    o += '\n';
    if (bd.notlar && bd.notlar.length) {
      o += '[ FAZ NOTLARI ]\n';
      bd.notlar.forEach(n => o += '\n· ' + n.baslik + '\n  ' + n.metin.replace(/\*\*/g, '') + '\n  (' + (n.kaynak || '') + ')\n');
      o += '\n';
    }
    const tro = trofikBul(bid, fz);            // ekranla ayni birikimli mantik
    if (tro && tro.kenarlar.length) {
      o += '[ BESİN ZİNCİRİ ]\n';
      o += tro.kaynakFaz === fz ? '  (bu fazda güncellendi)\n'
                                : '  (Faz ' + tro.kaynakFaz + '\'ten taşındı — o fazdan beri ağı değiştiren kayıt yok)\n';
      if (tro.dusen) o += '  (' + tro.dusen + ' bağlantı düştü: türü bölgeden ayrıldı)\n';
      const grup = {};
      tro.kenarlar.forEach(k => { (grup[k.tip] = grup[k.tip] || []).push(k); });
      ['avlanma', 'les', 'kleptoparazitizm', 'rekabet', 'habitat-etkisi'].forEach(tip => {
        const liste = grup[tip]; if (!liste) return;
        o += '\n  ' + ((KENAR_STIL[tip] || {}).ad || tip).toUpperCase() + '\n';
        liste.forEach(k => {
          o += '    ' + adOf(k.a) + '  ' + ILISKI_METIN[tip][0] + '  ' + adOf(k.b)
             + (k.siddet ? '  (' + (SIDDET_AD[k.siddet] || k.siddet) + ')' : '')
             + (k.not ? '\n        // ' + k.not.replace(/\*\*/g, '') : '') + '\n';
        });
      });
      o += '\n';
    }
    o += '[ TÜRLER ]\n';
    turler.forEach(id => { const h = hucre(id, fz, bid);
      o += '  · ' + SP[id].ad + '  (' + SP[id].kademe + ', ' + kutle(h && h.kutle_kg ? h.kutle_kg : SP[id].kutle_kg) + ')'
        + (h && h.evrim ? '  ◆ EVRİM EPİZODU' : '') + '\n'; });
    o += '\n\n' + CIZ + '\nDIŞ GÖRÜNÜŞ METİNLERİ\n' + CIZ + '\n\n';
  } else {
    o += '# ' + b.ad + ' — Faz ' + fz + ' — sadece EN promptlar\n\n';
  }
  turler.forEach(id => {
    const gr = gorunumBul(id, fz, bid);
    if (gr) o += gorunumMetni(gr[0], gr[1], sadeceEn) + '\n';
  });
  indir('faz' + String(fz).padStart(2, '0') + '_bolge' + bid + (sadeceEn ? '_EN' : '') + '.txt', o);
}

function disaAktarTur(id) {
  const s = SP[id], zin = gorunumZinciri(id);
  let o = CIZ + '\n' + s.ad.toUpperCase() + ' — 12 FAZLIK GÖRÜNÜM ZİNCİRİ\n'
    + 'Şablon: ' + s.sablon + ' · Aile: ' + s.aile + '\n'
    + 'Kademe: ' + s.kademe + ' · Nesil: ' + num(s.nesil_yil) + ' yıl · Köken: Bölge ' + s.koken_bolge + '\n' + CIZ + '\n\n';
  if (s.sonuc_faz12) o += '[ FAZ 12 SONUCU ]\n' + s.sonuc_faz12.replace(/\*\*/g, '') + '\n\n' + CIZ + '\n\n';
  if (!zin.length) o += '(Görünüm metni henüz üretilmedi.)\n';
  zin.forEach(([k, v]) => o += gorunumMetni(k, v) + '\n');
  o += '\n' + CIZ + '\nEVRİM KAYDI\n' + CIZ + '\n';
  W.fazlar.forEach(f => hucreler(id, f.no).forEach(h => {
    o += '\n[ FAZ ' + f.no + ' · Bölge ' + h.bolge + ' ]\n';
    if (h.evrim) {
      o += '  Tetikleyici: ' + (h.evrim.tetikleyici || []).join(', ') + '   Mod: ' + (h.evrim.mod || '—')
        + '   Baskı: ' + (h.evrim.baski || '—') + '   Bütçe: ' + (h.evrim.butce || '—') + '\n';
      (h.evrim.basamaklar || []).forEach(b => o += '  ' + b.no + '. ' + b.ad + ' — ' + b.metin.replace(/\*\*/g, '') + '\n');
      if (h.evrim.besin_zinciri_etkisi) o += '  ≈ Besin zinciri: ' + h.evrim.besin_zinciri_etkisi.replace(/\*\*/g, '') + '\n';
    } else if (h.degisim_yok) o += '  DEĞİŞİM YOK — ' + h.degisim_yok.gerekce.replace(/\*\*/g, '') + '\n';
  }));
  W.fazlar.forEach(f => sonmeler(id, f.no).forEach(s => {
    const kalan = roster(f.no)[id] || [];
    o += '\n[ FAZ ' + f.no + ' · Bölge ' + s.bolge + ' — SÖNDÜ ]\n'
      + '  ' + (kalan.length ? 'Yerel kayıp — kalan bölgeler: ' + kalan.join(', ')
                             : 'TÜR DÜZEYİNDE YOK OLUŞ — hiçbir bölgede kalmadı') + '\n'
      + (s.sebep ? '  ' + s.sebep.replace(/\*\*/g, '').replace(/`/g, '') + '\n' : '');
  }));
  indir(id.replace(/[^a-zA-Z0-9-]/g, '_') + '_tum_fazlar.txt', o);
}

/* ============================ ÇATI ============================ */
/** Telefonun/tarayıcının geri tuşu SPA ekranları arasında normal şekilde gezinsin diye
    her ekran geçişinde tarayıcı geçmişine bir durum yazılır. Aynı ekrana faz değişikliğiyle
    tekrar girildiğinde (fazSec) yeni bir geçmiş kaydı AÇILMAZ, üzerine yazılır — yoksa her
    faz değişimi geri tuşunda bir adım tüketir. */
let geriDondurmede = false;
function konumIt() {
  if (geriDondurmede) return;
  const yeni = { ekran: S.ekran, bolge: S.bolge, tur: S.tur, kapi: S.kapi };
  const eski = history.state;
  if (eski && eski.ekran === yeni.ekran && eski.bolge === yeni.bolge && eski.tur === yeni.tur
      && eski.kapi === yeni.kapi)
    history.replaceState(yeni, '');
  else
    history.pushState(yeni, '');
}
addEventListener('popstate', e => {
  geriDondurmede = true;
  try {
    const st = e.state;
    // yolculuk modu haritanin bir durumu -- haritadan (ve haritadan acilan bolge kartindan)
    // baska bir yere geri donulduyse kapansin, yoksa arkada takili kaliyor
    if (!st || (st.ekran !== 'harita' && st.ekran !== 'bolge')) yolculukKapat();
    if (st && st.ekran === 'bolge' && st.bolge) bolgeAc(st.bolge);
    else if (st && st.ekran === 'tur' && st.tur) turAc(st.tur);
    else if (st && st.ekran === 'tur') turListesi();
    else if (st && st.ekran === 'kapilar') kapilariAc(st.kapi);
    else if (st && st.ekran === 'anlati') anlatiAc();
    else { S.bolge = null; S.tur = null; ekran('harita'); ciz(); }
  } finally {
    geriDondurmede = false;          // ekran fonksiyonlarindan biri hata firlatsa bile bayrak takili kalmasin
  }
});

function ekran(ad) {
  S.ekran = ad;
  document.querySelectorAll('.ekran').forEach(e => e.classList.remove('acik'));
  $('#ekran-' + (ad === 'turler' ? 'tur' : ad === 'kapilar' ? 'kapi' : ad)).classList.add('acik');
  $('#geri').hidden = (ad === 'harita');
  $('#katman-dugme').hidden = (ad !== 'harita');
  document.querySelectorAll('#sekmeler button').forEach(b =>
    b.classList.toggle('aktif', b.dataset.ekran === ad || (ad === 'bolge' && b.dataset.ekran === 'harita')));
  if (ad === 'harita') { $('#baslik-ad').textContent = 'Harita';
    $('#baslik-alt').textContent = katmanAdi() + ' · Faz ' + S.faz; requestAnimationFrame(boyutla); }
}
const katmanAdi = () => W.harita.katmanlar[S.katman].ad;

/* ---------- fazın iklim künyesi ----------
   world.json'daki faz alanlarının (ritim, buzul_kyr, ds_m, kopru_nabiz,
   col_kapisi_acilma, refugia, b4_ee, alt_perde) tamamı doluydu ama hiçbiri
   ekranda görünmüyordu: uygulama "kim nerede"yi anlatıp "neden şimdi"yi
   atlıyordu. Kural kitabının tamamı bu saatin üstüne kurulu. */
const RITIM_AD = {
  stabil: 'stabil — buzul çevrimi yok', gecis: 'geçiş — ilk buz',
  '41kyr': '41 bin yıl (eğiklik)', MPT: 'MPT — ritim uzuyor',
  '100kyr': '100 bin yıl (eksantriklik)',
};
const REFUGIA_SEVIYE = { yok: 'yok', zayif: 'zayıf', baslar: 'başlıyor',
  duzenli: 'düzenli', guclu: 'güçlü', azami: 'azami' };
const ALT_PERDE_AD = { su: 'su perdesi', kara: 'kara perdesi' };
const isaretli = n => (n > 0 ? '+' : '') + my2(n);
const my2 = n => String(n).replace('-', '−');

function fazKunyeHtml(f) {
  const kn = f.kopru_nabiz || {};
  const sat = (k, v, vurgu) => '<div class="fk-sat"><b>' + k + '</b><span'
    + (vurgu ? ' class="' + vurgu + '"' : '') + '>' + v + '</span></div>';
  return '<div class="fk-izgara">'
    + sat('perde', 'Perde ' + f.perde + (f.alt_perde ? ' · ' + ALT_PERDE_AD[f.alt_perde] : ''))
    + sat('ritim', esc(RITIM_AD[f.ritim] || f.ritim || '—'))
    + sat('buzul', f.buzul_kyr ? f.buzul_kyr[0] + '-' + f.buzul_kyr[1] + ' bin yıl' : '—')
    + sat('deniz sev.', f.ds_m ? isaretli(f.ds_m[0]) + ' → ' + isaretli(f.ds_m[1]) + ' m' : '—')
    + sat('kara köprüsü', f.kopru_esik_ustu_m == null ? 'kapalı'
        : 'AÇIK · eşik üstü ' + f.kopru_esik_ustu_m + ' m'
          + (kn.adet ? ' · ' + kn.adet + ' nabız × ' + kn.uzunluk_kyr + ' bin yıl' : ''),
        f.kopru_esik_ustu_m == null ? 'kapali' : 'acik')
    + sat('çöl kapısı', f.col_kapisi_acilma != null
        ? 'faz boyunca ' + f.col_kapisi_acilma + ' kez açılır' : '—')
    + sat('refugia', esc(REFUGIA_SEVIYE[f.refugia] || f.refugia || '—'))
    + sat('Bölge 4 EE', f.b4_ee ? f.b4_ee[0] + '-' + f.b4_ee[1] + ' (ters yönlü bölge)' : '—')
    + '</div>'
    + (f.iklim ? '<p class="fk-iklim">' + md(f.iklim) + '</p>' : '');
}

function fazKunyeGuncelle() {
  const n = $('#faz-kunye'); if (!n) return;
  n.innerHTML = fazKunyeHtml(faz());
}
function fazKunyeAcKapa() {
  const n = $('#faz-kunye');
  n.hidden = !n.hidden;
  $('#kunye-ok').textContent = n.hidden ? '▾' : '▴';
  if (!n.hidden) fazKunyeGuncelle();
  if (S.ekran === 'harita') requestAnimationFrame(boyutla);   // tuval boyu degisti
}

function fazSerit() {
  const c = $('#faz-serit'); c.innerHTML = '';
  W.fazlar.forEach(f => {
    const b = el('button', 'p' + { I: 1, II: 2, III: 3 }[f.perde] + (f.no === S.faz ? ' aktif' : '')
      + (f.kopru_esik_ustu_m ? ' kopru' : ''), f.no + '<span class="p"></span>');
    b.title = f.ad + (f.kopru_esik_ustu_m ? ' · köprü açık (' + f.kopru_esik_ustu_m + ' m)' : '');
    b.onclick = () => fazSec(f.no);
    c.appendChild(b);
  });
  const f = faz();
  $('#faz-no').textContent = 'Faz ' + f.no;
  $('#faz-ad').textContent = f.ad;
  $('#faz-my').textContent = my(f.bas_my) + ' → ' + my(f.bit_my) + ' My';
  if (!$('#faz-kunye').hidden) fazKunyeGuncelle();
}
function fazSec(n) {
  S.faz = n; fazSerit(); $('#rota-etiket').hidden = true;
  if (S.ekran === 'bolge' && S.bolge) bolgeAc(S.bolge);
  else if (S.ekran === 'kapilar') kapilariAc(S.kapi);
  else if (S.ekran === 'anlati') anlatiAc();
  else if (S.ekran === 'tur' && S.tur) turAc(S.tur);
  else if (S.ekran === 'tur') turListesi();          // tür listesindeyken faz degistirmek haritaya firlatmasin
  else ekran('harita');
}

async function baslat() {
  await yukle();
  haritaKur(); anahtarKur(); fazSerit(); ekran('harita');
  history.replaceState({ ekran: 'harita', bolge: null, tur: null }, '');
  $('#yukleniyor').classList.add('bitti');
  setTimeout(() => { const t = $('#harita-ipucu'); if (t) t.style.opacity = 0; }, 4000);

  $('#geri').onclick = () => history.back();
  $('#katman-dugme').onclick = () => {
    const k = Object.keys(W.harita.katmanlar);
    S.katman = k[(k.indexOf(S.katman) + 1) % k.length];
    $('#baslik-alt').textContent = katmanAdi() + ' · Faz ' + S.faz;
    ciz();
  };
  $('#yolculuk-kapat').onclick = yolculukKapat;
  $('#faz-bilgi').onclick = fazKunyeAcKapa;
  document.querySelectorAll('#sekmeler button').forEach(b => b.onclick = () => {
    if (b.dataset.ekran === 'harita') { S.bolge = null; S.tur = null; yolculukKapat(); ekran('harita'); konumIt(); ciz(); }
    else if (b.dataset.ekran === 'anlati') anlatiAc();
    else if (b.dataset.ekran === 'kapilar') kapilariAc();
    else turListesi();
  });
  // updateViaCache:'none' — tarayici sw.js'in KENDISINI onbellekten servis edip
  // eski (onbellek-once) surumu calistirmasin. Bu olmadan kod guncellemeleri gorunmuyor.
  if ('serviceWorker' in navigator)
    navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' })
      .then(r => r.update()).catch(() => {});
}
baslat().catch(e => { $('#yukleniyor').textContent = 'Hata: ' + e.message
  + ' — yerelde açıyorsan baslat.bat ile sunucu üzerinden aç.'; console.error(e); });
