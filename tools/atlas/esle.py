import numpy as np,json,sys,re
from scipy import ndimage as nd
from PIL import Image
S=__import__('os').environ['ATLAS_GECICI']+'/'
E=np.load(S+'ortam.npz')
for k in E.files:
    if k not in('T','P'): globals()[k]=E[k]
D=__import__('os').environ['ATLAS_REPO']+'/data/';GO=__import__('os').environ['TUR_REPO']+'/data/'
h,w=biom.shape;LO,LA=np.meshgrid(lon,lat)
dkm=(lat[0]-lat[1])*111.195
# Q kodu 10*log10
Qd=np.where(Q>0,10**(Q/10),0)
bk=json.load(open(D+'tektonik.json'))['blok_kesit'];bl=np.array(Image.open(D+'blok.png'))
bi=nd.map_coordinates(bl,[(bk[3]-LA)/(bk[3]-bk[1])*bl.shape[0]-.5,(LO-bk[0])/(bk[2]-bk[0])*bl.shape[1]-.5],order=0)
if (kara&(bi==0)).any():
    ix=nd.distance_transform_edt(bi==0,return_indices=True)[1];bi=bi[tuple(ix)]
yan=np.zeros((h,w),np.uint8);yan[np.isin(bi,[11,12,13,14,21,22,23,24,3])]=1;yan[np.isin(bi,[41,42,43])]=2;yan[np.isin(bi,[51,52,53,6,8,9])]=3;yan[bi==7]=4
ada_=np.ones((h,w),bool);ada_&=(parca!=1)&kara
yan[~kara]=0
uz=lambda m:(nd.distance_transform_edt(~m)*dkm if m.any() else np.full((h,w),1e9)).astype(np.float32)
nz={q:uz(Qd>=q) for q in(50,200,1000)};golz=uz(gol)
# kiyi soguk anomali: enlem kusagi deniz ortancasindan fark
G=json.load(open(D+'atlas.json'))['data']['regions']['global'];d=G['dolasim'];dd=np.array(Image.open(D+'dolasim.png'))[...,2].reshape(12,d['h'],d['w']).astype(float)
s0=d['sst_lo']+(dd-1)/254*(d['sst_hi']-d['sst_lo']);s0[dd==0]=np.nan;sy=np.nanmean(s0,0)
Y0,Y1=G['bounds'][1],G['bounds'][3];zl=Y1-(np.arange(d['h'])+.5)*(Y1-Y0)/d['h'];zm=np.nanmedian(sy,1)
AN=SST-np.interp(lat,zl[::-1],zm[::-1])[:,None]
yalz=uz(gor==9);mang=np.isin(gor,[7,8])
B=lambda *a:np.isin(biom,a)
npp={1:2200,2:2000,3:900,4:1400,5:1200,6:800,7:600,8:500,9:700,10:500,11:700,12:140,13:60,14:120,15:0,16:800,17:400}
eri={1:.1,2:.2,3:.8,4:.35,5:.35,6:.35,7:.2,8:.3,9:.5,10:.9,11:1,12:.6,13:.5,14:.5,15:0,16:.7,17:.4}
bio=np.zeros(20);[bio.__setitem__(k,3*npp[k]*eri[k]) for k in npp]; BM=bio[biom]  # kg/km2 otobur, k=3
# açık arazi: yağıştan, Fritz ve Duncan 1994, besince fakir toprak; yağış en çok 1000 mm (kilitli)
ac_=np.isin(biom,[3,10,11,13,14,16]);BM=np.where(ac_,10**(1.96*np.log10(np.clip(Py,1,1000))-2.04),BM)
def kural(dT=0,f=1.):
    Tk_,Ts_,Ty_,P_=Tk+dT,Ts+dT,Ty+dT,Py*f
    k=lambda a=-99,b=99:(Tk_>=a)&(Tk_<=b)
    p=lambda a=0,b=9e9:(P_>=a)&(P_<=b)
    orm=yapi==1;ac=np.isin(yapi,[2,3,4,5,6]);duz=egim<15;yam=egim>=8;dik=egim>=20
    sul=np.isin(gor,[7,8,10,11])|(top==10)
    sis=(kiyi<=80)&(AN<=-1.5)&p(0,400)&B(10,11,13,14,9)&k(5)
    ada=yan==4;ada|=ada_
    R={
    'leptomeryx':B(4,5,6)&orm&k(-10,8)&p(700),
    'leptomeryx-kuzey':B(4,5,6,7)&orm&k(-12,8)&p(700)&(egim>=15),
    'bataklik-geyigi':B(5,6,7,8,12,11)&np.isin(gor,[10,11])&k(-22,5)&(Ts_>=9),
    'eomellivora':B(5,6,7)&k(-20,5)&p(500),
    'sarkastodon':B(5,6,7)&orm&k(-18,5)&p(550),
    'pelagornis-b1':(kiyi<=20)&(yalz<=20)&(SST<=12),
    'b1-kucuk-kus':B(6,7)&orm,
    'pachyrukhos':B(9,11,16)&ac&k(1,14)&p(250,900),
    'spirocerus':B(9,11,16)&ac&k(-3,14)&p(280,900),
    'proailurus':B(4,9,5)&orm&k(3,16)&p(500),
    'proailurus-bati':B(4,5)&orm&k(3,16)&p(1000),
    'hyaenodon':B(9,11,16)&ac&k(-6,14),
    'bathornis':B(9,11,10)&ac&k(-2,16)&duz,
    'uc-parmakli-at':B(11)&k(-8,10)&duz,
    'dev-leporid':B(11,6)&k(-18,4),
    'dev-leporid-guney':B(14,11)&k(-15,6)&p(0,330)&duz,
    'euceratherium':B(11,6)&k(-18,3)&p(380,1000)&duz&(uz(B(11))<=60)&(uz(B(6))<=60),
    'vulpes-alopecoides':B(11,12,6)&ac&k(-25,1),
    'homotherium':B(11,6)&ac&k(-18,6),
    'gyps-melitensis':B(11,16,9,14)&k(-12,14)&(Ts_>=16),
    'soguk-step-ati':B(11)&k(-18,0)&duz,
    'mamut':B(12,11)&k(-40,-7)&(Ts_<=20)&p(120,700)&duz,
    'elasmotherium':B(11,14,12)&k(-35,-8)&p(120,500)&duz&(Ts_>=8),
    'chasmaporthetes':B(11,12,6)&ac&k(-30,6),
    'puma-pardoides':B(12,7,8)&k(-40,-8),
    'dev-kuzgun':B(12,7,8)&k(-40,-7),
    'palaeocastor':B(11)&k(-14,4)&p(200,600)&(egim<10),
    'palaeocastor-kuzey':B(11,12)&k(-24,-8)&p(120,500)&(egim<10)&(Ts_>=9),
    'palaeocastor-guney':B(14,11)&k(-14,6)&p(0,300)&(egim<10),
    'tossunnoria-b5':B(11,14,12)&k(-20,4)&dik&(Z>=600),
    'step-ati-b5':B(11)&k(-18,3)&duz,
    'toplu-otlayici':B(11)&k(-18,3)&duz&p(250),
    'dev-deve':B(11,14)&k(-18,7)&p(0,500),
    'tarak-boynuzlu-geyik':B(11,6,7)&k(-20,3)&(nz[50]<=12),
    'lynx-issiodorensis':B(11,6,7)&k(-20,3),
    'panthera-blytheae':B(11,12,14,7)&k(-25,3)&dik&(Z>=1500),
    'zodiolestes':B(11,6,7)&k(-18,4)&duz,
    'b5-step-kusu':B(11)&k(-16,8)&duz,
    'dorcatherium':B(1,2,3,4,16)&k(6)&p(700)&(nz[50]<=8),
    'sivatherium':B(2,3,4,16)&k(6)&p(700)&duz&(yapi<=2),
    'vishnuonyx':(nz[200]<=6)&k(3)&(Ty_>=12),
    'megantereon':B(2,3,4,5,16)&k(2)&p(600)&yam&(yapi<=2),
    'pachycrocuta':B(3,10,11,16,4)&k(-10),
    'leptoptilos':(sul|(nz[200]<=10)|(golz<=10))&k(8)&~orm,
    'kolobin-primat':B(2,3,4,16)&k(6)&p(700)&(yapi<=2),
    'dev-nehir-timsahi':(nz[1000]<=6)&k(9)&(Ty_>=17),
    'hexaprotodon-b7':((nz[200]<=10)|(golz<=10)|np.isin(gor,[7,11]))&k(8)&(egim<10)&B(1,2,3,4,10,16,11,5),
    'boselaphin-b7':B(3,16,10,11)&ac&k(5)&p(500)&duz,
    'mangrov-chevrotain':mang&k(15)&(kiyi<=60),
    'stegodon':B(1,2,3,4,16)&k(8)&p(900)&((nz[50]<=30)|(kiyi<=40)),
    'dev-asya-civeti':B(1,2,3,4,16)&k(8)&p(700),
    'huracan':B(3,16,2,10)&k(6)&p(600)&duz,
    'boynuzgaga':B(1,2)&orm&k(15),
    'pithecophaga':B(1,2,4)&orm&k(13),
    'paradolichopithecus':B(1,2,3,16)&k(9)&p(700),
    'prodolichotis':sis|(B(10,13,14)&(kiyi<=80)&k(6)&(AN<=-1)),
    'palaeolama':B(10,14,13)&k(6)&(kiyi<=200)&p(80,450),
    'toxodon':B(3,10,14,11,16)&k(7)&(kiyi<=100)&p(120,1000)&duz,
    'lycalopex':B(10,13,14)&k(6)&(kiyi<=60),
    'arctotherium':B(10,13,14,9,16)&k(5)&(kiyi<=100),
    'protocyon':B(10,13,14,3)&ac&k(6)&(kiyi<=200),
    'pelagornis-chilensis':(kiyi<=20)&(AN<=-1.5)&k(8)&p(0,500),
    'b9-primat':sis&k(9)&(kiyi<=50),
    'b9-primat-guney':sis&k(11)&(kiyi<=50)&p(0,250),
    'procapra':B(10,11,14)&k(-6,12)&p(130,450)&duz,
    'tossunnoria':B(10,11,14,9,16)&k(-2,16)&dik,
    'karakulak':B(10,14,9,16,11)&k(1)&yam&p(120,900),
    'plesiogulo':B(10,11,14,9)&k(-6,15)&yam&p(120),
    'dev-eagle-owl':B(10,11,14,9,16)&k(-6)&dik,
    '11-A':(kiyi<=150)&(AN<=-1.5)&B(10,13,14,11)&p(0,450)&k(5),
    '11-B':(kiyi<=150)&(AN<=-1.5)&B(10,14,11,13)&p(80,450)&k(5),
    '11-C':sis&(kiyi<=50),'11-D':sis&(kiyi<=30),
    '11-E':(kiyi<=8)&(AN<=-1.5)&(SST<=21)&p(0,600),
    '12-A':B(13,14)&k(4),'12-B':B(13,14,10)&k(4)&p(40,350),
    'dev-varanid':B(13,14,10)&k(9)&(Ty_>=18),
    '13-A':B(9,16)&k(5)&yam&(uz(B(9))<=60),'13-B':B(9,16,4)&k(3)&dik&(uz(B(9))<=80),
    '13-C':B(9,16,4)&k(4,17)&p(450)&(uz(B(9))<=80),'13-D':B(9)&k(4),'13-E':B(9,16,10)&k(4)&(uz(B(9))<=150),
    '13-F':(kiyi<=20)&(uz(B(9,16))<=20)&(SST>=11),
    '13-primat':B(9,16,4)&k(6)&(uz(B(9))<=80),
    'vulpes-13':B(9,16,11)&k(3,16)&(uz(B(9))<=60),
    '14-A':B(1,2)&orm&k(15),'14-B':B(1,2)&k(15)&(egim<25),'14-C':B(1,2)&k(14),'14-D':B(1,2)&orm&k(14),
    '14-E':B(1)&orm&k(17),'14-F':B(1,2)&orm&k(15),'14-G':B(1,2)&orm&k(14),'14-H':B(1,2,4)&orm&k(10),
    '15-A':B(1,2,4)&orm&k(8),
    '15-B':((nz[200]<=10)|np.isin(gor,[7,11])|(golz<=8))&k(10)&(egim<10)&B(1,2,3,4,16,10),
    '15-C':B(3,10,16)&k(9)&p(450)&duz,'15-D':B(1,2,4)&k(8)&duz,'15-E':B(1,2,4)&orm&k(8),
    '15-F':B(3,10)&k(10)&duz&p(400),'15-G':B(2,3,16)&k(9)&p(700),
    '15-primat':B(2,3,16)&k(9)&p(700)&((nz[50]<=60)|(kiyi<=100)|(uz(B(1,2,4))<=30)),
    '15-primat-gece':B(2,3,16)&k(13)&p(700)&(kurak>=2)&(kurak<=7)&(yapi<=2),
    'halic-timsahi':(mang|((nz[200]<=8)&(kiyi<=60)))&k(15)&(kiyi<=60),
    '16-A':ada&B(9,10,11,16,14,4)&(egim>=12)&k(0),'16-B':ada&B(4,16,9,5,6)&(yapi<=2)&p(600)&k(2),
    '16-C':ada&B(4,5,16,9,3)&(yapi<=2)&k(2),
    'ada-timsahi':ada&B(9,10,11,14,16,3)&k(9)&(Ty_>=17),
    }
    return {a:m&kara for a,m in R.items()}
