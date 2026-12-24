"""Faz denetimi (FAZ ortam değişkeni): av, çakışan çiftler, denizi aşabilenlerin karşı kıyıdaki yeri. faz_yayil.py çıktısını okur."""
import os,json,numpy as np
from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';SP=json.load(open(os.environ['TUR_REPO']+'/data/species.json'))
SP['synthetoceras']=dict(kademe='buyuk-otobur',kutle_kg=[300,400])
SP['ada-kaplumbagasi']=dict(kademe='surungen-otobur',kutle_kg=[120,180]);SP['ada-yilani']=dict(kademe='surungen',kutle_kg=[15,25])
F=f"f{os.environ.get('FAZ','1')}_";Z=np.load(S+F+'yayilim.npz');O=json.load(open(S+F+'yayilim.json'));I,C=np.load(S+F+'ilik/maske3.npz'),np.load(S+F+'serin/maske3.npz')
sh=tuple(Z['sh']);A=I['A']*1000;g=lambda k:np.unpackbits(Z[k])[:A.size].reshape(sh).astype(bool)
ts=[t for t in O if 'i_'+t in Z.files and '@' not in t];Mi={t:g('i_'+t) for t in ts};Mc={t:g('c_'+t) for t in ts}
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
    if t not in Mc or not Mc[t].any():continue
    h=cKDTree(xy(Mc[t]));r=[]
    for ad,k in (('ara',5),('karsi',2 if O[t]['yer']=='bk' else 1),('ada',3)):
        u=C['m_'+t]&(G==k)&C['kara'];r.append((ad,round(float(h.query(xy(u))[0].min())) if u.any() else None,round(float(A[u].sum()))))
    print('%-22s'%t,O[t]['yer'],*r)
yan=np.where(G==1,1,np.where(G==2,3,0))
s=Mc['synthetoceras'];n=sum(Mc[t]&s for t in ts if lon(t)=='otobur' and kg(t)>=100 and t!='synthetoceras')
print('synthetoceras alanının baska buyuk otobursuz payi',A[s&(n==0)].sum()/A[s].sum())
for n_,D in(('ilik',I),('serin',C)):
    b=D['biom'];q=(yan<=2)&(yan>0)&D['kara'];print(n_,'BK milyon km2 tundra %.2f tayga %.2f serin karisik %.2f iliman %.2f bozkir %.2f soguk col %.2f'%tuple(A[q&(b==x)].sum()/1000 for x in(12,7,6,5,11,14)))

# küçük memeli otobur yoğunluğu: su şevroteni 11 kg'da 7,7 birey/km2 (Dubost 1978), eğim -0,75 (Damuth 1981); küçük etobur 0,26 (fosa); kuş sayısı yazılmaz
print('KUCUK TOPLULUKLAR: serin/ilik birey < 3000')
for t in [t for t in O if 'i_'+t in Z.files]+['k_'+x[3:] for x in Z.files if x.startswith('ki_')]:
    kr=t.startswith('k_') and 'k'+'c_'+t[2:] in Z.files;t=t[2:] if kr else t;ek='k' if kr else ''
    b=t.split('@')[0];m=kg(b);n=[]
    for D,k in((C,ek+'c_'),(I,ek+'i_')):
        q=g(k+t);bb=(D['BM']*A*1e3*q).sum()
        n.append(A[q].sum()*1e3*(.26 if et(b) else 7.7*(m/11)**-.75) if m<21.5 else bb*.6*.009/m*(3 if kd(b)=='surungen' else 1) if et(b) else bb*.1/m)
    if min(n)<3000 and 'kus' not in kd(b):print('%-22s %5.0f kg'%(t,m),[round(x) for x in n],'alan',round(float(A[g(ek+'c_'+t)].sum())),round(float(A[g(ek+'i_'+t)].sum())))
if 'c_stegodon@gb' in Z.files:
    v=g('c_stegodon@gb');h=cKDTree(xy(v));u=C['m_stegodon']&(G==3)&C['kara'];d=np.hypot((LO+18.3)*.9,LA-26.3)*111.2
    print('stegodon gb -> ada: evden gecite %.0f, gecitten adada uygun yere %.0f km, alan %.0f'%(d[v].min(),d[u].min(),A[u].sum()))
    v=g('c_15-primat-gece@ara');u=C['m_15-primat-gece']&(G==1)&C['kara'];print('primat ara -> buyuk kita uygun yer %.0f km'%cKDTree(xy(v)).query(xy(u))[0].min())
    for x in('15-G','14-D','15-F'):print(x,'stegodon@gb ortak',round(float(A[g('c_'+x)&g('c_stegodon@gb')].sum()/A[g('c_'+x)].sum()),2))
# mangrov: ılık ve serin yerler arası uzaklık, büyük kıta
gi=Z['gi'];w,c=I['m_mangrov-chevrotain']&(gi==1)&I['kara'],C['m_mangrov-chevrotain']&(G==1)&C['kara']
L,n=nd.label(nd.binary_dilation(c,iterations=3));T=cKDTree(xy(w))
for l in range(1,n+1):
    q=c&(L==l)
    if A[q].sum()>1:
        dd,j=T.query(xy(q));p=np.argwhere(q)[dd.argmin()];r=np.hypot((LO-LO[tuple(p)])*.98,LA-LA[tuple(p)])*111.2<200
        print('mangrov parcasi serin %.0f bin km2'%A[q].sum(),'yer %.1f,%.1f'%(LO[tuple(p)],LA[tuple(p)]),'en yakin ilik yer %.0f km'%dd.min(),'200 km icinde ilik %.0f'%A[w&r].sum())

for x in() if 'c_stegodon@gb' not in Z.files else('14-B','15-D','14-H','15-C','stegodon@gb'):
    v=g('c_'+x);print(x,'alan %.0f'%A[v].sum(),'ortak:',{y:round(float(A[v&g('c_'+y)].sum()/A[v].sum()),2) for y in('14-B','15-D','14-H','15-C','stegodon@gb') if y!=x})
if 'c_stegodon@gb' in Z.files:v=g('c_15-primat-gece@ara');w=g('i_15-primat-gece@ara');print('ara ada primat birey 40/km2:',[round(float(A[q].sum()*4e4)) for q in(w,v)])

# Köprü Kıstağı'nın iki ucu: sıçrama mesafesi içinde bekleyen türler (alan iki uçtan birinde)
D_=json.load(open(os.environ['TUR_REPO']+'/data/species.json'))
for ad,lo0,la0,yk in(('kuzey ucu',-28.4,33.2,'bk'),('guney ucu',-28.4,29.3,'gb')):
    d=np.hypot((LO-lo0)*np.cos(np.radians(la0)),LA-la0)*111.2;u=[]
    for t in ts:
        if O[t]['yer']!=yk:continue
        x=[(d[g(k+t)].min() if g(k+t).any() else 9e3) for k in('c_','i_')];sk=D_.get(t,{}).get('d_skor',6);si=30 if sk<=3 else 75 if sk<=6 else 150 if sk<=9 else 300
        hk=2 if yk=='bk' else 1;h=C['m_'+t]&(G==hk)&C['kara']&(d<1500)
        if min(x)<=si+150:u.append((round(min(x)),si,t,'karsida 1500 km icinde uygun %.0f, en yakin %s km'%(A[h].sum(),round(float(d[h].min())) if h.any() else '-')))
    print(ad);[print('  ',*q) for q in sorted(u)]
