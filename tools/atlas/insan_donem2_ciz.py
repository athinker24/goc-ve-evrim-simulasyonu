"""Dönem 2: ortak yer haritası ve ata nüfusunun rekabetle değişimi: python3 insan_donem2_ciz.py <çıktı.png>. Sayılar insan_rekabet.py serin uç, uzanma 0,5."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
S=os.environ['ATLAS_GECICI']+'/';Z=np.load(S+'insan/d2.npz');lo,la=Z['lon'],Z['lat'];K,A,C=Z['kara'],Z['c_A'],Z['c_C'];R=dict(a='#e79a4c',c='#2f7d5b',o='#7a1f0e')
q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[K]=to_rgb('#efece5');q[A]=to_rgb(R['a']);q[C]=to_rgb(R['c']);q[A&C]=to_rgb(R['o'])
plt.rcParams['font.family']='DejaVu Sans';f,(x,b)=plt.subplots(2,1,figsize=(7.2,8.7),dpi=200,height_ratios=[3.1,1]);x.imshow(q,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.013,interpolation='nearest');x.set_xlim(6,25);x.set_ylim(2,17.5)
x.legend(handles=[Patch(color=R[k],label=l) for k,l in(('a','ata'),('c','orman insansısı'),('o','ikisi aynı yerde: ata yarıdan çoğunu yitiriyor'))],loc='upper left',fontsize=10,framealpha=.95,edgecolor='none');x.set_xticks([10,15,20],['10° D','15°','20°']);x.set_yticks([5,10,15],['5° K','10°','15°']);x.set_title('Dönem 2: 3,67 ile 3,34 milyon yıl önce',loc='left',fontsize=12.5,weight='bold')
y=['Güneydoğu','Kuzeydoğu','Batı','Orta'];o=[17,39,46,69];s=[8,24,46,66];p=np.arange(4);b.barh(p,o,.62,color='#f3dcc0');b.barh(p,s,.62,color=R['a'])
for i in p:b.text(o[i]+1,i,f'{o[i]} → {s[i]}' if o[i]!=s[i] else f'{o[i]}, değişmiyor',va='center',fontsize=10)
b.set_yticks(p,y,fontsize=10.5);b.invert_yaxis();b.set_xlim(0,84);b.set_xticks([]);b.set_title('Ata nüfusu, bin birey: orman insansısı yokken → varken',loc='left',fontsize=11,weight='bold')
for z in(x,b):z.tick_params(length=0,colors='#444');[t.set_visible(False) for t in z.spines.values()]
f.tight_layout(pad=.8);f.savefig(sys.argv[1])
