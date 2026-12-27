"""İki kıtadaki atanın ortamı ne kadar farklı: python3 insan_fark.py <dönem> <kapi eki>. Nüfus ağırlıklı: en sıcak ay, yağış, kurak ay, açık savan payı, yoksul üç ayda yiyecekteki kök ve sert tohum payı (insan_besin, KOK: kök verimi, .15)."""
import os,sys,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import insan_besin as be
S=os.environ['ATLAS_GECICI']+'/';F,ek=sys.argv[1:3];ay=be.ayarla();K=np.load(S+f'insan/kapi{F}{ek}.npz');D=np.load(S+f'insan/d{F}.npz');X=np.load(S+'insan_sabit.npz')
for u,p in(('ilik','i_'),('serin','c_')):
    e=np.load(S+f'f{F}_{u}/ortam.npz');A,B=e['lat'],e['lon']
    for ad,a,b,N in(('evinde',D['lat'],D['lon'],D['N'+p+'A']),('karşı',K['la'],K['lo'],(K['N'] if u=='ilik' else K['N_ac'])*K['kar'])):
        k=np.ix_((a<25)&(a>0),(b>-45)&(b<26));a,b,N=a[(a<25)&(a>0)],b[(b>-45)&(b<26)],N[k];s=np.ix_(np.abs(A[:,None]-a).argmin(0),np.abs(B[:,None]-b).argmin(0));P=e['P'][(slice(None),)+s].astype(np.float32);T=e['T'][(slice(None),)+s].astype(np.float32);bi=e['biom'][s];ku=e['kurak'][s]
        z=be.yog(P,T,bi,ku,X['dq'][s]>=.5,ay,kok=float(os.environ.get('KOK','.15')));t=np.stack([np.take_along_axis(z['f'],((z['ay']+i)%12)[None],0)[0] for i in range(3)]).mean(0);ks=z['u']/np.maximum(z['u']+t,1e-9);LO,LA=np.meshgrid(b,a)
        for n,w in((('bütün',LO>-99),('doğu',LO>16),('batı',LO<12)) if ad=='evinde' else (('bütün',LO>-99),('batı yarı',LO<-15),('doğu yarı',LO>-15))):
            g=N*w;g=g/g.sum();o=lambda y:round(float((y*g).sum()),1);print(u,ad,n,'en sıcak ay',o(T.max(0)),'yağış',o(P.sum(0)),'kurak ay',o(ku),'açık savan %',round(100*float(g[bi==3].sum())),'kök payı %',round(100*o(ks*100)/100))
