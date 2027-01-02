"""Kuzey ile güneyi bağlayan kara: python3 deniz_kistak.py <geçici dizin>. Batı kıstağı kesilince 2, 1 ve 6 bağlı kalıyor mu, en geniş geçiş kaç km."""
import sys,numpy as np;from scipy import ndimage as nd
B=sys.argv[1];O=np.load(B+'/ortam.npz');la,lo=O['lat'],O['lon'];D=O['deniz'].astype(bool);k=~D;km=3.67
d=nd.distance_transform_edt(k,sampling=(km,km*.9))
S={2:(8,-13),5:(30,-41),1:(9,17),6:(38,-37)}
def at(L,a,o):
    r,c=np.abs(la-a).argmin(),np.abs(lo-o).argmin();w=L[r-40:r+41,c-40:c+41];w=w[w>0];return int(np.bincount(w).argmax()) if w.size else 0
# batı kıstağını kes: 29-34 K, 31-26 B arasında tek satırlık kesik dene
def gen(k2,a,b):
    dd=nd.distance_transform_edt(k2,sampling=(km,km*.9));u=0
    for w in range(2,400,4):
        L=nd.label(dd>w/2)[0]
        if at(L,*S[a])!=at(L,*S[b]) or at(L,*S[a])==0:return u
        u=w
    return u
W=k.copy();r=(la>28)&(la<33);c=(lo>-31)&(lo<-26.5)
best=min(((k[i,c]).sum()*km*.9*0+((k[i,(lo>-31)&(lo<-27)]).sum()),i) for i in np.flatnonzero((la>30)&(la<32.3)));i=best[1];print('batı satırı %.1f K'%la[i])
m=(la[:,None]>30.2)&(la[:,None]<30.8)&(lo>-32)&(lo<-26.5);W[m]=False;print('batı kesilince 5-6 bağlı mı',gen(W,5,6),'km; 2-1',gen(W,2,1),'km')
E_=k.copy();m=(lo>1.5)&(lo<2.1);q=(la[:,None]<14)&m;E_[q]=False;print('doğu (1,8 D, 14 K güneyi) kesilince 2-1',gen(E_,2,1),' hepsi',gen(k,2,1))
b=(la[:,None]>29.5)&(la[:,None]<32.5)&(lo>-31)&(lo<-27)&k;print('batı kıstağı Z yüzdelik',np.percentile(O['Z'][b],[10,50,90]))
for a in range(0,14,1):
    pass
L=nd.label(k)[0]
for x in np.arange(-3,8,1.):
    j=np.abs(lo-x).argmin();col=k[(la<14)&(la>4),j];print('boylam',x,'kara km %.0f'%(col.sum()*km),end='; ')
print()
