"""Atanın besine göre yoğunluğu ve ayların yiyeceği: python3 insan_besin_ciz.py <çıktı.png>"""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb,ListedColormap,BoundaryNorm
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from insan_besin import *
S=os.environ['ATLAS_GECICI']+'/';o=oku('serin',S);r=yog(**o,ay=ayarla());A=o['mA']&o['kara'];plt.rcParams['font.family']='DejaVu Sans';f,(x,y)=plt.subplots(2,1,figsize=(7,9.6),dpi=200,gridspec_kw=dict(height_ratios=[2.3,1]))
q=np.full(A.shape+(3,),to_rgb('#dbe7ee'));q[o['kara']]=to_rgb('#eeebe4');E_=(o['lo'][0],o['lo'][-1],o['la'][-1],o['la'][0]);x.imshow(q,extent=E_,aspect=1.013,interpolation='nearest')
R=['#f3c98b','#e08e45','#b8501f','#6d1f0c'];im=x.imshow(np.where(A,r['A'],np.nan),extent=E_,aspect=1.013,interpolation='nearest',cmap=ListedColormap(R),norm=BoundaryNorm([0,.4,.6,.9,3],4))
x.set_xlim(8,25);x.set_ylim(2,17);x.set_xticks([10,15,20],['10° D','15°','20°']);x.set_yticks([5,10,15],['5° K','10°','15°'])
from matplotlib.patches import Patch;x.legend(handles=[Patch(color=c,label=l) for c,l in zip(R,('0,4 birey/km² altı','0,4 ile 0,6','0,6 ile 0,9','0,9 üstü'))],loc='upper left',fontsize=10,framealpha=.93,edgecolor='none');x.set_title('Ata nerede sık, nerede seyrek yaşar',loc='left',fontsize=12.5,weight='bold')
t=o['a'][A];w=[float((t*z[A]).sum()/t.sum()) for z in r['f']];k=float((t*r['u'][A]).sum()/t.sum());ay=['Oca','Şub','Mar','Nis','May','Haz','Tem','Ağu','Eyl','Eki','Kas','Ara'];y.bar(ay,w,color='#7fa86b',width=.72,label='meyve ve filiz');y.bar(ay,[k]*12,bottom=w,color='#8a5a33',width=.72,label='kök ve sert tohum');y.set_ylim(0,.72);y.legend(loc='upper left',fontsize=9.5,frameon=False,ncol=2);y.set_yticks([]);y.set_title('Yıl içinde yiyecek: nüfusu en yoksul aylar belirler',loc='left',fontsize=12.5,weight='bold')
for z in(x,y):z.tick_params(length=0,colors='#555',labelsize=9.5);[s.set_visible(False) for s in z.spines.values()]
f.tight_layout(pad=.8,h_pad=1.6);f.savefig(sys.argv[1])
