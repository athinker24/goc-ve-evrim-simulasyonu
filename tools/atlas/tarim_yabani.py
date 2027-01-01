"""Yabani ekinler nerede biter: ekinlerin yabani atalarının Yeryüzü'ndeki iklimi Dünyam'da aranır.
Kullanım: (önce ortam.py) ATLAS_GECICI=... python3 -I tools/atlas/tarim_yabani.py <worldclim dizini> <nokta dizini> <çıktı.npz>
Noktalar GBIF kayıtları (tarim_yabani_indir.py), iklim WorldClim 2.1 (10 dakika). Ölçüler: en soğuk ay, en sıcak ay, yıllık yağış,
sıcak yarıyılın yağış payı, kurak ay sayısı (yağış < 2 x sıcaklık), en yağışlı üç ay. Zarf: kayıtların %5 ile %95'i (VARSAYIM, yaygın seçim);
altı ölçünün hepsi zarfta ise uygun.
Tropik ekinde (en soğuk ayın alt sınırı 12 °C üstü) yağış payına bakılmaz: aylar neredeyse eşit sıcak, mevsimi yağmur belirler. Toprak, rekabet ve atanın gerçekten oraya ulaşıp ulaşmadığı yok."""
import sys,os,json,numpy as np
from PIL import Image
WC,GB,CK=sys.argv[1:4];PAY=float(os.environ.get('PAY','5'))   # duyarlılık: 2.5 geniş, 10 dar
AD=['Tk','Ts','P','sicak_pay','kurak','P3']
def olcu(T,P):
    """T,P: (12,...) -> (6,...)"""
    o=T.argsort(0).argsort(0)>=6
    py=P.sum(0); u=np.concatenate([P,P[:2]]); p3=np.max([u[i:i+3].sum(0) for i in range(12)],0)
    return np.stack([T.min(0),T.max(0),py,(P*o).sum(0)/np.maximum(py,1),(P<np.maximum(2*T,0)).sum(0),p3]).astype(np.float32)
def tif(p): a=np.array(Image.open(p),np.float32); a[a<-1e30]=np.nan; return a
T=np.stack([tif(f'{WC}/tavg/wc2.1_10m_tavg_{m:02d}.tif') for m in range(1,13)]);P=np.stack([tif(f'{WC}/prec/wc2.1_10m_prec_{m:02d}.tif') for m in range(1,13)])
kara=np.isfinite(T).all(0)&np.isfinite(P).all(0);D=olcu(np.nan_to_num(T),np.nan_to_num(P))
alan=(np.cos(np.radians(90-(np.arange(1080)+.5)/6))[:,None]*kara)
uyg=lambda M,z:np.all([(M[k]>=z[0][k])&(M[k]<=z[1][k]) for k in range(6)],0)
O_=np.load(os.environ['ATLAS_GECICI']+'/ortam.npz');o=type('o',(),{k:O_[k] for k in('T','P','A','lat','lon','kara')})
o.T=o.T.astype(np.float32);o.P=o.P.astype(np.float32)
M=olcu(o.T,o.P);O={}
print('ekin        hücre içinde%  Yeryüzü%  Dünyam Mkm2 | zarf: '+' '.join(AD))
for e in sorted(f[:-5] for f in os.listdir(GB) if f.endswith('.json')):
    r=json.load(open(f'{GB}/{e}.json'));c=set()
    for la,lo,bel,es,bor,_ in r:
        if bel>20000 or bor=='LIVING_SPECIMEN' or es.upper() in('INTRODUCED','MANAGED','INVASIVE'):continue
        i,j=int((90-la)*6),int((lo+180)*6)
        if 0<=i<1080 and 0<=j<2160 and kara[i,j]:c.add((i,j))
    i,j=np.array(sorted(c)).T;X=D[:,i,j];z=np.percentile(X,[PAY,100-PAY],axis=1).astype(np.float32);z[:,3]=(0,1) if np.percentile(X[0],5)>12 else z[:,3];u=uyg(D,z)&kara;v=uyg(M,z)&o.kara
    O[e]=v;O[e+'_z']=z;O[e+'_d']=np.packbits(u)
    print(f'{e:10s} {len(c):5d} {100*u[i,j].mean():5.0f} {100*(alan*u).sum()/alan.sum():8.1f} {(o.A*v).sum():9.2f}   | '+' '.join(f'{z[0][k]:.3g}..{z[1][k]:.3g}' for k in range(6)))
np.savez_compressed(CK,lat=o.lat,lon=o.lon,kara=o.kara,M=M,**O)
