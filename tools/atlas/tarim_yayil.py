"""Tarımın yayılması: python3 tarim_yayil.py <tarim_ilkel çıktısı> <tarim_yabani çıktısı> <çıktı.npz>. Ayar: HIZ (km/yıl, 1), TEKNE (km, 60; 0 kapalı), ESIK (40), MU (.0005), KAY (yıl, güneydoğunun başlangıcını öne alır).
Dört paketin cephesi 22 km ızgarada ayrı ayrı yürür. Temel ekini puan >= ESIK yerde tam hız, yarısında yarı hız, daha kötüsünde 0,2 km/yıl ve tarla yok;
başka paketin çiftçisinin yaşadığı yerden tam hızla geçer. Deniz: iki kıyı arası TEKNE km'ye kadar, aynı hızla. Hepsi VARSAYIM; 1 km/yıl Yeryüzü'nün ortalaması.
Soy: çiftçi payı F yol boyunca azalır, dF/ds = -MU x F x (yerli yoğunluk / 7,4) x (60 / puan). MU karışma hızı, seçilmiş orta değer (VARSAYIM).
Çoban: çiftçinin vardığı yerden, ekin olmayan otlak ve çalılıkta 2,4 km/yıl (Güney Afrika); yalnız sürü hayvanı olan kuzeybatı paketiyle, sonra güneydoğununkiyle."""
import os,sys,re,ast,heapq,numpy as np;from scipy import ndimage as nd
E=lambda k,d:float(os.environ.get(k,d));HIZ,TEK,ESK,MU,KAY=E('HIZ',1),E('TEKNE',60),E('ESIK',40),E('MU',.0005),E('KAY',0)
I,YB,CK=sys.argv[1:4];Z=np.load(I);Y=np.load(YB);kod=list(Z['kod']);b=2
def bl(x,f=np.mean):h,w=x.shape[0]//b*b,x.shape[1]//b*b;return f(x[:h,:w].reshape(h//b,b,w//b,b).astype(np.float32),(1,3))
K0=Z['K'];K=bl(K0)>=.5;la,lo=Z['lat'][::b][:K.shape[0]],Z['lon'][::b][:K.shape[1]];LO,LA=np.meshgrid(lo,la);KM=22.02
pu={k:bl(Z['puan'][i])/np.maximum(bl(K0),.01)*100*K for i,k in enumerate(kod)}
PK=[('KB',6,8600,'bugday arpa cavdar yulaf'),('GB',3,7000,'misir manyok'),('GO',2,5100,'celtik yam tpatates'),('GD',1,3600+KAY,'sorgum patates')]
HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37,39),7:(20,35),8:(3,46),9:(12,57),10:(-26,47)};r=np.radians
halk=np.stack([np.sin(r(LA))*np.sin(r(y))+np.cos(r(LA))*np.cos(r(y))*np.cos(r(LO-x)) for x,y in HM.values()]).argmax(0)+1
yi=np.abs(Y['lat'][:,None]-la).argmin(0);yj=np.abs(Y['lon'][:,None]-lo).argmin(0)
D=np.load('veri-donem/insan/d17-dunya.npz');di=np.abs(D['lat'][:,None]-la).argmin(0);dj=np.abs(D['lon'][:,None]-lo).argmin(0);V=D['bin_birey'].astype(float);V/=(np.cos(r(D['lat']))[:,None]*(.0989737*111.195)**2/1e5)
yog=nd.uniform_filter(V,3)[np.ix_(di,dj)]*K;yog[yog<.01]=0 # kisi/100km2
S={p:np.max([pu[e] for e in es.split()],0) for p,_,_,es in PK}
den=~K&(nd.distance_transform_edt(~K)*KM<=max(TEK/2,0)) if TEK else np.zeros(K.shape,bool)
if TEK:
    # yalniz iki kiyi arasi TEKNE km'den dar su: kapama islemi
    den=nd.binary_closing(np.pad(K,4),structure=np.hypot(*np.mgrid[-2:3,-2:3])*KM<=TEK/2+KM/2)[4:-4,4:-4]&~K
elif True: K=K&~((abs(LO-7.3)<1.3)&(LA>8)&(LA<11.5)&(nd.uniform_filter(K.astype(float),3)<1)) # bogaz kapali kalsin
H,W=K.shape;komsu=[(i,j,np.hypot(i,j)) for i in(-1,0,1) for j in(-1,0,1) if i or j];cs=np.cos(r(la))
def cephe(p,t0,src,oteki):
    """t: varış; F: çiftçi soyu"""
    t=np.full((H,W),np.inf);F=np.zeros((H,W));bit=np.zeros((H,W),bool);h=[];s=S[p]
    for i,j in zip(*np.nonzero(src)):t[i,j]=t0;F[i,j]=1;h.append((t0,i,j))
    heapq.heapify(h)
    while h:
        u,i,j=heapq.heappop(h)
        if bit[i,j]:continue
        bit[i,j]=True
        for a,c,_ in komsu:
            x,y=i+a,j+c
            if not(0<=x<H and 0<=y<W) or bit[x,y] or not(K[x,y] or den[x,y]):continue
            d=np.hypot(a,c*cs[i])*KM;q=s[x,y]
            v=u+d/(HIZ*(1 if den[x,y] or q>=ESK else .5 if q>=ESK/2 else .2))
            if K[x,y] and q<ESK:v=min(v,max(u,oteki[x,y])+d/HIZ)
            if v<t[x,y]:
                t[x,y]=v;F[x,y]=F[i,j]*np.exp(-MU*d*yog[x,y]/7.4*60/max(q,20)) if K[x,y] else F[i,j];heapq.heappush(h,(v,x,y))
    return t,F
