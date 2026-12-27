"""Ortak kökün ormanı bütünken ve bölündükten sonra: python3 insan_ayrilma_ciz.py <çıktı.png>. Önce insan_ayrilma.py (e75, ilik1)."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
S=os.environ['ATLAS_GECICI']+'/insan/ayrilma_';plt.rcParams['font.family']='DejaVu Sans';f,ax=plt.subplots(2,1,figsize=(7,12.2),dpi=200)
for x,ad,b in((ax[0],'e75','7,5 °C daha sıcak: tek orman'),(ax[1],'ilik1','4,5 °C daha sıcak (4 milyon yıl önce): iki orman')):
    z=np.load(S+ad+'.npz');q=np.full(z['C'].shape+(3,),to_rgb('#dbe7ee'));q[z['kara']]=to_rgb('#eeebe4');q[z['A']]=to_rgb('#e9b872');q[z['C']]=to_rgb('#2f7d5b')
    x.imshow(q,extent=(z['lo'][0],z['lo'][-1],z['la'][-1],z['la'][0]),aspect=1/np.cos(np.radians(9)),interpolation='nearest');x.set_xlim(9,25);x.set_ylim(2,17);x.set_title(b,fontsize=12.5,loc='left',weight='bold');x.set_xticks([10,15,20],['10° D','15°','20°']);x.set_yticks([5,10,15],['5° K','10°','15°']);x.tick_params(length=0,colors='#666',labelsize=9);[s.set_visible(False) for s in x.spines.values()]
y=lambda s,p,u,**k:ax[1].annotate(s,p,u,fontsize=10.5,ha='center',arrowprops=dict(arrowstyle='-',lw=1),bbox=dict(fc='white',ec='none',alpha=.93,pad=2.5),**k)
y('Kuruyan yarı: ata',(17.3,6),(12.2,4.3),weight='bold');y('Islak kalan yarı:\norman insansısı',(22,13.6),(22.6,16),weight='bold');y('46 km kuru şerit',(19.1,8.7),(22.7,7))
ax[0].legend(handles=[Patch(color='#2f7d5b',label='orman'),Patch(color='#e9b872',label='açık ağaçlık')],loc='upper left',fontsize=10,framealpha=.93,edgecolor='none');f.tight_layout(pad=.8);f.savefig(sys.argv[1])
