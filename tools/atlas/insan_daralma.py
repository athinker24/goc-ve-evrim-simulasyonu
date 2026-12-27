"""İki dönem arasında ata ve orman insansısı nerede daralıyor, neden: python3 insan_daralma.py <önceki> <sonraki>. Yöre yöre alan (bin km2) ve nüfus (bin, rekabetten önce); yitirilen yerin sonraki dönemdeki biyomu."""
import os,sys,numpy as np;S=os.environ['ATLAS_GECICI']+'/';a,b=sys.argv[1:3];YO={'güneydoğu':(17,20,2.5,7.7),'orta':(12,19.5,7.7,12.8),'kuzeydoğu':(19.5,25,8.4,16.6),'batı':(5,12,7,12.8),'kuzey kıyısı':(19.5,24.5,16.6,23)}
X,Y=[np.load(S+f'insan/d{f}.npz') for f in(a,b)];la,lo=X['lat'],X['lon'];LO,LA=np.meshgrid(lo,la)
for u,p in(('ilik','i_'),('serin','c_')):
    e,g=[np.load(S+f'f{f}_{u}/ortam.npz') for f in(a,b)];s=np.ix_((e['lat']<45)&(e['lat']>-2),(e['lon']>-20)&(e['lon']<48));al=g['A'][s]*1000
    for t in'AC':
        m,n=X[p+t],Y[p+t];r={k:[round(float(v)) for v in(al[m&w].sum(),al[n&w].sum(),X['N'+p+t][w].sum(),Y['N'+p+t][w].sum())] for k,(q,z,c,d) in YO.items() for w in[(LO>q)&(LO<z)&(LA>c)&(LA<d)]};y=m&~n
        print(u,t,'alan önce, sonra; nüfus önce, sonra',r);print('   yitirilen',round(float(al[y].sum())),'kazanılan',round(float(al[n&~m].sum())),'| yitirilenin yeni biyomu %',{int(k):round(100*float(al[y&(g['biom'][s]==k)].sum()/al[y].sum())) for k in np.unique(g['biom'][s][y])} if y.any() else 'yok') if y.sum()<5 else print('   yitirilen',round(float(al[y].sum())),'kazanılan',round(float(al[n&~m].sum())),'| yitirilenin yeni biyomu %',{int(k):round(100*float(al[y&(g['biom'][s]==k)].sum()/al[y].sum())) for k in np.unique(g['biom'][s][y])},'yağış',round(float(e['Py'][s][y].mean())),'->',round(float(g['Py'][s][y].mean())),'soğuk ay',round(float(e['Tk'][s][y].mean()),1),'->',round(float(g['Tk'][s][y].mean()),1),'denize giden',round(float(al[y&~g['kara'][s]].sum())))
K,L=[np.load(S+f'insan/kapi{f}{ek}.npz') for f,ek in((a,sys.argv[3]),(b,sys.argv[4]))] if len(sys.argv)>4 else (None,None)
if K is not None:
    s=None
    for u,m,n in(('ilik',K['b_']&K['kar'],L['b_']&L['kar']),('serin',K['b_ac']&K['kar'],L['b_ac']&L['kar'])):
        g=np.load(S+f'f{b}_{u}/ortam.npz');s=np.ix_(np.abs(g['lat'][:,None]-K['la']).argmin(0),np.abs(g['lon'][:,None]-K['lo']).argmin(0));y=m&~n;al=g['A'][s]*1000;print(u,'karşı kıta yitirilen',round(float(al[y].sum())),'kazanılan',round(float(al[n&~m].sum())),'yeni biyomu %',{int(k):round(100*float(al[y&(g['biom'][s]==k)].sum()/al[y].sum())) for k in np.unique(g['biom'][s][y])})
    if os.environ.get('CIZ'):
        import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
        A,B=g['lat'],g['lon'];w=np.ix_((A<26)&(A>-1),(B>-41)&(B<26));A,B=A[w[0].ravel()],B[w[1].ravel()];q=np.full((len(A),len(B),3),to_rgb('#dbe7ee'));q[g['kara'][w]]=to_rgb('#efece5')
        def koy(m,x,z):i,j=np.abs(x[:,None]-A).argmin(0),np.abs(z[:,None]-B).argmin(0);return m[np.ix_(i,j)]&(np.abs(x[i]-A)<.04)[:,None]&(np.abs(z[j]-B)<.04)[None]
        on=koy(X['c_A'],la,lo)|koy(m,K['la'],K['lo']);so=koy(Y['c_A'],la,lo)|koy(n,K['la'],K['lo']);q[so]=to_rgb('#d99a6c');q[on&~so]=to_rgb('#8e1f14')
        plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(7.4,3.9),dpi=200);x.imshow(q,extent=(B[0],B[-1],A[-1],A[0]),aspect=1.03,interpolation='nearest');x.legend(handles=[Patch(color='#d99a6c',label=f'dönem {b}: ata yaşıyor'),Patch(color='#8e1f14',label=f'dönem {a}\'den sonra yitirilen')],loc='upper center',bbox_to_anchor=(.5,-.09),ncol=2,fontsize=10,frameon=False)
        x.set_xticks([-30,-15,0,15],['30° B','15° B','0°','15° D']);x.set_yticks([0,10,20],['0°','10° K','20°']);x.tick_params(length=0,colors='#555');[k.set_visible(False) for k in x.spines.values()];x.set_title(f'Dönem {b}: ata nerede çekiliyor, buzul doruğu',loc='left',fontsize=12.5,weight='bold');f.savefig(os.environ['CIZ'],bbox_inches='tight',pad_inches=.12)
