"""İnsansı ata adaylarının dönem dönem uygun yeri: python3 insan_aday.py <f1_ilik ...>. ATLAS_GECICI içinde <ad>/ortam.npz, <ad>/maske3.npz, fN_yayilim.npz ister.
Çıktı aday/<ad>.npz ve .json. Sınırlar VARSAYIM; dayanak insan-01-ata-adaylari.md. DUY_DT (°C) ve DUY_YAGIS (kat) sınırları, DUY_SU (km) suya uzaklığı kaydırır."""
import os,sys,json,re,numpy as np
from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';DT,YF=float(os.environ.get('DUY_DT','0')),float(os.environ.get('DUY_YAGIS','1'));EKA=os.environ.get('EK_AD','')
SU=float(os.environ.get('DUY_SU','10'))
os.makedirs(S+'aday',exist_ok=True);E8=np.ones((3,3))
def kural(z,tr=None):
    b,kara=z['biom'].copy(),z['kara']
    if tr is not None:m=np.isin(tr,(1,2))&(b==4)&(z['Tk']>=15.5);b[m]=tr[m] # sahibin Faz 11 kararı (faz_tur.py): ılık uçta tropik olan, soğukta sıcak kalan orman tropik sayılır
    B=lambda *a:np.isin(b,a);k=lambda x:z['Tk']+DT>=x;P=z['Py']*YF;dkm=(z['lat'][0]-z['lat'][1])*111.195
    Q=z['Q'];su=nd.distance_transform_edt(~((Q>=10)|z['gol']))*dkm<=SU # kod 10*log10: 10 m3/s ve üstü ırmak ya da göl
    return {'A':B(2,3,16)&k(10)&(P>=700)&su&kara,'B':B(3,16,9)&k(4)&(P>=500)&su&kara,'C':B(1,2,4)&k(8)&(P>=1100)&kara,'D':B(1,2)&k(14)&(P>=1400)&kara}
for ad in sys.argv[1:]:
    z=np.load(f'{S}{ad}/ortam.npz');M=np.load(f'{S}{ad}/maske3.npz');f=int(re.match(r'f(\d+)',ad)[1]);Y=np.load(f'{S}f{f}_yayilim.npz');u=ad.split('_')[1]
    h,w=(x//3*3 for x in z['kara'].shape);k3=lambda a:a[:h,:w].reshape(h//3,3,w//3,3).astype(np.float32).mean((1,3))
    A,sh=M['A']*1000,M['A'].shape;g=Y[{'ilik':'gi','serin':'gc','bugun':'gn'}[u]];on={'ilik':'i_','serin':'c_','bugun':'n_'}[u];LO,LA=np.meshgrid(M['lon'],M['lat'])
    ac=lambda t:np.unpackbits(Y[on+t])[:A.size].reshape(sh).astype(bool) if on+t in Y.files else np.zeros(sh,bool)
    r={};c={}
    for a,m in kural(z,np.load(f'{S}f{f}_ilik/ortam.npz')['biom'] if f>9 else None).items():
        m=(k3(m)>=.34)&M['kara'];c[a]=np.packbits(m);o={}
        for n,q in(('bk',1),('gb',2),('ada',3),('ara',5)):
            x=m&(g==q);L,_=nd.label(nd.binary_dilation(x,E8,iterations=2),E8);L[~x]=0;v=np.bincount(L.ravel(),A.ravel());v[0]=0;t=float(A[x].sum())
            o[n]=dict(alan=round(t),parca=round(float(v.max())),merkez=[round(float(np.average(j[L==v.argmax()],weights=A[L==v.argmax()])),1) for j in(LO,LA)] if t>0 else None)
        x=m&(g==1);t=max(float(A[x].sum()),1e-9);o['ortak']={s:round(100*float(A[x&ac(s)].sum())/t) for s in('paradolichopithecus','homotherium','megantereon','pachycrocuta','huracan','hyaenodon','chasmaporthetes','puma-pardoides','dev-nehir-timsahi')};r[a]=o
    np.savez_compressed(f'{S}aday/{ad}{EKA}.npz',**c);json.dump(r,open(f'{S}aday/{ad}{EKA}.json','w'))
