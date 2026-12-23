"""Faz 1 yayılımı: iki iklim ucu 9 kez değişir; tür, uygun parçaya karadan en çok sıçrama uzaklığı kadar boşlukla geçer.
Sıçrama (km, VARSAYIM) D-skorundan: 0-3 30, 4-6 75, 7-9 150, 10+ 300. Başlangıç: türün iki uçta da uygun kalan en büyük parçası."""
import os,json,sys,numpy as np
from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';SP=json.load(open(os.environ['TUR_REPO']+'/data/species.json'))
I,C=np.load(S+'f1_ilik/maske3.npz'),np.load(S+'f1_serin/maske3.npz')
A=I['A']*1000;LO,LA=np.meshgrid(I['lon'],I['lat']);px=(I['lat'][0]-I['lat'][1])*111.2;E8=np.ones((3,3));yan=C['yan']
SP['synthetoceras']=dict(ad='Soğuk orman Synthetoceras\'ı',kademe='buyuk-otobur',kutle_kg=[300,400],nesil_yil=7,koken_bolge=1,ilk_faz=0,d_skor=6,e_skor=6)
KARSI={'prodolichotis','pelagornis-chilensis','dev-nehir-timsahi'}
yer=lambda t:'ada' if SP[t]['koken_bolge']==16 else 'gb' if SP[t]['koken_bolge']>=11 or t in KARSI else 'bk'
# yurt: ince ızgarada gerçekten bağlı kara. 1 büyük kıta, 2 güneybatı, 3 ada, 5 güney boğazındaki ara ada, 0 öbür adacıklar
def yurt(ad):
    E=np.load(S+f'f1_{ad}/ortam.npz');k,lo,la=E['kara']|E['gol'],E['lon'],E['lat'];kis=np.ix_((la>29.5)&(la<33),(lo>-31)&(lo<-26));k[kis]=False
    L,_=nd.label(k,E8);a=np.bincount(L.ravel(),E['A'].ravel());a[0]=0;o=np.argsort(-a)
    p=lambda x,y:L[np.abs(la-y).argmin(),np.abs(lo-x).argmin()]
    n={o[0]:1,o[1]:2,p(-10.7,31.5):3,p(6.9,9.6):5};print(ad,'bin km2',{v:round(float(a[q]*1000)) for q,v in n.items() if q})
    g=np.zeros(k.shape,np.uint8)
    for q,v in n.items():
        if q:g[L==q]=v
    return g[1:g.shape[0]//3*3:3,1:g.shape[1]//3*3:3]
gi,gc=yurt('ilik'),yurt('serin')
kod={'bk':1,'gb':2,'ada':3};sic=lambda d:30 if d<=3 else 75 if d<=6 else 150 if d<=9 else 300
out={};pay=dict(gi=gi,gc=gc)
for t,v in SP.items():
    if v['ilk_faz']>0: continue
    k=kod[yer(t)];i,c=I['m_'+t]&(gi==k)&I['kara'],C['m_'+t]&(gc==k)&C['kara'];it=max(1,round(sic(v['d_skor'])/px))
    kus='kus' in v['kademe']
    or_=i&c;base=or_ if A[or_].sum()>1 else (c if A[c].sum()>A[i].sum() else i)
    L,n=nd.label(nd.binary_dilation(base,E8,iterations=2),E8)
    if n==0: out[t]=dict(b=0);continue
    a=np.bincount(np.where(base,L,0).ravel(),A.ravel(),minlength=n+1);a[0]=0;o=base&(L==a.argmax());bas=o.copy()
    son=[]
    for s in range(18):
        m,g=(i,gi==k) if s%2==0 else (c,gc==k)
        r=nd.binary_dilation(o&g if (o&g).any() else o,E8,iterations=it,mask=None if kus else g|o)&m
        q,_=nd.label(m,E8);ok=np.unique(q[r]);ok=ok[ok>0];r=np.isin(q,ok)&m
        if not r.any(): son.append(0);break
        o=r;son.append(float(A[o].sum()))
        if s%2==0: oi=o
        else: oc=o
    dur=son[-1]>0
    s_=lambda x:float(A[x].sum())
    f=lambda x:(lambda l:np.sort(np.bincount(l[0].ravel(),A.ravel())[1:])[::-1][:3].round().tolist() if l[1] else [])(nd.label(nd.binary_dilation(x,E8),E8))
    out[t]=dict(b=s_(bas),i=s_(oi) if dur else 0,c=s_(oc) if dur else 0,ui=s_(i),uc=s_(c),ort=s_(i&c),iki=f(oi) if dur else [],serp=f(oc) if dur else [],yer=yer(t),kg=float(np.mean(v['kutle_kg'])))
    if dur: pay['i_'+t],pay['c_'+t],pay['b_'+t]=map(np.packbits,(oi,oc,bas))
json.dump(out,open(S+'f1_yayilim.json','w'),ensure_ascii=False);np.savez_compressed(S+'f1_yayilim.npz',sh=np.array(A.shape),**pay)
if __name__=='__main__':
    print('%-22s yer   kg | baslangic | ilik tuttu/uygun | serin tuttu/uygun | ortak'%'')
    for t,o in out.items():
        if 'i' in o:print('%-22s %-4s %6.0f | %5.0f | %5.0f/%5.0f | %5.0f/%5.0f | %5.0f'%(t,o['yer'],o['kg'],o['b'],o['i'],o['ui'],o['c'],o['uc'],o['ort']),o['iki'][:3])
        else:print(t,'YERSIZ')
