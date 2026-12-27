"""python3 insan_oynak_ciz.py <çıktı.png>; önce insan_oynak.py'nin girdileri"""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import insan_arazi as a
S=os.environ['ATLAS_GECICI']+'/';O={u:a.oku(u,S) for u in('ilik','serin','kuru','yas')};o=O['serin'];K=o['kara'];la,lo=o['la'],o['lo'];e=np.load(S+'f1_serin/ortam.npz');s=np.ix_((e['lat']<24)&(e['lat']>0),(e['lon']>5)&(e['lon']<25));v=np.load(S+'insan_sabit.npz')['volkan'][s]
n=sum(O[u]['A'].astype(int) for u in O);y=o['A']|o['orman'];plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(1,2,figsize=(10,6.1),dpi=200)
def ciz(ax,kat,bas):
    q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[K]=to_rgb('#efece5')
    for c,m,_ in kat:q[K&m]=to_rgb(c)
    ax.imshow(q,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.013,interpolation='nearest');ax.set_xlim(8,25);ax.set_ylim(2,17);ax.set_title(bas,loc='left',fontsize=12,weight='bold');ax.set_xticks([10,15,20],['10° D','15°','20°']);ax.set_yticks([5,10,15],['5° K','10°','15°']);ax.tick_params(length=0,colors='#555');[k.set_visible(False) for k in ax.spines.values()];ax.legend(handles=[Patch(color=c,label=l) for c,_,l in kat],loc='upper left',fontsize=9,framealpha=.93,edgecolor='none')
ciz(x[0],[('#d9cfa8',y,'ata ya da orman insansısının yeri'),('#eb9a5b',y&(v==4),'volkan tehlikesi yüksek'),('#a8281e',y&(v==5),'volkan tehlikesi çok yüksek')],'Volkanlar')
ciz(x[1],[('#e9c987',(n>=1)&(n<4),'ata bazı iklimlerde yaşar'),('#2f7d5b',n==4,'ata dördünde de yaşar')],'Dört iklim denemesi')
f.tight_layout(pad=.8);f.savefig(sys.argv[1])
