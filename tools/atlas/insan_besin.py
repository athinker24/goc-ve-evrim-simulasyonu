"""Besine göre nüfus: python3 insan_besin.py [ilik serin]. Önce insan_sinama.py, insan_yayil.py. Belge insan-07-besin-nufus.md.
Aylık su kovası -> aylık bitki verimi -> en yoksul üç ayın yiyeceği -> yoğunluk. Şempanze toplulukları (Chitayat vd. 2021, çizelge 1) ile ayarlanır, sonra ata ve orman insansısına uygulanır."""
import os,sys,json,numpy as np
from scipy import ndimage as nd
ORT={1:1.,2:.85,3:.35,4:.8,16:.35,9:.2,5:.6,10:.1} # ağaç örtüsü payı, VARSAYIM
def nem(P,T,kap=150.):
    """aylık P (mm), T (C) -> gerçek/olası buharlaşma; kova üç yıl döner"""
    E=np.maximum(T,0)*5.;s=np.full(P.shape[1:],kap/2);w=np.zeros(P.shape)
    for t in range(36):
        m=t%12;v=s+P[m];a=np.minimum(E[m],v);s=np.minimum(v-a,kap);w[m]=a/np.maximum(E[m],1)
    return w
def yoksul(x,n=3):   # art arda en yoksul n ayın ortalaması
    y=np.stack([sum(x[(m+i)%12] for i in range(n))/n for m in range(12)]);return y.min(0),y.argmin(0)
def meyve(w,ortu,g,gec=.5):
    """meyve: bu ay ile önceki ayın nemi; g: su başı ormanı payı (hep ıslak)"""
    return (1-g)*ortu*((1-gec)*w+gec*np.roll(w,1,0))+g*.9
# yer: yağış, kurak ay (McGrew: Assirik 7, öbürleri çoğunlukla 4; gerisi yaklaşık), örtü, su başı ormanı, yoğunluk
YER={'Budongo':(1620,3,.95,.03,1.85),'Gombe':(1495,5,.6,.05,2.5),'Kalinzu':(1275,3,.95,.03,3.6),'Kibale':(1395,3,.95,.03,2.4),'Nouabale':(1728,3,.95,.03,1.8),'Odzala':(1957,3,.9,.03,.35),'Tai':(1800,3,1,.03,1.2),'Fongoli':(950,7,.35,.02,.4),'Haut-Niger':(1300,6,.35,.04,.9),'Issa':(1200,6,.35,.05,.3),'Mbam-Djerem':(1900,4,.6,.05,.3),'Assirik':(954,7,.35,.03,.1)}
def yer_iklim(P,k):
    p=np.full(12,8.);p[k:]=(P-8*k)/(12-k);return p[:,None],np.full((12,1),25.)
def ayarla(n=3,kap=150.,gec=.5,sec=None):
    x=np.array([yoksul(meyve(nem(*yer_iklim(P,k),kap),o,g,gec),n)[0][0] for P,k,o,g,d in YER.values()]);d=np.array([v[4] for v in YER.values()]);x,d=(x,d) if sec is None else (x[sec],d[sec]);b,a=np.polyfit(np.log(x),np.log(d),1);r=np.log(d)-a-b*np.log(x)
    return a,b,r.std(ddof=2),1-r.var()/np.log(d).var(),x,d
KUT=35.                                          # şempanze ortalaması kg
def su_basi(irmak,kurak):
    return nd.uniform_filter(np.where(irmak,.12,np.where(kurak<=4,.05,.02)).astype(float),3)
def yog(P,T,bi,kurak,irmak,ay,kok=.15,rakip=.25,g=None,kap=150.,gec=.5,n=3,**k):
    a,b,s,_,x,_=ay;ort=np.zeros(bi.shape);[ort.__setitem__(bi==i,v) for i,v in ORT.items()];w=nem(P,T,kap);g=su_basi(irmak,kurak) if g is None else g
    f=meyve(w,ort,g,gec);y,ne=yoksul(f,n);L=lambda z:np.exp(a+b*np.log(np.clip(z,.01,1.1*x.max())))
    C=L(y)*(24/KUT)**-.75
    # ata: açık alanda yağışlı mevsimde birikip kurakta kazılan kök ve sert tohum; yer maymunu payı düşülür
    u=kok*(1-ort)*w.mean(0);ya,na=yoksul(f+u,n);A_=L(ya)*(36/KUT)**-.75*(1-rakip)
    return dict(A=A_,C=C,y=y,ya=ya,ay=ne,f=f,u=u)
