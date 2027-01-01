"""Kasabalar arası yollar: python3 son_yol.py <son_kasaba çıktısı> <çıktı.npz>. Kasaba ALT (1500) kişi ve üstü; iki kasaba arası gidiş geliş P_i x P_j / bedel^US (US 2), bedel son_ag.py'den, en ucuz yol. TUR (3) tur: çok kullanılan kara yolu kolaylaşır (bedel x 0,6: atlasın yolsuz arazi çarpanının tersi), sonraki tur ona yaklaşır. UZAK (4000) bedel km'sinden uzağı yok. VARSAYIM."""
import os,sys,numpy as np,son_ag as g;from multiprocessing import Pool;from scipy.sparse.csgraph import dijkstra
E=lambda k,d:float(os.environ.get(k,d));ALT,US,TUR,UZAK=E('ALT',1500),E('US',2),int(E('TUR',3)),E('UZAK',4000)
Z=np.load(sys.argv[1]);k=np.flatnonzero(Z['P']>=ALT);P=Z['P'][k];dg=Z['dg'][k];n=len(k);M=g.N+len(g.h.nehir['hucre'])
def is_(a):
    d,o=dijkstra(G,directed=True,indices=dg[a],return_predecessors=True,limit=UZAK);u=d[dg];f=np.zeros(M);T=np.where(np.isfinite(u)&(u>0),P[a]*P/np.maximum(u,20)**US,0);np.add.at(f,dg,T)
    s=np.flatnonzero(np.isfinite(d));s=s[np.argsort(-d[s])];oo=o[s];F=f.tolist()
    for x,y in zip(s.tolist(),oo.tolist()):
        if y>=0 and F[x]:F[y]+=F[x]
    F=np.array(F);x=s[(F[s]>0)&(oo>=0)];return o[x].astype(np.int64)*M+x,F[x],u
if __name__=='__main__':
    car=g.car.copy()
    for t in range(TUR):
        G=g.graf(car)
        with Pool(3) as p:R=p.map(is_,range(n),chunksize=4)
        e,i=np.unique(np.concatenate([r[0] for r in R]),return_inverse=True);f=np.bincount(i,np.concatenate([r[1] for r in R]));a,b=e//M,e%M
        q=np.minimum(a,b)*M+np.maximum(a,b);q,i=np.unique(q,return_inverse=True);f=np.bincount(i,f);a,b=q//M,q%M
        kk=(a<g.N)&(b<g.N);kk[kk]&=g.gk[a[kk]]&g.gk[b[kk]];yk=np.zeros(M);np.maximum.at(yk,a[kk],f[kk]);np.maximum.at(yk,b[kk],f[kk]);es=np.quantile(f[kk],.5);car=np.where(yk[:g.N]>=es,g.car*.6,g.car);print('tur',t,'kasaba',n,'kara kenarı',kk.sum(),flush=True)
    hc=np.asarray(g.h.nehir['hucre']);c=lambda x:np.where(x<g.N,x,hc[np.maximum(x-g.N,0)]);ca,cb=c(a),c(b);xy=lambda x:(g.lon[x%g.W],g.lat[x//g.W]);(x1,y1),(x2,y2)=xy(ca),xy(cb);km=np.hypot((x1-x2)*np.cos(np.radians((y1+y2)/2)),y1-y2)*111.195
    tur=np.where(kk,0,np.where((a>=g.N)&(b>=g.N),1,2));np.savez_compressed(sys.argv[2],x1=x1,y1=y1,x2=x2,y2=y2,f=f,km=km,tur=tur,D=np.array([r[2] for r in R]),k=k)
    w=f*km
    for ad,z in(('kara',0),('nehir',1),('kıyı ve göl',2)):print(ad,'%.0f km, gidiş gelişin %%%.0f'%(km[tur==z].sum(),100*w[tur==z].sum()/w.sum()))
