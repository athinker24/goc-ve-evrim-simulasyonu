"""Küçük dereler: python3 insan_dere.py <ilik|serin|ort_eNN.npz> [faz]. Atlas yalnız 50 m3/s üstü ırmağı tutar; atanın içtiği su çoğunlukla daha küçüktür.
KITA=dunya: bütün atlas, çıktı insan/dunya/. KITA=1: bütün büyük kıta (20 B ile 48 D, 2 G ile 45 K), çıktı insan/kita/. KITA=gb: güney kapısının batısı (45 B ile 16 D, 2 G ile 35 K), çıktı insan/gb/.
Arazi (ince ızgara, 3,3 km) öncelikli su basmayla yönlendirilir; aylık su kovasının fazlası akar. Yarısı yüzeyden, yarısı yeraltından (boşalma süresi TAU ay).
qk: en kurak ayın debisi, qo: yıl ortalaması (m3/s). VARSAYIM: TAU 2 ay, kova 150 mm, yeraltı payı yarı."""
import os,sys,heapq,numpy as np
TAU=float(os.environ.get('TAU',2));YER=float(os.environ.get('YERALTI',.5));KAP=150.
def fazla(P,T):
    E=np.maximum(T,0)*5.;s=np.full(P.shape[1:],KAP/2);R=np.zeros(P.shape);B=np.zeros(P.shape);d=np.zeros(P.shape[1:]);c=1-np.exp(-1/TAU)
    for t in range(48):
        m=t%12;v=s+P[m];a=np.minimum(E[m],v);v=v-a;s=np.minimum(v,KAP);R[m]=v-s;d+=YER*R[m];B[m]=c*d;d-=B[m]
    return (1-YER)*R+B
def yon(Z,kara):
    h,w=Z.shape;z=Z.ravel().tolist();n=h*w;al=np.full(n,-1,np.int64);gor=bytearray(n);H=[];k=kara.ravel()
    from scipy import ndimage as nd
    kiy=(kara&(nd.binary_dilation(~kara,np.ones((3,3)))));kiy[[0,-1]]|=kara[[0,-1]];kiy[:,[0,-1]]|=kara[:,[0,-1]]
    for i in np.flatnonzero(kiy).tolist():gor[i]=1;heapq.heappush(H,(z[i],i))
    kl=k.tolist();sira=[];ad=[(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    while H:
        e,i=heapq.heappop(H);sira.append(i);r,c=divmod(i,w)
        for a,b in ad:
            y,x=r+a,c+b
            if 0<=y<h and 0<=x<w:
                j=y*w+x
                if not gor[j] and kl[j]:gor[j]=1;al[j]=i;heapq.heappush(H,(max(z[j],e+.001),j))
    return al,np.array(sira[::-1])
def topla(al,sira,X):
    """X: (ay, hücre) hacim; yukarıdan aşağı biriktirir"""
    Q=X.copy().T
    for i in sira.tolist():
        a=al[i]
        if a>=0:Q[a]+=Q[i]
    return Q.T
if __name__=='__main__':
    S=os.environ['ATLAS_GECICI']+'/';u=sys.argv[1];F=sys.argv[2] if len(sys.argv)>2 else '1';yol_=u if u.endswith('.npz') else f'f{F}_{u}/ortam.npz';ad=u[:-4] if u.endswith('.npz') else f'f{F}_{u}';e=np.load(S+yol_);la,lo=e['lat'],e['lon'];a,b=(la<999,lo<999) if os.environ.get('KITA')=='dunya' else ((la<35)&(la>-2),(lo>-45)&(lo<16)) if os.environ.get('KITA')=='gb' else ((la<45)&(la>-2),(lo>-20)&(lo<48)) if os.environ.get('KITA') else ((la<30)&(la>-2),(lo>-2)&(lo<32));s=np.ix_(a,b);kara=e['kara'][s];P=e['P'][(slice(None),)+s].astype(np.float32);T=e['T'][(slice(None),)+s].astype(np.float32)
    R=fazla(P,T)*kara*e['A'][s]*1e9/(30.44*86400) # mm/ay -> m3/s; A milyon km2
    print(u,'yıllık akış mm, ortanca',round(float(np.median((fazla(P,T)).sum(0)[kara]))),'hücre km2',round(1e6*float(np.median(e['A'][s])),1),kara.shape)
    al,sira=yon(e['Z'][s],kara);Q=topla(al,sira,R.reshape(12,-1)).reshape(R.shape);np.savez_compressed(S+('insan/dunya/' if os.environ.get('KITA')=='dunya' else 'insan/gb/' if os.environ.get('KITA')=='gb' else 'insan/kita/' if os.environ.get('KITA') else 'insan/')+f'dere_{ad}'+os.environ.get('EK','')+'.npz',qk=Q.min(0).astype(np.float32),qo=Q.mean(0).astype(np.float32),la=la[a],lo=lo[b])
