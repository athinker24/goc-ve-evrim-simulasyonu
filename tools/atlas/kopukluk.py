"""Kıta içi kopukluk: bir türün iki topluluğu faz boyunca ayrı mı? python3 tools/atlas/kopukluk.py 1 10 (ilk ve son faz)
Ölçüt: ılık ve serin uçta tutulan yerlerin birleşimi türün sıçrama mesafesiyle bile bağlanmıyor; iki uçta da en az 10 bin km2.
Son sütun iki topluluğu bağlayacak en küçük sıçrama (km). Tür sınırı 25 bin nesil; ayrım ancak sıçrama iki katına çıkınca da sürüyorsa sayılır (*)."""
import json,os,sys,numpy as np
from scipy import ndimage as nd
from multiprocessing import Pool
S=os.environ['ATLAS_GECICI']+'/';SP=json.load(open(os.environ.get('TUR_REPO','.')+'/data/species.json'));E8=np.ones((3,3))
sic=lambda d:30 if d<=3 else 75 if d<=6 else 150 if d<=9 else 300
def faz(f):
    Z=np.load(S+f'f{f}_yayilim.npz');M,C=(np.load(S+f'f{f}_{k}/maske3.npz') for k in('ilik','serin'));A=M['A']*1e3;la,lo=M['lat'],M['lon'];px=abs(la[1]-la[0])*111.2;ka=M['kara']|C['kara'];R=[]
    u=lambda k:np.unpackbits(Z[k])[:A.size].reshape(A.shape).astype(bool)
    for t in SP:
        if 'i_'+t not in Z.files:continue
        i,c=u('i_'+t),u('c_'+t);m=i|c;s=sic(SP[t]['d_skor']);it=max(1,round(s/px))
        lb,n=nd.label(nd.binary_dilation(m,E8,iterations=(it+1)//2,mask=ka|m),E8);lb=lb*m;a,b=(np.bincount(lb.ravel(),(A*q).ravel(),n+1) for q in(i,c));a[0]=b[0]=0
        J=[j for j in np.argsort(-a-b)[:6] if min(a[j],b[j])>=10]
        if len(J)<2:continue
        w=m.copy();G={};q=0
        while len(G)<len(J)-1 and q<60:
            q+=1;w=nd.binary_dilation(w,E8,mask=ka|m);l2,_=nd.label(w,E8);G.update({j:2*q*px for j in J[1:] if j not in G and l2[lb==j][0]==l2[lb==J[0]][0]})
        for j in J[1:]:
            y,x=np.where(lb==j);d=G.get(j,2*q*px);R.append((t,f,SP[t]['nesil_yil'],s,f'{a[j]:.0f}/{b[j]:.0f} @{la[y].mean():.0f},{lo[x].mean():.0f}',f'{d:.0f}'+('*' if d>=2*s else '')))
    return R
if __name__=='__main__':
    with Pool(3) as p:R=sum(p.map(faz,range(int(sys.argv[1]),int(sys.argv[2])+1),chunksize=1),[])
    print('tür, faz, nesil (yıl), sıçrama (km), küçük topluluk ılık/serin bin km2 @enlem,boylam, gereken sıçrama')
    for r in sorted(R):print(*r)
