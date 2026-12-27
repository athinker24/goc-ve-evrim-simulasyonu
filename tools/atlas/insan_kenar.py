"""Atanın orman kenarına yerleşmesi: python3 insan_kenar.py <dönem> <kapi eki, ORMAN_A ile> <kapi eki, temel>. Önce insan_donem.py ve insan_kapi.py ORMAN_A=10 EK_AD=_orman. Evinde orman insansısının bulunduğu ve bulunmadığı ormanda kazanılan yer (bin km2) ve birey (bin; rakip hayvan payı RAK .5, VARSAYIM). CIZ: harita, serin uç."""
import os,sys,numpy as np;S=os.environ['ATLAS_GECICI']+'/';F,a,b=sys.argv[1:4];RAK=float(os.environ.get('RAK',.5))
Z,O=np.load(S+f'insan/d{F}_orman.npz'),np.load(S+f'insan/d{F}.npz');K,L=np.load(S+f'insan/kapi{F}{a}.npz'),np.load(S+f'insan/kapi{F}{b}.npz');la,lo=Z['lat'],Z['lon']
for u,p in(('ilik','i_'),('serin','c_')):
    g=np.load(S+f'f{F}_{u}/ortam.npz');s=np.ix_((g['lat']<45)&(g['lat']>-2),(g['lon']>-20)&(g['lon']<48));al=g['A'][s]*1000;A,C=Z[p+'A'],O[p+'C'];N=Z['N'+p+'A'];of=A&np.isin(g['biom'][s],(1,4))
    for ad,m in(('orman insansısı var',of&C),('yok',of&~C)):print(u,ad,'yer',round(float(al[m].sum())),'birey, rakipsiz ve rakipli',round(float(N[m].sum()),1),round(float(N[m].sum()*(1-RAK)),1))
if os.environ.get('CIZ'):
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
    g=np.load(S+f'f{F}_serin/ortam.npz');A,B=g['lat'],g['lon'];w=np.ix_((A<26)&(A>-1),(B>-41)&(B<26));A,B=A[w[0].ravel()],B[w[1].ravel()]
    def koy(m,x,z):i,j=np.abs(x[:,None]-A).argmin(0),np.abs(z[:,None]-B).argmin(0);return m[np.ix_(i,j)]&(np.abs(x[i]-A)<.04)[:,None]&(np.abs(z[j]-B)<.04)[None]
    C=koy(O['c_C'],la,lo);e=koy(O['c_A'],la,lo)|koy(L['b_ac']&L['kar'],L['la'],L['lo']);y=(koy(Z['c_A'],la,lo)|koy(K['b_ac']&K['kar'],K['la'],K['lo']))&~e
    q=np.full((len(A),len(B),3),to_rgb('#dbe7ee'));q[g['kara'][w]]=to_rgb('#efece5');R=[('#d99a6c','savanda yaşayan ata',e),('#8fb39a','orman insansısının yeri',C&~e),('#1f5fa8','yeni: orman kenarı',y&~C)]
    for c,_,m in R:q[m]=to_rgb(c)
    plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(7.4,3.9),dpi=200);x.imshow(q,extent=(B[0],B[-1],A[-1],A[0]),aspect=1.03,interpolation='nearest');x.legend(handles=[Patch(color=c,label=n) for c,n,_ in R],loc='upper center',bbox_to_anchor=(.5,-.09),ncol=3,fontsize=9.5,frameon=False)
    x.set_xticks([-30,-15,0,15],['30° B','15° B','0°','15° D']);x.set_yticks([0,10,20],['0°','10° K','20°']);x.tick_params(length=0,colors='#555');[k.set_visible(False) for k in x.spines.values()];x.set_title(f'Dönem {F}: ata orman kenarına yerleşirse, buzul doruğu',loc='left',fontsize=12.5,weight='bold');f.savefig(os.environ['CIZ'],bbox_inches='tight',pad_inches=.12)
