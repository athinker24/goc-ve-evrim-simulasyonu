"""Yaşanır yerler arasındaki en küçük zorunlu adım: python3 insan_adim.py <ilik|serin>. insan_arazi.py'nin ağını kullanır.
Yağışlı mevsim ağında her parçadan yayılıp en küçük bağlayan ağaç kurulur; yoldaki en uzun adım bulunur (eğimle ağırlıklı km)."""
import os,sys,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from insan_arazi import *
from scipy.sparse.csgraph import minimum_spanning_tree,breadth_first_order
def adimlar(o,H,g,enaz=100):
    h,w=H.shape;lab,n=nd.label(H&g,np.ones((3,3)));al=np.bincount(lab.ravel())*o['km']**2;tut=al>=enaz;tut[0]=False;H=tut[lab];lab=np.where(H,lab,0)
    G=ag(o,g);D,pr,kay=dijkstra(G,directed=False,indices=np.flatnonzero(H),min_only=True,return_predecessors=True);L=np.where(kay>=0,lab.ravel()[kay],0);E=G.tocoo();a,b=L[E.row],L[E.col];m=(a!=b)&(a>0)&(b>0);x=D[E.row[m]]+D[E.col[m]]+E.data[m];a,b=a[m],b[m];q=a>b;a[q],b[q]=b[q],a[q]
    s=np.lexsort((x,b,a));a,b,x,i,j=a[s],b[s],x[s],E.row[m][s],E.col[m][s];ilk=np.r_[True,(a[1:]!=a[:-1])|(b[1:]!=b[:-1])];a,b,x,i,j=a[ilk],b[ilk],x[ilk],i[ilk],j[ilk]
    T=minimum_spanning_tree(coo_matrix((x,(a,b)),shape=(n+1,)*2).tocsr());yer={(min(p,r),max(p,r)):(k,l) for p,r,k,l in zip(a,b,i,j)};return lab,al,T+T.T,yer
if __name__=='__main__':
    S=os.environ['ATLAS_GECICI']+'/';u=sys.argv[1];o=oku(u,S);LO,LA=np.meshgrid(o['lo'],o['la']);w=LO.shape[1]
    for ad,H in(('savan ve su başı',o['A']),('orman da basamak',o['A']|(o['orman']&((o['d']<=10)|o['kurak'])))):
        lab,al,T,yer=adimlar(o,H,o['yas'])
        def pa(p):
            q=(lab>0);return lab.ravel()[int(np.where(q,(LO-p[0])**2+(LA-p[1])**2,9e9).argmin())]
        b=pa(YER['güneydoğu']);sira,pr=breadth_first_order(T,b,directed=False);en=np.zeros(T.shape[0])
        for k in sira[1:]:en[k]=max(en[pr[k]],T[pr[k],k])
        top=al[1:][np.unique(lab)[1:]-1].sum();print(u,ad,'| en uzun adım X km iken ulaşılan alan %:',{x:round(100*al[[k for k in sira if en[k]<=x]].sum()/top) for x in(10,20,30,40,50,75,100,150)})
        for n,p in list(YER.items())[1:]:
            k=pa(p);z=[]
            if k not in sira:print('   ',n,'bağlantısız');continue
            while k!=b:
                q=pr[k];c=yer[(min(q,k),max(q,k))][0];z.append((round(float(T[q,k])),round(float(LO.ravel()[c]),1),round(float(LA.ravel()[c]),1)));k=q
            print('   ',n,'adım sayısı',len(z),'en uzun üçü',sorted(z,reverse=True)[:3])
