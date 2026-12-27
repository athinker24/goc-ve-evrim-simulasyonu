"""Karşı kıtaya yayılma: python3 insan_gecis_ciz.py <çıktı.png>. Önce FAZ=6 insan_donem.py, EK_AD=_g1 insan_kapi.py."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
S=os.environ['ATLAS_GECICI']+'/';Z=np.load(S+'insan/kapi6_g1.npz');la,lo=Z['la'],Z['lo'];D=np.load(S+'insan/d6.npz')
i=np.abs(D['lat'][:,None]-la).argmin(0);j=np.abs(D['lon'][:,None]-lo).argmin(0);ok=(np.abs(D['lat'][i]-la)<.02)[:,None]&(np.abs(D['lon'][j]-lo)<.02)[None];ev=D['i_A'][np.ix_(i,j)]&ok;R=('#7a1f0e','#c4511d','#eeb27a')
q=np.full(ev.shape+(3,),to_rgb('#dbe7ee'));q[Z['kara']]=to_rgb('#efece5');q[ev]=to_rgb('#5f7f95');[q.__setitem__(Z['cev']==n+1,to_rgb(R[n])) for n in range(3)]
plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(7,4.4),dpi=200);x.imshow(q,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.02,interpolation='nearest');x.set_xlim(-40,16);x.set_ylim(0,27)
x.annotate('Güney kapısı',(8.2,9.3),(6,17.5),fontsize=10.5,ha='center',arrowprops=dict(arrowstyle='-',lw=1),bbox=dict(fc='white',ec='none',alpha=.93,pad=2.5))
x.legend(handles=[Patch(color=c,label=l) for c,l in(('#5f7f95','ata, evinde'),(R[0],'ilk geçişten sonraki ılık çağ'),(R[1],'ikinci geçişten sonra'),(R[2],'üçüncü geçişten sonra'))],loc='upper center',bbox_to_anchor=(.5,-.08),ncol=2,fontsize=10,frameon=False)
x.set_xticks([-30,-15,0,15],['30° B','15° B','0°','15° D']);x.set_yticks([0,10,20],['0°','10° K','20°']);x.tick_params(length=0,colors='#555');[c.set_visible(False) for c in x.spines.values()];x.set_title('Dönem 6: ata karşı kıtaya yayılıyor',loc='left',fontsize=12.5,weight='bold');f.savefig(sys.argv[1],bbox_inches='tight',pad_inches=.12)