def rakipler(S,F,p,la,lo):
    """atanın besininden komşu primatların aldığı pay: yer maymunu .25; yer primatı (15-primat) RAK2, varsayılan .15 = .25 x yoksul mevsimde meyvenin yaklaşık payı .6 (VARSAYIM; kök kazamaz)"""
    u='ilik' if p=='i_' else 'serin';M=np.load(S+f'f{F}_{u}/maske3.npz');Y=np.load(S+f'f{F}_yayilim.npz');k='15-primat';i=np.abs(M['lat'][:,None]-la).argmin(0);j=np.abs(M['lon'][:,None]-lo).argmin(0)
    return .25+float(os.environ.get('RAK2',.15))*(np.unpackbits(Y[p+k])[:M['A'].size].reshape(M['A'].shape)[np.ix_(i,j)] if p+k in Y.files else 0)
def oku(u,S):
    e=np.load(S+f'f1_{u}/ortam.npz');la,lo=e['lat'],e['lon'];s=np.ix_((la<24)&(la>0),(lo>5)&(lo<25));X=np.load(S+'insan_sabit.npz')['dq'][s]>=.5
    q=lambda k:e[k][(slice(None),)+s].astype(float);bi=e['biom'][s].copy();Z=np.load(S+'insan/f1.npz');on='i_' if u=='ilik' else 'c_';M=np.load(S+f'f1_{u}/maske3.npz');LA,LO=la[la<24],lo
    yk=lambda ad:np.array(Z[ad])[np.ix_(np.abs(Z['lat'][:,None]-la[(la<24)&(la>0)]).argmin(0),np.abs(Z['lon'][:,None]-lo[(lo>5)&(lo<25)]).argmin(0))]
    return dict(P=q('P'),T=q('T'),bi=bi,kurak=e['kurak'][s],irmak=X,a=e['A'][s]*1000,kara=e['kara'][s],la=la[(la<24)&(la>0)],lo=lo[(lo>5)&(lo<25)],mA=yk(on+'A'),mC=yk(on+'C'))
if __name__=='__main__':
    S=os.environ['ATLAS_GECICI']+'/';ay=ayarla();a,b,s,r2,x,d=ay;print(f'ayar: d=exp({a:.2f})*x^{b:.2f}, sapma çarpanı {np.exp(s):.2f}, açıklanan {r2:.2f}')
    for (n,v),xx in zip(YER.items(),x):print(f'  {n:12s} yoksul mevsim {xx:.2f} gözlenen {v[4]:.2f} model {np.exp(a+b*np.log(xx)):.2f}')
    for u in sys.argv[1:] or ('ilik','serin'):
        o=oku(u,S);r=yog(**o,ay=ay);C=np.isin(o['bi'],(1,2,4))&(o['P'].sum(0)>=1100)&o['kara'];LO,LA=np.meshgrid(o['lo'],o['la']);kd=C&(LO>19.3)&(LA>8.4)&(LA<16.6);t=o['a'];A=o['mA']&o['kara'];o_=lambda m,z:float((t*z)[m].sum()/t[m].sum())
        yore={'güneydoğu':(17,20,2.5,7.7),'orta':(12,19.5,7.7,12),'kuzeydoğu':(19.5,23,9,16),'batı':(8,12,8,10.2)}
        print(u,'ATA alan',round(t[A].sum()),'nüfus bin',round(float((t*r['A'])[A].sum()),1),'yoğ',round(o_(A,r['A']),2),{n:(round(t[q].sum()),round(o_(q,r['A']),2)) for n,(w,z,g,h) in yore.items() for q in[A&(LO>w)&(LO<z)&(LA>g)&(LA<h)] if q.any()})
        print('   ırmak boyu',round(o_(A&o['irmak'],r['A']),2),'uzak',round(o_(A&~nd.binary_dilation(o['irmak'],iterations=2),r['A']),2),'biyom',{i:round(o_(A&(o['bi']==i),r['A']),2) for i in(2,3,16) if (A&(o['bi']==i)).any()},'en yoksul üç ayın başı',np.bincount(r['ay'][A],minlength=12))
        print('   ORMAN insansısı kuzeydoğu alan',round(t[kd].sum()),'nüfus bin',round(float((t*r['C'])[kd].sum()),1),'yoğ',round(o_(kd,r['C']),2))
        f=[(float((t*o_z)[A].sum()/t[A].sum())) for o_z in r['f']];print('   atanın yerinde aylık meyve',np.round(f,2),'kök',round(o_(A,r['u']),3))
