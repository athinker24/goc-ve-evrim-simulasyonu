"""Yontma ve et: python3 insan_et.py <dönem> . Önce insan_donem.py. (1) taş bilgisinin yöreler arasında aşması gereken en geniş taşsız kuşak; (2) leşten alınan pay ile sırtlan riskinin ata nüfusuna net etkisi.
Leş eti = otobur x 0,1 ölüm x 0,5 yenebilir. Yontan ata: SEC yörelerinde volkanik taşa ulaşan. RISK: sırtlanın olduğu yerde yontan ataya yılda eklenen ölüm. Hepsi VARSAYIM. CAKIL_MM: ırmağın taşıdığı bu irilikte ve üstü taş da kaynak sayılır (önce insan_cakil.py). TABAN_TAS=1: açılan deniz tabanında kuvars çakılı var sayılır."""
import os,sys,numpy as np;Y0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Y0);S=os.environ['ATLAS_GECICI']+'/'
import insan_besin as be,insan_yirtici as yi;from scipy import ndimage as nd
F=int(sys.argv[1]);gc_=float(os.environ.get('GECE_C',1));gd_=float(os.environ.get('GUN_C',1));kf_=(float(os.environ.get('KUTLE',36))/36)**-.75
for k_ in yi.PAY['A']:yi.PAY['A'][k_]*=yi.GECE[k_]*gc_+(1-yi.GECE[k_])*gd_
X=np.load(S+'insan_sabit.npz');ay=be.ayarla();Z=np.load(S+f'insan/d{F}.npz');la,lo=Z['lat'],Z['lon'];w=(slice((la>24).sum(),(la>0).sum()),slice((lo<4).sum(),(lo<26).sum()));lx,ly=np.meshgrid(lo[w[1]],la[w[0]]);km=(la[0]-la[1])*111.195;E8=np.ones((3,3))
YO={'güneydoğu':(17,20,2.5,7.7),'orta':(12,19.5,7.7,12.8),'kuzeydoğu':(19.5,25,8.4,16.6),'batı':(5,12,7,12.8),'kuzey kıyısı':(19.5,24.5,16.6,23)};kut=lambda n:(lx>YO[n][0])&(lx<YO[n][1])&(ly>YO[n][2])&(ly<YO[n][3])
for u,p in(('ilik','i_'),('serin','c_')):
    e=np.load(S+f'f{F}_{u}/ortam.npz');s=np.ix_((e['lat']<45)&(e['lat']>-2),(e['lon']>-20)&(e['lon']<48));k=lambda x:x[s][w];t=lambda x:np.stack([k(q) for q in x]).astype(float);D=np.load(S+f'insan/kita/dere_f{F}_{u}.npz');al=k(e['A'])*1000;kara=k(e['kara'])
    dy=nd.distance_transform_edt(~((X['dq'][s]>=.5)|(D['qk']>=.05)))[w]*km;r=be.yog(t(e['P']),t(e['T']),k(e['biom']),k(e['kurak']),dy<2,ay,rakip=be.rakipler(S,F,p,la[w[0]],lo[w[1]]),kok=.15*float(os.environ.get('KOK',1)));r['A']=np.where(np.isin(k(e['biom']),(1,4)),r['A']*(1-float(os.environ.get('ORMAN_RAK',0))),r['A']);a=np.clip((r['ya']-r['u'])/np.maximum(r['ya'],1e-6),0,1);A,C=Z[p+'A'][w],Z[p+'C'][w];yo=kf_*np.nan_to_num(r['A']*np.where(A&C,(1-a)/(1-a*.5),1))*A
    vk=(X['volk'][s][w]<=13)|(nd.distance_transform_edt(~((X['cakil'][s]<=150)&(X['dq'][s]>0)))[w]*km<=10);kv=X['kuv'][s][w]<=13
    mm=float(os.environ.get('CAKIL_MM',0))
    if mm:q_=np.load(S+f'insan/cakil_f{F}_{u}.npz');yk=lambda x:nd.distance_transform_edt(~(q_[x]>=mm))[w]*km<=13;kv=kv|yk('kuv');vk=vk|yk('vol')
    if os.environ.get('TABAN_TAS') and 'sahan' in e.files:kv=kv|(nd.distance_transform_edt(~k(e['sahan']))*km<=13)
    M=np.load(S+f'f{F}_{u}/maske3.npz');i=np.minimum(np.searchsorted(-M['lat'],-la[w[0]]),len(M['lat'])-1);j=np.minimum(np.searchsorted(M['lon'],lo[w[1]]),len(M['lon'])-1);sh=M['A'].shape;ij=np.ix_(i,j);BM=M['BM'];Y=np.load(S+f'f{F}_yayilim.npz');tur=lambda n:np.unpackbits(Y[p+n])[:M['A'].size].reshape(sh).astype(np.float32) if p+n in Y.files else np.zeros(sh,np.float32)
    G=kara&(nd.distance_transform_edt(~(A|C))*km<=float(os.environ.get('GEC',12)))
    for ad,ta in(('volkanik',vk),('volkanik + kuvars',vk|kv)):
        d=nd.distance_transform_edt(~(ta&A))*km
        for x,y in(('kuzeydoğu','orta'),('kuzeydoğu','güneydoğu'),('kuzeydoğu','batı')):
            def bag(g):
                L,_=nd.label(G&(d<=max(g/2,1)),E8);m=lambda n:np.bincount(L[ta&A&vk&kut(n)] if n!='orta' else L[ta&A&kut(n)],minlength=L.max()+1);P,Q=m(x),m(y);P[0]=Q[0]=0;return P.any() and Q.any() and P.argmax()==Q.argmax()
            print(F,u,ad,x,'->',y,'en geniş taşsız kuşak km',next((g for g in range(2,600,4) if bag(g)),None))
    pen=np.ix_(np.flatnonzero((M['lat']>-1)&(M['lat']<26)),np.flatnonzero((M['lon']>3)&(M['lon']<27)))
    m0=sum(q*tur(n) for n,q in yi.PAY['A'].items());sr=tur('pachycrocuta');r0=yi.artis(float(os.environ.get('ILK',13)),float(os.environ.get('ARA',4.5)));top=lambda y:(lambda K:(np.add.at(K,ij,al*y),K)[1])(np.zeros(sh))
    def nuf(sec,pay,risk):
        z=vk&A&sum(kut(n) for n in sec).astype(bool);ek=np.where(z,BM[ij]*.05*pay*1500/(1400*365)*kf_,0);K=top(yo+ek);zz=top(yo*z)/np.maximum(top(yo),1e-9);N=np.zeros(sh);N[pen]=yi.denge(K[pen],np.maximum(m0+risk*sr*zz-yi.TABAN,0)[pen],r0,yil=2000);f=np.where(K>0,N/np.maximum(K,1e-9),0)[ij]*al*(yo+ek);return f.sum(),f[z].sum(),float((ek*al)[z].sum()/((yo+ek)*al)[z].sum())
    # bilgi alanı: kuzeydoğunun volkanik taşından başlar, taş kaynakları arası en çok TASI*2 km (iki komşu yurt da 13 km'den taş getirir)
    kay=A&(vk|kv);d=nd.distance_transform_edt(~kay)*km;L,_=nd.label(G&(d<=float(os.environ.get('TASI',13))),E8);c=np.bincount(L[A&vk&kut('kuzeydoğu')],minlength=L.max()+1);c[0]=0;B=kay&(L==c.argmax())
    def nuf(z,pay,risk):
        ek=np.where(z,BM[ij]*.05*pay*1500/(1400*365)*kf_,0);K=top(yo+ek);zz=top(yo*z)/np.maximum(top(yo),1e-9);N=np.zeros(sh);N[pen]=yi.denge(K[pen],np.maximum(m0+risk*sr*zz-yi.TABAN,0)[pen],r0,yil=2000);f=np.where(K>0,N/np.maximum(K,1e-9),0)[ij]*al*(yo+ek);return f.sum(),f[z].sum(),float((ek*al)[z].sum()/f[z].sum()),f
    t0=nuf(B,0,0);f=t0[3];print(F,u,'ata',round(t0[0],1),'yontan',round(t0[1],1),'alan',round(float(al[B].sum())),{n:round(float(f[B&kut(n)].sum()),1) for n in YO},'sırtlanla %',round(100*float(f[B&(sr[ij]>0)].sum()/f[B].sum())),'volkanik %',round(100*float(f[B&vk].sum()/f[B].sum())),'otobur',round(float(np.average(BM[ij][B],weights=f[B]))))
    for pay in(() if os.environ.get('KISA') else (.01,.03,.05,.1)):
        n0=nuf(B,pay,0);lo_,hi=0,.03
        for _ in range(7):
            md=(lo_+hi)/2;lo_,hi=(md,hi) if nuf(B,pay,md)[0]>t0[0] else (lo_,md)
        print('   leş payı %',round(100*pay),'yediğinde et %',round(100*n0[2]),'risksiz nüfus',round(n0[0],1),'kazancı silen ek ölüm, yılda binde',round(1000*lo_,1))
    np.savez_compressed(S+f'insan/yontma{F}{"" if u=="serin" else "_ilik"}.npz',f=f,B=B,A=A,lat=np.linspace(ly.max(),ly.min(),A.shape[0]),lon=np.linspace(lx.min(),lx.max(),A.shape[1]))
    if u=='serin' and os.environ.get('CIZ'):
        import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
        R=dict(a='#ecd3ae',b='#c4511d',s='#1f5fa8');g=np.full(A.shape+(3,),to_rgb('#dbe7ee'));g[kara]=to_rgb('#efece5');g[A]=to_rgb(R['a']);g[A&vk&~B]=to_rgb(R['s']);g[B]=to_rgb(R['b'])
        plt.rcParams['font.family']='DejaVu Sans';fg,x=plt.subplots(figsize=(7.4,6.6 if F<5 else 8.4),dpi=200);x.imshow(g,extent=(lx.min(),lx.max(),ly.min(),ly.max()),aspect=1.013,interpolation='nearest');x.set_xlim(6,25);x.set_ylim(2,17.5 if F<5 else 23.5)
        x.legend(handles=[Patch(color=R[c],label=l) for c,l in(('b','yontma bilgisi ulaşıyor, taş var'),('s','volkanik taş var, bilgi ulaşmıyor'),('a','ata yaşıyor, yontma yok'))],loc='upper left',fontsize=9.8,framealpha=.95,edgecolor='none')
        x.set_xticks([10,15,20],['10° D','15°','20°']);x.set_yticks([5,10,15],['5° K','10°','15°']);x.tick_params(length=0,colors='#555');[c.set_visible(False) for c in x.spines.values()];x.set_title(f'Dönem {F}: düzenli yontma nereye yayılıyor',loc='left',fontsize=12.5,weight='bold');fg.tight_layout(pad=.6);fg.savefig(os.environ['CIZ'])
