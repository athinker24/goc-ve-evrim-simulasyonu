"""Güney kapısından geçiş: FAZ=5 python3 insan_kapi.py. Önce KITA=gb insan_dere.py, insan_donem.py. Kurallar insan_donem.py'ninki (aynı kod), pencere 45 B ile 16 D.
Her çevrim: deniz -44 m (kapı kapalı) KAP bin yıl, -51 m (açık) ACIK bin yıl, -44 KAP, ılık kalan süre. NABIZ kez. Güneybatının yırtıcıları benzerlerine göre eklenir (VARSAYIM): 15-G ve 14-D = Megantereon, 15-E = .002, koşucu avcı kuş 15-F .01, orman kartalı 14-G = Pithecophaga. YK: karşıdaki yırtıcı kaybının çarpanı.
BATI: karşıda önceki dönemden kalan yer (ör. kapi6_son). DAV=1: karşıdaki onaylı davranış, besin -%3 (yalnız karşının sayısı geçerli). GECE_C, GUN_C: bütün yırtıcıların gece ve gündüz ölüm çarpanı (deneme). BASLA: büyük kıtadaki başlangıç dosyasının eki. Çıktı insan/kapi<FAZ><EK_AD>.npz: b_ (karşıdaki yer), aşama aşama sayılar ekrana."""
import os,sys,numpy as np;Y0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Y0);os.environ.setdefault('FAZ','5');GB=True
src=open(os.path.join(Y0,'insan_donem.py')).read().split("R={};P={}")[0].split('YO={')[0]+"def oku"+open(os.path.join(Y0,'insan_donem.py')).read().split("def oku")[1].split("O={u:oku")[0]
exec(compile(src.replace('__file__','Y0+"/x"'),'donem','exec'));yi.PAY['A'].update({'15-G':.03,'14-D':.03,'15-E':.002,'15-F':.01,'14-G':.006})
for k_ in('15-G','14-D','15-E','15-F','14-G'):yi.PAY['A'][k_]*=v('YK',1)
for k_ in yi.PAY['A']:yi.PAY['A'][k_]*=yi.GECE[k_]*v('GECE_C',1)+(1-yi.GECE[k_])*v('GUN_C',1) # deneme: gece ve gündüz ölümünün çarpanı
if v('DAV',0): # onaylı davranış (insan-24): yüksek yuva, kalabalık topluluk
    for k_ in yi.PAY['A']:yi.PAY['A'][k_]*=yi.GECE[k_]*.75+(1-yi.GECE[k_])*.8
AC_,KAP,NAB=v('ACIK',4.5),v('KAP',4),int(v('NABIZ',7));O={}
for ad,u,tb in(('ilik','ilik',999),('kapali','serin',44),('acik','serin',999)):
    os.environ['TABAN_EN']=str(tb);O[ad]=oku(u);os.environ.pop('TABAN_EN')
fon=open(os.path.join(Y0,'insan_donem.py')).read();exec(compile('def aga'+fon.split('def aga')[1].split('R={};P={}')[0],'donem2','exec'))
o=O['acik'];la,lo=o['la'],o['lo'];LO,LA=np.meshgrid(lo,la);Z=np.load(S+f'insan/d{F}{os.environ.get("BASLA","")}.npz');m=np.zeros(LO.shape,bool)
i=np.abs(Z['lat'][:,None]-la).argmin(0);j=np.abs(Z['lon'][:,None]-lo).argmin(0);ok=(np.abs(Z['lat'][i]-la)<.02)[:,None]&(np.abs(Z['lon'][j]-lo)<.02)[None];m=Z['c_A'][np.ix_(i,j)]&ok
# karşı yaka: -44 m'de ayrı kara parçası; büyük kıtayla (11 D, 9,3 K) bağlı olmayan
L,_=nd.label(O['kapali']['kara'],E8);bk=L[np.abs(la-9.3).argmin(),np.abs(lo-11).argmin()];x=nd.distance_transform_edt(L!=bk);y=nd.distance_transform_edt((L==bk)|(L==0));kar=y<x
m&=~kar
if os.environ.get('BATI'):m|=np.load(S+'insan/'+os.environ['BATI']+'.npz')['b_']&kar
if v('DAV',0):
    for q in O.values():q['yo']['A']=q['yo']['A']*.97
ag={k:aga(k,'A')[0] for k in O};R_={k:aga(k,'A')[1] for k in O};sure=36.7;son=[];ilk=None;t=0.;cev=np.zeros(m.shape,np.uint8)
print('karşıda uygun yer bin km2',{k:round(float(q['al'][q['uy']['A']&kar].sum())) for k,q in O.items()})
for c in range(NAB):
    for k,bin_ in(('kapali',KAP),('acik',AC_),('kapali',KAP),('ilik',sure-AC_-2*KAP)):
        q=O[k];kay=np.flatnonzero((nd.distance_transform_edt(~m)*q['km']<=AA+.1)&q['uy']['A']&R_[k]&(True if k=='acik' else ~kar|nd.binary_dilation(m&kar,E8,iterations=int(AA/q['km']))))
        D=dijkstra(ag[k],directed=False,indices=kay,min_only=True,limit=HIZ*bin_*1000).reshape(m.shape);m=np.isfinite(D)&q['uy']['A'];lab=connected_components(ag[k],directed=False)[1].reshape(m.shape);N,_=nufus(k,'A',m);n=np.bincount(lab[m],N[m]*1000,lab.max()+1);m&=~(n[lab]<EN);z=m&kar;t+=bin_
        if ilk is None and z.any():ilk=t
        if k=='acik':N_ac,b_ac=N.copy(),m.copy()
        if k=='ilik':cev[z&(cev==0)]=c+1
        son.append((c+1,k,round(float(q['al'][z].sum()),1),round(float(N[z].sum()),1)))
print(EK,'ilk varış (kapı ilk kez kapanırken 0), bin yıl',ilk,'| çevrim, aşama, alan bin km2, bin birey:',[s for s in son if s[1] in('acik','ilik')])
bat=[(k,round(float(LO[m&kar].min()),1),round(float(LA[m&kar].min()),1),round(float(LA[m&kar].max()),1)) for k in('ilik',) if (m&kar).any()];print('  en batı, güney, kuzey',bat);np.savez_compressed(S+f'insan/kapi{F}{EK}.npz',b_=m,N=N.astype(np.float32),cev=cev,N_ac=N_ac.astype(np.float32),b_ac=b_ac,kar=kar,la=la,lo=lo,kara=O['ilik']['kara'],kara_s=o['kara'],uy=O['ilik']['uy']['A'])
