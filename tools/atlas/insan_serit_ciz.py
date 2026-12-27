"""python3 insan_serit_ciz.py <çıktı.png>: iki orman arasındaki şerit ve dere boyu ormanları (+5,5 °C koşusu, ayrılma çağı)"""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt,matplotlib.patheffects as pe;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from insan_ayrilma import oku
S=os.environ['ATLAS_GECICI']+'/';d=oku(S+'ort_e55.npz');D=np.load(S+'insan/dere_ort_e55.npz');s=np.ix_((D['la']<24)&(D['la']>0),(D['lo']>5)&(D['lo']<25));g=(D['qk'][s]>=1)&(d['Py']>=700);la,lo,K,C=d['la'],d['lo'],d['kara'],d['C']
q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));R=('#efe3c4','#4f8f63','#1d4a8a')
for c,m in zip(R,(K,K&C,K&g&~C)):q[m]=to_rgb(c)
plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(1,2,figsize=(9.6,5.6),dpi=200)
for a,m,t in((x[0],K&g&~C,'Dereler olmadan'),(x[1],None,'Derelerle')):
    p=q.copy()
    if m is not None:p[m]=to_rgb(R[0])
    a.imshow(p,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.013,interpolation='nearest');a.set_xlim(17.2,21.2);a.set_ylim(6.6,10.8);a.set_title(t,loc='left',fontsize=12,weight='bold');a.set_xticks([18,19,20,21],['18° D','19°','20°','21°']);a.set_yticks([7,8,9,10],['7° K','8°','9°','10°']);a.tick_params(length=0,colors='#555');[v.set_visible(False) for v in a.spines.values()]
    a.add_patch(plt.Circle((19.1,8.6),.42,fill=False,ec='#b03a2e',lw=2));a.text(19.6,8.12,'şerit',color='#b03a2e',fontsize=11,weight='bold',path_effects=[pe.withStroke(linewidth=3,foreground='white')])
f.legend(handles=[Patch(color=c,label=l) for c,l in zip(R,('kuru, açık arazi','orman','dere boyu ormanı'))],loc='lower center',ncol=3,fontsize=10.5,frameon=False);f.tight_layout(rect=(0,.06,1,1));f.savefig(sys.argv[1])
