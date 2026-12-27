"""Atanın kendini sürdürdüğü ve sürdüremediği yerler: python3 insan_yirtici_ciz.py <çıktı.png>. Önce insan_yirtici.py serin."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from insan_yirtici import artis,TABAN
Z=np.load(os.environ['ATLAS_GECICI']+'/insan/yirtici_serin_A.npz');K,N,m=Z['K'],Z['N'],Z['m'];v=K/np.maximum(Z['al'],1e-9)>.02;f=np.maximum(m-TABAN,0);r=artis();ku=f>=r;or_=(f>0)&~ku
for a,q in(('sürdürür',f==0),('zorlanır',or_),('sürdüremez',ku)):print(a,'besin payı %',round(100*K[q].sum()/K.sum()),'nüfus payı %',round(100*N[q].sum()/N.sum()),'kalan',round(N[q].sum()/max(K[q].sum(),1e-9),2),'ölüm %',round(100*(m*K)[q].sum()/max(K[q].sum(),1e-9),1))
q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[Z['kara']]=to_rgb('#eeebe4');R=('#2f7d5b','#e9b04a','#b03a2e')
for c,g in zip(R,(f==0,or_,ku)):q[v&g]=to_rgb(c)
plt.rcParams['font.family']='DejaVu Sans';h,x=plt.subplots(figsize=(7,7.2),dpi=200);la,lo=Z['la'],Z['lo'];x.imshow(q,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.013,interpolation='nearest');x.set_xlim(8,25);x.set_ylim(2,17);x.set_xticks([10,15,20],['10° D','15°','20°']);x.set_yticks([5,10,15],['5° K','10°','15°']);x.tick_params(length=0,colors='#555',labelsize=9.5);[s.set_visible(False) for s in x.spines.values()]
x.legend(handles=[Patch(color=c,label=l) for c,l in zip(R,('kendini sürdürür','azalır ama tutunur','yalnız komşudan gelenlerle yaşar'))],loc='upper left',fontsize=10,framealpha=.93,edgecolor='none');x.set_title('Yırtıcılar atayı nerede zorluyor',loc='left',fontsize=12.5,weight='bold');h.tight_layout(pad=.8);h.savefig(sys.argv[1])
