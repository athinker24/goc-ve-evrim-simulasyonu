"""Irmaklar yontulacak taşı nereye taşıyor: python3 insan_cakil.py <ilik|serin> <dönem>. Açılan deniz tabanı da içinde (derinlik d0.45, 16k harita).
Irmak araziden yönlenir (insan_dere.py). Taşkının kaldırdığı en iri taş D = h*S/(0,045*1,65); h = 0,27*Q^0,30 (Q: en yağışlı ayın debisi x TASKIN); S: 5 kare (18 km) boyunca eğim. Taş ancak yol boyunca hiç takılmadığı yere varır.
Kaynak: gnays, şist, granit, kuvarsit (kuvars) ve volkanik kaya. Çıktı insan/cakil_f<N>_<uç>.npz: kuv, vol = o karedeki kolda ulaşan en iri taş, mm; yolda en çok YOL km. KITA=gb: güney kapısının batısı, insan/gb/."""
import os,sys,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from insan_dere import fazla,yon,topla
S=os.environ['ATLAS_GECICI']+'/';u,F=sys.argv[1],sys.argv[2];T_=float(os.environ.get('TASKIN',3));YOL=float(os.environ.get('YOL',150))
e=np.load(S+f'f{F}_{u}/ortam.npz');la,lo=e['lat'],e['lon'];GB=os.environ.get('KITA')=='gb';wa,wo=((la<35)&(la>-2),(lo>-45)&(lo<16)) if GB else ((la<45)&(la>-2),(lo>-20)&(lo<48));s=np.ix_(wa,wo);kara=e['kara'][s];sh=kara.shape;km=(la[0]-la[1])*111.195
R=(fazla(e['P'][(slice(None),)+s].astype(np.float32),e['T'][(slice(None),)+s].astype(np.float32))*kara*e['A'][s]*1e9/(30.44*86400)).reshape(12,-1);al,sira=yon(e['Z'][s],kara);Q=topla(al,sira,R).max(0)*T_
z=e['Z'][s].ravel().astype(float);dol=z.copy() # çukurlar dolu yüzey
for i in sira[::-1].tolist():
    if al[i]>=0 and dol[i]<dol[al[i]]:dol[i]=dol[al[i]]
n=len(z);a=al.copy();a[a<0]=np.flatnonzero(a<0);j=np.arange(n);yol=np.zeros(n)
for _ in range(5):
    b=a[j];yol+=np.where(b==j,0,np.where((b//sh[1]!=j//sh[1])&(b%sh[1]!=j%sh[1]),1.414,1)*km);j=b
eg=np.maximum(dol-dol[j],0)/np.maximum(yol*1000,1);cap=1000*.27*np.maximum(Q,1e-6)**.30*eg/(.045*1.65);cap[Q<1]=0 # taşkında 1 m3/s altı: çay
ky=np.load(S+'insan_sabit.npz')['kaya'][s].ravel().copy();sahan=(e['sahan'][s].ravel() if 'sahan' in e.files else np.zeros(n,bool));ky[sahan]=0;out={}
for ad,tip in(('kuv',(1,2,3,4)),('vol',(11,12,13))):
    kay=np.isin(ky,tip);D=np.where(kay,cap,0.);L=np.where(kay,0.,1e9);D_,L_,c_=D.tolist(),L.tolist(),cap.tolist()
    for i in sira.tolist():
        b=al[i]
        if b<0:continue
        l=L_[i]+km*1.2;d=min(D_[i],c_[b])
        if l<=YOL and d>D_[b]:D_[b]=d;L_[b]=l
    out[ad]=np.array(D_,np.float32).reshape(sh)
np.savez_compressed(S+f'insan/{"gb/" if GB else ""}cakil_f{F}_{u}.npz',**out,cap=cap.astype(np.float32).reshape(sh),lat=la[wa],lon=lo[wo])
q=cap.reshape(sh);w=sahan.reshape(sh);c=Q.reshape(sh)>100;print(F,u,'taşkını 100 m3/s üstü kolda en iri taş mm p10/50/90: kara',np.percentile(q[c&kara&~w],[10,50,90]).round(1),'taban',np.percentile(q[c&w],[10,50,90]).round(1) if w.any() else None)