YU={h:es for _,h,_,es in ast.literal_eval(re.search(r'^YURT=(\[.*?\])$',open(os.path.dirname(os.path.abspath(__file__))+'/tarim_yabani_ciz.py').read(),re.M|re.S)[1])} # 3. adımın onaylı yurtları: en az iki ekin bir arada
src={p:K&(halk==h)&(sum(Y[e][np.ix_(yi,yj)].astype(int) for e in YU[h].split())>=2)&(S[p]>=ESK) for p,h,_,_ in PK}
if __name__=='__main__':
    TT={p:np.full((H,W),np.inf) for p,*_ in PK};FF={}
    for tur in range(3):
        yeni={}
        for p,h,t0,_ in PK:
            ot=np.min([np.where(S[q]>=ESK/2,TT[q],np.inf) for q,*_ in PK if q!=p],0);yeni[p],FF[p]=cephe(p,10000-t0,src[p],ot)
        TT=yeni
    U=np.stack([np.where((S[p]>=ESK/2)&K,TT[p],np.inf) for p,*_ in PK]);ilk=U.argmin(0);tc=U.min(0);F=np.take_along_axis(np.stack([FF[p] for p,*_ in PK]),ilk[None],0)[0]
    B=np.load(os.environ['ATLAS_GECICI']+'/ortam.npz');m=lambda x:x[np.ix_(np.abs(B['lat'][:,None]-la).argmin(0),np.abs(B['lon'][:,None]-lo).argmin(0))]
    otl=K&(np.max([S[p] for p in S],0)<ESK/2)&(m(B['Py'])>=150)&(m(B['Ts'])>=8)&(yog>0)
    th=np.where(np.isin(ilk,(0,3)),tc,np.inf);h=[(th[i,j],i,j) for i,j in zip(*np.nonzero(np.isfinite(th)))];heapq.heapify(h);tp=th.copy();bit=np.zeros((H,W),bool)
    while h:
        u,i,j=heapq.heappop(h)
        if bit[i,j]:continue
        bit[i,j]=True
        for a,c,_ in komsu:
            x,y=i+a,j+c
            if 0<=x<H and 0<=y<W and not bit[x,y] and otl[x,y] and u+np.hypot(a,c*cs[i])*KM/2.4<tp[x,y]:tp[x,y]=u+np.hypot(a,c*cs[i])*KM/2.4;heapq.heappush(h,(tp[x,y],x,y))
    tp[~otl]=np.inf;A=cs[:,None]*KM*KM/1e3*K
    np.savez_compressed(CK,tc=tc,ilk=ilk,F=F,tp=tp,K=K,la=la,lo=lo,halk=halk,A=A,yog=yog,**{'t'+p:TT[p] for p in TT},**{'s'+p:S[p] for p in S})
    once=lambda x:10000-x
    print('kaynak hücre',{p:int(v.sum()) for p,v in src.items()})
    for y in(8000,7000,6000,5000,4000,3000,2000,1000,0):print(f'{y} yıl önce: tarım yapılan yer %{100*A[tc<=once(y)].sum()/A.sum():.0f} karanın, çoban %{100*A[tp<=once(y)].sum()/A.sum():.0f}; paket '+' '.join(f"{PK[q][0]}:{A[(tc<=once(y))&(ilk==q)].sum()/1e3:.1f}" for q in range(4)))
    print('halk | ekilebilir bin km2 | yarısı ne zaman (yıl önce), %10-%90 | ilk paket payı | çiftçi soyu | tarım / çoban / avcı nüfus payı')
    en=np.max([S[p] for p in S],0)
    for h in HM: # payda sabit: ekin yetişebilen bütün yer, ulaşılsın ulaşılmasın
        q=K&(halk==h);e=q&(en>=ESK/2);t=np.where(tc[e]<=10000,tc[e],np.inf);w=A[e]*np.maximum(yog[e],.5);v=np.isfinite(t);vw=w*v
        o=np.argsort(t);c=np.cumsum(w[o])/w.sum();pr=[10000-t[o][min(np.searchsorted(c,z),len(o)-1)] for z in(.1,.5,.9)];n=(A*yog)[q].sum();y=lambda x:f'{x:.0f}' if np.isfinite(x) else 'yok'
        print(f"{h:2d} | {A[e].sum():5.0f} | {y(pr[1]):>5s} ({y(pr[0])}..{y(pr[2])}) | "+' '.join(f"{PK[z][0]}:{100*vw[ilk[e]==z].sum()/vw.sum():.0f}" for z in range(4) if vw[ilk[e]==z].sum()/vw.sum()>.02)+f" | {100*(F[e]*vw).sum()/vw.sum():.0f} | {100*(A*yog)[e&(tc<=10000)].sum()/n:.0f} / {100*(A*yog)[q&(tp<=10000)].sum()/n:.0f} / {100*(A*yog)[q&~(tp<=10000)&~(e&(tc<=10000))].sum()/n:.0f}")
