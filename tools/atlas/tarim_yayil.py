"""Tarımın yayılması: python3 tarim_yayil.py <tarim_ilkel çıktısı> <tarim_yabani çıktısı> <çıktı.npz>. Ayar: HIZ (km/yıl, 1), TEKNE (km, 60; 0 kapalı), ESIK (40), MU (.0005), SURU (km/yıl, 1), KENAR (km, 50), KAY (yıl, güneydoğunun başlangıcını öne alır), NEHIR (1), KUMDARI (yıl önce; 0 kapalı: 7'de beşinci merkez, tarim_kumdari.py çıktısı ve SOGUK=soğuk ekinlerin tarim_yabani çıktısı ister), H12 (on ikinci halkın merkezi: boylam,enlem), ENGEL (1: dağ sırası ne halk sınırında ne cephede aşılır, engel.py; 0 eski kuş uçuşu), KARA (1: halk sınırı denizi ancak halksız adaya aşar), BALIK (insan_nehir_balik.py CIK çıktısı; yerli nüfusu onunla). Halklar 11 (tarim-01..06 on halkla koşuldu).
Dört paketin cephesi 22 km ızgarada ayrı ayrı yürür. Geçim biçimini önce iklim ve bitki kuşağı belirler, ekin puanı onun içinde ikinci ölçüttür (VARSAYIM):
  sürü: bozkır biyomu, kurak iklimli (Köppen BS) her açık yer ve yılda 150 mm üstü yağan yarı çöl; yalnız sürü hayvanı olan paketle (kuzeybatı, güneydoğu).
  tarla: orman, savan, açık orman, maki; bir de bozkırın KENAR km'ye kadar ormana komşu, kurak olmayan kenarı. Puan >= ESIK/2; taygada >= ESIK.
  sürü hayvanı olmayan paket kurak yerde yalnız puan >= ESIK ise tarla açar. Tundra, buz, çöl ve geri kalan tayga: avcı toplayıcı.
Hız: tarla kuşağında HIZ (puan < ESIK ise yarısı), sürü kuşağında SURU km/yıl, uygun olmayan yerde 0,2; başka paketin yaşadığı yerden tam hızla geçer. Deniz: iki kıyı arası TEKNE km'ye kadar.
Soy: çiftçi payı F yol boyunca azalır, dF/ds = -MU x F x (yerli yoğunluk / 7,4) x (60 / puan). MU karışma hızı, seçilmiş orta değer (VARSAYIM)."""
import os,sys,re,ast,heapq,numpy as np;from scipy import ndimage as nd
E=lambda k,d:float(os.environ.get(k,d));HIZ,TEK,ESK,MU,KAY,SURU,KEN=E('HIZ',1),E('TEKNE',60),E('ESIK',40),E('MU',.0005),E('KAY',0),E('SURU',1),E('KENAR',50)
I,YB,CK=sys.argv[1:4];Z=np.load(I);Y=np.load(YB);kod=list(Z['kod']);b=2
def bl(x,f=np.mean):h,w=x.shape[0]//b*b,x.shape[1]//b*b;return f(x[:h,:w].reshape(h//b,b,w//b,b).astype(np.float32),(1,3))
K0=Z['K'];K=bl(K0)>=.5;la,lo=Z['lat'][::b][:K.shape[0]],Z['lon'][::b][:K.shape[1]];LO,LA=np.meshgrid(lo,la);KM=22.02
pu={k:bl(Z['puan'][i])/np.maximum(bl(K0),.01)*100*K for i,k in enumerate(kod)}
PK=[('KB',6,8600,'bugday arpa cavdar yulaf'),('GB',3,7000,'misir manyok'),('GO',2,5100,'celtik yam tpatates'),('GD',1,3600+KAY,'sorgum patates')]
KD=E('KUMDARI',0);PK+=[('KD',7,KD,'kumdari')] if KD else []
HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37,39),7:(20,35),8:(3,46),9:(12,57),10:(-26,47),11:(-9.5,45.5)}
if 'H12' in os.environ:HM[12]=tuple(float(x) for x in os.environ['H12'].split(','))
r=np.radians
halk=np.stack([np.sin(r(LA))*np.sin(r(y))+np.cos(r(LA))*np.cos(r(y))*np.cos(r(LO-x)) for x,y in HM.values()]).argmax(0)+1
ENG=E('ENGEL',0)
if ENG:
    import engel;assert engel.z.shape==K.shape and abs(engel.la-la).max()<.1;UZ=engel.bolusum(HM,K,la,lo);kay_h=UZ.argmin(0)+1 # kay_h: onaylı merkezlerin yurt sınırı
    if E('KARA',0): # KARA=1: kendi halkı olan kara parçası denizin öte yanındaki halka yazılmaz; halksız adalar en yakına
        L_,_=nd.label(K,np.ones((3,3)));mk=[L_[K&(u==u[K].min())][0] for u in UZ];print('merkezlerin kara parçası',dict(zip(HM,map(int,mk))))
        dolu=np.isin(L_,mk)
        for n_,u in enumerate(UZ):u[dolu&(L_!=mk[n_])]=np.inf
    halk=UZ.argmin(0)+1
    if E('KARA',0): # dağların içinde kapalı kalan hücre en yakın ulaşılan hücrenin halkına
        ul=K&np.isfinite(UZ.min(0));_e=nd.distance_transform_edt(~ul,return_distances=False,return_indices=True);halk=np.where(K&~ul,halk[tuple(_e)],halk);print('kapalı hücre',int((K&~ul).sum()))
    for halk in(kay_h,halk):halk[(halk==12)&(LO>33)&(LA<np.interp(LO,[33,36,39.4,44],[39.8,41.4,42,42]))]=7 # tasarım: 7 ile 12'nin sınırı sıranın kendisi, uçtaki geçitten denize kadar
