"""Taşsız yerleri ne aşar: python3 insan_kusak.py <dönem>. Önce insan_donem.py, insan_cakil.py, insan_et.py <dönem>.
(1) taşsız yerde yaşayan ata; (2) kökten KAT kat yararlanınca, ölümün gece payı yarıya inince besin tavanı ve büyük beynin seçilim kazancı; (3) kuru mevsim: doğal yangın ve ateşsiz geçen en uzun süre.
Seçilim (kuşakta, 25 yıl): 25 x [ (r-m) x (1-1/(1+g)^2) + ölüm kazancı ]; g besin değişimi. Büyük beynin bedeli g=-BEDEL (.022, insan-41). Yangın ayı: örtüsü otlu ya da seyrek ağaçlı yerde yağışı 30 mm'nin altında ay (VARSAYIM)."""
import os,sys,numpy as np;from scipy import ndimage as nd;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import insan_besin as be,insan_yirtici as yi
S=os.environ['ATLAS_GECICI']+'/';F=sys.argv[1];ay=be.ayarla();X=np.load(S+'insan_sabit.npz');BED=float(os.environ.get('BEDEL','.022'));KM=3.67
for u,ek,p in(('ilik','_ilik','i_'),('serin','','c_')):
    Z=np.load(S+f'insan/yontma{F}{ek}.npz');e=np.load(S+f'f{F}_{u}/ortam.npz');s=np.ix_(np.abs(e['lat'][:,None]-Z['lat']).argmin(0),np.abs(e['lon'][:,None]-Z['lon']).argmin(0));P=e['P'][(slice(None),)+s].astype(np.float32);T=e['T'][(slice(None),)+s].astype(np.float32);bi=e['biom'][s];f,B,A=Z['f'],Z['B'],Z['A'];LO,LA=np.meshgrid(Z['lon'],Z['lat'])
    y0,x0=(X['dq'].shape);C=np.load(S+f'insan/cakil_f{F}_{u}.npz');Dn=np.load(S+f'insan/d{F}.npz');iy=np.abs(Dn['lat'][:,None]-Z['lat']).argmin(0);ix=np.abs(Dn['lon'][:,None]-Z['lon']).argmin(0);c_=lambda k:C[k][np.ix_(iy,ix)]
    yk=lambda m,d:nd.distance_transform_edt(~m)*KM<=d
    tas=(X['volk'][s]<=13)|yk((X['cakil'][s]<=150)&(X['dq'][s]>0),10)|(X['kuv'][s]<=13)|yk(np.maximum(c_('vol'),c_('kuv'))>=60,13)
    BT=A&(LO<13)&(LA<16.6);KY=A&(LA>16.6);ts=A&~tas;print(f'\n{u}: ata {f[A].sum():.0f} bin | yontan {f[B].sum():.0f} | taşlı ama yontmayan {f[A&tas&~B].sum():.0f} | taşsız {f[ts].sum():.0f} (yüzde {100*f[ts].sum()/f[A].sum():.0f})')
    M=np.load(S+f'f{F}_{u}/maske3.npz');Y=np.load(S+f'f{F}_yayilim.npz');i3=np.abs(M['lat'][:,None]-Z['lat']).argmin(0);j3=np.abs(M['lon'][:,None]-Z['lon']).argmin(0);tr=lambda n:np.unpackbits(Y[p+n])[:M['A'].size].reshape(M['A'].shape)[np.ix_(i3,j3)] if p+n in Y.files else np.zeros(f.shape)
    m0=sum(q*tr(n) for n,q in yi.PAY['A'].items());gece=sum(q*tr(n)*yi.GECE.get(n,.3) for n,q in yi.PAY['A'].items());r=yi.artis(ilk=13.6,ara=4.79)
    rk=be.rakipler(S,int(F),p,Z['lat'],Z['lon']);yog=lambda k:be.yog(P,T,bi,e['kurak'][s],X['dq'][s]>=.5,ay,rakip=rk,kok=.15*k)['A'];y1=yog(1)
    kur=((P<30)&np.isin(bi,(2,3,11,16,5,9,10))[None]);n=kur.sum(0);uz=np.zeros(n.shape,int);say=np.zeros(n.shape,int)
    for t in range(24):say=np.where(kur[t%12],0,say+1);uz=np.maximum(uz,say)
    for ad,w in(('yontan doğu',B&(LO>13)),('taşsız orta (13-19 D)',ts&(LO>13)&(LO<19)&(LA<16.6)),('batı',BT),('kuzey kıyısı',KY)):
        g=f*w;t_=g.sum()
        if t_<.5:print('  ',ad,'ata yok');continue
        o=lambda q:float((q*g).sum()/t_);m=max(o(m0)-yi.TABAN,0);sec=lambda gg,dm=0:25*((r-m)*(1-1/(1+gg)**2)+dm)*100
        K=[(k,o(yog(k)/np.maximum(y1,1e-9))-1) for k in(1.1,1.25,1.5,2)]
        print(f'   {ad:24s} {t_:5.1f} bin | ölüm %/yıl {100*o(m0):.2f}, gecesi {100*o(gece):.2f} | besin: '+' '.join(f'kök x{k}: %{100*x:+.0f}' for k,x in K)+f' | beyin seçilimi %/kuşak: kök aynı {sec(-BED):+.1f}, '+' '.join(f'x{k} {sec((1+x)*(1-BED)-1):+.1f}' for k,x in K)+f', ateş geceyi yarılarsa {sec(-BED,.5*o(gece)):+.1f}')
        d=n[w];gw=g[w];print(f'      yangın ayı: ortalama {o(n):.1f}; hiç olmayan yerde ata %{100*gw[d==0].sum()/t_:.0f}; yangınsız en uzun süre {float((uz*g)[n>0].sum()/max(g[n>0].sum(),1e-9)):.1f} ay')
