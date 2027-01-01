"""Büyük ölçekli tarım, açılan orman ve ilk kasabalar: python3 tarim_son.py <tarim_yayil çıktısı> <çıktı.npz>. Nüfus ayarları tarim_nufus.py'den; ayrıca HA (kişi başına açılan hektar, 3.2), ESNUF (kasabaya tahıl getirebilen çevrede sürekli tarımla yaşayan kişi, 15000), SUYOLU (tarim_suyolu.py çıktısı).
Büyük ölçek: kişi, sabanlı, setli ya da sulanan (sürekli ekilen) yerde yaşıyor; bir halk nüfusunun yarısı böyleyse geçmiş sayılır.
Açılan yer: nüfus x HA (alt uç 1,8: HYDE'ın tarla ve otlağı; üst uç 5,5: İngiltere 1086, km2'ye 15 kişi ve %15 orman; ortası 3,2); yalnız orman biyomlarında orman kaybı, kare başına en çok %90 (VARSAYIM).
Kasaba: karada 40 km, nehir boyunca 200 km içinde sürekli tarımla yaşayanlar (ürün fazlası verenler); ESNUF'a en erken ulaşandan başlayıp 400 km aralıkla (VARSAYIM)."""
import os,sys,numpy as np;from scipy import ndimage as nd;import tarim_nufus as t;from scipy.sparse import load_npz
HA=float(os.environ.get('HA',3.2));ES=float(os.environ.get('ESNUF',15000));K,A,h,la,lo,bm=t.K,t.A,t.halk,t.la,t.lo,t.bm
orm=K&np.isin(bm,(1,2,4,5,6,7,8,16));N=t.av*A;son={};dt=50;gec={}
B=K&np.isin(bm,(4,5,6));AD={1:'tropikal',2:'tropikal',4:'ılık ve ılıman',5:'ılık ve ılıman',6:'serin karışık',7:'tayga',16:'kuru ağaçlık'}
km=t.KM;yk=np.zeros((5,5));i,j=np.mgrid[-2:3,-2:3]
kiyi=K&(nd.distance_transform_edt(np.pad(K,1))[1:-1,1:-1]<=1.5);gol=nd.label(~np.pad(K,1,constant_values=False))[0][1:-1,1:-1];den=gol==np.bincount(gol[gol>0]).argmax();kiyi=K&(nd.distance_transform_edt(~den)*km<=45);neh=nd.maximum_filter(t.qm,3)>=200
SY=load_npz(os.environ['SUYOLU'])
def cevre(n):
    o=np.zeros_like(n);o[K]=SY@n[K];return o
ilk=np.full(K.shape,-1);S_={}
for y in range(10000,-1,-dt):
    C=t.guc(y);N=np.where(C>0,C/(1+(np.maximum(C/np.maximum(N,1e-9),1e-9)-1)*np.exp(-t.R*dt)),N);
    sul=np.minimum(N,(t.sut>=y)*t.va*t.DSU*t.sp/70);b=(t.tar>=y)&((t.sab>=y)|(t.setli>=y));s=np.where(b,N,sul);c=cevre(s);ilk[(ilk<0)&(c>=ES)]=y
    for x in range(1,h.max()+1):
        p=s[h==x].sum()/N[h==x].sum()
        if p>=.5 and x not in gec:gec[x]=y
    d=s.sum()/N.sum()
    if d>=.5 and 0 not in gec:gec[0]=y
    if y in(4000,3000,2000,0):S_[y]=(N.copy(),s.copy(),c)
if __name__=='__main__':
    print('büyük ölçeğe geçiş (yıl önce):',dict(sorted(gec.items())))
    for y in(3000,2000):print(y,'sürekli tarımla yaşayan %',{x:round(100*S_[y][1][h==x].sum()/S_[y][0][h==x].sum()) for x in range(1,h.max()+1)},'dünya',round(100*S_[y][1].sum()/S_[y][0].sum()))
    ac={};n0=S_[0][0];n17=n0*150e6/n0.sum()
    for y,n,ha in((3000,S_[3000][0],HA),(2000,S_[2000][0],HA),(0,n17,HA)):
        g=np.minimum(n*ha/100/np.maximum(A,1),.9);ac[y]=g;f=lambda m:100*(g*A)[m].sum()/A[m].sum()
        print(('bugün, 150 milyon' if y==0 else y),'açılan: bütün orman %.1f'%f(orm),{b:round(f(K&np.isin(bm,[q for q in AD if AD[q]==b])),1) for b in dict.fromkeys(AD.values())},'halk ormanı',{x:round(f(orm&(h==x)),1) for x in range(1,h.max()+1)},'10 tayga dışı %.1f'%f(orm&(h==10)&(bm!=7)))
    n,_,c=S_[2000];p=c.copy();p[c<ES]=0;q=np.where(p>0,ilk*1e6+p,0);kas=[];LO,LA=np.meshgrid(lo,la)
    while q.max()>0 and len(kas)<16:
        a,b=np.unravel_index(q.argmax(),q.shape);kas.append((a,b));q[np.hypot((LA-la[a]),(LO-lo[b])*np.cos(np.radians(la[a])))*111.2<400]=0
    va7=(h==7)&(t.va>0)&(LA>30)&(LA<36);print('7 büyük vadi: çevresinde en çok',{y:round(S_[y][2][va7].max()) for y in S_},'eşik',ilk[va7].max());print('eşiği geçen yer',{x:(int(((c>=ES)&(h==x)).sum()),int(ilk[(h==x)].max())) for x in range(1,h.max()+1)})
    hv=K&(LO>-13.2)&(LO<-4.75)&(LA>40.6)&(LA<54.8);print('iki sıra arası havza: sürekli tarım % ',{y:round(100*S_[y][1][hv].sum()/S_[y][0][hv].sum()) for y in S_},'eşik',ilk[hv].max(),'açılan orman %',{y:round(float(100*(ac[y]*A)[orm&hv&(bm!=7)].sum()/A[orm&hv&(bm!=7)].sum()),1) for y in ac})
    for y in(2000,0):
        q=np.where(K,S_[y][2],0);l=[]
        while len(l)<10:
            a,b=np.unravel_index(q.argmax(),q.shape);l.append('%.1f/%.1f h%d %d bin'%(lo[b],la[a],h[a,b],q[a,b]/1e3));q[np.hypot((LA-la[a]),(LO-lo[b])*np.cos(np.radians(la[a])))*111.2<400]=0
        print(y,'en kalabalık çevreler:',' | '.join(l))
    for a,b in kas:print('  kasaba halk %d, %.1f D %.1f K, çevresinde %d bin, eşik %d yıl önce, nehir %d kıyı %d'%(h[a,b],lo[b],la[a],c[a,b]/1e3,ilk[a,b],neh[a,b],kiyi[a,b]))
    buyuk=(t.tar>=2000)&((t.sab>=2000)|(t.setli>=2000));np.savez_compressed(sys.argv[2],buyuk=buyuk,tar=t.tar>=2000,sur=t.sur>=2000,su=(t.va>0)&(t.sut>=2000),a2=ac[2000],a0=ac[0],orm=orm,kas=np.array([(lo[b],la[a],ilk[a,b],h[a,b]) for a,b in kas]),K=K,la=la,lo=lo,ilk=ilk,c2=c,c0=S_[0][2],n2=n)
