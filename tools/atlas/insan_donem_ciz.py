"""Dönem yayılma haritası (serin uç): python3 insan_donem_ciz.py <çıktı.png>. Önce insan_donem.py."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt,matplotlib.patheffects as pe;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
S=os.environ['ATLAS_GECICI']+'/';Z=np.load(S+'insan/d1.npz');lo,la=Z['lon'],Z['lat'];K=Z['kara'];A,C,t=Z['c_A'],Z['c_C'],Z['ilk_A']
R=dict(a0='#7a1f0e',a1='#cc5a22',a2='#eda856',c='#2f7d5b',o='#8a7a2b')
q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[K]=to_rgb('#efece5');q[C]=to_rgb(R['c']);k=A&~C;q[k&(t<=.1)]=to_rgb(R['a0']);q[k&(t>.1)&(t<=10)]=to_rgb(R['a1']);q[k&(t>10)]=to_rgb(R['a2']);q[A&C]=to_rgb(R['o'])
plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(7.6,8),dpi=200);x.imshow(q,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.013,interpolation='nearest');x.set_xlim(6,25);x.set_ylim(1.5,19)
def y(s,p,u,**w):x.annotate(s,p,u,fontsize=10.5,ha='center',color='#1f1f1f',arrowprops=dict(arrowstyle='-',lw=1,color='#1f1f1f'),bbox=dict(fc='white',ec='none',alpha=.92,pad=2.5),**w)
y('Ata: başlangıç',(18.6,6.2),(12.6,4.6),weight='bold');y('Orman insansısı: başlangıç',(20.8,12.4),(20.4,17.6),weight='bold');y('Batıya yaklaşık\n12 bin yılda',(11.6,9.2),(9,6));y('Güneydoğu ormanına\nyaklaşık 10 bin yılda',(20,4.6),(22.3,6.4))
x.legend(handles=[Patch(color=R[k],label=l) for k,l in(('a0','ata: başlangıç'),('a1','ata: ilk 10 bin yıl'),('a2','ata: sonra'),('c','orman insansısı'),('o','ikisi birlikte'))],loc='upper left',fontsize=9.8,framealpha=.93,edgecolor='none')
x.set_xticks([10,15,20],['10° D','15°','20°']);x.set_yticks([5,10,15],['5° K','10°','15°']);x.tick_params(length=0,colors='#555');[s.set_visible(False) for s in x.spines.values()];x.set_title('Dönem 1: 4,00 ile 3,67 milyon yıl önce',loc='left',fontsize=12.5,weight='bold');f.tight_layout(pad=.6);f.savefig(sys.argv[1])
