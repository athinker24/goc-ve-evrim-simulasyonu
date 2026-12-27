"""python3 insan_arazi_ciz.py <çıktı.png>; önce insan_arazi.py serin"""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt,matplotlib.patheffects as pe;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch;from matplotlib.lines import Line2D
Z=np.load(os.environ['ATLAS_GECICI']+'/insan/arazi_serin_kurak.npz');la,lo=Z['la'],Z['lo'];k,A,D,O=Z['kara'],Z['A'],Z['D'],Z['orman'];z=np.where(k,Z['Z'],0.);gy,gx=np.gradient(z);g=np.clip(1-(gx+gy)/420,.72,1.12)
q=np.full(k.shape+(3,),to_rgb('#dbe7ee'));q[k]=to_rgb('#efebe2')
for c,m in(('#c3d3c4',O&~A),('#e2b45a',A)):q[k&m]=to_rgb(c)
q=np.where(k[...,None],np.clip(q*g[...,None],0,1),q);plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(7,7.5),dpi=200);x.imshow(q,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.013);x.set_xlim(8,25);x.set_ylim(2,17)
def yo(n,r):
    y=Z['y_'+n];i,j=np.divmod(y,k.shape[1]);s=lambda v:np.convolve(np.pad(v.astype(float),4,'edge'),np.ones(9)/9,'valid');x.plot(s(lo[j]),s(la[i]),color=r,lw=2.6,path_effects=[pe.Stroke(linewidth=4.6,foreground='white'),pe.Normal()]);x.plot(lo[j[-1]],la[i[-1]],'o',color=r,ms=7,mec='white')
yo('batı','#1f5fa8');yo('kuzeydoğu ucu','#8a2f6b');yo('kuzeydoğu','#8a2f6b');x.plot(18.6,6.2,'o',color='#222',ms=9,mec='white')
t=lambda a,b,s,r='#222',**w:x.text(a,b,s,fontsize=10,color=r,path_effects=[pe.withStroke(linewidth=3,foreground='white')],**w)
t(19,6,'başlangıç');t(8.4,8.3,'batıya\n1070 km','#1f5fa8',va='top');t(21.4,9.4,'kuzeydoğuya\n650 km','#8a2f6b',va='top');t(16.3,8.35,'2070 m geçit','#1f5fa8',ha='center')
x.legend(handles=[Patch(color='#e2b45a',label='atanın yaşayabildiği yer'),Patch(color='#c3d3c4',label='sık orman'),Patch(color='#efebe2',label='kurak, soğuk ya da ağaçsız')],loc='upper left',fontsize=9.5,framealpha=.93,edgecolor='none');x.set_xticks([10,15,20],['10° D','15°','20°']);x.set_yticks([5,10,15],['5° K','10°','15°']);x.tick_params(length=0,colors='#555');[s.set_visible(False) for s in x.spines.values()];x.set_title('Atanın en kolay iki yolu',loc='left',fontsize=12.5,weight='bold');f.tight_layout(pad=.8);f.savefig(sys.argv[1])
