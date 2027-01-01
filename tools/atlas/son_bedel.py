"""Çiftçiden pazara taşıma bedeli: python3 son_bedel.py <fazla.npz> <çıktı.npz> [parça/parça sayısı]. Kaynak ve aday: 2.000 yıl önce sürekli tarım yapılan 22 km'lik kareler; YOL (150) bedel km'sine kadar."""
import os,sys,numpy as np,son_ag as g;from scipy.sparse.csgraph import dijkstra
Z=np.load(sys.argv[1]);YOL=float(os.environ.get('YOL',150));k,m=map(int,(sys.argv[3] if len(sys.argv)>3 else '0/1').split('/'))
i,j=np.nonzero(Z['K']&(Z['s2000']>20));la,lo=Z['la'][i],Z['lo'][j];a=np.abs(g.lat[:,None]-la).argmin(0);b=np.abs(g.lon[:,None]-lo).argmin(0)
# en yakın geçilir kara hücresi
from scipy import ndimage as nd
ix=nd.distance_transform_edt(~g.gk.reshape(g.H,g.W),return_distances=False,return_indices=True);dg=ix[0][a,b]*g.W+ix[1][a,b];G=g.graf();r=np.arange(k,len(i),m);S,T,U=[],[],[]
for p in range(0,len(r),64):
    d=dijkstra(G,directed=True,indices=dg[r[p:p+64]],limit=YOL)[:,dg];x,y=np.nonzero(np.isfinite(d));S.append(r[p+x]);T.append(y);U.append(d[x,y].astype(np.float32))
np.savez(sys.argv[2],s=np.concatenate(S).astype(np.int32),t=np.concatenate(T).astype(np.int32),u=np.concatenate(U),i=i,j=j,dg=dg,n=len(i));print(k,len(i),sum(map(len,S)))
