"""Kuzey ile güney arasındaki çöl: python3 deniz_col.py <geçici dizin>. Yalnız kara ve nehir yolunun (2'nin kasabalarından 11'e, 3'ten 6'ya) çölden geçen kısmı; çöl kapalı sayılınca yol kalıyor mu. Çöl: Köppen BW (yağış, yıllık sıcaklık ve mevsimden; ortam.npz)."""
import os,sys,numpy as np;B=sys.argv[1];os.environ.update(YAYIL=B+'/k12.npz',DNZ='100000',KIYI='-99')
import son_ag as g;from scipy.sparse.csgraph import dijkstra
O=np.load(B+'/ortam.npz');T=O['T'].astype(np.float32);P=O['P'].astype(np.float32);k=O['kara'].astype(bool);py=P.sum(0);print('yağış toplam/Py oranı',float(np.median(py[k]/np.maximum(O['Py'][k],1))))
if np.median(py[k]/np.maximum(O['Py'][k],1))<.5:py=O['Py']
Ta=T.mean(0);yaz=np.r_[3:9];oy=P[yaz].sum(0)/np.maximum(P.sum(0),1e-6);es=10*(2*Ta+np.where(oy>=.7,28,np.where(oy<=.3,0,14)));BW=k&(py<es/2);BS=k&(py<es)&~BW;A=O['A'];la,lo=O['lat'],O['lon']
Y=np.load(B+'/k12.npz');ii=np.abs(Y['la'][:,None]-la).argmin(0);jj=np.abs(Y['lo'][:,None]-lo).argmin(0);h=Y['halk'][np.ix_(ii,jj)]
print('halk: çöl %, bozkır %',{x:(round(float(100*A[BW&(h==x)].sum()/A[k&(h==x)].sum())),round(float(100*A[BS&(h==x)].sum()/A[k&(h==x)].sum()))) for x in range(1,13)},'dünya',round(float(100*A[BW].sum()/A[k].sum())))
for y in range(8,46,3):m=k&(np.abs(la[:,None]-y)<1.5);print(y,'K kara içinde çöl: batı (25 B batısı) %%%.0f, doğu (0 D doğusu) %%%.0f'%tuple(100*A[m&BW&q].sum()/max(A[m&q].sum(),1e-9) for q in(lo<-25,lo>0)))
ki=(la[:,None]>29)&(la[:,None]<32)&(lo>-31)&(lo<-27)&k;print('kıstak çöl %%%.0f bozkır %%%.0f, yağış ortanca %.0f mm'%(100*BW[ki].mean(),100*BS[ki].mean(),np.median(py[ki])))
bw=BW[np.ix_(np.abs(la[:,None]-g.lat).argmin(0),np.abs(lo[:,None]-g.lon).argmin(0))].ravel()
C=np.load(B+'/kas_k.npz');K=np.flatnonzero(C['P']>=1500);hh,dg=C['h'][K],C['dg'][K];M=g.N+len(g._hc);hc=np.r_[np.arange(g.N),g._hc]
def yol(a,b,G,ad):
    s=dg[hh==a];t=dg[hh==b];d,o=dijkstra(G,directed=True,indices=s,return_predecessors=True);q=np.unravel_index(d[:,t].argmin(),(len(s),len(t)));v=d[q[0],t[q[1]]]
    if not np.isfinite(v):print(ad,a,b,'yol yok');return
    u=t[q[1]];r=[u]
    while o[q[0],u]>=0:u=o[q[0],u];r.append(u)
    c=hc[np.array(r)];x,y=g.lon[c%g.W],g.lat[c//g.W];l=np.r_[np.hypot(np.diff(x)*np.cos(np.radians(y[1:])),np.diff(y))*111.2,0];w=bw[c];nh=np.array(r)>=g.N
    e=0;m=0
    for i in range(len(c)):e=e+l[i] if w[i] and not nh[i] else 0;m=max(m,e)
    print(ad,a,b,'bedel %.0f, uzunluk %.0f km, çölde %.0f km, nehirsiz kesintisiz çöl %.0f km, %.0f D %.0f K -> %.0f D %.0f K'%(v,l.sum(),l[w].sum(),m,x[-1],y[-1],x[0],y[0]),'boylam uçları %.0f..%.0f'%(x.min(),x.max()))
G=g.graf();car=np.where(bw,g.car*3,g.car);G2=g.graf(car)
gk0=g.gk.copy();G3=g.graf(np.where(bw,g.car*1e4,g.car))
for a,b in((2,11),(2,10),(3,6)):
    yol(a,b,G,'olağan');yol(a,b,G2,'çöl 3 kat');yol(a,b,G3,'çöl kapalı gibi')
