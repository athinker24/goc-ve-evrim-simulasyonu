"""Yabani ekin haritaları: python3 tarim_yabani_ciz.py <tarim_yabani çıktısı> <yurt png> <ekinler png>. YURT önerisi tasarım."""
import sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
sys.argv,ar=[sys.argv[0],sys.argv[1]],sys.argv;import tarim_yabani_kume as k
plt.rcParams['font.family']='DejaVu Sans'
TR=dict(bugday='Buğday',arpa='Arpa',cavdar='Çavdar',yulaf='Yulaf',misir='Mısır',celtik='Çeltik',sorgum='Sorgum',dari='Darı',patates='Patates',tpatates='Tatlı patates',manyok='Manyok',yam='Yam',nohut='Nohut, mercimek',bezelye='Bezelye, bakla',borulce='Börülce',pamuk='Pamuk',keten='Keten',zeytin='Zeytin',uzum='Üzüm',hurma='Hurma',muz='Muz',seker='Şeker kamışı')
YURT=[('Kuzeybatı kıyısı',6,'#d9822b','bugday arpa nohut bezelye keten zeytin uzum yulaf cavdar'),('Güneybatı',3,'#2f7fc1','misir manyok muz seker'),('Güney ortası',2,'#1f9e89','celtik yam tpatates pamuk'),('Güneydoğu',1,'#a0468c','sorgum patates borulce'),('İç deniz kıyıları',4,'#b59a00','hurma dari')]
Z=k.Z;kara=Z['kara'];ex=(k.lo[0],k.lo[-1],k.la[-1],k.la[0])
def zemin(): q=np.full(kara.shape+(3,),to_rgb('#dbe7ee'));q[kara]=to_rgb('#efece5');return q
if __name__=='__main__':
    f,x=plt.subplots(figsize=(7.2,9.6),dpi=200);q=zemin()
    for ad,h,c,es in YURT:
        n=sum((Z[e]&(k.halk==h)).astype(int) for e in es.split());c=np.array(to_rgb(c));t=np.clip(.35+.65*n/n.max(),0,1)[...,None];m=n>0;q[m]=(t*c+(1-t)*np.array(to_rgb('#efece5')))[m]
    x.imshow(q,extent=ex,aspect=1.22,interpolation='nearest')
    for (ad,h,c,es),(tx,ty) in zip(YURT,[(-22.5,45.5),(-44,-5),(-16,-5),(13,-5),(13,27.5)]):
        x.text(tx,ty,ad,color=c,fontsize=10.5,fontweight='bold',va='top',bbox=dict(fc='white',ec='none',alpha=.75,pad=1.5));L=[TR[e] for e in es.split()]
        s='\n'.join(', '.join(L[i:i+2]) for i in range(0,len(L),2)) if h!=6 else 'Buğday, arpa, yulaf\nNohut, bezelye\nKeten, zeytin, üzüm\nÇavdar (kuzeyinde)'
        x.text(tx,ty-1.9,s,fontsize=8.6,color='#222',va='top',bbox=dict(fc='white',ec='none',alpha=.75,pad=1.5),linespacing=1.3)
    for h,(a,b) in k.HM.items():x.text(a,b,str(h),ha='center',va='center',fontsize=8,fontweight='bold',color='white',bbox=dict(boxstyle='circle,pad=.25',fc='#333',ec='white',lw=.8))
    x.set_ylim(-14,65);x.axis('off');x.set_title('Önerilen yabani ekin yurtları',loc='left',fontsize=14,fontweight='bold');x.text(0,.004,'Koyu: o yurdun ekinlerinden daha çoğu bir arada. Sayılar halkların merkezi.',transform=x.transAxes,fontsize=8,color='#555')
    f.savefig(ar[2],bbox_inches='tight',pad_inches=.15)
    f,X=plt.subplots(6,4,figsize=(9,14.6),dpi=170);X=X.ravel();i=0
    for ad,h,c,es in YURT:
        for e in es.split():
            q=zemin();q[Z[e]]=to_rgb('#9a9a9a');q[Z[e]&(k.halk==h)]=to_rgb(c);X[i].imshow(q,extent=ex,aspect=1.22,interpolation='nearest');X[i].set_title(TR[e],fontsize=10.5,color=c,fontweight='bold',loc='left',pad=3);i+=1
    [a.axis('off') for a in X];f.subplots_adjust(wspace=.04,hspace=.12);f.savefig(ar[3],bbox_inches='tight',pad_inches=.15)
