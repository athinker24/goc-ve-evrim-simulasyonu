"""Dönem 13 görseli: kopuk kalan iki topluluk. python3 faz_ciz13.py (önce FAZ=13 faz_yayil.py). Çıktı ATLAS_GECICI/faz13.png"""
import os,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
S=os.environ['ATLAS_GECICI']+'/';Z=np.load(S+'f13_yayilim.npz');M={k:np.load(S+f'f13_{k}/maske3.npz') for k in('ilik','serin')};la,lo=M['ilik']['lat'],M['ilik']['lon'];LO,LA=np.meshgrid(lo,la);sh=LO.shape
u=lambda k:np.unpackbits(Z[k])[:LO.size].reshape(sh).astype(bool)
plt.rcParams['font.family']='DejaVu Sans';f,ax=plt.subplots(2,2,figsize=(8,5.9),dpi=200,gridspec_kw=dict(hspace=.12,wspace=.08));C=('#c44f1c','#8fb0a0')
for r,(t,ad,kut,cep) in enumerate((('vulpes-alopecoides','Tilki (Vulpes)',(-34,46,38,68),(LA>46.5)&(LA<54.5)&(LO>-19)&(LO<-10.5)),('16-C','Ada yer kuşu',(-20,-2,24,36),LO<-12))):
    for j,(x,k,b) in enumerate((('i','ilik','ılık çağ'),('c','serin','buzul dibi'))):
        a=ax[r,j];q=np.full(sh+(3,),to_rgb('#dbe7ee'));q[M[k]['kara']]=to_rgb('#efece5');m=u(x+'_'+t);q[m&~cep]=to_rgb(C[1]);q[m&cep]=to_rgb(C[0]);a.imshow(q,extent=(lo[0],lo[-1],la[-1],la[0]),interpolation='nearest',aspect=1/np.cos(np.radians((kut[2]+kut[3])/2)));a.set_xlim(kut[:2]);a.set_ylim(kut[2:]);a.set_xticks([]);a.set_yticks([]);a.set_title(f'{ad}, {b}',loc='left',fontsize=10.5);[s.set_visible(False) for s in a.spines.values()]
        if t=='16-C' and x=='i':a.annotate('940 km²',(-16.2,30.4),(-19.3,26.2),fontsize=9,color=C[0],arrowprops=dict(arrowstyle='-',color=C[0]))
f.legend(handles=[Patch(color=C[0],label='kopuk topluluk'),Patch(color=C[1],label='türün kalanı (adada güney kardeşiyle)')],loc='lower center',ncol=2,frameon=False,fontsize=10);f.suptitle('Dönem 13: ayrı türe dönüşen iki topluluk (öneri)',x=.125,ha='left',fontsize=12.5,weight='bold',y=1.0);f.savefig(S+'faz13.png',bbox_inches='tight',pad_inches=.12)
