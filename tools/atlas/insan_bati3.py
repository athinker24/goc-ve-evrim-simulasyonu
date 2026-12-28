"""Yontma karşı kıtada bulunursa nereye yayılır: python3 insan_bati3.py <dönem>. Önce insan_bati.py. Volkanik taşlı her topluluktan TASI (30) km taşımayla: taşlı yer, taşın TASI km çevresi. Çıktı insan/yontma_karsi<F>.npz (B_ilik, B_serin)."""
import os,sys,numpy as np;from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';F=sys.argv[1];TA=float(os.environ.get('TASI',30));Z=np.load(S+f'insan/yontma_bati{F}.npz');K=np.load(S+f'insan/kapi{F}_kurk.npz');X=np.load(S+'insan_sabit.npz');la,lo,kar=Z['la'],Z['lo'],Z['kar'];LO,LA=np.meshgrid(lo,la);km=(la[0]-la[1])*111.195;dt=nd.distance_transform_edt;O={}
for u,n in(('ilik','N'),('serin','N_ac')):
    g=np.load(S+f'f{F}_{u}/ortam.npz');s=np.ix_(np.abs(g['lat'][:,None]-la).argmin(0),np.abs(g['lon'][:,None]-lo).argmin(0));C=np.load(S+f'insan/gb/cakil_f{F}_{u}.npz')
    T,A,N=Z['T'+u],Z['A'+u],K[n];vol=((X['volk'][s]<=13)|(dt(~((X['cakil'][s]<=150)&(X['dq'][s]>0)))*km<=10)|(dt(~(C['vol']>=60))*km<=13))&A&kar
    d=dt(~(T&kar))*km;L,_=nd.label(Z['kara'+u]&(dt(~A)*km<=14.6)&(d<=TA),np.ones((3,3)));B=A&kar&(d<=TA);print(F,u,'volkanik taşlı ata bin',round(float(N[vol].sum()),1),'boylam',np.percentile(LO[vol],[5,50,95]).round(1),'enlem',np.percentile(LA[vol],[5,50,95]).round(1))
    c=np.bincount(L[vol],weights=N[vol],minlength=L.max()+1);c[0]=0
    for i in np.argsort(-c)[:4]:
        if c[i]:m=B&(L==i);print('   topluluk: volkanik',round(float(c[i]),1),'yontabilecek bin',round(float(N[m].sum()),1),'boylam',LO[m].min().round(1),LO[m].max().round(1),'enlem',LA[m].min().round(1),LA[m].max().round(1))
    O['B_'+u]=B&(L==c.argmax())
np.savez_compressed(S+f'insan/yontma_karsi{F}.npz',**O,la=la,lo=lo)
