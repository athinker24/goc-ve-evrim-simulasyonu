"""2.000 yıl önceki başlangıç: python3 tarim_baslangic_ciz.py <eski yayil> <yeni yayil> <yeni nufus> <yeni son> <png>. Üç harita: eski varış, yeni varış, 2.000 yıl önce nüfus ve kasaba adayları."""
import sys,numpy as np,matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch;from matplotlib.lines import Line2D
E,Y,N,S=(np.load(x) for x in sys.argv[1:5]);K,la,lo=Y['K'],Y['la'],Y['lo'];ex=(lo[0],lo[-1],la[-1],la[0])
HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37.5,38),7:(20,35),8:(3,48.5),9:(12,57),10:(-26,47),11:(-9.5,45.5),12:(34.5,39.5)}
f,X=plt.subplots(3,1,figsize=(7.2,22.5),dpi=150,gridspec_kw=dict(hspace=.22))
R=[(7000,1e9,'#6b2c12','7.000’den önce'),(5000,7000,'#b5562b','7.000 ile 5.000'),(3000,5000,'#dd9a4b','5.000 ile 3.000'),(2000,3000,'#f0d78c','3.000 ile 2.000'),(0,2000,'#9dc7d8','son 2.000 yılda')]
t=lambda Z:10000-np.minimum(Z['tc'],Z['tp']);cev=Y['halk']==12
def ciz(x,L,bas,taban,isaret=[],no=range(1,13)):
    q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[K]=to_rgb('#efece5')
    for m,c,_ in L:q[m&K]=to_rgb(c)
    x.imshow(q,extent=ex,aspect=1.22,interpolation='nearest');x.contour(lo,la,np.where(K,cev,np.nan),[.5],colors='#c0202a',linewidths=1.5,linestyles='--');x.axis('off');x.set_title(bas,loc='left',fontsize=13.5,fontweight='bold')
    for h in no:a,b=HM[h];x.text(a,b,str(h),ha='center',va='center',fontsize=8,fontweight='bold',color='white',bbox=dict(boxstyle='circle,pad=.22',fc='#c0202a' if h==12 else '#222',ec='white',lw=.7))
    x.legend(handles=[Patch(color=c,label=l) for _,c,l in L]+[Patch(color='#efece5',label=taban)]+isaret,loc='upper center',bbox_to_anchor=(.5,0),ncol=3,fontsize=9,frameon=False)
for x,Z,b,no in((X[0],E,'Önce: tarım ve sürü kaç yıl önce varıyor',range(1,12)),(X[1],Y,'Şimdi: doğuda kum darısı da başlıyor',range(1,13))):ciz(x,[(np.isfinite(t(Z))&(t(Z)>=a)&(t(Z)<u),c,l) for a,u,c,l in R],b,'avcı toplayıcı ya da boş',[Line2D([],[],color='#c0202a',ls='--',label='atlanan doğu')],no)
n=N['n2000']/np.maximum(N['A'],1)*K;ciz(X[2],[(n>=a,c,l) for a,c,l in((.05,'#dfe8cf','1’den az'),(1,'#a9cf8f','1 ile 3'),(3,'#4f9d5d','3 ile 6'),(6,'#14532d','6’dan çok'))],'2.000 yıl önce km²’de kişi: 32,7 milyon','neredeyse boş',[Line2D([],[],marker='s',ls='',ms=7,mfc='#c0202a',mec='white',label='çevresi en kalabalık on yer')])
LO,LA=np.meshgrid(lo,la);q=np.where(K,S['c2'],0)
for _ in range(10):
    i,j=np.unravel_index(q.argmax(),q.shape);X[2].plot(lo[j],la[i],'s',ms=6.5,mfc='#c0202a',mec='white',mew=1);q[np.hypot(LA-la[i],(LO-lo[j])*np.cos(np.radians(la[i])))*111.2<400]=0
for x in X:x.set_xlim(ex[:2]);x.set_ylim(ex[2:])
f.savefig(sys.argv[5],bbox_inches='tight',pad_inches=.15)
