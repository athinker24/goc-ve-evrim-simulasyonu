"""Büyük beyinli biçim küçük beyinlinin yerine geçebilir mi: python3 insan_secilim.py <dönem> <ev|karsi> <yeni beyin> <eski beyin> [kök katları] [ölüm çarpanları]
insan_kusak.py'nin eksiği: orada iki biçim eşit hızla ürüyor sayılmıştı. Yerli denge: r1(1-(N/K)^2)=m. Yeni: r2(1-(1-m/r1)/(1+g)^2)-m'. m: tabanın üstündeki yırtıcı ölümü, g: besin değişimi (kök katı, beyin bedeli BEDEL). r: insan_bakim2 (US). ARA1: eski biçimin doğum aralığı (yoksa paylaşımsız).
Yazılan: doğum aralığına göre kuşaktaki kazanç %, ve kazancın %+0,5 olması için gereken aralık ile kişi başına paylaşım."""
import os,sys,numpy as np;Y0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Y0);A_=sys.argv[1:];F,nere,b2,b1=A_[0],A_[1],float(A_[2]),float(A_[3]);KK=[float(q) for q in (A_[4] if len(A_)>4 else '1,1.25,1.5').split(',')];OC=[float(q) for q in (A_[5] if len(A_)>5 else '1').split(',')]
S=os.environ['ATLAS_GECICI']+'/';BED=float(os.environ.get('BEDEL','.022'));TB=.02;ARA_D=os.environ.get('D_AD');os.environ['FAZ']=F
if nere=='karsi':
    os.environ.setdefault('DAV','1');ks=open(Y0+'/insan_kapi.py').read().split('AC_,KAP,NAB')[0]
    exec(compile(ks.replace('__file__','Y0+"/x"'),'k','exec'))
    Z=np.load(S+f'insan/{os.environ["KAPI"]}.npz')
else:exec(compile(open(Y0+'/insan_donem.py').read().split('O={u:oku(u)')[0].replace('__file__','Y0+"/x"'),'d','exec'))
import insan_bakim2 as bk
OP={}
for u in('ilik','serin'):
    for kk in(1.,)+tuple(q for q in KK if q!=1):os.environ['KOK']=str(kk);OP[u,kk]=oku(u)
R={}
for u,p in(('ilik','i_'),('serin','c_')):
    q=OP[u,1.];LO,LA=np.meshgrid(q['lo'],q['la'])
    if nere=='karsi':
        N=Z['N'] if u=='ilik' else Z['N_ac'];kar=Z['kar'];yr={'karşı kıta':kar,'  kapıya yakın (5 B doğusu)':kar&(LO>-5),'  orta (5-20 B)':kar&(LO<-5)&(LO>-20),'  batı ucu':kar&(LO<-20)}
    else:
        D=np.load(S+f'insan/d{F}{os.environ.get("D_EK","")}.npz');N=D['N'+p+'A'];yr={'doğu ve orta':(LO>13)&(LA<16.6),'batı':(LO<13)&(LA<16.6),'kuzey':(LA>16.6)}
    m0=q['av']['A'][np.ix_(q['ia'],q['ib'])];R[u]={}
    for ad,w in yr.items():
        g=N*w;t=g.sum()
        if t<.5:continue
        o=lambda z:float((np.nan_to_num(z)*g).sum()/t)
        R[u][ad]=(t,max(o(m0)-TB,0),{k:o(OP[u,k]['yo']['A']/np.maximum(q['yo']['A'],1e-9))-1 for k in KK})
if os.environ.get('YAZ'): # yer yer kazanç (kuşakta %), aralık YAZ yıl, kök KK[-1], US .31: insan/secilim<dönem>_<nere>.npz
    bk.US=.31;d=lambda b:(13*(b/400)**.31,4.5*(b/400)**.31);r1=bk.r(d(b1)[0],float(os.environ.get('ARA1',d(b1)[1])))/100;r2=bk.r(d(b2)[0],float(os.environ['YAZ']))/100;W={}
    for u in R:
        q=OP[u,1.];m0=q['av']['A'][np.ix_(q['ia'],q['ib'])];m=np.maximum(m0-TB,0);g=np.nan_to_num(OP[u,KK[-1]]['yo']['A']/np.maximum(q['yo']['A'],1e-9),nan=1.);W[u]=(2500*(r2*(1-(1-np.minimum(m/r1,.95))/np.maximum(g*(1-BED),.1)**2)-((m+TB)*OC[-1]-TB))).astype(np.float32)
    np.savez_compressed(S+f'insan/secilim{F}_{nere}{os.environ.get("SEK","")}.npz',la=q['la'],lo=q['lo'],**W);print('artış yeni',round(100*r2,2),'eski',round(100*r1,2),{u:{ad:round(float((W[u]*(Z['N'] if u=='ilik' else Z['N_ac'])*w).sum()/((Z['N'] if u=='ilik' else Z['N_ac'])*w).sum()),1) for ad,w in yr.items()} for u in R} if nere=='karsi' else '')
for US in(.5,.31):
    bk.US=US;d=lambda b:(13*(b/400)**US,4.5*(b/400)**US);r1=bk.r(d(b1)[0],float(os.environ.get('ARA1',d(b1)[1])))/100;i2,a2=d(b2);print(f'US {US} eski {b1:.0f} artış {100*r1:.2f} | yeni {b2:.0f} ilk doğum {i2:.1f}, doğal aralık {a2:.1f}')
    for u in R:
        for ad,(t,m,G) in R[u].items():
            for oc in OC:
                def sec(ar,g):
                    r2=bk.r(i2,ar)/100;m1=max(m,0);d1=min(m1/r1,.95);m2=(m+TB)*oc-TB;return 2500*(r2*(1-(1-d1)/((1+g)*(1-BED))**2)-m2)
                s=[]
                for k in KK:
                    lo,hi=1.2,a2
                    for _ in range(40):
                        md=(lo+hi)/2;lo,hi=(md,hi) if sec(md,G[k])>.5 else (lo,md)
                    kc=[c*max(a2-lo,0)/lo/n for c,n in((500,6),(900,4))];s.append(f'kök x{k} (besin %{100*G[k]:+.0f}): aralık {lo:.2f}, {kc[0]:.0f}-{kc[1]:.0f} kcal')
                print(f'  {u:5s} {ad:28s} {t:5.0f} bin ek ölüm {100*m:.2f} ölüm x{oc} | '+' | '.join(s))
