"""Deniz ucuzladıkça kasabalar arası gidiş geliş: DNZ=.1|.04|.02 ERZAK=300|3000 python3 deniz_gemi.py <geçici dizin>; yalnız kara: DNZ=100000 KIYI=-99."""
import os,sys,numpy as np;B=sys.argv[1];os.environ['YAYIL']=B+'/k12.npz'
import son_ag as g;from scipy.sparse.csgraph import dijkstra
C=np.load(B+'/kas_k.npz');k=np.flatnonzero(C['P']>=1500);P,h,dg=C['P'][k],C['h'][k],C['dg'][k];D=dijkstra(g.graf(),directed=True,indices=dg)[:,dg]
u=np.where(np.isfinite(D)&(D>0),np.outer(P,P)/np.maximum(D,20)**2,0);G=np.isin(h,(2,3));K=np.isin(h,(6,10,11));t=u.sum()
print(os.environ.get('DNZ','.1'),os.environ.get('ERZAK','300'),'kuzey güney payı %%%.1f'%(100*(u[np.ix_(G,K)].sum()+u[np.ix_(K,G)].sum())/t),'2-3 %%%.1f'%(100*2*u[np.ix_(h==2,h==3)].sum()/t),'kuzey üçlü arası %%%.1f'%(100*sum(2*u[np.ix_(h==a,h==b)].sum() for a,b in((6,10),(6,11),(10,11)))/t),'en yakın çift bedeli',{(a,b):round(float(D[np.ix_(h==a,h==b)].min())) for a,b in((2,11),(2,6),(3,6),(2,10),(2,7),(1,2),(1,7))},'ortanca',round(float(np.median(D[np.ix_(G,K)]))))
