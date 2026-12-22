import numpy as np,json
from scipy import ndimage as nd
S=__import__('os').environ['ATLAS_GECICI']+'/'
SP=json.load(open(__import__('os').environ['TUR_REPO']+'/data/species.json'))
O=json.load(open(S+'sonuc.json'));Z=np.load(S+'maske.npz');E=np.load(S+'ortam.npz')
A=E['A'];kara=E['kara'];parca=E['parca'];yan=Z['yan'];sh=A.shape
M={t:np.unpackbits(Z['m_'+t])[:A.size].reshape(sh).astype(bool) for t in SP}
m=lambda t:np.mean(SP[t]['kutle_kg']);kd=lambda t:SP[t]['kademe']
et=lambda t:'etobur' in kd(t) or kd(t)=='surungen'
ada=(yan==4)|((parca!=1)&kara)
def K(t):
    b=SP[t]['koken_bolge'];return ada if b==16 else ((yan==3)|(yan==4) if b>=11 else (yan>0)&(yan<=2))
grup=lambda t:'ada' if SP[t]['koken_bolge']==16 else('K' if SP[t]['koken_bolge']>=11 else 'B')
son={'16-C','11-E','13-C','11-D'}
kiyi={'pelagornis-b1','pelagornis-chilensis','dev-nehir-timsahi','halic-timsahi','vishnuonyx','11-E'} # yogunluk alanla olculmez
R={}
for t in SP:
    k,c=O[t]['kendi'],O[t]['karsi'];mv=1000 if m(t)>=50 else 500
    f=lambda x,e:x['enb']*1000>=e and (x['N']>=mv or t in kiyi)
    av=None
    if et(t) and m(t)>=21.5 and kd(t)!='surungen':
        u=np.zeros(sh,bool)
        for x in SP:
            if not et(x) and 'kus' not in kd(x) and grup(x)==grup(t) and m(x)>=.45*m(t): u|=M[x]
        own=M[t]&K(t);av=float(A[u&own].sum()/A[own].sum())
    s='yer' if f(k,50) else 'dar' if f(k,10) else 'karsi' if f(c,20) else 'yok'
    if av is not None and av<.5: s='av'
    R[t]=dict(s=s,av=av,kb=k['enb']*1000,kt=k['alan']*1000,cb=c['enb']*1000,ct=c['alan']*1000,N=k['N'],m=m(t),kad=kd(t),b=SP[t]['koken_bolge'],ad=SP[t]['ad'],son=t in son)
for s in('yer','dar','karsi','yok','av'):
    print(s,sum(r['s']==s for r in R.values()),[(t,round(r['kb']),round(r['cb']),r['av'] and round(r['av'],2)) for t,r in R.items() if r['s']==s and s!='yer'])
print({t:round(r['av'],2) for t,r in R.items() if r['av'] is not None})
# kistak gecisi: 4x kaba, 50 km genisleme
q={t:nd.binary_dilation(M[t][::4,::4],iterations=3) for t in SP};y=yan[::4,::4];lk=kara[::4,::4]
gec=[]
for t in SP:
    if grup(t)=='ada' or R[t]['cb']<50: continue
    L,n=nd.label(q[t]&lk,np.ones((3,3)));a=set(np.unique(L[(y>0)&(y<=2)&M[t][::4,::4]]));b=set(np.unique(L[(y==3)&M[t][::4,::4]]))
    if (a&b)-{0}: gec.append(t)
print('karsi yakada >=50 bin km2:',[sum(1 for t in SP if grup(t)==g and R[t]['cb']>=50) for g in'BK'],'kesintisiz baglanan',len(gec),gec)
json.dump(gec,open(S+'gec.json','w'))
# cakisma
def lonca(t):
    k=kd(t)
    if 'primat' in k:return 'primat'
    if 'kus' in k:return k
    return 'etobur' if et(t) else 'otobur' if 'otobur' in k else k
ts=[t for t in SP if not R[t]['son']];c=[]
for i,a in enumerate(ts):
    for b in ts[i+1:]:
        if lonca(a)==lonca(b) and max(m(a),m(b))/min(m(a),m(b))<1.6 and (SP[a].get('ata')!=b and SP[b].get('ata')!=a):
            o=A[M[a]&M[b]].sum()/min(A[M[a]].sum(),A[M[b]].sum())
            if o>.5:c.append((round(float(o),2),a,b,grup(a)+grup(b)))
c.sort(reverse=True);print(len(c));print(*c,sep='\n')
json.dump(R,open(S+'sinif.json','w'),ensure_ascii=False)
n=sum(M[t]&K(t) for t in SP).astype(np.uint8);print('0 tur alan',A[(n==0)&kara].sum(),np.percentile(n[kara],[5,25,50,75,95,100]));np.save(S+'zengin.npy',n)
bm=E['biom']
for i in range(1,18): print(i,'B',A[(bm==i)&(yan<=2)&(yan>0)].sum().round(2),'K',A[(bm==i)&(yan==3)].sum().round(2),'ada',A[(bm==i)&(yan==4)].sum().round(2))
