"""Dönem 5: deniz çekilince atanın yayıldığı taban: python3 insan_taban_ciz.py <çıktı.png>. Önce insan_donem.py FAZ=5."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
S=os.environ['ATLAS_GECICI']+'/';Z=np.load(S+'insan/d5.npz');la,lo=Z['lat'],Z['lon'];LO,LA=np.meshgrid(lo,la);k=[]
for u in('ilik','serin'):
    e=np.load(S+f'f5_{u}/ortam.npz');k.append(e['kara'][np.ix_((e['lat']<45)&(e['lat']>-2),(e['lon']>-20)&(e['lon']<48))])
A,I=Z['c_A'],Z['i_A'];R=dict(t='#d8cfa8',e='#e79a4c',y='#c4511d',k='#7a1f0e');q=np.full(A.shape+(3,),to_rgb('#dbe7ee'));q[k[0]]=to_rgb('#efece5');q[k[1]&~k[0]]=to_rgb(R['t']);q[A]=to_rgb(R['e']);q[A&~k[0]]=to_rgb(R['y']);q[A&I&(LA>16.5)]=to_rgb(R['k'])
plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(7,8.4),dpi=200);x.imshow(q,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.02,interpolation='nearest');x.set_xlim(5,26);x.set_ylim(1.5,25)
y=lambda s,p,u:x.annotate(s,p,u,fontsize=10.5,ha='center',arrowprops=dict(arrowstyle='-',lw=1),bbox=dict(fc='white',ec='none',alpha=.93,pad=2.5));y('Kuzey kıyısı\ndeniz yükselince de 22 bin ata',(21.2,19.5),(14.5,21))
x.legend(handles=[Patch(color=R[c],label=l) for c,l in(('e','ata, eski karada'),('y','ata, deniz çekilince açılan tabanda'),('k','ata, yeni ve kalıcı yer'),('t','açılan taban, ata yok'))],loc='upper center',bbox_to_anchor=(.5,-.05),ncol=2,fontsize=10,frameon=False)
x.set_xticks([10,15,20,25],['10° D','15°','20°','25°']);x.set_yticks([5,10,15,20],['5° K','10°','15°','20°']);x.tick_params(length=0,colors='#555');[c.set_visible(False) for c in x.spines.values()];x.set_title('Dönem 5, buzul doruğu: deniz 51 m aşağıda',loc='left',fontsize=12.5,weight='bold');f.tight_layout(pad=.6);f.savefig(sys.argv[1],bbox_inches='tight',pad_inches=.12)
