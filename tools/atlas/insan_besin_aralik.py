"""insan_besin.py'nin belirsizliği: rastgele değişkenler ve yeniden seçilen şempanze yerleri. python3 insan_besin_aralik.py <ilik|serin> [deneme]. Yüzde 10, 50, 90 yazar."""
import os,sys,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from insan_besin import *
S=os.environ['ATLAS_GECICI']+'/';u=sys.argv[1];N=int(sys.argv[2]) if len(sys.argv)>2 else 300;o=oku(u,S);g=su_basi(o['irmak'],o['kurak']);LO,LA=np.meshgrid(o['lo'],o['la']);k=o['kara']
C=np.isin(o['bi'],(1,2,4))&(o['P'].sum(0)>=1100)&k&(LO>19.3)&(LA>8.4)&(LA<16.6);A=o['mA']&k;q=lambda m:dict(P=o['P'][:,m],T=o['T'][:,m],bi=o['bi'][m],kurak=o['kurak'][m],irmak=None,g=g[m]);a_,c_=q(A),q(C);tA,tC=o['a'][A],o['a'][C];R=np.random.default_rng(1);sa=[];K=[];kd=(LO[A]>19.5)&(LA[A]>9);gd=(LO[A]>17)&(LA[A]<7.7)
while len(sa)<N:
    v=dict(n=int(R.integers(2,5)),kap=R.uniform(100,200),gec=R.uniform(.3,.7));s=R.integers(0,len(YER),len(YER))
    if len(set(s))<5:continue
    ay=ayarla(**v,sec=s)
    if not 0<ay[1]<2:continue
    kok,ra=R.uniform(0,.3),R.uniform(0,.5);z=yog(**a_,ay=ay,kok=kok,rakip=ra,**v)['A'];y=yog(**c_,ay=ay,**v)['C'];K.append((kok,ra,v['kap'],ay[1]));sa.append(((z*tA).sum(),(y*tC).sum(),(z*tA)[kd].sum()/tA[kd].sum()/((z*tA)[gd].sum()/tA[gd].sum())))
sa=np.array(sa);K=np.array(K);p=lambda x:np.percentile(x,[10,50,90]);print(u,'ata bin',p(sa[:,0]).round(),'yoğ',p(sa[:,0]/tA.sum()).round(2),'orman insansısı bin',p(sa[:,1]).round(),'yoğ',p(sa[:,1]/tC.sum()).round(2),'kuzeydoğu/güneydoğu oranı',p(sa[:,2]).round(2),'\n  ata nüfusuyla ilişki kök, rakip, kova, üs',[round(float(np.corrcoef(K[:,i],np.log(sa[:,0]))[0,1]),2) for i in range(4)],'kök 0-0,1 / 0,2-0,3 ortanca',[round(float(np.median(sa[(K[:,0]>=l)&(K[:,0]<h),0]))) for l,h in((0,.1),(.2,.3))])
