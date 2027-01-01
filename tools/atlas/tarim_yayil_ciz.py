"""Yayılma haritası: python3 tarim_yayil_ciz.py <tarim_yayil çıktısı> <png>. Üstte geçim biçimi, altta tarımın ya da sürünün vardığı zaman."""
import sys,numpy as np,matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
Z=np.load(sys.argv[1]);K,la,lo=Z['K'],Z['la'],Z['lo'];ex=(lo[0],lo[-1],la[-1],la[0]);HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37,39),7:(20,35),8:(3,46),9:(12,57),10:(-26,47)}
tar=K&(Z['tc']<=10000);cob=K&(Z['tp']<=10000);s=10000-np.minimum(Z['tc'],Z['tp']);var=tar|cob
f,X=plt.subplots(2,1,figsize=(7.2,15),dpi=170,gridspec_kw=dict(hspace=.1))
def ciz(x,sin,bas):
    q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[K]=to_rgb('#efece5')
    for m,c,_ in sin:q[m]=to_rgb(c)
    x.imshow(q,extent=ex,aspect=1.22,interpolation='nearest');x.axis('off');x.set_title(bas,loc='left',fontsize=14,fontweight='bold')
    for h,(a,b) in HM.items():x.text(a,b,str(h),ha='center',va='center',fontsize=8,fontweight='bold',color='white',bbox=dict(boxstyle='circle,pad=.22',fc='#222',ec='white',lw=.7))
    x.legend(handles=[Patch(color=c,label=l) for _,c,l in sin]+[Patch(color='#efece5',label='avcı toplayıcı ya da boş')],loc='upper center',bbox_to_anchor=(.5,0),ncol=4,fontsize=8.5,frameon=False,handlelength=1.2,columnspacing=1.2)
ciz(X[0],[(tar,'#3f8f5b','tarla (ve ahır hayvanı)'),(cob,'#c98a3c','sürü (dere boyunda küçük tarla)')],'Kim nasıl geçiniyor (bugüne doğru)')
B=[(9000,7000,'#0d3b2e','7.000 yıldan önce'),(7000,5000,'#1f7a5c','7.000 ile 5.000'),(5000,3000,'#6cb56a','5.000 ile 3.000'),(3000,-1,'#dbe38a','3.000 yıldan sonra')]
ciz(X[1],[(var&(s<a)&(s>=b),c,l) for a,b,c,l in B],'Tarla ya da sürü ne zaman vardı (yıl önce)')
f.savefig(sys.argv[2],bbox_inches='tight',pad_inches=.15)
