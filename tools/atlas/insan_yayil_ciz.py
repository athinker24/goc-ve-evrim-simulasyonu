"""ESKİ: yerine insan_donem.py geçti, sonuçları geçersiz. Dönem 1 insansı yayılma haritası: python3 insan_yayil_ciz.py <çıktı.png>. Önce insan_yayil.py."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
S=os.environ['ATLAS_GECICI']+'/';Z=np.load(S+'insan/f1.npz');M=np.load(S+'f1_serin/maske3.npz');lon,lat=Z['lon'],Z['lat'];kes=np.ix_(np.isin(M['lat'],lat),np.isin(M['lon'],lon));sh=M['A'].shape
g=np.load(S+'f1_yayilim.npz')['gc'][kes];C=np.unpackbits(np.load(S+'sinama/f1_serin.npz')['m_C'])[:M['A'].size].reshape(sh).astype(bool)[kes]&(g==1)
R=dict(c='#2f7d5b',b='#bcd6c6',a0='#6d1f0c',a1='#c4511d',a2='#e79a4c');q=np.full(g.shape+(3,),to_rgb('#dbe7ee'));q[M['kara'][kes]]=to_rgb('#cfcbc3');q[g==1]=to_rgb('#eeebe4');q[C]=to_rgb(R['b']);q[Z['c_C']|Z['i_C']]=to_rgb(R['c'])
a=Z['c_A']|Z['i_A'];t=Z['ilk_A'];q[a&(t<=.1)]=to_rgb(R['a0']);q[a&(t>.1)&(t<=10)]=to_rgb(R['a1']);q[a&(t>10)]=to_rgb(R['a2'])
plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(8,8),dpi=200);x.imshow(q,extent=(lon[0],lon[-1],lat[-1],lat[0]),aspect=1/np.cos(np.radians(9)),interpolation='nearest');x.set_xlim(6,25);x.set_ylim(1,19)
y=lambda s,p,u,**k:x.annotate(s,p,u,fontsize=10.5,ha='center',color='#1f1f1f',arrowprops=dict(arrowstyle='-',lw=1,color='#1f1f1f'),bbox=dict(fc='white',ec='none',alpha=.92,pad=2.5),**k)
y('Başlangıç',(18.6,6.6),(22.6,4.6),weight='bold');y('Yağmur ormanı şeridi',(18.1,7.5),(12.4,4.6));y('Boş kalan orman',(20.3,9.9),(23,7));y('Batı çekirdeği: 11 bin yılda',(10.3,9.2),(9.8,13.2))
x.legend(handles=[Patch(color=R[k],label=l) for k,l in(('a0','ata: başlangıç'),('a1','ata: ilk 10 bin yıl'),('a2','ata: sonra'),('c','orman insansısı'),('b','ormana uygun, ulaşılamayan'))],loc='upper left',fontsize=9.5,framealpha=.93,edgecolor='none')
x.set_xticks([10,15,20],['10° D','15°','20°']);x.set_yticks([5,10,15],['5° K','10°','15°']);x.tick_params(length=0,colors='#666',labelsize=9);[s.set_visible(False) for s in x.spines.values()];f.tight_layout(pad=.6);f.savefig(sys.argv[1])
