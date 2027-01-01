"""Dağ sırası ve yeni halk sınırı: python3 dag_sinir_ciz.py <yayil çıktısı> <png>. Üst: doğu yarısı, 3.000 m üstü ve geçitler; alt: dünya, tarımın varışı."""
import sys,os,numpy as np,matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch;from matplotlib.lines import Line2D
Y=np.load(sys.argv[1]);K,la,lo,H=Y['K'],Y['la'],Y['lo'],Y['halk'];O=np.load(os.environ['ATLAS_GECICI']+'/ortam.npz');zl,zo=O['lat'],O['lon'];yuk=O['kara'].astype(bool)&(O['Z']>=3000)
HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37.5,38),7:(20,35),8:(3,48.5),9:(12,57),10:(-26,47),11:(-9.5,45.5),12:(30,45)}
RK={7:'#e3b05f',8:'#9cc3a0',9:'#b9c6dd',12:'#d98c86',1:'#cdb6d6'}
f,X=plt.subplots(2,1,figsize=(7.2,14.6),dpi=150,gridspec_kw=dict(hspace=.2));ex=(lo[0],lo[-1],la[-1],la[0])
def no(x,hs):
    for h in hs:a,b=HM[h];x.text(a,b,str(h),ha='center',va='center',fontsize=9,fontweight='bold',color='white',bbox=dict(boxstyle='circle,pad=.22',fc='#c0202a' if h==12 else '#222',ec='white',lw=.7))
def taban(renk):
    q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[K]=to_rgb('#efece5')
    for m,c in renk:q[m&K]=to_rgb(c)
    return q
x=X[0];x.imshow(taban([(H==h,c) for h,c in RK.items()]),extent=ex,aspect=1.3,interpolation='nearest')
q=np.zeros(yuk.shape+(4,));q[yuk]=(.2,.17,.16,1);x.imshow(q,extent=(zo[0],zo[-1],zl[-1],zl[0]),aspect=1.3,interpolation='nearest')
for a,b,t,ha,dx in((9.8,39.4,'1.950 m','center',0),(39.4,42.0,'1.300 m','center',0)):x.plot(a,b,'o',ms=11,mfc='none',mec='#0b57d0',mew=2.4);x.text(a+dx,b-2.9,t,ha=ha,fontsize=10,color='#0b57d0',fontweight='bold',bbox=dict(fc='white',ec='none',alpha=.8,pad=1))
no(x,(7,8,9,12));x.set_xlim(-4,43.5);x.set_ylim(28,63);x.axis('off');x.set_title('12 yalnız sıranın kuzeyinde, güney kıyısı 7’de',loc='left',fontsize=13.5,fontweight='bold')
x.legend(handles=[Patch(color=RK[h],label=f'{h}') for h in(7,8,9,12)]+[Patch(color='#332b29',label='3.000 m üstü'),Line2D([],[],marker='o',ls='',ms=9,mfc='none',mec='#0b57d0',mew=2,label='sıranın iki geçidi')],loc='upper center',bbox_to_anchor=(.5,0),ncol=3,fontsize=9.5,frameon=False)
x=X[1];t=10000-np.minimum(Y['tc'],Y['tp']);R=[(7000,1e9,'#6b2c12','7.000’den önce'),(5000,7000,'#b5562b','7.000 ile 5.000'),(3000,5000,'#dd9a4b','5.000 ile 3.000'),(2000,3000,'#f0d78c','3.000 ile 2.000'),(0,2000,'#9dc7d8','son 2.000 yılda')]
x.imshow(taban([(np.isfinite(t)&(t>=a)&(t<u),c) for a,u,c,_ in R]),extent=ex,aspect=1.22,interpolation='nearest')
for h in HM:x.contour(lo,la,np.where(K,H==h,np.nan),[.5],colors='#222',linewidths=.7)
no(x,HM);x.axis('off');x.set_xlim(ex[:2]);x.set_ylim(ex[2:]);x.set_title('Tarım ve sürü kaç yıl önce varıyor, dağ aşılmadan',loc='left',fontsize=13.5,fontweight='bold')
x.legend(handles=[Patch(color=c,label=l) for _,_,c,l in R]+[Patch(color='#efece5',label='avcı toplayıcı ya da boş')],loc='upper center',bbox_to_anchor=(.5,0),ncol=3,fontsize=9,frameon=False)
f.savefig(sys.argv[2],bbox_inches='tight',pad_inches=.15)
