"""Merkezlerin birbirine kara yolu uzaklığı ve boğazın genişliği: python3 tarim_yol.py <tarim_yabani çıktısı>. Yol 8 yönlü, karadan; çöl ve dağ cezası yok, yani alt sınır."""
import numpy as np,tarim_yabani_kume as k;from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import dijkstra;from scipy import ndimage as nd
a=3;K=k.Z['kara'][::a,::a];la,lo=k.la[::a],k.lo[::a];km=k.km*a;N=-np.ones(K.shape,int);N[K]=np.arange(K.sum());r=[];c=[];d=[]
for di,dj in((0,1),(1,0),(1,1),(1,-1)):
    i,j=np.nonzero(K);i2,j2=i+di,j+dj;o=(i2<K.shape[0])&(j2>=0)&(j2<K.shape[1]);i,j,i2,j2=i[o],j[o],i2[o],j2[o];o=K[i2,j2];i,j,i2,j2=i[o],j[o],i2[o],j2[o]
    r+=list(N[i,j]);c+=list(N[i2,j2]);d+=list(np.hypot(di,dj*np.cos(np.radians(la[i])))*km)
G=coo_matrix((d,(r,c)),shape=(K.sum(),)*2).tocsr()
Q={'kuzeybatı':(-33,37),'güneybatı':(-28,8),'güney ortası':(-2,14),'güneydoğu':(12,12),'iç kuşak 8':(3,46),'dağların güneyi 7':(20,35),'batı cebi 5':(-40,30),'batı ormanı 10':(-26,47),'uzak kuzey 9':(12,57)}
def en(x,y):
    q=(np.meshgrid(lo,la)[0]-x)**2+(np.meshgrid(lo,la)[1]-y)**2;q[~K]=9e9;return N[np.unravel_index(q.argmin(),K.shape)]
n=[en(*v) for v in Q.values()];D=dijkstra(G,directed=False,indices=n[:4])
if __name__=='__main__':
    print(' '*14+' '.join(f'{x[:10]:>10s}' for x in Q))
    for a_,x in zip(Q,D):print(f'{a_:14s}'+' '.join(f'{x[m]:10.0f}' for m in n))
    LO,LA=np.meshgrid(k.lo,k.la);B=k.Z['kara'];kut=(LO>-3)&(LO<14)&(LA>4)&(LA<21)
    # bogaz: bati ve dogu kiyisi; bati = guney ortasindan karayla 6000 km'den yakin
    R=nd.zoom(np.where(K,0,0),1);F=np.full(K.shape,np.inf);F[K]=D[2];bati=(np.repeat(np.repeat(F,a,0),a,1)[:B.shape[0],:B.shape[1]]<6000)&B&kut;dogu=B&kut&~bati&(LO>3)
    L,m=nd.label(B&kut);dg=L==np.bincount(L[dogu]).argmax();u,ix=nd.distance_transform_edt(~bati,return_indices=True);u=np.where(dg,u,9e9);p=np.unravel_index(u.argmin(),u.shape);print('boğaz km %.0f'%(u.min()*k.km),'yer',LO[p].round(1),LA[p].round(1))
