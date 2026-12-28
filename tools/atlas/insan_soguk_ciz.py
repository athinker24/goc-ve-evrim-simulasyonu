"""Ölçülmüş soğuk eğrisiyle insan haritası, gerçekçi yoğunluk (0,273 katı): python3 insan_soguk_ciz.py <png> [dunya17 eki]"""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
Z=np.load(os.environ['ATLAS_GECICI']+f'/insan/dunya17{sys.argv[2] if len(sys.argv)>2 else "_g"}.npz');la,lo,k,m,T=Z['la'],Z['lo'],Z['kara'],Z['bugun_yer'],Z['Tk'];y=100*.273*Z['bugun_N']/np.maximum(Z['al'],1e-9)
R=[(0,1,'#f6dfc0','1 altı'),(1,3,'#eeb27a','1 ile 3'),(3,8,'#d2713a','3 ile 8'),(8,999,'#8a3210','8 üstü')];g=np.full(k.shape+(3,),to_rgb('#dbe7ee'));g[k]=to_rgb('#c9ccc4')
for a,b,c,_ in R:g[m&(y>=a)&(y<b)]=to_rgb(c)
plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(7.6,7.5),dpi=200);e=(lo[0],lo[-1],la[-1],la[0]);x.imshow(g,extent=e,aspect=1/np.cos(np.radians(32)),interpolation='nearest')
from scipy import ndimage as nd
t=nd.gaussian_filter(np.where(k,T,np.nan_to_num(T)),4);x.contour(lo,la,np.where(k&(la[:,None]>34),t,np.nan),[-10],colors='#1d3f5e',linewidths=1.3)
x.set_xticks([-40,-20,0,20,40],['40° B','20°','0°','20°','40° D']);x.set_yticks([0,20,40,60],['0°','20° K','40°','60°']);x.tick_params(length=0,colors='#555');[s.set_visible(False) for s in x.spines.values()]
x.set_title('İnsan, yeni soğuk kuralıyla (100 km²\'ye düşen kişi)',loc='left',fontsize=12,weight='bold')
f.legend(handles=[Patch(color=c,label=n) for _,_,c,n in R]+[Patch(color='#c9ccc4',label='boş'),plt.Line2D([],[],color='#1d3f5e',label='eski sınır')],loc='lower center',ncol=6,fontsize=9,frameon=False);f.tight_layout(rect=(0,.035,1,1));f.savefig(sys.argv[1])
