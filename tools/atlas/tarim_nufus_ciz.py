"""Nüfus görseli: python3 tarim_nufus_ciz.py <tarim_nufus çıktısı> <png> [duyarlılık npz...]. Üstte 2.000 yıl önceki yoğunluk ve sulanan vadiler, altta nüfusun artışı."""
import sys,numpy as np,matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch;from scipy import ndimage as nd
Z=np.load(sys.argv[1]);K,la,lo,A=Z['K'],Z['la'],Z['lo'],Z['A'];ex=(lo[0],lo[-1],la[-1],la[0]);HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37,39),7:(20,35),8:(3,46),9:(12,57),10:(-26,47)}
f,X=plt.subplots(2,1,figsize=(7.2,12.2),dpi=170,gridspec_kw=dict(hspace=.24,height_ratios=[2.35,1]));x=X[0]
y=Z['n2000']/np.maximum(A,1);q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[K]=to_rgb('#efece5')
B=[(.1,.5,'#f3d9a4','0,1 ile 0,5'),(.5,1.5,'#e8a45c','0,5 ile 1,5'),(1.5,3.5,'#c9592f','1,5 ile 3,5'),(3.5,1e9,'#7c1d1d','3,5 üstü')]
for a,b,c,_ in B:q[K&(y>=a)&(y<b)]=to_rgb(c)
v=(Z['va']>0)&(Z['sut']>=2000);q[v]=to_rgb('#1668b5')
x.imshow(q,extent=ex,aspect=1.22,interpolation='nearest');x.axis('off');x.set_title('2.000 yıl önce nüfus (km²’de kişi)',loc='left',fontsize=14,fontweight='bold')
for h,(a,b) in HM.items():x.text(a,b,str(h),ha='center',va='center',fontsize=8,fontweight='bold',color='white',bbox=dict(boxstyle='circle,pad=.22',fc='#222',ec='white',lw=.7))
x.legend(handles=[Patch(color='#efece5',label='0,1 altı')]+[Patch(color=c,label=l) for *_,c,l in B]+[Patch(color='#1668b5',label='sulanan vadi')],loc='upper center',bbox_to_anchor=(.5,0),ncol=3,fontsize=9,frameon=False)
x=X[1];Y=np.arange(0,10001,1000);n=lambda z:np.array([z[f'n{i}'].sum()/1e6 for i in Y]);m=Y>=2000
D=np.array([n(np.load(g)) for g in sys.argv[3:]]);x.fill_between(Y[m],D.min(0)[m],D.max(0)[m],color='#c9592f',alpha=.18,lw=0,label='denemelerin aralığı');N=n(Z);x.plot(Y[m],N[m],color='#c9592f',lw=2.4,label='Dünyam')
hy=np.exp(np.interp(1950-Y-1700,[-10000,-5000,1,500],np.log([4.4,19,232,253])))*A.sum()/1.3e8;x.plot(Y[m],hy[m],color='#555',lw=1.4,ls='--',label='Yeryüzü (HYDE), kara oranıyla')
for i in(3000,2000):x.annotate(f'{N[i//1000]:.0f} milyon',(i,N[i//1000]),(-6,8),textcoords='offset points',ha='right',fontsize=9.5,color='#8c3414',fontweight='bold')
x.set_xlim(10000,2000);x.set_ylim(0);x.set_xticks(range(2000,10001,2000),[f'{i//1000}.000' for i in range(2000,10001,2000)]);x.set_xlabel('yıl önce',fontsize=9);x.set_title('Nüfus (milyon)',loc='left',fontsize=14,fontweight='bold');x.legend(frameon=False,fontsize=9,loc='upper left');[x.spines[k].set_visible(False) for k in('top','right')];x.grid(axis='y',color='#eee')
f.savefig(sys.argv[2],bbox_inches='tight',pad_inches=.15)
