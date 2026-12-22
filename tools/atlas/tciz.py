import numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap,BoundaryNorm
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=__import__('os').environ['ATLAS_GECICI']+'/'
sl=np.load(S+'sl.npy');t=np.arange(len(sl))/1000
FZ=[4,3.67,3.34,3.01,2.68,2.35,2.02,1.69,1.36,1.03,.7,.37,0]
f=plt.figure(figsize=(15,17),facecolor='white')
f.text(.03,.977,'Üç kapı, üç ayrı takvim',fontsize=22,fontweight='bold',color='#191919')
f.text(.03,.96,'Deniz seviyesi: LR04 derin deniz kaydından ölçeklendi (son buzul −120 m). Eşikler: senin 16k haritandaki deniz tabanı.',fontsize=12,color='#666')
a=f.add_axes([.17,.68,.80,.25]);a.plot(t,sl,color='#666',lw=.9)
for h,c,l in((-21,'#f47230','ada −21 m'),(-45,'#257de0','güney −45 m')):
    a.axhline(h,color=c,lw=1.6);a.text(3.98,h-4,l,color='#191919',fontsize=11,va='top')
a.set_xlim(4,0);a.set_ylim(-132,34);a.set_yticks([0,-40,-80,-120]);a.set_ylabel('Deniz seviyesi, m',color='#666',fontsize=11)
b=f.add_axes([.17,.565,.80,.10]);b.set_xlim(4,0);b.set_ylim(3,0)
G=[('Köprü Kıstağı',t<=3,'#00b894'),('Ada',sl<=-21,'#f47230'),('Güney kapısı',sl<=-45,'#257de0')]
tab=[]
for i,(n,m,c) in enumerate(G):
    b.fill_between(t,i+.08,i+.62,where=m,step='mid',color=c,lw=0);b.text(4.03,i+.35,n,ha='right',va='center',fontsize=12.5,fontweight='bold',color='#191919')
    for k in range(12):
        q=(t<=FZ[k])&(t>FZ[k+1]) if k<11 else t<=FZ[k];p=100*m[q].mean();tab.append((n,k+1,round(p)))
        b.text((FZ[k]+FZ[k+1])/2,i+.8,f'%{p:.0f}',ha='center',va='center',fontsize=9.5,color='#666')
for x in(a,b):
    for k in FZ:x.axvline(k,color='#e7e7e7',lw=.8,zorder=0)
    [x.spines[z].set_visible(False) for z in x.spines];x.tick_params(length=0,colors='#666',labelsize=10.5)
a.set_xticks([(FZ[k]+FZ[k+1])/2 for k in range(12)]);a.set_xticklabels([f'Faz {k}' for k in range(1,13)]);a.xaxis.tick_top()
b.set_yticks([]);b.set_xticks([4,3,2,1,0]);b.set_xticklabels(['4 milyon yıl önce','3','2','1','bugün'])
d=np.load(S+'d0.45.npy');ex=[-45,45,-3,65]
for i,(h,tt,s) in enumerate(((0,'Bugün','Yalnız çöl kıstağı açık'),(35,'Deniz 35 m aşağıda','Ada iki kıtaya bağlı, güney kapısı kapalı'),(120,'Deniz 120 m aşağıda','Üçü de açık'))):
    x=f.add_axes([.03+.325*i,.255,.31,.24]);z=np.zeros(d.shape);z[d>0]=1;z[(d>0)&(d<=h)]=2
    x.imshow(z[::2,::2],extent=ex,aspect=1.18,cmap=ListedColormap(['#c9c9c9','#edf2f6','#f2a600']),vmin=0,vmax=2,interpolation='nearest');x.axis('off')
    x.text(0,1.09,tt,transform=x.transAxes,fontsize=14,fontweight='bold',color='#191919');x.text(0,1.03,s,transform=x.transAxes,fontsize=10.5,color='#666')
    for xy,c in(((-28.5,31),'#00b894'),((-19,30),'#f47230'),((7.5,10),'#257de0')):x.plot(*xy,'o',ms=15,mfc='none',mec=c,mew=2.4)
f.legend(handles=[Patch(color='#f2a600',label='Denizden çıkan sahanlık'),*[plt.Line2D([],[],marker='o',mfc='none',mec=c,mew=2.2,ms=11,lw=0,label=n) for n,_,c in G]],loc='upper left',bbox_to_anchor=(.02,.245),ncol=4,frameon=False,fontsize=11.5)
f.savefig(S+'takvim.png',dpi=120,bbox_inches='tight',pad_inches=.25)
for n in('Ada','Güney kapısı'):print(n,[p for a_,k,p in tab if a_==n])
for h in(-11,-21,-31,-35,-45,-55):
    print(h,[round(100*(sl[(t<=FZ[k])&(t>=FZ[k+1])]<=h).mean()) for k in range(12)],'ilk',t[sl<=h].max())
