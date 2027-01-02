"""Denizden kazanç: python3 son_gemici.py <kasaba.npz> <çıktı.npz>. Yıllara göre kıyı kayığının kasabalara getirdiği ek gidiş geliş: P_i x toplam P_j (1/kayıkla bedel^2 - 1/karadan bedel^2)."""
import os,sys,numpy as np,subprocess
if len(sys.argv)==4:
    import son_ag as g;from scipy.sparse.csgraph import dijkstra
    C=np.load(sys.argv[1]);k=np.flatnonzero(C['P']>=1000);np.save(sys.argv[2],dijkstra(g.graf(),directed=True,indices=C['dg'][k])[:,C['dg'][k]].astype(np.float32));sys.exit()
C=np.load(sys.argv[1]);k=np.flatnonzero(C['P']>=1000);e=dict(os.environ);o=sys.argv[2]
ps=[subprocess.Popen([sys.executable,__file__,sys.argv[1],o+ad,'x'],env={**e,**v}) for ad,v in(('.d.npy',{'DNZ':'0.1'}),('.k.npy',{'DNZ':'100000','KIYI':'-99'}))];assert all(p.wait()==0 for p in ps)
Dd,Dk=np.load(o+'.d.npy'),np.load(o+'.k.npy');f=lambda D:np.where(np.isfinite(D)&(D>0),1/np.maximum(D,20)**2,0);E=np.maximum(f(Dd)-f(Dk),0);ys=list(range(5500,1999,-500));V=np.array([C[f'p{y}'][k]*(E@C[f'p{y}'][k]) for y in ys]);h,la,lo=C['h'][k],C['la'][k],C['lo'][k]
np.savez(o,k=k,V=V,ys=ys,h=h,la=la,lo=lo)
kum=np.cumsum(V,0)
for y,v in zip(ys,kum):print(y,'biriken, halk %',{x:round(100*v[h==x].sum()/v.sum()) for x in range(1,13) if v[h==x].sum()>.02*v.sum()},'en çok',[(round(float(lo[q]),1),round(float(la[q]),1),int(h[q])) for q in np.argsort(-v)[:3]])