SP=json.load(open(GO+'species.json'));W=json.load(open(GO+'world.json'))
R=kural();print(set(SP)^set(R))
def parcalar(m):
    g=nd.binary_dilation(m,iterations=2);L,n=nd.label(g,np.ones((3,3)));L=np.where(m,L,0)
    a=np.bincount(L.ravel(),A.ravel())if n else np.zeros(1);a[0]=0;return L,a
ot=lambda t:'otobur' in SP[t]['kademe']
et=lambda t:'etobur' in SP[t]['kademe'] or SP[t]['kademe']=='surungen'
m_=lambda t:np.mean(SP[t]['kutle_kg'])
def olc(R):
    out={}
    for t,m in R.items():
        kb=SP[t]['koken_bolge'];kend=(yan==3)|(yan==4) if kb>=11 else (yan<=2)
        if kb==16: kend=(yan==4)|ada_
        o={}
        for ad,mm in(('kendi',m&kend),('karsi',m&~kend&kara)):
            L,a=parcalar(mm);b=int(a.argmax());mn=L==b if a.max()>0 else np.zeros_like(m)
            M=m_(t);bb=float((BM*A*1e6)[mn].sum()) if a.max()>0 else 0
            if M<21.5 or SP[t]['kademe'] in('buyuk-kus','taban-kus'): N=a.max()*1e6*0.05
            elif et(t): N=bb*.6*.009/M*(3 if SP[t]['kademe']=='surungen' else 1)
            else: N=bb*.10/M
            o[ad]=dict(alan=float(A[mm].sum()),enb=float(a.max()),n=int((a>.002).sum()),N=float(N))
        out[t]=o
    return out
