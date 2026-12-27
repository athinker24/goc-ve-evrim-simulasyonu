"""İki insansının ortak yerde besin paylaşımı ve yöre yöre alet koşulları: FAZ=2 python3 insan_rekabet.py. Önce insan_donem.py, DERE=1 insan_sinama.py.
Ortak yerde meyve bölüşülür. a: atanın yoksul mevsim yiyeceğinde meyvenin payı (kalanı kök, orman insansısı yemez). c: orman insansısının meyvesinden atanın da erişebildiği pay (UZAN, VARSAYIM .5; tepe dallarına ata ulaşamaz).
Denge: nA+a*nC=1, nC+c*nA=1 (her biri kendi besin tavanına oranla). Sonra yırtıcı eklenir."""
import os,sys,json,numpy as np;os.environ.setdefault('EK_AD','_rk')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));S=os.environ['ATLAS_GECICI']+'/';F=int(os.environ.get('FAZ','2'))
import insan_besin as be;from scipy import ndimage as nd
YO={'güneydoğu':(17,20,2.5,7.7),'orta':(12,19.5,7.7,12.8),'kuzeydoğu':(19.5,25,8.4,16.6),'batı':(5,12,7,12.8),'kuzey kıyısı':(19.5,24.5,16.6,23)};Z=np.load(S+f"insan/d{F}{os.environ.get('GIR','')}.npz");la,lo=Z['lat'],Z['lon'];LO,LA=np.meshgrid(lo,la)
X=np.load(S+'insan_sabit.npz');ay=be.ayarla();print('sabit',X.files)
for u,p in(('ilik','i_'),('serin','c_')):
    e=np.load(S+f'f{F}_{u}/ortam.npz');s=np.ix_((e['lat']<45)&(e['lat']>-2),(e['lon']>-20)&(e['lon']<48));w=(slice((la>24).sum(),(la>0).sum()),slice((lo<4).sum(),(lo<26).sum()));k=lambda x:x[s][w];t=lambda x:np.stack([k(q) for q in x]).astype(float)
    P,T=t(e['P']),t(e['T']);bi,ku,al=k(e['biom']),k(e['kurak']),k(e['A'])*1000;D=np.load(S+f'insan/kita/dere_f{F}_{u}.npz');dy=nd.distance_transform_edt(~((X['dq'][s]>=.5)|(D['qk']>=.05)))[w]*(la[0]-la[1])*111.195
    A,C,NA,NC=(Z[p+'A'][w],Z[p+'C'][w],Z['N'+p+'A'][w],Z['N'+p+'C'][w]);lx,ly=LO[w],LA[w];r=be.yog(P,T,bi,ku,dy<2,ay);a=np.clip((r['ya']-r['u'])/np.maximum(r['ya'],1e-6),0,1);or_=A&C;kut=lambda n:(lx>YO[n][0])&(lx<YO[n][1])&(ly>YO[n][2])&(ly<YO[n][3])
    print(u,'nüfus',round(NA.sum()),round(NC.sum()),'ortak yer bin km2',round(float(al[or_].sum())),'orada meyve payı a',round(float(np.average(a[or_],weights=NA[or_])),2),'ata/orman ins. yoğunluk ortak yerde',round(float(NA[or_].sum()/al[or_].sum()),2),round(float(NC[or_].sum()/al[or_].sum()),2))
    for c in(.25,.5,.75):
        for ek,aa in(('',a),(' kök yarı',np.clip(a+(1-a)/2,0,1))):
            nA=(1-aa)/(1-aa*c);nC=(1-c)/(1-aa*c);QA=np.where(or_,NA*nA,NA);QC=np.where(or_,NC*nC,NC);print('  uzanma',c,ek,'ata',round(float(QA.sum())),{n:round(float(QA[kut(n)].sum()/NA[kut(n)].sum()),2) for n in YO},'orman ins.',round(float(QC.sum())))
            if ek:break
    for kk in(.15,.225,.3):
        for ra in(.25,.15,.4):
            z=be.yog(P,T,bi,ku,dy<2,ay,kok=kk,rakip=ra)['A'];print('  kök',kk,'yer maymunu payı',ra,'besin tavanı',round(float((z*al)[A].sum())),{n:round(float((z*al)[A&kut(n)].sum()/al[A&kut(n)].sum()),2) for n in YO})
    kv=X['kuv'][s][w]<=13;vk=X['volk'][s][w]<=13;ck=(nd.distance_transform_edt(~((X['cakil'][s]<=150)&(X['dq'][s]>0)))[w]*(la[0]-la[1])*111.195)<=10
    M=np.load(S+f'f{F}_{u}/maske3.npz');i=np.minimum(np.searchsorted(-M['lat'],-la[w[0]]),len(M['lat'])-1);j=np.minimum(np.searchsorted(M['lon'],lo[w[1]]),len(M['lon'])-1);BM=M['BM'][np.ix_(i,j)];Y=np.load(S+f'f{F}_yayilim.npz')
    tur=lambda n:np.unpackbits(Y[p+n])[:M['A'].size].reshape(M['A'].shape).astype(bool)[np.ix_(i,j)] if p+n in Y.files else np.zeros(A.shape,bool)
    pk=lambda q,m:round(100*float(NA[q&m].sum()/NA[m].sum()));koku=1-a
    for n in YO:
        m=A&kut(n);print('  ',n,'birey bin',round(float(NA[m].sum())),'kökün yoksul mevsim payı %',round(100*float(np.average(koku[m],weights=NA[m]))),'volkanik taş %',pk(vk|ck,m),'kuvars %',pk(kv,m),'iki taştan biri %',pk(vk|ck|kv,m),'otobur kg/km2',round(float(np.average(BM[m],weights=NA[m]))),{q:pk(tur(q),m) for q in('pachycrocuta','megantereon','protocyon','paradolichopithecus')})
    print('  bütün yerin yüzdesi, ata / orman insansısı',{q:(round(100*al[A&tur(q)].sum()/al[A].sum()),round(100*al[C&tur(q)].sum()/al[C].sum())) for q in('paradolichopithecus','pachycrocuta','protocyon','megantereon','pithecophaga','homotherium','huracan','hyaenodon')})
