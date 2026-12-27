"""Bir fazın iklim koşusundan ince ortam: python3 faz_ortam.py <koşu.npz> <deniz m> <çıktı.npz>
Yöntem: atlasın bugünkü ince ortamı + (faz koşusu - bugünkü koşu) farkı; biyom iki koşuda da atlasın kendi
kurallarıyla (bitki.py) çıkar, değişmeyen yerde atlasın biyomu kalır. ATLAS_KOPYA: atlas klonu ya da kopyası.
3 MYÖ'den önce Köprü Kıstağı deniz sayılır (dördüncü bağımsız değişken: 'kistak' yazılırsa kara kalır).
Beşinci değişken 'sahanlik': deniz alçalınca açılan taban kara olur (esik16.py derinliği d0.45.npy); iklim ve bitkisi en yakın karanınki, VARSAYIM."""
import os,sys,json,numpy as np
from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';K=os.environ['ATLAS_KOPYA']+'/uretim/'
sys.path[:0]=[K+'bitki',K+'su',K+'ortak']
import bitki,akim,yapi as Y,uret
from motor import koppen
w=uret.dunya_yukle()
def kos(f):
    d=akim.hesapla(f);Tc,Tw,g5,g0,al=bitki.degiskenler(d,w);KP=koppen.classify(d['Tay'],d['Pay'])
    k=bitki.siniflandir(Tc,Tw,g5,g0,al,d['buzul'],KP);y=bitki.yangin_otlagi(k,al,Tc,d);k[y]=bitki.yangin_hedef(Tc)[y]
    return d,k,Y.yapi_sinifla(k,al,g5)
b,kb,yb=kos(S+'ik_bugun.npz');z,kz,yz=kos(sys.argv[1]);den=float(sys.argv[2])
E=np.load(S+'ortam.npz');o={k:E[k] for k in E.files if k not in('T','P')};lat,lon=o['lat'],o['lon'];LO,LA=np.meshgrid(lon,lat)
ij=[np.interp(LA,b['lat'][::-1],np.arange(len(b['lat']))[::-1]),np.interp(LO,b['lon'],np.arange(len(b['lon'])))]
g=lambda a,r=1:nd.map_coordinates(a.astype(np.float32),ij,order=r,mode='nearest')
dT=np.array([g(z['Tay'][m]-b['Tay'][m]) for m in range(12)]);rP=np.array([g((z['Pay'][m]+2)/(b['Pay'][m]+2)) for m in range(12)])
T=E['T'].astype(np.float32)+dT;P=E['P'].astype(np.float32)*np.clip(rP,.2,5)
o.update(Tk=T.min(0),Ts=T.max(0),Ty=T.mean(0),Py=P.sum(0),kurak=(P<np.maximum(2*T,0)).sum(0).astype(np.uint8))
kbf,kzf,ybf,yzf=(g(a,0).astype(np.uint8) for a in(kb,kz,yb,yz))
deg=(kbf!=kzf);bi=np.where(deg,kzf,o['biom']);ya=np.where(deg|(ybf!=yzf),yzf,o['yapi'])
kara=o['kara']&((o['Z']>=den) if den>0 else True)
kis=(LO>-31)&(LO<-26)&(LA>29.5)&(LA<33)
if len(sys.argv)<5: kara&=~kis
if len(sys.argv)>5 and den<0:
    D=np.load(S+'d0.45.npy');dl=nd.map_coordinates(D,[(65-LA)/.03,(LO+45)/.03],order=1,mode='nearest') # 0,03 derece, 65K 45B köşesi
    yeni=~kara&~o['gol']&(dl<=-den)&(LA>-3);ix=nd.distance_transform_edt(~kara,return_distances=False,return_indices=True)
    for k in('Tk','Ts','Ty','Py','kurak','gor','sekil','top','SST'):o[k]=np.where(yeni,o[k][tuple(ix)],o[k])
    for t_ in range(12):T[t_]=np.where(yeni,T[t_][tuple(ix)],T[t_]);P[t_]=np.where(yeni,P[t_][tuple(ix)],P[t_])
    bi=np.where(yeni,bi[tuple(ix)],bi);ya=np.where(yeni,ya[tuple(ix)],ya);o['Z']=np.where(yeni,-dl,o['Z']);o['egim']=np.where(yeni,.5,o['egim']);o['Q']=np.where(yeni,0,o['Q'])
    kara=kara|yeni;o['sahan']=yeni;print('sahanlik bin km2',(o['A'][yeni].sum()*1000).round())
bi[~kara]=0;ya[~kara]=0
o.update(biom=bi.astype(np.uint8),yapi=ya.astype(np.uint8),kara=kara)
A=o['A'];print('degisen biyom payi',(A[deg&kara].sum()/A[kara].sum()).round(3),'dT kara',np.average(dT.mean(0)[kara],weights=A[kara]).round(2),'yagis orani',(np.average(P.sum(0)[kara],weights=A[kara])/np.average(E['Py'][kara],weights=A[kara])).round(3),'kara',A[kara].sum().round(2),'su basan',A[E['kara']&~kara&~kis].sum().round(3))
print('model bugun = atlas',(A[(kbf==E['biom'])&kara].sum()/A[kara].sum()).round(3))
for i in range(1,18): print(i,bitki.BIYOM[i][0],*(round(float(100*A[(q==i)&kara].sum()/A[kara].sum()),1) for q in(E['biom'],bi)))
np.savez_compressed(sys.argv[3],**o,T=T.astype(np.float16),P=P.astype(np.float16))
