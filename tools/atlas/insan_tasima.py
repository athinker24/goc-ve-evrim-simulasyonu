"""Yontma, taş kaç km taşınırsa kuzeye ve batıya ulaşır: python3 insan_tasima.py <dönem>. Önce insan_donem.py, insan_cakil.py. Taşıma: iki komşu yurdun her birinin taşı getirdiği uzaklık; aşılan aralık bunun iki katı. Nüfus rekabetten önce, bin."""
import sys,numpy as np;from scipy import ndimage as nd;import os;S=os.environ['ATLAS_GECICI']+'/';E8=np.ones((3,3));F=int(sys.argv[1])
for u,p in(('ilik','i_'),('serin','c_')):
    Z=np.load(S+f'insan/d{F}.npz');la,lo=Z['lat'],Z['lon'];LO,LA=np.meshgrid(lo,la);X=np.load(S+'insan_sabit.npz');e=np.load(S+f'f{F}_{u}/ortam.npz');s=np.ix_((e['lat']<45)&(e['lat']>-2),(e['lon']>-20)&(e['lon']<48));C=np.load(S+f'insan/cakil_f{F}_{u}.npz');A=Z[p+'A'];CC=Z[p+'C'];k=e['kara'][s];N=Z['N'+p+'A']
    y=lambda m:nd.distance_transform_edt(~m)*3.67<=13
    vol=(X['volk'][s]<=13)|(nd.distance_transform_edt(~((X['cakil'][s]<=150)&(X['dq'][s]>0)))*3.67<=10)|y(C['vol']>=60);T=(vol|(X['kuv'][s]<=13)|y(C['kuv']>=60))&A
    d=nd.distance_transform_edt(~T)*3.67;ku=(LA>16.6)&(LO>19)
    print(F,u,'kuzey ata bin',round(float(N[ku].sum()),1),'taşlı',round(float(N[ku&T].sum()),1))
    for g in(14.6,):
        G=k&(nd.distance_transform_edt(~(A|CC))*3.67<=g);r=[]
        for ta in list(range(13,50,2))+[60,75,90,120]:
            L,_=nd.label(G&(d<=ta),E8);c=np.bincount(L[A&vol&(LO>19.5)&(LO<25)&(LA>8.4)&(LA<16.6)],minlength=L.max()+1);c[0]=0;B=T&(L==c.argmax());z=(round(float(N[B&ku].sum()),1),round(float(N[B&(LO<12)].sum()),1))
            if not r or r[-1][1:]!=z:r.append((ta,)+z)
        print('  geçit payı',g,'| (taşıma km, kuzeyde yontan, 12 D batısında yontan)',r)
