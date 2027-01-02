"""Kıstaktaki kanal (sahibinin hikaye kararı): python3 deniz_kanal.py <yayil> <nüfus> <kasaba>. En alçak ve en kısa geçitler, tatlı su, yolculuk kazancı. Yükseklik 3,7 km'lik ızgaranın ortalaması."""
import os,sys,heapq,numpy as np
B=os.environ['ATLAS_GECICI'];O=np.load(B+'/ortam.npz');Q=np.load(B+'/icdeniz.npz')['f'];la,lo=O['lat'],O['lon'];i=np.flatnonzero((la>26.5)&(la<33.5));j=np.flatnonzero((lo>-35)&(lo<-21));s=np.ix_(i,j);q=Q[s];Z=np.maximum(O['Z'][s].astype(float),0);la,lo=la[i],lo[j];dy=abs(la[1]-la[0])*111.2;dx=(lo[1]-lo[0])*111.2*np.cos(np.radians(30));G=O['gol'][s].astype(bool)
print('hücre km %.2f %.2f'%(dy,dx),'göl hücresi',int(G.sum()))
def yol(der,ust=1e9):
    """der: kotun üstündeki her m^2 kazı ağırlığı; 0 ise en kısa."""
    c=np.full(q.shape,np.inf);o={};h=[]
    for a,b in np.argwhere(q==1):c[a,b]=0;heapq.heappush(h,(0.,a,b))
    while h:
        u,a,b=heapq.heappop(h)
        if u>c[a,b]:continue
        if q[a,b]==2:break
        for x in(-1,0,1):
            for y in(-1,0,1):
                m,n=a+x,b+y
                if (x or y) and 0<=m<q.shape[0] and 0<=n<q.shape[1] and q[m,n]!=1 and Z[m,n]<=ust:
                    k=np.hypot(x*dy,y*dx);v=u+k*(1+der*(Z[m,n]+8)**2/1000)
                    if v<c[m,n]:c[m,n]=v;o[m,n]=(a,b);heapq.heappush(h,(v,m,n))
    else:return None
    p=[(a,b)]
    while p[-1] in o:p.append(o[p[-1]])
    p=p[::-1];z=np.array([Z[t] for t in p]);km=sum(np.hypot((p[t+1][0]-p[t][0])*dy,(p[t+1][1]-p[t][1])*dx) for t in range(len(p)-1));return p,z,km
for ad,d,u in(('en kısa',0,1e9),('kazı az',1,1e9),('kazı çok az',20,1e9)):
    p,z,km=yol(d,u);print(ad,'%.0f km, en yüksek %.0f m, ortanca %.0f m'%(km,z.max(),np.median(z)),'iç deniz ucu %.1f D %.1f K, okyanus ucu %.1f D %.1f K'%(lo[p[0][1]],la[p[0][0]],lo[p[-1][1]],la[p[-1][0]]),'kot',z[::3].round().astype(int).tolist(),'yıllık yağış mm %.0f'%np.median([O['P'][:,i[a],j[b]].sum() for a,b in p]))
t=lo[:,None]
for u in(10,20,30,40,60,80,100,150,200):
    r=yol(0,u)
    if r:print('eşik kotu en çok %d m'%u,'%.0f km'%r[2]);break
a,b=p[0];a2,b2=p[-1]
A=[(la[a],lo[b]),(la[a2],lo[b2])]
import son_sefer as S
from scipy.sparse.csgraph import dijkstra
from scipy.sparse import coo_matrix
g,KR,h,W=S.g,S.KR,S.h,S.W
uc=[]
for (y,x),k in zip(A,(1,2)):
    c=np.argwhere(S.L==k);uc.append(int(c[np.hypot(g.lat[c[:,0]]-y,(g.lon[c[:,1]]-x)*.87).argmin()]@[W,1]))
def ay(m,kan):
    ac=(((h.bit2>>m)&1)==1)&g.deniz;s,t,k,y,_=KR.kenarlar(ac.reshape(S.H,W),h.lat,h.lon);v=KR.deniz_sure(s,t,k,y,h.u[m],h.v[m],h.cu[m],h.cv[m],h.deniz_ayar())
    if kan:s=np.r_[s,uc];t=np.r_[t,uc[::-1]];v=np.r_[v,2.,2.]
    l=[x[2] for x in S.LM];return dijkstra(KR.graf(s,t,v,S.N),directed=True,indices=l)[:,l]
M=(0,3,6,9);E=np.min([ay(m,0) for m in M],0);K=np.min([ay(m,1) for m in M],0)
ad=[f"{x[0]}{'i' if x[1]==1 else 'o'}" for x in S.LM];print('liman (i iç deniz, o okyanus) gün: önce, kanalla (2 gün geçiş)')
for a in range(len(ad)):
    for b in range(a+1,len(ad)):
        if E[a,b]-K[a,b]>5:print(ad[a],ad[b],'%.0f -> %.0f'%(E[a,b],K[a,b]))
