"""Son harita: python3 tarim_son_ciz.py <tarim_son çıktısı> <png>. Üstte 2.000 yıl önce geçim ve ilk kasabalar, altta bugün açılmış orman."""
import sys,os,json,numpy as np,matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch;from matplotlib.lines import Line2D
Z=np.load(sys.argv[1]);K,la,lo=Z['K'],Z['la'],Z['lo'];ex=(lo[0],lo[-1],la[-1],la[0]);HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37.5,38),7:(20,35),8:(3,48.5),9:(12,57),10:(-26,47)}
f,X=plt.subplots(2,1,figsize=(7.2,16),dpi=170,gridspec_kw=dict(hspace=.24))
def ciz(x,L,bas,taban,isaret=[]):
    q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[K]=to_rgb('#efece5')
    for m,c,_ in L:q[m]=to_rgb(c)
    x.imshow(q,extent=ex,aspect=1.22,interpolation='nearest');x.axis('off');x.set_title(bas,loc='left',fontsize=14,fontweight='bold')
    for h,(a,b) in HM.items():x.text(a,b,str(h),ha='center',va='center',fontsize=8,fontweight='bold',color='white',bbox=dict(boxstyle='circle,pad=.22',fc='#222',ec='white',lw=.7))
    x.legend(handles=[Patch(color=c,label=l) for _,c,l in L]+[Patch(color='#efece5',label=taban)]+isaret,loc='upper center',bbox_to_anchor=(.5,0),ncol=2 if isaret else 3,fontsize=9,frameon=False)
t,b,s=Z['tar'],Z['buyuk'],Z['sur']
ciz(X[0],[(t&~b,'#b9d38a','çapa tarımı'),(b,'#2f7d4f','büyük ölçekli: sabanlı ya da setli'),(s,'#d8a866','sürü'),(Z['su'],'#1668b5','sulanan vadi')],'2.000 yıl önce tarım, büyük nehirler ve kasabalar','avcı toplayıcı ya da boş',[Line2D([],[],marker='s',ls='',ms=8,mfc='#c0202a',mec='white',label='en erken üç kasaba adayı'),Line2D([],[],marker='s',ls='',ms=6,mfc='white',mec='black',label='çevresi en kalabalık on yer'),Line2D([],[],color='#1b3f8b',lw=1.6,label='büyük nehir (1.000 m³/s üstü)'),Line2D([],[],color='#c0202a',ls='--',lw=1.6,label='iki sıra arası havza')])
for n in json.load(open(os.environ['ATLAS_REPO']+'/data/su.json'))['nehirler']:
    xy=np.cumsum(np.asarray(n['p'],float).reshape(-1,2),0)/100;q=10**(np.asarray(n['q'],float)/10)
    for i in range(len(xy)-1):
        if q[i]>=1000:X[0].plot(*xy[i:i+2].T,color='#1b3f8b',lw=.35+.55*np.log10(q[i]/300),solid_capstyle='round')
for x in X:x.plot([-12.9,-10.6,-5.2,-4.2,-6.6,-12.6,-12.9],[46,54.3,54.3,51,42.6,42.9,46],'--',color='#c0202a',lw=1.5)
for a,c,*_ in Z['kas'][:3]:X[0].plot(a,c,'s',ms=9,mfc='#c0202a',mec='white',mew=1)
LO,LA=np.meshgrid(lo,la);q=np.where(K,Z['c2'],0)
for _ in range(10):
    i,j=np.unravel_index(q.argmax(),q.shape);X[0].plot(lo[j],la[i],'s',ms=5.5,mfc='white',mec='black',mew=1);q[np.hypot(LA-la[i],(LO-lo[j])*np.cos(np.radians(la[i])))*111.2<400]=0
X[0].set_xlim(ex[:2]);X[0].set_ylim(ex[2:])
g,o=Z['a0'],Z['orm'];ciz(X[1],[(o&(g<.1),'#1f5b3a','orman, %10’dan azı açılmış'),(o&(g>=.1)&(g<.3),'#6fa35a','%10 ile 30'),(o&(g>=.3)&(g<.5),'#d9c465','%30 ile 50'),(o&(g>=.5),'#b5562b','%50’den çoğu')],'Bugün açılmış orman (150 milyon kişiyle, kaba tahmin)','orman değil')
f.savefig(sys.argv[2],bbox_inches='tight',pad_inches=.15)
