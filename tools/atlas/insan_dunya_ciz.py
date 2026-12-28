"""İnsanın bugünkü haritası: python3 insan_dunya_ciz.py <çıktı png> [çıktı eki]. Önce insan_dunya.py."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
Z=np.load(os.environ['ATLAS_GECICI']+f'/insan/dunya17{sys.argv[2] if len(sys.argv)>2 else ""}.npz');la,lo,k,m=Z['la'],Z['lo'],Z['kara'],Z['bugun_yer'];y=Z['bugun_N']/np.maximum(Z['al'],1e-9)
R=[(0,.3,'#f3c89b','0,3 altı'),(.3,.6,'#dd8142','0,3 ile 0,6'),(.6,99,'#9c3d12','0,6 üstü')];g=np.full(k.shape+(3,),to_rgb('#dbe7ee'));g[k]=to_rgb('#ebe6da');g[k&~m&(Z['Tk']<-10)]=to_rgb('#c3cbd3')
for a,b,c,_ in R:g[m&(y>=a)&(y<b)]=to_rgb(c)
plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(7.6,7.5),dpi=200);x.imshow(g,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1/np.cos(np.radians(32)),interpolation='nearest')
kw=dict(fontsize=9,color='#1c2a33',ha='center',va='center',bbox=dict(fc='white',ec='none',alpha=.82,pad=1.8))
for a,b,t in((18.5,6.2,'1  başlangıç'),(7.2,9.4,'2  güney kapısı'),(24.6,28.7,'3  doğu çölü'),(-28.3,31.2,'4  kıstak')):x.text(a,b,t,**kw)
x.set_xticks([-40,-20,0,20,40],['40° B','20°','0°','20°','40° D']);x.set_yticks([0,20,40,60],['0°','20° K','40°','60°']);x.tick_params(length=0,colors='#555');[s.set_visible(False) for s in x.spines.values()]
x.set_title('İnsanın dünyası, 1650 bin yıl sonra (kişi / km², üst sınır)',loc='left',fontsize=12,weight='bold')
f.legend(handles=[Patch(color=c,label=n) for _,_,c,n in R]+[Patch(color='#ebe6da',label='susuz ya da ulaşılmadı'),Patch(color='#c3cbd3',label='çok soğuk')],loc='lower center',ncol=5,fontsize=9,frameon=False,bbox_to_anchor=(.5,.0));f.tight_layout(rect=(0,.035,1,1));f.savefig(sys.argv[1])
