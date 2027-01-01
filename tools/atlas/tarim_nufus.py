"""Saban, sulama ve nüfus: python3 tarim_nufus.py <tarim_yayil çıktısı> <çıktı.npz>. Ayar: DC .5, DS 4, DSU 150, DSR .5 (kişi/km2), SAB 3800 ve SET 4400 (yıl önce), SHIZ 3 (km/yıl), R .003.
Taşıma gücü (VARSAYIM; puanı 70 olan yerde, yöre ortalaması): çapa DC (Ren'de ilk çiftçiler 0,42 ile 0,6), saban ve gübre DS (Roma çağı Ren kırsalının en düşük tahmini 4; öbürleri 11 ile 26),
setli çeltik sabansız da DS, sürü DSR (Moğolistan 1950: 0,5), sulanan vadi toprağı DSU. Yerli avcı yoğunluğundan aşağı inmez. Saban Spirocerus'un vardığı yere gider, çekirdekten SHIZ ile; yağmur ormanında yok.
Sulama: çöl ve kurak kuşakta debisi 200 m3/s üstü nehrin iki yanında 2 km (2000 üstü 5 km) toprağın KUL kadarı (.1; HYDE'ın İÖ 2000 sulama alanı kara oranıyla 3.600 km2); puan atlasın sulamalı haritasından. Büyüme lojistik, hızı R."""
import os,sys,json,heapq,numpy as np;from PIL import Image
R_=os.environ['ATLAS_REPO'];E=lambda k,d:float(os.environ.get(k,d));DC,DS,DSU,DSR,SAB,SET,SH,R,KUL=E('DC',.5),E('DS',4),E('DSU',150),E('DSR',.5),E('SAB',3800),E('SET',4400),E('SHIZ',3),E('R',.003),E('KUL',.1)
Z=np.load(sys.argv[1]);K,la,lo,A,halk,bm=Z['K'],Z['la'],Z['lo'],Z['A']*1e3,Z['halk'],Z['bm'];H,W=K.shape;KM=22.02;cs=np.cos(np.radians(la))
ya=lambda t:np.where(t<=10000,10000-t,-1.);tar=ya(Z['tc']);sur=ya(Z['tp']);ilk=Z['ilk'];PA=['KB','GB','GO','GD']+(['KD'] if 'sKD' in Z else []);P=np.stack([Z['s'+p] for p in PA]);av=Z['yog']/100
pu=np.where(sur>=0,np.max([P[i] for i in range(len(PA)) if PA[i] in('KB','GD','KD')],0),P.max(0)) # zamanla en uygun ekin öğrenilir
# saban cephesi; çeki hayvanı Spirocerus ya da 7'nin mızrak boynuzlusu (VARSAYIM)
kay=tuple(np.argwhere((halk==6)&(tar>=8500)&(P[0]>=60))[len(np.argwhere((halk==6)&(tar>=8500)&(P[0]>=60)))//2]);d=np.full((H,W),np.inf);d[kay]=0;q=[(0,*kay)];yer=(tar>=0)|(sur>=0)
while q:
    u,i,j=heapq.heappop(q)
    if u>d[i,j]:continue
    for a in(-1,0,1):
        for c in(-1,0,1):
            x,y=i+a,j+c
            if(a or c) and 0<=x<H and 0<=y<W and K[x,y]:
                v=u+np.hypot(a,c*cs[i])*KM/(SH if yer[x,y] else SH/6)
                if v<d[x,y]:d[x,y]=v;heapq.heappush(q,(v,x,y))
sab=np.minimum(SAB-d,np.maximum(ya(Z['tKB']),ya(Z['tKD'])) if 'tKD' in Z else ya(Z['tKB']));sab=np.where((bm!=1)&K&np.isfinite(d),sab,-1)
ceo=(P[2]>=40)&(tar>=0);setli=np.where(ceo,np.minimum(SET,ya(Z['tGO'])),-1) # setli çeltik çeltiğin cephesiyle yayılır
# nehirler: karedeki uzunluk x genişlik
js=json.load(open(R_+'/data/su.json'));va=np.zeros((H,W));ad={};dl,dn=la[0]-la[1],lo[1]-lo[0];qm=np.zeros((H,W))
for n in js['nehirler']:
    xy=np.cumsum(np.asarray(n['p'],float).reshape(-1,2),0)/100;Q=10**(np.asarray(n['q'],float)/10)
    for i in range(len(xy)-1):
        if Q[i]<200:continue
        (x0,y0),(x1,y1)=xy[i],xy[i+1];x,y=(x0+x1)/2,(y0+y1)/2;L=np.hypot((x1-x0)*np.cos(np.radians(y)),y1-y0)*111.195;r,c=int(round((la[0]-y)/dl)),int(round((x-lo[0])/dn))
        if 0<=r<H and 0<=c<W:va[r,c]+=L*(4 if Q[i]<2000 else 10);qm[r,c]=max(qm[r,c],Q[i])
T=np.array(Image.open(R_+'/data/tarim_veri.png'))[:1018];k=json.load(open(R_+'/data/tarim.json'))['kesit'];ti=((k[3]-la)/(k[3]-k[1])*1018).astype(int).clip(0,1017);tj=((lo-k[0])/(k[2]-k[0])*T.shape[1]).astype(int).clip(0,T.shape[1]-1)
from scipy import ndimage as nd
sp=nd.maximum_filter(T[...,1]/2.5,5)[np.ix_(ti,tj)];kurak=K&(np.isin(bm,(10,13,14))|(sur>=0)|((tar<0)&(sur<0)&np.isin(bm,(9,10,11,13,14))))
va=np.where(kurak&(sp>=40),np.minimum(va,.5*A),0)*KUL
# sulama bilgisi: yakındaki çiftçi, kuzeybatıda tarımdan 2.600 yıl sonra (Yeryüzü: 10.600 -> 8.000)
ik=nd.distance_transform_edt(~yer,return_distances=True,return_indices=True);yk=np.where(ik[0]*KM<=300,np.maximum(tar,sur)[tuple(ik[1])],-1)
sut=np.where(va>0,np.minimum(6300,yk),-1)
def guc(y):
    c=(tar>=y)*DC*pu/70;s=((tar>=0)&(sab>=y)|(setli>=y))*DS*pu/70;h=(sur>=y)*(DSR+((sab>=y)&(pu>=40))*.1*DS*pu/70)
    return np.maximum(np.maximum(np.maximum(c,s*(tar>=y)),h),av)*A+(sut>=y)*(y<=6300)*va*DSU*sp/70
if __name__=='__main__':
    N=av*A;dt=50;son={}
    for y in range(10000,-1,-dt):
        C=guc(y);N=np.where(C>0,C/(1+(np.maximum(C/np.maximum(N,1e-9),1e-9)-1)*np.exp(-R*dt)),N)
        if y%1000==0:son[y]=N.copy()
    U=va*DSU*sp/70;hy=lambda y:np.exp(np.interp(y,[-10000,-5000,1,500,1000],np.log([4.4,19,232,253,323])))*A.sum()/1.3e8;print('kara milyon km2 %.1f'%(A.sum()/1e6))
    for y in sorted(son,reverse=True):
        n=son[y];t=(tar>=y);b_=t&((sab>=y)|(setli>=y));h=(sur>=y)&~t;print(f"{y:5d} yıl önce: {n.sum()/1e6:5.1f} milyon (HYDE, kara oranıyla {hy(1950-y-1700):.1f}) | tarlada %{100*n[t].sum()/n.sum():.0f} sürüde %{100*n[h].sum()/n.sum():.0f} | sabanlı ya da setli tarla %{100*A[b_].sum()/max(A[t].sum(),1):.0f} | halk (bin) "+' '.join(f'{x}:{n[halk==x].sum()/1e3:.0f}' for x in range(1,halk.max()+1)))
    print('sulanabilir vadi km2 %.0f, tam dolunca %.1f milyon kişi'%(va.sum(),U.sum()/1e6))
    L,m=nd.label(nd.binary_dilation(va>0,iterations=2))
    for i in np.argsort(-nd.sum(U,L,range(1,m+1)))[:9]+1:
        g=(L==i)&(va>0);w=U[g];a,b=np.nonzero(g);print('  vadi %.0f km2, %.0f bin kişi, merkez %.1f D %.1f K, halk %d, en erken %d, debi %d, puan %d'%(va[g].sum(),w.sum()/1e3,(lo[b]*w).sum()/w.sum(),(la[a]*w).sum()/w.sum(),np.bincount(halk[g]).argmax(),sut[g].max(),qm[g].max(),np.median(sp[g])))
    print('saban varış (tarla alanının yarısı, yıl önce):',{x:int(np.median(sab[q])) for x in range(1,halk.max()+1) for q in [(halk==x)&(tar>=0)&(bm!=1)] if q.any()})
    np.savez_compressed(sys.argv[2],**{f'n{y}':v.astype(np.float32) for y,v in son.items()},sab=sab,va=va,sut=sut,setli=setli,U=U,tar=tar,sur=sur,K=K,la=la,lo=lo,A=A,halk=halk)
