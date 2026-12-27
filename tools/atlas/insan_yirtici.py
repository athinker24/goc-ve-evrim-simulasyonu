"""Yırtıcı baskısı: python3 insan_yirtici.py <ilik|serin> [deneme]. Önce insan_besin.py. Belge insan-08-yirtici.md.
Yerde yılda ölüm payı (yırtıcıların toplamı) ile bedenin en çok artış hızı karşılaştırılır; besin tavanı insan_besin'den.
Besin ayarındaki şempanzeler zaten leoparla yaşadığından yalnız onlardan fazlası (TABAN üstü) düşülür."""
import os,sys,json,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from insan_besin import *
# yılda ölen pay, yırtıcı oradayken. A: ata, C: orman insansısı. Ölçek: Tai şempanzesi 0,055 (leopar), 24 maymun topluluğu ortanca 0,03
PAY={'A':{'megantereon':.03,'pachycrocuta':.015,'homotherium':.02,'huracan':.015,'protocyon':.007,'hyaenodon':.01,'pithecophaga':.006,'dev-asya-civeti':.003,'ada-timsahi':.005,'halic-timsahi':.005},'C':{'megantereon':.006,'huracan':.004,'pithecophaga':.012,'dev-asya-civeti':.004}}
# ölümün gece payı, VARSAYIM: pusucu kediler ve keseliler çoğu gece/alacakaranlık
GECE={'megantereon':.7,'15-G':.7,'14-D':.7,'pachycrocuta':.5,'homotherium':.3,'huracan':.7,'protocyon':.2,'pithecophaga':0,'14-G':0,'dev-asya-civeti':.5,'15-F':0,'ada-timsahi':.2,'halic-timsahi':.2,'hyaenodon':.5,'15-E':.5}
TABAN=.02                                        # ayar yerlerindeki şempanzelerin yırtıcı kaybı, VARSAYIM (0,01 ile 0,03 sınanır)
def artis(ilk=13,ara=4.5,yav=.7,er=.025,omur=40):
    """Euler-Lotka: yılda en çok artış. yav: ilk doğuma sağ kalan pay (yırtıcısız), er: erişkinin yıllık ölümü (yırtıcısız)"""
    x=np.arange(ilk,omur);l=yav*(1-er)**(x-ilk);f=lambda r:(np.exp(-r*x)*l*.5/ara).sum()-1;lo,hi=-.1,.2
    for _ in range(50):
        m=(lo+hi)/2;lo,hi=(m,hi) if f(m)>0 else (lo,m)
    return lo
def yer(u,tur,S):
    M=np.load(S+f'f1_{u}/maske3.npz');Y=np.load(S+'f1_yayilim.npz');on='i_' if u=='ilik' else 'c_';sh=M['A'].shape;k=np.ix_((M['lat']<24)&(M['lat']>0),(M['lon']>5)&(M['lon']<25))
    return {t:np.unpackbits(Y[on+t])[:M['A'].size].reshape(sh).astype(bool)[k] for t in PAY[tur] if on+t in Y.files},M['lat'][(M['lat']<24)&(M['lat']>0)],M['lon'][(M['lon']>5)&(M['lon']<25)],M['A'][k]*1000,M['kara'][k]
def denge(K,m,r,teta=2.,yil=3000,ad=10,gec=.02):
    """yayılmalı nüfus: her on yılda bireyin payı gec komşu yerlere, oranın besiniyle orantılı geçer (toplam korunur)"""
    N=K.copy();v=K>0;ks=np.ones((3,3));kom=np.maximum(nd.convolve(K,ks,mode='constant'),1e-9);k1=np.maximum(K,1e-9)
    for _ in range(yil//ad):
        N=N*np.exp(np.clip(ad*(r*(1-np.minimum(N/k1,3)**teta)-m),-2,2));N=np.where(v,(1-gec)*N+gec*K*nd.convolve(N/kom,ks,mode='constant'),0)
    return N
if __name__=='__main__':
    S=os.environ['ATLAS_GECICI']+'/';u=sys.argv[1];D=int(sys.argv[2]) if len(sys.argv)>2 else 200;rng=np.random.default_rng(2)
    print('artış %/yıl: ata',[round(100*artis(ara=a,yav=y,er=e),1) for a,y,e in((4.5,.7,.025),(4,.75,.02),(5,.65,.03))],'orman insansısı',round(100*artis(ilk=11,omur=35),1))
    o=oku(u,S);z=yog(**o,ay=ayarla());LO,LA=np.meshgrid(o['lo'],o['la']);Cm=np.isin(o['bi'],(1,2,4))&(o['P'].sum(0)>=1100)&o['kara']&(LO>19.3)&(LA>8.4)&(LA<16.6)
    for tur,mk,yo in(('A',o['mA']&o['kara'],z['A']),('C',Cm,z['C'])):
        T,la,lo,al,ka=yer(u,tur,S);iy=np.abs(o['la'][:,None]-la).argmin(1);ix=np.abs(o['lo'][:,None]-lo).argmin(1);I=(iy[:,None]*len(lo)+ix).ravel();top=np.bincount(I,(o['a']*yo*mk).ravel(),len(la)*len(lo)).reshape(al.shape) # birey, bin/kaba yer
        lo2,la2=np.meshgrid(lo,la);m0=sum(PAY[tur][t]*T[t] for t in T);c=top>0;W=top/top.sum();print(u,tur,'besin tavanı bin',round(top.sum(),1),'ölüm %/yıl ort',round(100*(m0*W).sum(),2),'yüzde 10/50/90',np.percentile(m0[c],[10,50,90]).round(3),{t:round(100*float((T[t]*W).sum())) for t in T})
        r0=artis() if tur=='A' else artis(ilk=11,omur=35);N=denge(top,np.maximum(m0-TABAN,0),r0);B={'güneydoğu':(17,20,2.5,7.7),'orta':(12,19.5,7.7,12),'kuzeydoğu':(19.5,23,9,16),'batı':(8,12,8,10.2)}
        print('   nüfus bin',round(N.sum(),1),'kalan pay',round(N.sum()/top.sum(),2),{n:(round(100*float((m0*top)[q].sum()/top[q].sum()),1),round(float(N[q].sum()/top[q].sum()),2)) for n,(a,b,d,e) in B.items() for q in[c&(lo2>a)&(lo2<b)&(la2>d)&(la2<e)] if q.any()})
        for kat in(.5,1,1.5,2,3):print('   ölüm x',kat,round(denge(top,np.maximum(kat*m0-TABAN,0),r0).sum()/top.sum(),2),end='')
        print();sn=[]
        while len(sn)<D:
            kat=np.exp(rng.normal(0,.5));tb=rng.uniform(.01,.03);r=artis(ilk=13 if tur=='A' else 11,omur=40 if tur=='A' else 35,ara=rng.uniform(4,5.5),yav=rng.uniform(.55,.75),er=rng.uniform(.02,.04))
            if r<.005:continue                       # bundan yavaş artan hayvan bugüne kalamaz
            pp=sum(PAY[tur][t]*np.exp(rng.normal(0,.4))*T[t] for t in T);sn.append(denge(top,np.maximum(kat*pp-tb,0),r,rng.uniform(1,4),gec=rng.uniform(.005,.05)).sum()/top.sum())
        print('   kalan pay yüzde 10/50/90',np.percentile(sn,[10,50,90]).round(2),'yarıdan az kalan deneme %',round(100*np.mean(np.array(sn)<.5)));np.savez_compressed(S+f'insan/yirtici_{u}_{tur}.npz',N=N,K=top,m=m0,la=la,lo=lo,al=al,kara=ka)
