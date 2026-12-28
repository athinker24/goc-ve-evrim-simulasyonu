"""İnsansıların dönem yayılması, 3,3 km ızgara: FAZ=1 python3 insan_donem.py. Eski insan_yayil.py'nin yerine geçer; kurallar insan-07 ile insan-11.
Önce KITA=1 insan_dere.py. Dönem iki uç arasında 9 kez gidip gelir. Her yarım çevrimde: yer değişince ADIM km içindeki uygun yere çekilir, sonra HIZ km/yıl (eğim ve ormanla yavaşlar) yayılır.
Ata: sulu savan ve açık ağaçlıkta yaşar; ormandan geçer; başka yerde bir seferde en çok ADIM_A km. Orman insansısı: ormanda yaşar; dere boyu ormanından (GAL m3/s) geçer; açıkta en çok ADIM_C km.
Nüfus: besin tavanı (insan_besin) - yırtıcı (insan_yirtici); ENAZ bireyin altındaki kopuk topluluk söner. BAS: başka bir başlangıç dosyası (ör. d2). TABAN_EN: açılan deniz tabanının en çok derinliği, m (0: taban yok). SU: sudan uzaklık sınırlarının çarpanı (daha uzun bacak, az su kaybı). SOGUK_A, YAGIS_A: atanın dayandığı en soğuk ay (10 C) ve yıllık yağış (700 mm); ORMAN_A: savandan ormanın kaç km içinde yaşar (0); ORMAN_DISI: orman insansısının yerini veren dönem dosyası (ör. d10_deg), ata oraya yerleşmez; ACIK_BESIN: savanda besinin çarpanı (1); KOK: kökten yararlanma katı; KUTLE: ortalama kg (36); ET: avlanan et payı; GECE_C, GUN_C: gece ve gündüz ölüm çarpanı; ILK, ARA: atanın ilk doğum yaşı (13) ve doğum aralığı (4,5 yıl); ORMAN_RAK: atanın yeni girdiği ormanda (biyom 1, 4) başka hayvanların aldığı besin payı (0). Çıktı insan/d<FAZ><EK_AD>.npz/.json"""
import os,sys,json,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scipy import ndimage as nd
from scipy.sparse.csgraph import dijkstra,connected_components
import insan_arazi as ar,insan_besin as be,insan_yirtici as yi
v=lambda k,d:float(os.environ.get(k,d));S=os.environ['ATLAS_GECICI']+'/';F=int(os.environ.get('FAZ','1'));EK=os.environ.get('EK_AD','');DK=os.environ.get('DERE_EK','')
HIZ,EN,AA,AC,DE,GAL,OLUM=v('HIZ',.07),v('ENAZ',1000),v('ADIM_A',25),v('ADIM_C',5),v('DERE',.05),v('GAL',.2),v('OLUM',1);YARI=36700/2;GB=globals().get('GB',False);ADK=['ilik','serin'];E8=np.ones((3,3))
YO={'güneydoğu':(17,20,2.5,7.7),'orta':(12,19.5,7.7,12.8),'kuzeydoğu':(19.5,25,8.4,16.6),'batı':(5,12,7,12.8),'daha batı':(-20,5,-2,24),'kuzey (24 K üstü)':(-20,48,24,45)}
def oku(u):
    e=np.load(S+f'f{F}_{u}/ortam.npz');la,lo=e['lat'],e['lon'];a,b=((la<35)&(la>-2),(lo>-45)&(lo<16)) if GB else ((la<45)&(la>-2),(lo>-20)&(lo<48));s=np.ix_(a,b);X=np.load(S+'insan_sabit.npz');D=np.load(S+f'insan/{"gb" if GB else "kita"}/dere_f{F}_{u}{DK}.npz');q=lambda k:e[k][s];M=np.load(S+f'f{F}_{u}/maske3.npz');Y=np.load(S+f'f{F}_yayilim.npz');sh=M['A'].shape
    P=e['P'][(slice(None),)+s].astype(np.float32);T=e['T'][(slice(None),)+s].astype(np.float32);kara=q('kara');kara=kara&~(q('sahan')&(q('Z')<-v('TABAN_EN',999))) if 'sahan' in e.files else kara;bi=q('biom');ku=q('kurak');Tk=q('Tk');Py=q('Py');dq=X['dq'][s];km=(la[0]-la[1])*111.195
    ia,ib=np.minimum(np.flatnonzero(a)//3,sh[0]-1),np.minimum(np.flatnonzero(b)//3,sh[1]-1);kb=np.ix_(ia,ib);bk=np.isin(Y['gi' if u=='ilik' else 'gc'][kb],(1,2,5) if GB else (1,));bk=bk|(nd.binary_dilation(bk,E8,iterations=4)&kara) # büyük kıta; kaba kıyı payı
    d=nd.distance_transform_edt(~((dq>=.5)|q('gol')|(D['qk']>=DE)))*km;irm=dq>=300;orman=np.isin(bi,(1,2,4))&kara;yas=(P>=50).sum(0);ge=((d<=12.5*v('SU',1))|(ku<=4)|(yas>=2))&kara&~irm&(Tk>=v('SOGUK_G',4))&bk
    acik=np.isin(bi,(2,3,16))&(Tk>=v('SOGUK_A',10))&(Py>=v('YAGIS_A',700));A=(acik|(orman&(Tk>=v('SOGUK_A',10))&(nd.distance_transform_edt(~acik)*km<=v('ORMAN_A',0))))&((d<=10*v('SU',1))|(ku<=4))&ge;C=orman&(Tk>=8)&(Py>=1100)&kara&bk&~irm;z=be.yog(P,T,bi,ku,d<2,be.ayarla(),rakip=be.rakipler(S,F,'i_' if u=='ilik' else 'c_',la[a],lo[b]),kok=.15*v('KOK',1))
    if os.environ.get('ORMAN_DISI'): # orman insansısının yaşadığı ormana ata yerleşmez
        o_=np.load(S+f"insan/{os.environ['ORMAN_DISI']}.npz");i_=np.abs(o_['lat'][:,None]-la[a]).argmin(0);j_=np.abs(o_['lon'][:,None]-lo[b]).argmin(0);ic=(np.abs(o_['lat'][i_]-la[a])<.02)[:,None]&(np.abs(o_['lon'][j_]-lo[b])<.02)[None];A&=acik|~(o_['i_C' if u=='ilik' else 'c_C'][np.ix_(i_,j_)]&ic)
    z['A']=np.where(orman&~np.isin(bi,(2,)),z['A']*(1-v('ORMAN_RAK',0)),z['A'])
    z['A']=np.where(acik,z['A']*v('ACIK_BESIN',1),z['A']) # savanda besin çarpanı
    kf=(v('KUTLE',36)/36)**-.75;z['A']=z['A']*kf # iri beden çok yer
    if v('ET',0):z['A']=z['A']+M['BM'][kb]*.05*v('ET',0)*1500/(1400*365)*kf*np.where(orman&~acik,.3,1) # avlanan et: yılda ölen otobur etinin ET payı; kapalı ormanda üçte bir (VARSAYIM)
    c=np.exp(3.5*q('egim')/100)*np.where(orman,1.3,1.);on='i_' if u=='ilik' else 'c_';av={t:sum(p*np.unpackbits(Y[on+n])[:sh[0]*sh[1]].reshape(sh).astype(np.float32) for n,p in yi.PAY[t].items() if on+n in Y.files) for t in'AC'}
    return dict(la=la[a],lo=lo[b],km=km,c=c,al=q('A')*1000,kara=kara,bk=bk,uy=dict(A=A,C=C),gec=dict(A=(ge,orman&ge),C=(kara&bk&~irm&(Tk>=4),(D['qk']>=GAL)&(Py>=700)&kara)),yo=z,av=av,ia=ia,ib=ib,sh=sh)
for k_ in (() if GB else yi.PAY['A']):yi.PAY['A'][k_]*=yi.GECE[k_]*v('GECE_C',1)+(1-yi.GECE[k_])*v('GUN_C',1) # ateş ve iri beden: gece ve gündüz ölümünün çarpanı; karşı kıtada insan_kapi.py uygular
O={u:oku(u) for u in ADK};o=O['serin'];LO,LA=np.meshgrid(o['lo'],o['la']);kut=lambda n:(LO>YO[n][0])&(LO<YO[n][1])&(LA>YO[n][2])&(LA<YO[n][3])
def aga(u,t):
    """geçilir ağ: uygun yer + serbest geçit (orman ya da dere boyu) + bunlardan ADIM/2 km içi"""
    q=O[u];G,ser=q['gec'][t];ad=AA if t=='A' else AC;H=q['uy'][t];b=(H|ser)&G;R=G&(nd.distance_transform_edt(~b)*q['km']<=max(ad/2,1));return ar.ag(dict(km=q['km'],c=q['c']),R),R
def nufus(u,t,m,ol=OLUM):
    q=O[u];K=np.zeros(q['sh']);np.add.at(K,np.ix_(q['ia'],q['ib']),q['al']*q['yo'][t]*m);r=yi.artis(ilk=v('ILK',13),ara=v('ARA',4.5)) if t=='A' else yi.artis(ilk=11,omur=35);N=yi.denge(K,np.maximum(ol*q['av'][t]-yi.TABAN,0),r,yil=2000);pay=np.where(K>0,N/np.maximum(K,1e-9),0)[np.ix_(q['ia'],q['ib'])];return q['al']*q['yo'][t]*m*pay,K.sum() # bin birey, ince
R={};P={};bas={'A':'güneydoğu','C':'kuzeydoğu'}
for t in'AC':
    ag={u:aga(u,t) for u in ADK};ad=AA if t=='A' else AC
    if F==1:m=O['ilik']['uy'][t]&O['serin']['uy'][t]&kut(bas[t])
    else:m=np.load(S+'insan/'+os.environ.get('BAS',f'd{F-1}{os.environ.get("ONCE",EK)}')+'.npz')['c_'+t]
    P['b_'+t]=m.copy();ilk=np.full(m.shape,999.,np.float32);iz=[];sonan=[];once={}
    for s in range(18):
        u=ADK[s%2];q=O[u];G,Rm=ag[u];ka=nd.distance_transform_edt(~m)*q['km']<=ad+.1;kay=np.flatnonzero(ka&q['uy'][t]&Rm) # iklim dönünce çekilme
        if not kay.size:break
        D=dijkstra(G,directed=False,indices=kay,min_only=True,limit=HIZ*YARI).reshape(m.shape);m=np.isfinite(D)&q['uy'][t];y=m&(ilk>998);ilk[y]=(s*YARI+D[y]/HIZ)/1000
        lab=connected_components(G,directed=False)[1].reshape(m.shape);N,K=nufus(u,t,m);n=np.bincount(lab[m],N[m]*1000,lab.max()+1);az=m&(n[lab]<EN);m&=~az;sonan.append(round(float(q['al'][az].sum()),1));iz.append(round(float(q['al'][m].sum())))
        if u in once and (once[u]==m).all() and s%2==1 and iz[-2]==iz[-4 if len(iz)>3 else -2]:iz+=['aynı'];break
        once[u]=m.copy()
    r=dict(bas=round(float(o['al'][P['b_'+t]].sum()),1),iz=iz,az_topluluk=sonan[:6])
    for u in ADK:
        m=once[u];q=O[u];N,K=nufus(u,t,m);lab=connected_components(ag[u][0],directed=False)[1].reshape(m.shape);n=np.bincount(lab[m],N[m],lab.max()+1);a_=np.bincount(lab[m],q['al'][m],lab.max()+1);j=np.argsort(-n)[:5];uy=q['uy'][t]
        r[u]=dict(alan=round(float(q['al'][m].sum())),uygun=round(float(q['al'][uy].sum())),besin=round(float(K)),nufus=round(float(N[m].sum())),yer={k:(round(float(q['al'][m&kut(k)].sum())),round(float(N[m&kut(k)].sum())),round(float(q['al'][uy&kut(k)].sum()))) for k in YO},topluluk=[(round(float(a_[i])),round(float(n[i]),1),round(float(LO[m&(lab==i)].mean()),1),round(float(LA[m&(lab==i)].mean()),1)) for i in j if n[i]>0]);P[('i_' if u=='ilik' else 'c_')+t]=m;P[('Ni_' if u=='ilik' else 'Nc_')+t]=N.astype(np.float32)
    r['varis']={k:[round(float(x),1) for x in np.percentile(ilk[kut(k)&(ilk<998)],[0,50,90])] for k in YO if (kut(k)&(ilk<998)).any()};P['ilk_'+t]=ilk;R[t]=r
for u,p in(('ilik','i_'),('serin','c_')):
    x=P[p+'A'];y=P[p+'C'];R['ortak_'+u]=(round(float(O[u]['al'][x&y].sum())),round(float(O[u]['al'][x&(nd.distance_transform_edt(~y)*O[u]['km']<=10)].sum())))
if not EK:P.update(uy_A=O['serin']['uy']['A'],uy_C=O['serin']['uy']['C'],kara=o['kara'],bk=o['bk'])
np.savez_compressed(S+f'insan/d{F}{EK}.npz',**P,lon=o['lo'],lat=o['la']);json.dump(R,open(S+f'insan/d{F}{EK}.json','w'),ensure_ascii=False);print(EK,json.dumps(R,ensure_ascii=False) if not EK else {t:(R[t]['serin']['alan'],R[t]['serin']['nufus'],{k:x[:2] for k,x in R[t]['serin']['yer'].items() if x[0]},R[t]['varis'].get('kuzeydoğu' if t=='A' else 'güneydoğu')) for t in'AC'})
