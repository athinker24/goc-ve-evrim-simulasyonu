"""Dağ engeli ve kara yoluyla halk bölüşümü, 22 km ızgara (tarim_yayil.py okur). Ayar: DAG (m, 3000): bundan yüksek yer geçilmez (sahibi: "geçilemez bir dağ sırası var"; sınır VARSAYIM).
Engel ince yükseltiden: 3,7 km hücrelerde DAG altı kalan parçalar; 22 km'lik iki komşu hücre ancak aralarında DAG altında kesintisiz bir parça varsa bağlı. Yol bedeli: 1.000 m altı 1, 2.000 m'de 2, 3.000 m'de 5; deniz 3 (VARSAYIM)."""
import os,heapq,numpy as np;from scipy import ndimage as nd
DAG=float(os.environ.get('DAG',3000));KM=22.02;C=6
O=np.load(os.environ['ATLAS_GECICI']+'/ortam.npz');h,w=(x//(2*3)*6 for x in O['Z'].shape);H,W=h//C,w//C
Z=O['Z'][:h,:w].astype(np.float32);kr=O['kara'][:h,:w].astype(bool);acik=~(kr&(Z>=DAG));la=O['lat'][:h].reshape(H,C).mean(1);z=np.where(kr,np.maximum(Z,0),0).reshape(H,C,W,C).mean((1,3))
def bagli():
    """komşu hücreler arası geçiş: iki hücrenin birleşik karesinde, ikisinin çekirdeğini DAG altından bağlayan parça"""
    o={};yuk=np.maximum(0,(~acik).reshape(H,C,W,C).sum((1,3)))
    suph=nd.maximum_filter(yuk,3)>0
    for a,b in((0,1),(1,0),(1,1),(1,-1)):
        g=np.ones((H,W),bool)
        for i,j in zip(*np.nonzero(suph)):
            x,y=i+a,j+b
            if not(0<=x<H and 0<=y<W):continue
            y0=min(j,y);P=acik[i*C:(x+1)*C,y0*C:(max(j,y)+1)*C];L,_=nd.label(P,np.ones((3,3)))
            p=L[:C,(j-y0)*C:(j-y0+1)*C];q=L[a*C:(a+1)*C,(y-y0)*C:(y-y0+1)*C]
            # her hücrenin en büyük DAG altı parçası
            f=lambda r:np.bincount(r[r>0]).argmax() if (r>0).sum()>=C*C//4 else -1
            u,v=f(p),f(q);g[i,j]=u>0 and u==v
        o[(a,b)]=g;s=np.zeros((H,W),bool);ii,jj=np.nonzero(g);k=(ii+a<H)&(jj+b>=0)&(jj+b<W);s[ii[k]+a,jj[k]+b]=True;o[(-a,-b)]=s
    return o
G=bagli();car=np.interp(z,[0,1000,2000,3000],[1,1,2,5])
def uzaklik(s,K,cs,deniz=3.):
    """s: [(i,j)] başlangıç; bütün hücrelere bedelli km"""
    d=np.full((H,W),np.inf);q=[]
    for p in s:d[p]=0;q.append((0.,*p))
    m=np.where(K,car,deniz)
    while q:
        u,i,j=heapq.heappop(q)
        if u>d[i,j]:continue
        for (a,b),g in G.items():
            x,y=i+a,j+b
            if 0<=x<H and 0<=y<W and g[i,j]:
                v=u+np.hypot(a,b*cs[i])*KM*(m[i,j]+m[x,y])/2
                if v<d[x,y]:d[x,y]=v;heapq.heappush(q,(v,x,y))
    return d
def bolusum(HM,K,la,lo):
    """halk no -> merkez; her hücre en yakın merkeze, dağdan dolaşarak. Merkez karaya ve dağ dışına çekilir."""
    cs=np.cos(np.radians(la));D=[]
    for x,y in HM.values():
        i,j=np.abs(la-y).argmin(),np.abs(lo-x).argmin();ii,jj=np.nonzero(K&(z<2000));k=np.hypot(ii-i,(jj-j)*cs[i]).argmin();D.append(uzaklik([(ii[k],jj[k])],K,cs))
    return np.stack(D)
