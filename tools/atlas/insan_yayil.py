"""ESKİ: yerine insan_donem.py geçti, sonuçları geçersiz. İnsansıların yayılması: FAZ=1 python3 insan_yayil.py. Önce insan_sabit.py, insan_sinama.py. Çıktı insan/f<FAZ><EK_AD>.npz ve .json (ATLAS_GECICI).
Dönem iki uç arasında 9 kez gidip gelir. Cephe uygun yerde HIZ km/yıl ilerler, uygun olmayan karayı en çok SIC km aşar, en kurak ayda IRMAK m3/s üstü akan ırmağı geçemez.
Birbirine SIC km'den yakın yerler tek topluluktur; ENAZ bireyin altındaki topluluk her yarım çevrimin sonunda söner. Hepsi VARSAYIM (insan-03-donem-01.md)."""
import os,json,numpy as np
from scipy import ndimage as nd
e=lambda k,d:float(os.environ.get(k,d));S=os.environ['ATLAS_GECICI']+'/';F=int(os.environ.get('FAZ','1'));EK=os.environ.get('EK_AD','')
V,IR,EN,KS=e('HIZ',.07),e('IRMAK',300),e('ENAZ',1000),e('SIC_KAT',1);YOG=os.environ.get('YOG','orta')
TUR={'A':dict(sic=75,yog=dict(az=.1,orta=.3,cok=.9)[YOG]),'C':dict(sic=30,yog=dict(az=.5,orta=2,cok=4)[YOG])} # birey/km2
YO={'güneydoğu':(17,20,5,7.7),'kuzeydoğu':(19.5,23,9,12),'orta':(12,19.5,7.7,12),'batı':(8,12,8,10.2),'kuzey kıyı':(19.5,23,17,23),'kuzey (32-42 K)':(-10,45,32,42)}
M=np.load(S+f'f{F}_ilik/maske3.npz');lon,lat=M['lon'],M['lat'];sh=M['A'].shape;km=(lat[0]-lat[1])*111.195;os.makedirs(S+'insan',exist_ok=True)
kes=np.ix_((lat>-2)&(lat<45),(lon>-20)&(lon<48));A=M['A'][kes]*1000;LO,LA=(q[kes] for q in np.meshgrid(lon,lat));E8=np.ones((3,3))
ac=lambda q:np.unpackbits(q)[:sh[0]*sh[1]].reshape(sh).astype(bool)[kes]
X=np.load(S+'insan_sabit.npz')['dq'];h,w=sh;r_=X[:h*3,:w*3]>=IR
# kaba hücrede ırmak çizgisi: 4 komşulu kesintisiz olsun diye üç hücrelik en büyükten; göller de engel
irm=r_.reshape(h,3,w,3).max((1,3))[kes]
kara={u:np.load(S+f'f{F}_{u}/maske3.npz')['kara'][kes] for u in('ilik','serin')};GY={u:np.load(S+f'f{F}_yayilim.npz')[k][kes] for u,k in(('ilik','gi'),('serin','gc'))}
Z={u:np.load(S+f'sinama/f{F}_{u}.npz') for u in('ilik','serin')};son={}
kutu=lambda m:{n:round(float(A[m&(LO>a)&(LO<b)&(LA>c)&(LA<d)].sum()),1) for n,(a,b,c,d) in YO.items()}
yari=36700/2;adim=max(1,int(V*yari/km))
def yay(o,m,kr,it,ilk,t0):
    """adim kez bir hücre ilerlet; G: en son uygun hücreden beri aşılan boşluk. Irmak hücresinde durulmaz ve üstünden geçilmez."""
    gec=kr&~irm;m=m&gec;G=np.where(o&m,0,99).astype(np.uint8)
    for s in range(adim):
        n=nd.minimum_filter(G,3,mode='constant',cval=99);y=np.where(m,np.where(n<=it,0,99),np.where(gec&(n<it),n+1,99));y=np.minimum(G,y).astype(np.uint8)
        if (y==G).all():break
        G=y;ilk[(G==0)&m&(ilk>998)]=t0+(s+1)*km/V/1000
    return (G==0)&m
def topluluk(o,kr,it):
    L,n=nd.label(nd.binary_dilation(o,E8,iterations=max(1,it//2),mask=(kr&~irm)|o),E8);L=np.where(o,L,0);return L,np.bincount(L.ravel(),A.ravel(),n+1)
R={};P={}
for t,p in TUR.items():
    it=max(1,round(p['sic']*KS/km));U={u:ac(Z[u]['m_'+t])&(GY[u]==1) for u in Z}
    if F==1:a,b,c,d=YO['güneydoğu'];o=U['ilik']&U['serin']&(LO>a)&(LO<b)&(LA>c)&(LA<d)
    else:o=np.load(S+f'insan/f{F-1}{EK}.npz')['c_'+t]
    o&=~irm;bas=o.copy();varis={};iz=[];ilk=np.full(A.shape,999.,np.float32)
    for s in range(18):
        u='ilik' if s%2==0 else 'serin';g=nd.binary_dilation(o,E8,iterations=it,mask=(kara[u]&~irm)|o)&U[u]&~irm # iklim dönünce en yakın uygun yere çekilir
        ilk[g&(ilk>998)]=s*yari/1000;o=yay(g,U[u],kara[u],it,ilk,s*yari/1000);L,v=topluluk(o,kara[u],it);v[0]=0;o=np.isin(L,np.where(v*1000*p['yog']>=EN)[0])&o
        iz.append(round(float(A[o].sum())));son[u]=o.copy()
        if not o.any():break
    for n,(a,b,c,d) in YO.items():
        q=ilk[(ilk<998)&(LO>a)&(LO<b)&(LA>c)&(LA<d)];varis[n]=[round(float(x),1) for x in np.percentile(q,[0,90])] if q.size else None # ilk varan, yöredeki son yerin yüzde 90'ı; bin yıl
    r=dict(bas=round(float(A[bas].sum()),1),iz=iz,varis=varis)
    for u in son:
        q=son[u];L,v=topluluk(q,kara[u],it);v[0]=0;j=np.argsort(-v)[:6];uy=float(A[U[u]].sum());r[u]=dict(alan=round(float(A[q].sum())),uygun=round(uy),nufus=round(float(A[q].sum())*1000*p['yog']),yer=kutu(q),topluluk=[(round(float(v[i])),round(float(v[i])*1000*p['yog']),round(float(np.average(LO[L==i],weights=A[L==i])),1),round(float(np.average(LA[L==i],weights=A[L==i])),1)) for i in j if v[i]>0]);P[('i_' if u=='ilik' else 'c_')+t]=q
    P['ilk_'+t]=ilk;P['b_'+t]=bas;R[t]=r
np.savez_compressed(S+f'insan/f{F}{EK}.npz',**P,lon=lon[(lon>-20)&(lon<48)],lat=lat[(lat>-2)&(lat<45)],irmak=irm);json.dump(R,open(S+f'insan/f{F}{EK}.json','w'),ensure_ascii=False)
if not EK:print(json.dumps(R,ensure_ascii=False,indent=0))
