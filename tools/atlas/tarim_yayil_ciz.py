"""Yayılma haritası: python3 tarim_yayil_ciz.py <tarim_yayil çıktısı> <png>. Üstte tarımın vardığı zaman, altta çiftçi merkezinden gelen soyun payı."""
import sys,numpy as np,matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
Z=np.load(sys.argv[1]);K,la,lo=Z['K'],Z['la'],Z['lo'];ex=(lo[0],lo[-1],la[-1],la[0]);HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37,39),7:(20,35),8:(3,46),9:(12,57),10:(-26,47)}
s=10000-Z['tc'];tar=K&(s>=0)&np.isfinite(s);cob=K&~tar&(Z['tp']<=10000)
f,X=plt.subplots(2,1,figsize=(7.2,15),dpi=170,gridspec_kw=dict(hspace=.1))
def ciz(x,sin,bas,ek):
    q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[K]=to_rgb('#efece5')
    if ek:q[cob]=to_rgb('#cbb9a0')
    for m,c,_ in sin:q[m]=to_rgb(c)
    x.imshow(q,extent=ex,aspect=1.22,interpolation='nearest');x.axis('off');x.set_title(bas,loc='left',fontsize=14,fontweight='bold')
    for h,(a,b) in HM.items():x.text(a,b,str(h),ha='center',va='center',fontsize=8,fontweight='bold',color='white',bbox=dict(boxstyle='circle,pad=.22',fc='#222',ec='white',lw=.7))
    x.legend(handles=[Patch(color=c,label=l) for _,c,l in sin]+([Patch(color='#cbb9a0',label='çobanlık')] if ek else [])+[Patch(color='#efece5',label='avcı toplayıcı' if ek else 'tarım yok')],loc='upper center',bbox_to_anchor=(.5,0),ncol=4,fontsize=8.5,frameon=False,handlelength=1.2,columnspacing=1.2)
B=[(9000,7000,'#0d3b2e','7.000 yıldan önce'),(7000,5000,'#1f7a5c','7.000 ile 5.000'),(5000,3000,'#6cb56a','5.000 ile 3.000'),(3000,-1,'#dbe38a','3.000 yıldan sonra')]
ciz(X[0],[(tar&(s<(a if a<9000 else 1e9))&(s>=b),c,l) for a,b,c,l in B],'Tarım ne zaman vardı (yıl önce)',True)
F=Z['F']*100;B=[(85,101,'#7a2f5d','%85 üstü'),(65,85,'#b0629a','%65 ile 85'),(45,65,'#d6a3c6','%45 ile 65'),(0,45,'#f0d9e8','%45 altı')]
ciz(X[1],[(tar&(F>=a)&(F<b),c,l) for a,b,c,l in B],'İlk çiftçinin soyunun payı',False)
f.savefig(sys.argv[2],bbox_inches='tight',pad_inches=.15)
