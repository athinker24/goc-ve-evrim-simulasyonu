"""Faz 1 denetimi: av, çakışan çiftler, denizi aşabilenlerin karşı kıyıdaki yeri. faz_yayil.py çıktısını okur."""
import os,json,numpy as np
from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';SP=json.load(open(os.environ['TUR_REPO']+'/data/species.json'))
SP['synthetoceras']=dict(kademe='buyuk-otobur',kutle_kg=[300,400])
Z=np.load(S+'f1_yayilim.npz');O=json.load(open(S+'f1_yayilim.json'));I,C=np.load(S+'f1_ilik/maske3.npz'),np.load(S+'f1_serin/maske3.npz')
sh=tuple(Z['sh']);A=I['A']*1000;g=lambda k:np.unpackbits(Z[k])[:A.size].reshape(sh).astype(bool)
ts=[t for t in O if 'i_'+t in Z.files];Mi={t:g('i_'+t) for t in ts};Mc={t:g('c_'+t) for t in ts}
kg=lambda t:float(np.mean(SP[t]['kutle_kg']));kd=lambda t:SP[t]['kademe']
et=lambda t:'etobur' in kd(t) or kd(t)=='surungen'
print('AV: erişilen alanın avlı payı ilik/serin, birey sayısı (etobur biyokütlesi = otoburun binde 9u, alanın yüzde 60 otobur payı)')
for t in ts:
    if et(t) and kg(t)>=21.5 and kd(t)!='surungen':
        r=[]
        for M,D in((Mi,I),(Mc,C)):
            av=[x for x in ts if not et(x) and 'kus' not in kd(x) and O[x]['yer']==O[t]['yer'] and kg(x)>=.45*kg(t)]
            u=np.zeros(sh,bool)
            for x in av:u|=M[x]
            m=M[t]&u;r+=[A[m].sum()/A[M[t]].sum(),(D['BM']*A*1e3*m).sum()*.6*.009/kg(t)]
        best=sorted(((round(float(A[Mc[x]&Mc[t]].sum()/A[Mc[t]].sum()),2),x) for x in av),reverse=True)[:4]
        print('%-20s %4.0f kg avli %.2f/%.2f N %6.0f/%6.0f'%(t,kg(t),r[0],r[2],r[1],r[3]),best)
def lon(t):
    k=kd(t)
    return 'primat' if 'primat' in k else k if 'kus' in k else 'etobur' if et(t) else 'otobur'
print('CIFT: ortak alan / küçüğün alanı > %50, kütle farkı 1,6 kattan az')
c=[]
for i,a in enumerate(ts):
    for b in ts[i+1:]:
        if O[a]['yer']==O[b]['yer'] and lon(a)==lon(b) and max(kg(a),kg(b))/min(kg(a),kg(b))<1.6:
            o=[A[M[a]&M[b]].sum()/max(min(A[M[a]].sum(),A[M[b]].sum()),1e-9) for M in(Mi,Mc)]
            if max(o)>.5:c.append((round(float(o[0]),2),round(float(o[1]),2),a,b,round(float(A[Mc[a]].sum())),round(float(A[Mc[b]].sum()))))
print(*sorted(c,key=lambda x:-x[0]-x[1]),sep='\n')
from scipy.spatial import cKDTree
LO,LA=np.meshgrid(I['lon'],I['lat']);G=Z['gc'];xy=lambda m:np.c_[LA[m],LO[m]*np.cos(np.radians(10))]*111.2
print('DENIZ (serin uç): evden ara adaya, karşı kıtaya, adaya en kısa uzaklık (km) ve oradaki uygun alan (bin km2)')
for t in ['stegodon','15-primat-gece','halic-timsahi','leptoptilos','gyps-melitensis','dev-eagle-owl','pithecophaga','boynuzgaga','14-F','14-G','13-F','pelagornis-chilensis','pelagornis-b1','dev-kuzgun']:
    h=cKDTree(xy(Mc[t]));r=[]
    for ad,k in (('ara',5),('karsi',2 if O[t]['yer']=='bk' else 1),('ada',3)):
        u=C['m_'+t]&(G==k)&C['kara'];r.append((ad,round(float(h.query(xy(u))[0].min())) if u.any() else None,round(float(A[u].sum()))))
    print('%-22s'%t,O[t]['yer'],*r)
yan=np.where(G==1,1,np.where(G==2,3,0))
s=Mc['synthetoceras'];n=sum(Mc[t]&s for t in ts if lon(t)=='otobur' and kg(t)>=100 and t!='synthetoceras')
print('synthetoceras alanının baska buyuk otobursuz payi',A[s&(n==0)].sum()/A[s].sum())
for n_,D in(('ilik',I),('serin',C)):
    b=D['biom'];q=(yan<=2)&(yan>0)&D['kara'];print(n_,'BK milyon km2 tundra %.2f tayga %.2f serin karisik %.2f iliman %.2f bozkir %.2f soguk col %.2f'%tuple(A[q&(b==x)].sum()/1000 for x in(12,7,6,5,11,14)))
