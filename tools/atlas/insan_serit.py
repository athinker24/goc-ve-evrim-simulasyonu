"""Kuru şerit dere boyu ormanlarıyla kapanıyor mu: python3 insan_serit.py <ad>=<ortam.npz>:<dere.npz> ...
İki güney ormanı arasında aşılması gereken en büyük boşluk (km): yalnız orman; dere boyu ormanı basamak (qk eşiği, l/s); dere boyunca kesintisiz mi."""
import os,sys,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from insan_ayrilma import oku
from scipy import ndimage as nd;S=os.environ['ATLAS_GECICI']+'/'
def bosluk(M,K,gd,kd,km):
    u=nd.distance_transform_edt(~(M&K))*km
    for g in np.arange(0,160,km):
        l,_=nd.label((u<=g/2+.01)&K,np.ones((3,3)));a,b=(np.bincount(l[m]).argmax() for m in(gd,kd))
        if a==b and a:return round(float(g)),l==a
    return None,None
if __name__=='__main__':
    for q in sys.argv[1:]:
        ad,p=q.split('=');p,dp=p.split(':');d=oku(S+p);D=np.load(S+'insan/'+dp);s=np.ix_((D['la']<24)&(D['la']>0),(D['lo']>5)&(D['lo']<25));qk=D['qk'][s];LO,LA=np.meshgrid(d['lo'],d['la']);K,C,P=d['kara'],d['C'],d['Py'];gd=C&(LA<7)&(LO>16.5);kd=C&(LA>11.5)&(LA<15)&(LO>19.5)
        b0=bosluk(C,K,gd,kd,d['km'])[0];r={}
        for t in(.05,.2,1,5):r[int(t*1000)]=bosluk(C|((qk>=t)&(P>=700)),K,gd,kd,d['km'])[0]
        k=(LO>18.6)&(LO<19.7)&(LA>8.2)&(LA<9.1)&K;a=(k&~C);print(ad,'| yalnız orman',b0,'| dere ormanıyla, en kurak ay l/s eşiği',r,'| şerit: orman %',round(100*C[k].mean()),'kurak ay',round(float(d['ku'][a].mean()),1),'yağış',round(float(P[a].mean())),'dereli kare %',round(100*(qk[a]>=.05).mean()))