if not ENG:kay_h=halk
yi=np.abs(Y['lat'][:,None]-la).argmin(0);yj=np.abs(Y['lon'][:,None]-lo).argmin(0)
D=np.load('veri-donem/insan/d17-dunya.npz');di=np.abs(D['lat'][:,None]-la).argmin(0);dj=np.abs(D['lon'][:,None]-lo).argmin(0);V=(np.load(os.environ['BALIK'])['bin_birey'] if 'BALIK' in os.environ else D['bin_birey']).astype(float);V/=(np.cos(r(D['lat']))[:,None]*(.0989737*111.195)**2/1e5)
yog=nd.uniform_filter(V,3)[np.ix_(di,dj)]*K;yog[yog<.01]=0 # kisi/100km2
S={p:np.max([pu[e] for e in es.split()],0) for p,_,_,es in PK}
sys.path.insert(0,os.environ['ATLAS_REPO']+'/uretim/iklim/motor');import koppen
B=np.load(os.environ['ATLAS_GECICI']+'/ortam.npz');bi=np.abs(B['lat'][:,None]-la).argmin(0);bj=np.abs(B['lon'][:,None]-lo).argmin(0);bm=B['biom'];ix=nd.distance_transform_edt(bm==0,return_distances=False,return_indices=True);bm=bm[tuple(ix)][np.ix_(bi,bj)]
Ta=B['T'][:,bi][:,:,bj].astype(float);Pa=B['P'][:,bi][:,:,bj].astype(float);kp=np.array([koppen.CODES.get(x,'') for x in range(31)])[koppen.classify(Ta,Pa)];Py=Pa.sum(0)
BS=np.char.startswith(kp,'BS');BW=np.char.startswith(kp,'BW');orman=np.isin(bm,(1,2,4,5,6,7,16))&K
acik=np.isin(bm,(3,9,10,11,14,17));yakin=nd.distance_transform_edt(~orman)*KM<=KEN
suru=K&((bm==11)|(acik&BS)|(np.isin(bm,(10,14))&BW&(Py>=150)))&~((bm==11)&~BS&~BW&yakin)&(yog>0)
tarlak=K&~suru&~BW&np.isin(bm,(1,2,3,4,5,6,9,10,11,16,17))
SP=[p for p,*_ in PK if p in('KB','GD','KD')] # sürü hayvanı olan takımlar
def uygun(p):
    """paketin tarla açtığı yer, sürü güttüğü yer"""
    t=(tarlak&(S[p]>=ESK/2))|(K&(bm==7)&(S[p]>=ESK))
    return (t,suru) if p in SP else (t|(suru&(S[p]>=ESK)),np.zeros_like(K))
den=~K&(nd.distance_transform_edt(~K)*KM<=max(TEK/2,0)) if TEK else np.zeros(K.shape,bool)
if TEK:
    # yalniz iki kiyi arasi TEKNE km'den dar su: kapama islemi
    den=nd.binary_closing(np.pad(K,4),structure=np.hypot(*np.mgrid[-2:3,-2:3])*KM<=TEK/2+KM/2)[4:-4,4:-4]&~K
