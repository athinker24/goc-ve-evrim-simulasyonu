"""İnsanın ilk deniz geçişi nerede, ne kadar geniş: python3 insan_bogaz.py. Önce insan_dunya.py (DENIZ içinde 0). Karadan ulaşılan yer (SECIM=0 çıktısı _kara) ile ulaşılmayan yaşanır yer arası, 3,3 km ızgarada kıyıdan kıyıya deniz; bugün, ılık ve son buzul. Sonra karadan en kolay yol: iki yaşanır yer arası yaşanmaz karanın genişliği."""
import os,numpy as np;from scipy import ndimage as nd;from scipy.spatial import cKDTree
S=os.environ['ATLAS_GECICI']+'/';Z=np.load(S+'insan/dunya17_kara.npz');la,lo=Z['la'],Z['lo'];R=6371;o=np.deg2rad;kr=lambda a,b:np.c_[np.cos(o(a))*np.cos(o(b)),np.cos(o(a))*np.sin(o(b)),np.sin(o(a))];E8=np.ones((3,3))
for ad,f,y in(('bugün','f12_bugun','bugun'),('ılık','f12_ilik','bugun'),('son buzul −99 m','f10_serin','serin'),('derin buzul −119 m','f12_serin','serin')):
    e=np.load(S+f+'/ortam.npz');k=e['kara'];LA,LO=e['lat'],e['lon'];i=np.minimum(np.arange(len(LA))//3,len(la)-1);j=np.minimum(np.arange(len(LO))//3,len(lo)-1)
    m=(Z[y+'_yer'])[np.ix_(i,j)]&k;u=Z['uy_'+y][np.ix_(i,j)]&k&~nd.binary_dilation(m,E8,iterations=9);den=~k&~(e['gol']>0);L,n=nd.label(den,E8);b=np.bincount(L.ravel());b[0]=0;den=L==b.argmax()
    km=abs(LA[0]-LA[1])*111.195;kiy=k&nd.binary_dilation(den,E8);yak=lambda x:kiy&(nd.distance_transform_edt(~x)*km<=50)
    P,Q=np.argwhere(yak(m)),np.argwhere(yak(u));p,q=kr(LA[P[:,0]],LO[P[:,1]]),kr(LA[Q[:,0]],LO[Q[:,1]]);d,ix=cKDTree(p).query(q);d=2*R*np.arcsin(d/2);s=np.argsort(d);say=[];print(ad,'kıyı hücreleri',len(P),len(Q))
    for c in s:
        a,g=P[ix[c]],Q[c]
        ts=np.linspace(0,1,40);r_=np.round(a[0]+(g[0]-a[0])*ts).astype(int);c_=np.round(a[1]+(g[1]-a[1])*ts).astype(int);pay=den[r_,c_].mean()
        if pay<.5 or d[c]<4 or any(abs(LO[g[1]]-x)<4 and abs(LA[g[0]]-w)<4 for x,w in say):continue
        say.append((LO[g[1]],LA[g[0]]));print('   ',round(float(d[c]),1),'km:',LO[a[1]].round(1),LA[a[0]].round(1),'->',LO[g[1]].round(1),LA[g[0]].round(1),'deniz payı',round(float(pay),2),'en derin m',round(float(e['Z'][r_,c_][den[r_,c_]].min())),'su °C',round(float(np.nanmean(e['SST'][r_,c_][den[r_,c_]])),1))
        if len(say)>=5 or d[c]>120:break
