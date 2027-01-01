"""Halk yurtları, kasabalar ve yollar haritası: python3 son_kasaba_ciz.py <yayil> <kasaba.npz> <yol.npz> <png>"""
import sys,os,numpy as np,matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.collections import LineCollection;from matplotlib.lines import Line2D;from matplotlib.patches import Patch
Y,C,R=(np.load(x) for x in sys.argv[1:4]);K,la,lo=Y['K'],Y['la'],Y['lo'];ex=(lo[0],lo[-1],la[-1],la[0]);O=np.load(os.environ['ATLAS_GECICI']+'/ortam.npz');yuk=O['kara'].astype(bool)&(O['Z']>=3000);zo,zl=O['lon'],O['lat']
HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37.5,38),7:(20,35.9),8:(3,48.5),9:(12,57),10:(-26,47),11:(-6,46.5),12:(30,45)}
RK={1:'#e6d3ea',2:'#f3dcc0',3:'#f6e7a8',4:'#cfe3c4',5:'#e0d2c0',6:'#f2c9c4',7:'#ecd9a0',8:'#c3dcc9',9:'#d3daea',10:'#d5e6b5',11:'#bfe0e2',12:'#e9c3a8'}
f,x=plt.subplots(figsize=(7.2,7.4),dpi=220);q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[K]=to_rgb('#f1eee6');[q.__setitem__(K&(Y['halk']==h_),to_rgb(c_)) for h_,c_ in RK.items()];x.imshow(q,extent=ex,aspect=1.22,interpolation='nearest')

for h_ in RK:x.contour(lo,la,np.where(K,Y['halk']==h_,np.nan),[.5],colors='#777',linewidths=.5)
m=np.zeros(yuk.shape+(4,));m[yuk]=(.55,.5,.47,1);x.imshow(m,extent=(zo[0],zo[-1],zl[-1],zl[0]),aspect=1.22,interpolation='nearest')
kara=R['tur']==0;es=np.quantile(R['f'][kara],.45);S=np.stack([np.c_[R['x1'],R['y1']],np.c_[R['x2'],R['y2']]],1)
for z,c,a in((2,'#2f6fb0',.75),(1,'#2f6fb0',1),(0,'#b3341f',1)):
    g=(R['tur']==z)&(R['f']>=es*(1 if z==0 else 1));w=np.clip(.35+.5*np.log10(np.maximum(R['f'][g]/es,1)),.35,1.7);x.add_collection(LineCollection(S[g],colors=c,linewidths=w,alpha=a,capstyle='round'))
P=C['P']
for alt,ust,s,c in((1500,5000,3,'#222'),(5000,20000,13,'#222'),(20000,1e9,42,'#222')):
    g=(P>=alt)&(P<ust);x.scatter(C['lo'][g],C['la'][g],s=s,c=c,edgecolors='white',linewidths=.4,zorder=5)
for h,(a,b) in HM.items():x.text(a,b,str(h),ha='center',va='center',fontsize=7.5,fontweight='bold',color='#7a4a00',zorder=6,bbox=dict(boxstyle='circle,pad=.2',fc='#ffe9b8',ec='#7a4a00',lw=.6))
x.set_xlim(ex[:2]);x.set_ylim(ex[2:]);x.axis('off');x.set_title('2.000 yıl önce on iki halk, kasabalar ve yollar',loc='left',fontsize=12.5,fontweight='bold')
x.legend(handles=[Line2D([],[],color='#b3341f',lw=1.6,label='kara yolu'),Line2D([],[],color='#2f6fb0',lw=1.6,label='nehir ve kıyı yolu')]+[Line2D([],[],marker='o',ls='',ms=s,mfc='#222',mec='white',label=l) for s,l in((6.5,'20 binden çok'),(3.8,'5 ile 20 bin'),(2,'1,5 ile 5 bin'))]+[Patch(color='#8c807a',label='3.000 m üstü, kapalı')],loc='upper center',bbox_to_anchor=(.5,.01),ncol=3,fontsize=8.5,frameon=False)
f.savefig(sys.argv[4],bbox_inches='tight',pad_inches=.1)
