"""Yelkenli sefer süreleri, atlasın aylık rüzgârı, akıntısı ve buzuyla (uretim/ulasim/kural.py: CLIWOC jurnalleri): python3 son_sefer.py <yayil> <nüfus> <çıktı.npz>.
Liman: her halkın kıyıya 60 km'den yakın nüfusunun en yoğun olduğu kıyı hücresi (75 km yumuşatma); iki ayrı denizi olan halkta ikisi. Yalnız deniz, gece de yol alınır."""
import sys,os,numpy as np;os.environ.setdefault('YAYIL',sys.argv[1]);import son_ag as g;KR=g.KR;from scipy import ndimage as nd;from scipy.sparse.csgraph import dijkstra;from multiprocessing import Pool
h=g.h;H,W,N=g.H,g.W,g.N;D=g.deniz.reshape(H,W);km=13.9;Q=np.load(os.environ['ATLAS_GECICI']+'/icdeniz.npz');L=np.where(D,Q['f'][np.ix_(np.abs(Q['la'][:,None]-g.lat).argmin(0),np.abs(Q['lo'][:,None]-g.lon).argmin(0))],0) # 1 iç deniz, 2 okyanus (deniz_bogaz.py)
Y=np.load(sys.argv[1]);n=np.nan_to_num(np.load(sys.argv[2])['n2000']);P=np.zeros((H,W));i,j=np.nonzero(Y['K']);a=np.abs(g.lat[:,None]-Y['la'][i]).argmin(0);b=np.abs(g.lon[:,None]-Y['lo'][j]).argmin(0);np.add.at(P,(a,b),n[i,j])
HK=Y['halk'][np.ix_(np.abs(Y['la'][:,None]-g.lat).argmin(0),np.abs(Y['lo'][:,None]-g.lon).argmin(0))];ix=nd.distance_transform_edt(D,return_distances=False,return_indices=True);HK=HK[ix[0],ix[1]]
kiyi=D&nd.binary_dilation(~D,np.ones((3,3)))&(L>0);dk=nd.distance_transform_edt(~D)*km;Ps=nd.gaussian_filter(P*(dk<=60),75/km/2)
LM=[]
for x in range(1,13):
    for s in(1,2):
        m=kiyi&(HK==x)&(L==s)
        if m.any() and np.where(m,Ps,0).max()*(75/km)**2>=500:
            v=np.where(m,Ps,-1);q=np.unravel_index(v.argmax(),v.shape)
            LM.append((x,int(s),q[0]*W+q[1],round(float(Ps[q]*(75/km)**2)/1e3,1)))
off=nd.distance_transform_edt(D)*km
def ay(m):
    ac=(((h.bit2>>m)&1)==1)&g.deniz;s,t,k,y,_=KR.kenarlar(ac.reshape(H,W),h.lat,h.lon);G=KR.graf(s,t,KR.deniz_sure(s,t,k,y,h.u[m],h.v[m],h.cu[m],h.cv[m],h.deniz_ayar()),N);p=[l[2] for l in LM];return dijkstra(G,directed=True,indices=p)[:,p]
if __name__=='__main__':
    print('karadan en uzak deniz, km %.0f'%off[D].max())
    for l in LM:print('liman halk %d %s: %.1f D %.1f K, çevre %.0f bin'%(l[0],('','iç deniz','okyanus')[l[1]],g.lon[l[2]%W],g.lat[l[2]//W],l[3]))
    with Pool(3) as p:T=np.stack(p.map(ay,range(12)))
    np.savez(sys.argv[3],T=T,LM=np.array([l[:3] for l in LM]),off=off.astype(np.float32),D=D)
    hl=[l[0] for l in LM]
    print('gidiş gün: en iyi ay / en kötü ay (aynı denizde olan limanlar)')
    for a in range(len(LM)):
        for b in range(a+1,len(LM)):
            if LM[a][1]==LM[b][1] and a!=b:
                f=lambda q:'%.0f/%.0f (ay %d)'%(np.nanmin(q),np.nanmax(np.where(np.isfinite(q),q,np.nan)),q.argmin()+1);print(hl[a],hl[b],f(T[:,a,b]),'dönüş',f(T[:,b,a]),'kapalı ay',int((~np.isfinite(T[:,a,b])).sum()))
