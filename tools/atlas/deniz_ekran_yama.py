"""Deneme: atlas kopyasının app.js ve hayvan.js dosyalarına deniz hayvanlarını ekler (örnek ekranlar). python3 deniz_ekran_yama.py <scratchpad>"""
import sys
D=sys.argv[1]+'/deneme/'
def y(f,L):
    s=open('/home/user/dunyam-atlas-mobil/uygulama/'+f,encoding='utf-8').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:80]);s=s.replace(a,b)
    open(D+'uygulama/'+f,'w',encoding='utf-8').write(s);open(D+'site/'+f,'w',encoding='utf-8').write(s)
y('hayvan.js',[
('surungen: "Sürüngen"};\nconst kucult','surungen: "Sürüngen", deniz: "Deniz"};\nconst kucult'),
('''const w = J.w, h = J.h, N = w*h, kes = J.kesit, T = J.turler,''','''const w = J.w, h = J.h, N = w*h, kes = J.kesit, DZ = J.denizler, DN = DZ.w*DZ.h, T = J.turler,'''),
('const YAS = T.filter(t => !t.sondu), SON = T.length - YAS.length;','const YAS = T.filter(t => !t.sondu), SON = T.length - YAS.length, KARADA = YAS.filter(t => !t.cins), DENIZDE = YAS.filter(t => t.cins);'),
('const say13 = b => { const l = []; let p = 0, u; for(let k = 0; k < SAYFA; k++){ [u, p] = uclar(b, p, N);','const say13 = (b, n = N) => { const l = []; let p = 0, u; for(let k = 0; k < SAYFA; k++){ [u, p] = uclar(b, p, n);'),
('let yer = null, kara = null, isi = null;','let yer = null, kara = null, isi = null, dYer = null, dKara = null, dIsi = null;'),
('for(const t of YAS){ let u;','for(const t of KARADA){ let u;'),
('''  function hucre(n){''','''  // denizin hayvanları ayrı ızgarada (0,08 derece); sonda dört balık grubu
  const dHazirla = () => dIsi || (dIsi = Promise.all([cek("deniz_bugun.bin"), cek("deniz_kara.bin")]).then(([b, k]) => { let p = 0; const l = [];
      for(const t of [...DENIZDE, ...DZ.balik]){ let u; [u, p] = uclar(b, p, DN); l.push([t, u]); } dKara = say13(k, DN); dYer = l; }).catch(e => { dIsi = null; throw e; }));
  // denizde yaşayanlar: {l: türler, b: balık grupları}; veri inmediyse ya da pencere dışıysa null
  function denizde(n){ if(!dYer){ dHazirla().then(K.tazele, () => {}); return null; }
    const k = DZ.kesit, x = Math.min(DZ.w - 1, Math.max(0, Math.floor((n.lon - k[0])/(k[2] - k[0])*DZ.w))), y = Math.min(DZ.h - 1, Math.max(0, Math.floor((k[3] - n.lat)/(k[3] - k[1])*DZ.h)));
    let i = y*DZ.w + x, ed = 99; if(dolu(dKara[BUGUN], i)) for(let dy = -4; dy <= 4; dy++) for(let dx = -4; dx <= 4; dx++){ const X = x + dx, Y = y + dy, d = dx*dx + dy*dy; if(d < ed && X >= 0 && Y >= 0 && X < DZ.w && Y < DZ.h && !dolu(dKara[BUGUN], Y*DZ.w + X)){ ed = d; i = Y*DZ.w + X; } }
    const o = dYer.filter(([, u]) => dolu(u, i)).map(([t]) => t); return {l: o.filter(t => t.id).sort((a, b) => b.kg - a.kg), b: o.filter(t => !t.id)}; }
  function hucre(n){'''),
('const HEPSI = `','''const DGRUP = [["Memeliler", ["Deniz memelisi"]], ["Balıklar", ["Balık"]], ["Ahtapotlar ve kabuklular", ["Ahtapot", "Kabuklu kafadan bacaklı"]], ["Öbürleri", ["Deniz sürüngeni", "Denizyıldızı akrabası", "Eklem bacaklı"]]];
  const denizGrup = l => DGRUP.map(([ad, c]) => { const g = l.filter(t => c.includes(t.cins)); return g.length ? `<section class="d-bolum"><h4 class="hv-b">${ad}<span>${g.length}</span></h4>${kapak(g)}</section>` : ""; }).join("");
  const suru = b => b.length ? `<p class="hv-yz">Balık sürüleri: ${nerede(b)}.</p>` : "";
  function denizYaz(n){ const o = denizde(n); if(!o) return `<div class="hv-yer"><p class="d-cumle">Hayvanlar yükleniyor.</p></div>`;
    return `<div class="hv-yer"><p class="d-cumle">${o.l.length ? `Bu denizde ${o.l.length} tür yaşıyor.` : "Tasarlanan türlerden hiçbiri burada yaşamıyor."}</p>${suru(o.b)}${denizGrup(o.l)}<p class="hv-not">Sayı yalnız bu dünya için tasarlanan ${DENIZDE.length} deniz hayvanını sayar.</p>${HEPSI}</div>`; }
  const denizSatir = n => { const o = denizde(n); return !o ? "" : K.kalem("Hayvanlar", o.l.length ? `${o.l.length} tür` : "tasarlanan tür yok", (o.l.length ? kapak(o.l) : "") + suru(o.b) + HEPSI); };
  const HEPSI = `'''),
('tasarlanan ${YAS.length} türü sayar','tasarlanan ${KARADA.length} kara türünü sayar'),
('a: "Kanat açıklığı"};','a: "Kanat açıklığı", c: "Kolları açıkken boyu", s: "Sapları"};'),
('const V = Math.max((yakin','const yuz = t.cins && !t.yerde && !yakin, V = Math.max((yakin'),
('yakin ? 68 : Math.max(170, yuk)','yakin ? 68 : Math.max(170, yuz ? Math.min(yuk*1.15, yuk + 40) : yuk)'),
('return `<div class="hv-bb" hidden><svg class="hv-boy"','const alt = yuz ? Math.max((170 - yuk)/2, yuk*.08) : 0;\n    return `<div class="hv-bb" hidden><svg class="hv-boy${t.cins ? " su" : ""}"'),
('y="${(yer - yuk).toFixed(1)}"','y="${(yer - yuk - alt).toFixed(1)}"'),
(': t.dusman ? bol("Düşmanları", 0,',': t.dusNot ? bol("Düşmanları", 0, `<p class="hv-yz">${t.dusNot}</p>`) : t.dusman ? bol("Düşmanları", 0,'),
('const ilk = kg ?','const ilk = t.id === "kutuk-zambagi" ? ["4 ile 8 m", "sapının boyu"] : kg ?'),
('"yurdunun kışı"]','t.gocmen ? "kışlığının suyu" : t.cins ? "kışın suyu" : "yurdunun kışı"]'),
('"yurdunun yazı"]','t.gocmen ? "yazlığının suyu" : t.cins ? "yazın suyu" : "yurdunun yazı"]'),
('`${TEKIL[t.sinif]} · ${','`${t.cins || TEKIL[t.sinif]} · ${'),
('<p class="hv-not">Yurdu ${t.yurt}. Nerede','<p class="hv-not">${t.cins ? DNOT(t) : `Yurdu ${t.yurt}. Nerede'),
('Göç dönemlerinin deniz düzeyi varsayımdır.</p>`; }','Göç dönemlerinin deniz düzeyi varsayımdır.`}</p>`; }\n  const DNOT = t => `Nerede yaşadığı bu atlasın deniz sıcaklığı, derinliği ve kıyılarından hesaplandı; sıcaklık ve derinlik sınırları varsayım${t.gocmen ? ", haritada yazlığı görünüyor" : ""}. Yaşayış bilgilerinin çoğu yaşayan benzer hayvanlara bakılarak yapılmış tahmin, sesler tasarımdır. Kimin kimi yediği tasarım kararıdır. Göç dönemlerinin deniz düzeyi varsayımdır.`;'),
('`${YAS.length} yaşayan, ${SON} sönen`','`Karada ${KARADA.length}, denizde ${DENIZDE.length} yaşayan; ${SON} sönen`'),
('TEKIL[t.sinif], t.tarif]','t.cins || TEKIL[t.sinif], t.cins ? "deniz" : "", t.tarif]'),
('''  async function goc(id){ const [b]''','''  async function denizGoc(id){ const [b] = await Promise.all([cek(`tur/${id}.bin`), dHazirla()]), M = say13(b, DN), t = ID[id], w = DZ.w, h = DZ.h, hafiza = {};
    const yeniler = f => { const s = new Set(); if(!f) return s; const W1 = w + 1, I = new Int32Array(W1*(h + 1)), o = new Uint8Array(DN);
      for(let k = 0; k < f; k++) boya(M[k], i => { o[i] = 1; });
      for(let y = 0; y < h; y++) for(let x = 0, r = 0; x < w; x++){ r += o[y*w + x]; I[(y+1)*W1 + x + 1] = I[y*W1 + x + 1] + r; }
      boya(M[f], i => { const x = i % w, y = (i - x)/w, x0 = Math.max(0, x - YENI), x1 = Math.min(w, x + YENI + 1), y0 = Math.max(0, y - YENI)*W1, y1 = Math.min(h, y + YENI + 1)*W1;
        if(I[y1 + x1] - I[y0 + x1] - I[y1 + x0] + I[y0 + x0] === 0) s.add(i); }); return s; };
    const yeni = f => hafiza[f] || (hafiza[f] = yeniler(f));
    return {t, w, h, deniz: true, kesit: DZ.kesit, pal: (() => { const p = new Uint8Array(1024); PAL.forEach((c, i) => p.set(c, 4*i)); return p; })(),
      dizi: (f, kucuk) => { const v = new Uint8Array(DN); boya(dKara[f], i => { v[i] = 3; }); if(kucuk) boya(dKara[BUGUN], i => { v[i] = 1; }); else boya(dKara[BUGUN], i => { v[i] = 0; });
        boya(M[f], i => { if(!v[i]) v[i] = 2; }); for(const i of yeni(f)) if(v[i] === 2) v[i] = 5; return v; },
      yeni: f => yeni(f).size, ilk: BUGUN, ...yazilar(t, f => yeni(f).size)}; }
  async function goc(id){ if(ID[id].cins) return denizGoc(id); const [b]'''),
('''      ilk: t.sondu ? t.sondu - 2 : BUGUN,
      zaman:''','''      ilk: t.sondu ? t.sondu - 2 : BUGUN, ...yazilar(t, f => yeni(f).size)}; }
  const yazilar = (t, yeniN) => ({
      zaman:'''),
('atasının yeri görünüyor." : yeni(f).size > 40','atasının yeri görünüyor." : yeniN(f) > 40'),
('const a = t.alanlar[f], ata = t.ata && f + 1 < t.ayrildi ? `atası ${ID[t.ata].ad} · ` : "";','const a = t.alanlar[f], ata = f + 1 < t.ayrildi ? `atası ${t.ataAd || ID[t.ata].ad} · ` : "";'),
(': t.ata && f + 1 < t.ayrildi ? "Henüz',': f + 1 < t.ayrildi ? "Henüz'),
('` · deniz ${-J.deniz[f]} m alçak`); }}; }','` · deniz ${-J.deniz[f]} m alçak`); }});'),
('const d = V.dizi(+x.parentElement.dataset.hvf)','const d = V.dizi(+x.parentElement.dataset.hvf, true)'),
("Math.floor((y + .5)*h/x.height)*w + Math.floor((q + .5)*w/x.width)","Math.floor((y + .5)*V.h/x.height)*V.w + Math.floor((q + .5)*V.w/x.width)"),
('return {J, ID, gorsel,','return {J, ID, denizde, denizYer: denizYaz, denizSatir, dHazirla, gorsel,'),
])
y('app.js',[
('else if(HVX)','else if(HVX)') if False else ('gl.uniform1f(U.uKat, kk ? goc ? 2 : 1 : 0);','gl.uniform1f(U.uKat, kk ? goc ? goc.V.deniz ? 3 : 2 : 1 : 0);'),
('vec4(0.149, 0.196, 0.227, 1.0);   // göç haritası: kara hep koyu zemin','vec4(0.149, 0.196, 0.227, 1.0);   // göç haritası: kara hep koyu zemin\n        if(uKat > 2.5) kt = vec4(0.149, 0.196, 0.227, 1.0);   // deniz hayvanında kara yalnız zemin'),
('''    if(!D.land[i]){ let alt = "";''','''    if(!D.land[i]){ let alt = "";
      if(HV && katman === "arazi" && ayar.araziMod === "hayvan" && hayvanSayi()){ const o = HV.denizde(n), l = o && o.l;
        return {renk: "#1d3544", bas: !l ? "Hayvanlar" : l.length ? `${l.length} hayvan` : "Hayvan yok", alt: !l ? "yükleniyor" : l.length > 1 ? "aynı yerde yaşıyor" : l.length ? l[0].ad : "tasarlanan türlerden", dizi: l && HV.dizi(l)}; }'''),
('''      + (sayilar ? kutular(sayilar) : "")
      + bol("Deniz", satirlar.join(""))''','''      + (hvK ? HV.denizYer(hvN) : "") + (sayilar ? kutular(sayilar) : "")
      + bol("Deniz", satirlar.join("")) + (HV && !hvK ? bol("Yaşam", HV.denizSatir(hvN)) : "")'''),
('''    const satirlar = [];
    let sayilar = null, serit = "";''','''    const satirlar = [], hvN = secN || {lon, lat}, hvK = HV && ayar.araziMod === "hayvan" && katman === "arazi";
    let sayilar = null, serit = "";'''),
('() => HV && HV.hazirla().catch(() => {}),','() => HV && HV.hazirla().catch(() => {}), () => HV && HV.dHazirla().catch(() => {}),'),
])
