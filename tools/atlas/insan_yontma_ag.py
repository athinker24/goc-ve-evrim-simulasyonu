"""Doğudaki yontma ağı buzulda kopuyor mu: python3 insan_yontma_ag.py <dönemler>. Taşlı yerlerin toplamı ile kuzeydoğudan ulaşılanın farkı kopuk parçadır. Önce insan_donem.py, insan_cakil.py serin."""
import os,sys
import numpy as np;from scipy import ndimage as nd;S=os.environ['ATLAS_GECICI']+'/';dt=nd.distance_transform_edt;X=np.load(S+'insan_sabit.npz')
for F in map(int,sys.argv[1:]):
    e=np.load(S+f'f{F}_serin/ortam.npz');Z=np.load(S+f'insan/d{F}.npz');la,lo=Z['lat'],Z['lon'];LO,LA=np.meshgrid(lo,la);s=np.ix_((e['lat']<45)&(e['lat']>-2),(e['lon']>-20)&(e['lon']<48));km=(la[0]-la[1])*111.195;A,C,N=Z['c_A'],Z['c_C'],Z['Nc_A'];al=e['A'][s]*1000;Q=np.load(S+f'insan/cakil_f{F}_serin.npz');y=lambda m:dt(~m)*km<=13
    vk=(X['volk'][s]<=13)|(dt(~((X['cakil'][s]<=150)&(X['dq'][s]>0)))*km<=10);kaya=vk|(X['kuv'][s]<=13);ck=y(Q['vol']>=60)|y(Q['kuv']>=60);T=(kaya|ck)&A;E=LO>12
    G=e['kara'][s]&(dt(~(A|C))*km<=12)
    for ta in(20,30,40,50,60):
        L,_=nd.label(G&(dt(~T)*km<=ta),np.ones((3,3)));c=np.bincount(L[T&(vk)&(LO>19.5)&(LA>8.4)&(LA<16.6)],minlength=L.max()+1);c[0]=0;B=T&(L==c.argmax());print(F,'taşıma',ta,'yontan',round(float(N[B].sum()),1),'alan',round(float(al[B].sum())),end=' | ')
    w=T&E&(LA<16.6);print('\n   doğu ve orta: ata',round(float(N[A&E&(LA<16.6)].sum()),1),'taşlı',round(float(N[w].sum()),1),'alan',round(float(al[w].sum())),'yalnız çakılla',round(float(N[w&~kaya].sum()),1),'kaya',round(float(N[w&kaya].sum()),1))
