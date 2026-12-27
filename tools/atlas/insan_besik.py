"""Beşik: A adayının uygun yerinde altı dönüşüm koşulundan en az dördünün, dönem 1 ile 7'nin 14 ucundan en az 11'inde birlikte sağlandığı yer. Önce insan_sinama.py."""
import os,sys,json,numpy as np
from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';M=np.load(S+'f1_ilik/maske3.npz');A=M['A']*1000;sh=A.shape;LO,LA=np.meshgrid(M['lon'],M['lat']);E8=np.ones((3,3));KO=['mozaik','kurak','les','tas','engebe','yangin']
ac=lambda q:np.unpackbits(q)[:A.size].reshape(sh).astype(bool)
U=[f'f{f}_{u}' for f in range(1,8) for u in('ilik','serin')];V=[np.load(f'{S}sinama/{u}'+os.environ.get('EK_AD','')+'.npz') for u in U]
def besik(aday,cik=None,en=4,pay=11):
    return sum(((sum(ac(z['k_'+k]).astype(int) for k in KO if k!=cik)>=en-(cik is not None))&ac(z['m_'+aday])).astype(int) for z in V)>=pay
def kume(m,n=5):
    L,_=nd.label(nd.binary_dilation(m,E8,iterations=2),E8);L[~m]=0;v=np.bincount(L.ravel(),A.ravel());v[0]=0
    return [(round(float(v[i]),1),round(float(np.average(LO[L==i],weights=A[L==i])),1),round(float(np.average(LA[L==i],weights=A[L==i])),1)) for i in np.argsort(-v)[:n] if v[i]>0]
if __name__=='__main__':
    # yöreler (boylam, enlem kutusu); her koşul sırayla çıkarılır, kalan beşin üçü aranır; YU: koşulun kaç uçta sağlanması gerektiği
    YO={'kuzeydoğu':(19.5,23,9,12),'güneydoğu':(17,20,5,7.7),'batı':(8,12,8,10.2),'orta':(12,19.5,7.7,12),'kuzey kıyı':(19.5,23,17,23)}
    kutu=lambda m:{n:round(float(A[m&(LO>a)&(LO<b)&(LA>c)&(LA<d)].sum()),1) for n,(a,b,c,d) in YO.items()}
    for a in'ABC':
        m=besik(a);print(a,'toplam',round(float(A[m].sum()),1),kume(m),kutu(m));np.save(f'{S}sinama/besik_{a}'+os.environ.get('EK_AD','')+'.npy',m)
        for c in KO:print('   çıkarılan',c.ljust(7),kutu(besik(a,c)))
    for en,py in((5,11),(4,14),(4,7),(3,11)):print('A en az',en,'koşul,',py,'uç',kutu(besik('A',None,en,py)))
