"""Bir yere tahıl getirebilen çevre, nehir taşımasıyla: python3 tarim_suyolu.py <tarim_yayil çıktısı> <çıktı.npz>. Ayar: UCUZ 5 (nehirde km, karadakinin kaçta biri; Roma fiyat fermanı, ORBIS: araba 0,035, nehir yukarı 0,0068, aşağı 0,0034 denarius/kg/km, yani 5 ile 10), QN 200 (m3/s), YOL 40 (kara km'si olarak menzil).
Çağlayan ve kış donu yok sayıldı (VARSAYIM). Çıktı: kara hücreleri arası seyrek matris; nüfusla çarpılınca menzildeki kişi."""
import os,sys,json,heapq,numpy as np;from scipy.sparse import csr_matrix,save_npz
E=lambda k,d:float(os.environ.get(k,d));U,QN,YOL=E('UCUZ',5),E('QN',200),E('YOL',40)
Z=np.load(sys.argv[1]);K,la,lo=Z['K'],Z['la'],Z['lo'];H,W=K.shape;cs=np.cos(np.radians(la));no=np.full((H,W),-1);no[K]=np.arange(K.sum());n=K.sum();e={}
def ekle(a,b,w):
    for p in((a,b),(b,a)):
        if w<e.get(p,1e9):e[p]=w
for a,b in((0,1),(1,0),(1,1),(1,-1)):
    i,j=np.mgrid[0:H-a,max(0,-b):W-max(0,b)];g=K[i,j]&K[i+a,j+b];i,j=i[g],j[g]
    for p,q,w in zip(no[i,j].tolist(),no[i+a,j+b].tolist(),(22.02*np.hypot(a,b*cs[i])).tolist()):ekle(p,q,w)
if U>1:
    for v in json.load(open(os.environ['ATLAS_REPO']+'/data/su.json'))['nehirler']:
        xy=np.cumsum(np.asarray(v['p'],float).reshape(-1,2),0)/100;Q=10**(np.asarray(v['q'],float)/10);son=-1;L=0
        for i in range(len(xy)):
            if i:L+=np.hypot((xy[i,0]-xy[i-1,0])*np.cos(np.radians(xy[i,1])),xy[i,1]-xy[i-1,1])*111.195
            if Q[min(i,len(Q)-1)]<QN:son=-1;continue
            r,c=int(round((la[0]-xy[i,1])/(la[0]-la[1]))),int(round((xy[i,0]-lo[0])/(lo[1]-lo[0])));h=no[r,c] if 0<=r<H and 0<=c<W else -1
            if h<0:continue
            if son>=0 and h!=son:ekle(son,int(h),L/U)
            if h!=son:son=int(h);L=0
kom=[[] for _ in range(n)]
for (p,q),w in e.items():
    if w<=YOL:kom[p].append((q,w))
R_,C_=[],[]
for s in range(n):
    d={s:0.};q=[(0.,s)]
    while q:
        u,i=heapq.heappop(q)
        if u>d[i]:continue
        for j,w in kom[i]:
            v=u+w
            if v<=YOL and v<d.get(j,1e9):d[j]=v;heapq.heappush(q,(v,j))
    C_+=d;R_.append(len(d))
save_npz(sys.argv[2],csr_matrix((np.ones(len(C_),np.float32),C_,np.r_[0,np.cumsum(R_)]),(n,n)))
