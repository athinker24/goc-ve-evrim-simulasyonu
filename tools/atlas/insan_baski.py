"""Yırtıcı baskısı iki kıtada ve hangi değişim işe yarar: FAZ=7 python3 insan_baski.py ev|karsi. Önce insan_donem.py (ev), insan_kapi.py EK_AD=_on (karşı).
Yıllık ölüm payları insan_yirtici.PAY ve insan_kapi.py'deki ekler (VARSAYIM). GECE: ölümün yuvada ya da ağaç dibinde olan payı; GUN: gündüz yerde. Değişimler çarpan olarak denenir; besin tavanı beden^-0,75."""
import os,sys,numpy as np;Y0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Y0);os.environ.setdefault('FAZ','7');GB=sys.argv[1]=='karsi';M_=open(os.path.join(Y0,'insan_donem.py')).read()
exec(compile("import"+M_.split('"""',2)[2].split("import",1)[1].split('YO={')[0]+"def oku"+M_.split("def oku")[1].split("O={u:oku")[0],'donem','exec'))
EKP={'15-G':.03,'14-D':.03,'15-E':.002,'15-F':.01};yi.PAY['A'].update(EKP if GB else {})
# ölümün gece payı, VARSAYIM: pusucu kediler ve keseliler çoğu gece/alacakaranlık
GECE={'megantereon':.7,'15-G':.7,'14-D':.7,'pachycrocuta':.5,'homotherium':.3,'huracan':.7,'protocyon':.2,'pithecophaga':0,'dev-asya-civeti':.5,'15-F':0,'ada-timsahi':.2,'halic-timsahi':.2,'hyaenodon':.5,'15-E':.5}
u='ilik';q=oku(u);Y=np.load(S+f'f{F}_yayilim.npz');sh=q['sh'];al=q['al']
if GB:Z=np.load(S+f'insan/kapi{F}_on.npz');A=Z['b_']&Z['kar']
else:A=np.load(S+f'insan/d{F}.npz')['i_A']
K=np.zeros(sh);np.add.at(K,np.ix_(q['ia'],q['ib']),al*q['yo']['A']*A);m={t:p*np.unpackbits(Y['i_'+t])[:sh[0]*sh[1]].reshape(sh).astype(float) for t,p in yi.PAY['A'].items() if 'i_'+t in Y.files};r=yi.artis();k=K>0;kes=np.ix_(np.flatnonzero(k.any(1)),np.flatnonzero(k.any(0)))
def nuf(gece=1.,gun=1.,bes=1.,cik=None):
    d=sum(v*(GECE[t]*gece+(1-GECE[t])*gun) for t,v in m.items() if t!=cik);return float(yi.denge((K*bes)[kes],np.maximum(d-yi.TABAN,0)[kes],r,yil=2000).sum())
w=lambda x:float((x*K).sum()/K.sum());n0=nuf();print(sys.argv[1],'besin tavanı',round(K.sum()),'nüfus',round(n0),'kalan pay',round(n0/K.sum(),2),'yıllık yırtıcı ölümü %',round(100*w(sum(m.values())),2),'gece payı %',round(100*w(sum(v*GECE[t] for t,v in m.items()))/w(sum(m.values()))))
print('  pay (ölümün %), yokken nüfus',{t:(round(100*w(v)/w(sum(m.values()))),round(nuf(cik=t))) for t,v in m.items() if w(v)>0})
for ad,x in(('yuva daha yüksek ve sık: gece ölümü -%25',dict(gece=.75)),('gece ölümü -%50',dict(gece=.5)),('topluluk %40 kalabalık: gündüz -%20, besin -%3',dict(gun=.8,bes=.97)),('ikisi birden (-%25, -%20)',dict(gece=.75,gun=.8,bes=.97)),('beden %10 iri: gündüz -%10, besin -%7',dict(gun=.9,bes=1.1**-.75)),('beden %25 iri: gündüz -%25, besin -%15',dict(gun=.75,bes=1.25**-.75)),('beden %10 iri, gündüz -%20',dict(gun=.8,bes=1.1**-.75))):print('  ',ad,round(nuf(**x)),f'{100*(nuf(**x)/n0-1):+.0f}%')
if GB:
    g=m['15-G']>0;print('  kılıç dişlinin olduğu yerde kalan pay',end=' ');d=np.maximum(sum(m.values())-yi.TABAN,0);N=yi.denge(K[kes],d[kes],r,yil=2000);T=np.zeros(sh);T[kes]=N;print(round(T[g].sum()/K[g].sum(),2),'olmadığı yerde',round(T[~g].sum()/K[~g].sum(),2),'yoğun ölüm yerleri %4 üstü',round(100*float(K[(sum(m.values())>.04)].sum()/K.sum())))
if GB:
    def har(**x):
        d=sum(v*(GECE[t]*x.get('gece',1)+(1-GECE[t])*x.get('gun',1)) for t,v in m.items());b=x.get('bes',1);T=np.zeros(sh);T[kes]=yi.denge((K*b)[kes],np.maximum(d-yi.TABAN,0)[kes],r,yil=2000);return T
    P_=lambda T:(round(float(T.sum())),'kılıç dişli yerinde',round(float(T[g].sum())),'dışında',round(float(T[~g].sum())),'besininin %20 altında kalan yer %',round(100*float(K[(T<.2*K)].sum()/K.sum())))
    for ad,x in(('şimdi',{}),('küçük: gece -%10, gündüz -%10',dict(gece=.9,gun=.9,bes=.985)),('orta: gece -%25, gündüz -%20',dict(gece=.75,gun=.8,bes=.97)),('büyük: gece -%50, gündüz -%30',dict(gece=.5,gun=.7,bes=.95))):print('  davranış',ad,*P_(har(**x)))
    np.savez_compressed(S+f'insan/baski{F}.npz',once=har(),sonra=har(gece=.75,gun=.8,bes=.97),K=K,g=g,ia=q['ia'],ib=q['ib'],la=q['la'],lo=q['lo'],A=A,kara=q['kara'])
