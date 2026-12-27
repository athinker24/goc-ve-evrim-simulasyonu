"""Ortak kök sınaması: python3 insan_ayrilma.py <ad>=<ortam.npz> ... Güneyde (24 K altı, 5 D doğusu) orman (C kuralı) ve açık ağaçlığın (A kuralı) kaç parça olduğu.
Parça: ormanda SIC km'den dar boşluk bağlar. Çıktı insan/ayrilma_<ad>.npz. Kurallar insan_sinama.py ile aynı."""
import os,sys,numpy as np
from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';X=np.load(S+'insan_sabit.npz')['dq'];E8=np.ones((3,3))
def oku(p):
    z=np.load(p);la,lo=z['lat'],z['lon'];km=(la[0]-la[1])*111.195;kara=z['kara'];b=z['biom'];P=z['Py'];T=z['Tk'];ku=z['kurak']
    su=(nd.distance_transform_edt(~((X>=.5)|z['gol']))*km<=10)|(ku<=4);C=np.isin(b,(1,2,4))&(T>=8)&(P>=1100)&kara;A=np.isin(b,(2,3,16))&(T>=10)&(P>=700)&su&kara
    s=np.ix_((la<24)&(la>0),(lo>5)&(lo<25));return dict(C=C[s],A=A[s],kara=kara[s],alan=z['A'][s]*1000,la=la[(la<24)&(la>0)],lo=lo[(lo>5)&(lo<25)],km=km,Py=P[s],ku=ku[s],b=b[s],Z=z['Z'][s])
def parca(m,kara,a,km,sic):
    n=max(1,int(sic/km/2));L,_=nd.label(nd.binary_dilation(m,E8,iterations=n,mask=kara),E8);L=np.where(m,L,0);return L,np.bincount(L.ravel(),a.ravel())
if __name__=='__main__':
    os.makedirs(S+'insan',exist_ok=True)
    for q in sys.argv[1:]:
        ad,p=q.split('=');d=oku(p);LO,LA=np.meshgrid(d['lo'],d['la']);a=d['alan'];K=d['kara'];print(ad,'kara',round(a[K].sum()),'orman',round(a[d['C']].sum()),'ağaçlık',round(a[d['A']].sum()),'ikisi',round(a[d['A']&d['C']].sum()),'yağış',round(np.average(d['Py'][K],weights=a[K])),'kurak ay',round(np.average(d['ku'][K],weights=a[K]),1))
        for t,sic in(('C',30),('A',75)):
            L,v=parca(d[t],K,a,d['km'],sic);v[0]=0;print('  ',t,[(round(v[j]),round(float(np.average(LO[L==j],weights=a[L==j])),1),round(float(np.average(LA[L==j],weights=a[L==j])),1)) for j in np.argsort(-v)[:6] if v[j]>=5])
        np.savez_compressed(S+f'insan/ayrilma_{ad}.npz',**{k:d[k] for k in('C','A','kara','la','lo','alan')})