if __name__=='__main__':
    O=olc(R)
    for y in(1,2,3,4): print('yan',y,A[yan==y].sum().round(2))
    # av
    for t in SP:
        if et(t) and m_(t)>=21.5:
            av=[x for x in SP if (ot(x) or SP[x]['kademe']=='primat') and m_(x)>=.45*m_(t)]
            u=np.zeros_like(kara);best=[]
            for x in av:
                f=float(A[R[x]&R[t]].sum()/max(A[R[t]].sum(),1e-9));best.append((round(f,2),x));u|=R[x]
            O[t]['av']=(round(float(A[u&R[t]].sum()/max(A[R[t]].sum(),1e-9)),2),sorted(best,reverse=True)[:4])
    va=[olc(kural(dt,f)) for dt,f in((-1.5,1),(1.5,1),(0,.85),(0,1.15))]
    for t in SP: O[t]['duy']=[min(v[t]['kendi']['enb'] for v in va),max(v[t]['kendi']['enb'] for v in va)]
    json.dump(O,open(S+'sonuc.json','w'),ensure_ascii=False)
    np.savez_compressed(S+'maske.npz',yan=yan,**{('m_'+k):np.packbits(v) for k,v in R.items()})
    for t,o in O.items():
        k,c=o['kendi'],o['karsi'];print(f"{t:22s} B{SP[t]['koken_bolge']:<2d} {m_(t):7.1f}kg kendi {k['alan']*1000:7.0f} enb {k['enb']*1000:7.0f}bin n{k['n']:3d} N{k['N']:9.0f} [{o['duy'][0]*1000:.0f}-{o['duy'][1]*1000:.0f}] | karsi {c['alan']*1000:7.0f} enb {c['enb']*1000:6.0f}", o.get('av',''))
