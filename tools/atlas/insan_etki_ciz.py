"""İnsandan sonra iri otçulların kalan payı: python3 insan_etki_ciz.py <png>. 44 kg üstü otçul türlerin göz başına kalan payı, bugünkü harita."""
import os,sys,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import insan_etki as e
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
_,k=e.kos('dunya17.npz',ver=True);T=[t for t in k if ':' not in t and 'otobur' in e.kd(t) and e.kg(t)>=44];a=sum(k[t][0]*1. for t in T);b=sum(k[t][0]*k[t][1] for t in T);p=np.where(a>0,b/np.maximum(a,1),np.nan);kara=e.D['n']['kara']>0;A=e.D['n']['A']*1e3
R=[(-1,.1,'#8f2d1b','%10 altı'),(.1,.5,'#d98a4a','%10 ile 50'),(.5,.9,'#a9bf8f','%50 ile 90'),(.9,9,'#3f7a55','%90 üstü')];g=np.full(kara.shape+(3,),to_rgb('#dbe7ee'));g[kara]=to_rgb('#eeeae1')
for x,y,c,n in R:m=kara&(p>=x)&(p<y);g[m]=to_rgb(c);print(n,'milyon km2',round(float(A[m].sum())/1e3,1))
lo,la=e.D['n']['lon'],e.D['n']['lat'];plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(7.6,7.5),dpi=200);x.imshow(g,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1/np.cos(np.radians(32)),interpolation='nearest')
x.set_xticks([-40,-20,0,20,40],['40° B','20°','0°','20°','40° D']);x.set_yticks([0,20,40,60],['0°','20° K','40°','60°']);x.tick_params(length=0,colors='#555');[s.set_visible(False) for s in x.spines.values()]
x.set_title('İnsan yayılınca iri otçulların kalan payı (44 kg üstü)',loc='left',fontsize=12,weight='bold');f.legend(handles=[Patch(color=c,label=n) for _,_,c,n in R]+[Patch(color='#eeeae1',label='iri otçul yok')],loc='lower center',ncol=5,fontsize=9,frameon=False);f.tight_layout(rect=(0,.035,1,1));f.savefig(sys.argv[1])
