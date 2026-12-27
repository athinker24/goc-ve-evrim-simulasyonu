"""Kopuk orman parçası (dönem 2, serin uç): python3 insan_kopuk_ciz.py <çıktı.png>. Önce insan_donem.py FAZ=2."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch;from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';Z=np.load(S+'insan/d2.npz');lo,la=Z['lon'],Z['lat'];K,C=Z['kara'],Z['c_C'];qk=np.load(S+'insan/kita/dere_f2_serin.npz')['qk'];LO,LA=np.meshgrid(lo,la);L,_=nd.label(C,np.ones((3,3)))
t=(LO>21.6)&(LO<23.6)&(LA>8.8)&(LA<11.4)&C;b=np.bincount(L[t]);b[0]=0;P=L==b.argmax()
R=dict(c='#2f7d5b',p='#c4511d',g='#1f6fb0',k='#9cc4e4');q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[K]=to_rgb('#efece5');q[K&~C&(qk>=.05)]=to_rgb(R['k']);q[K&~C&(qk>=.2)]=to_rgb(R['g']);q[C]=to_rgb(R['c']);q[P]=to_rgb(R['p'])
plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(7.2,7.8),dpi=200);x.imshow(q,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.02,interpolation='nearest');x.set_xlim(19,24.6);x.set_ylim(8.2,14.2)
y=lambda s,p,u:x.annotate(s,p,u,fontsize=10.5,ha='center',arrowprops=dict(arrowstyle='-',lw=1),bbox=dict(fc='white',ec='none',alpha=.93,pad=2.5))
y('Aralık 8 ile 11 km',(21.35,9.85),(20.1,8.65));y('Kopuk topluluk\n41 bin birey',(22.8,10.3),(24,9.3))
x.legend(handles=[Patch(color=R[k],label=l) for k,l in(('c','ana topluluğun ormanı'),('p','kopuk topluluğun ormanı'),('g','dere, geçit sayılan'),('k','daha küçük dere, geçit sayılmayan'))],loc='upper left',fontsize=9.8,framealpha=.95,edgecolor='none')
x.set_xticks([20,22,24],['20° D','22°','24°']);x.set_yticks([9,11,13],['9° K','11°','13°']);x.tick_params(length=0,colors='#555');[s.set_visible(False) for s in x.spines.values()];x.set_title('Dönem 2: kuzeydoğudaki kopuk orman',loc='left',fontsize=12.5,weight='bold');f.tight_layout(pad=.6);f.savefig(sys.argv[1]);print(P.sum())