elif True: K=K&~((abs(LO-7.3)<1.3)&(LA>8)&(LA<11.5)&(nd.uniform_filter(K.astype(float),3)<1)) # bogaz kapali kalsin
H,W=K.shape;komsu=[(i,j,np.hypot(i,j)) for i in(-1,0,1) for j in(-1,0,1) if i or j];cs=np.cos(r(la))
NEH=E('NEHIR',1);neh=np.zeros((H,W),bool) # NEHIR: 200 m3/s üstü nehir boyunca hız çarpanı (sınama; LBK Tuna ve Ren'de ~4)
if NEH>1:
    import json
    for n in json.load(open(os.environ['ATLAS_REPO']+'/data/su.json'))['nehirler']:
        xy=np.cumsum(np.asarray(n['p'],float).reshape(-1,2),0)/100;g=10**(np.asarray(n['q'],float)/10)>=200;m=min(len(xy),len(g));xy=xy[:m][g[:m]];ri=np.round((la[0]-xy[:,1])/(la[0]-la[1])).astype(int).clip(0,H-1);ci=np.round((xy[:,0]-lo[0])/(lo[1]-lo[0])).astype(int).clip(0,W-1);neh[ri,ci]=True
def cephe(p,t0,src,oteki):
    """t: varış; F: çiftçi soyu"""
    t=np.full((H,W),np.inf);F=np.zeros((H,W));bit=np.zeros((H,W),bool);h=[];s=S[p];tr,sr=uygun(p)
    for i,j in zip(*np.nonzero(src)):t[i,j]=t0;F[i,j]=1;h.append((t0,i,j))
    heapq.heapify(h)
    while h:
        u,i,j=heapq.heappop(h)
        if bit[i,j]:continue
        bit[i,j]=True
        for a,c,_ in komsu:
            x,y=i+a,j+c
            if not(0<=x<H and 0<=y<W) or bit[x,y] or not(K[x,y] or den[x,y]) or (ENG and not engel.G[a,c][i,j]):continue
            d=np.hypot(a,c*cs[i])*KM;q=s[x,y]
            d/=NEH if neh[i,j] and neh[x,y] else 1;iy=den[x,y] or sr[x,y] or (tr[x,y] and q>=ESK);v=u+d/(SURU if sr[x,y] else HIZ*(1 if iy else .5 if tr[x,y] else .2))
            if K[x,y] and not iy:v=min(v,max(u,oteki[x,y])+d/HIZ)
            if v<t[x,y]:
                t[x,y]=v;F[x,y]=F[i,j]*np.exp(-MU*np.hypot(a,c*cs[i])*KM*yog[x,y]/7.4*60/max(q,20)) if K[x,y] else F[i,j];heapq.heappush(h,(v,x,y))
    return t,F
YU={h:es for _,h,_,es in ast.literal_eval(re.search(r'^YURT=(\[.*?\])$',open(os.path.dirname(os.path.abspath(__file__))+'/tarim_yabani_ciz.py').read(),re.M|re.S)[1])} # 3. adımın onaylı yurtları: en az iki ekin bir arada
src={p:K&(kay_h==h)&(sum(Y[e][np.ix_(yi,yj)].astype(int) for e in YU[h].split())>=2)&(S[p]>=ESK) for p,h,_,_ in PK if p!='KD'}
if KD: # kum darısı: yabani bittiği, puanı ESIK üstü, yerlisi dünya ortalamasından (7,4) sık yer; yurt 7 ve doğusu
    YK=np.load(os.environ['SOGUK']);src['KD']=K&np.isin(kay_h,(7,12))&YK['kumdari'][np.ix_(yi,yj)].astype(bool)&(S['KD']>=ESK)&(yog>=7.4)
    for k in(7,12):print('kum darısı kaynağı halk',k,int((src['KD']&(halk==k)).sum()),'hücre')
    if ENG:src['KD']&=kay_h==7 # tek merkez: sıranın güneyi
if E('BOS',0): # sınama, varsayılan kapalı: tek merkez: her paketin en büyük öbeği; öbek içi boşluk en çok BOS km
    BOS=E('BOS',0)
    for p in src:
        L_,m_=nd.label(nd.distance_transform_edt(~src[p])*KM<=BOS/2,np.ones((3,3)));say=np.bincount(L_[src[p]],minlength=m_+1);sira=np.argsort(-say)
        print('merkez öbekleri',p,[(int(say[q]),'%.1f D %.1f K'%(LO[src[p]&(L_==q)].mean(),LA[src[p]&(L_==q)].mean())) for q in sira if say[q]]);src[p]&=L_==sira[0]
if __name__=='__main__':
    TT={p:np.full((H,W),np.inf) for p,*_ in PK};FF={}
    for tur in range(3):
        yeni={}
        for p,h,t0,_ in PK:
            ot=np.min([np.where(uygun(q)[0]|uygun(q)[1],TT[q],np.inf) for q,*_ in PK if q!=p],0);yeni[p],FF[p]=cephe(p,10000-t0,src[p],ot)
        TT=yeni
    U=np.stack([np.where(uygun(p)[0],TT[p],np.inf) for p,*_ in PK]);ilk=U.argmin(0);tc=U.min(0);F=np.take_along_axis(np.stack([FF[p] for p,*_ in PK]),ilk[None],0)[0]
    V=np.stack([np.where(suru,TT[p],np.inf) for p in SP]);tp=V.min(0) # sürü kuşağı; tarla sayılmaz
    tc=np.where(np.isfinite(tp)&(tp<=10000),np.inf,tc);A=cs[:,None]*KM*KM/1e3*K
    np.savez_compressed(CK,tc=tc,ilk=ilk,F=np.where(tp<=10000,np.take_along_axis(np.stack([FF[p] for p in SP]),V.argmin(0)[None],0)[0],F),tp=tp,bm=bm,K=K,la=la,lo=lo,halk=halk,A=A,yog=yog,**{'t'+p:TT[p] for p in TT},**{'s'+p:S[p] for p in S})
    once=lambda x:10000-x
    print('kaynak hücre',{p:int(v.sum()) for p,v in src.items()})
    for y in(8000,7000,6000,5000,4000,3000,2000,1000,0):print(f'{y} yıl önce: tarım yapılan yer %{100*A[tc<=once(y)].sum()/A.sum():.0f} karanın, sürü %{100*A[tp<=once(y)].sum()/A.sum():.0f}; paket '+' '.join(f"{PK[q][0]}:{A[(tc<=once(y))&(ilk==q)].sum()/1e3:.1f}" for q in range(len(PK))))
    tu=np.minimum(tc,tp);bil=np.where(tp<=10000,np.array([[q[0] for q in PK].index(p) for p in SP])[V.argmin(0)],ilk);FS=np.where(tp<=10000,np.take_along_axis(np.stack([FF[p] for p in SP]),V.argmin(0)[None],0)[0],F)
    en=np.any([uygun(p)[0]|uygun(p)[1] for p in S],0);print('halk | tarla ya da sürüye elverişli bin km2 | yarısına varış (%10..%90) | ilk paket | getirenin soyu | alanın tarla / sürü / avcı %si | eski nüfusa göre')
    for h in HM: # payda sabit: elverişli bütün yer, ulaşılsın ulaşılmasın
        q=K&(halk==h);e=q&en;t=np.where(tu[e]<=10000,tu[e],np.inf);w=A[e]*np.maximum(yog[e],.5);v=np.isfinite(t);vw=w*v
        o=np.argsort(t);c=np.cumsum(w[o])/w.sum();pr=[10000-t[o][min(np.searchsorted(c,z),len(o)-1)] for z in(.1,.5,.9)];y=lambda x:f'{x:.0f}' if np.isfinite(x) else 'yok'
        g=lambda a_:' / '.join(f'{100*a_[q&m].sum()/a_[q].sum():.0f}' for m in(tc<=10000,tp<=10000,tu>10000))
        print(f"{h:2d} | {A[e].sum():5.0f} | {y(pr[1]):>5s} ({y(pr[0])}..{y(pr[2])}) | "+' '.join(f"{PK[z][0]}:{100*vw[bil[e]==z].sum()/vw.sum():.0f}" for z in range(len(PK)) if vw[bil[e]==z].sum()/vw.sum()>.02)+f" | {100*(FS[e]*vw).sum()/vw.sum():.0f} | {g(A)} | {g(A*yog)}")
    i_=K&(LO>-4)&(LO<29)&(LA>39.5)&(LA<47);print('işaretli bozkır: tarla %.0f sürü %.0f avcı %.0f'%tuple(100*A[i_&m].sum()/A[i_].sum() for m in(tc<=10000,tp<=10000,tu>10000)))
