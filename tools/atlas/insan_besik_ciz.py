"""Beşik haritası: python3 insan_besik_ciz.py <çıktı.png>. Önce insan_besik.py."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from insan_besik import *
from matplotlib.colors import to_rgb
X=np.load(S+'insan_sabit.npz');k3=lambda q:q[1:sh[0]*3:3,1:sh[1]*3:3];vk=k3(X['volk'])<=2;ir=nd.maximum_filter(X['dq'],3);ir=k3(ir)>=20
g=np.load(S+'f7_yayilim.npz')['gi'];q=np.full(sh+(3,),to_rgb('#dbe7ee'));q[M['kara']]=to_rgb('#cfcbc3');q[g==1]=to_rgb('#eeebe4');q[vk&(g==1)]=to_rgb('#c9b4bd')
say=np.mean([sum(ac(z['k_'+k]).astype(int) for k in KO)*ac(z['m_A']) for z in V],0)
RK=['#f3dcae','#eab866','#d98630','#a8431a'];ET=['1 ya da 2 koşul','3 koşul','4 koşul','5 ya da 6 koşul']
for r,(a,b) in zip(RK,((.5,2.5),(2.5,3.5),(3.5,4.5),(4.5,9))):q[(say>=a)&(say<b)]=to_rgb(r)
q[ir&(g==1)&(say<.5)]=to_rgb('#8fb4cc')
plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(8,8.6),dpi=200);x.imshow(q,extent=(M['lon'][0],M['lon'][-1],M['lat'][-1],M['lat'][0]),aspect=1/np.cos(np.radians(10)),interpolation='nearest');x.set_xlim(4,26);x.set_ylim(1,23)
x.contour(LO,LA,nd.gaussian_filter(np.load(S+'sinama/besik_A.npy').astype(float),2),[.12],colors='#1f1f1f',linewidths=1.3)
yz=lambda s,p,t,**k:x.annotate(s,p,t,fontsize=10.5,ha='center',color='#1f1f1f',arrowprops=dict(arrowstyle='-',lw=1,color='#1f1f1f'),bbox=dict(fc='white',ec='none',alpha=.9,pad=2.5),**k)
yz('Kuzeydoğu\nçekirdeği',(21.2,10.3),(24.3,7.6),weight='bold');yz('Güneydoğu\nçekirdeği',(18.6,6.6),(22.6,4),weight='bold');yz('Batı\nçekirdeği',(10.3,9.1),(10,5.4),weight='bold');yz('Güney kapısı',(6.6,9.3),(6.3,12.6));yz('Volkan kuşağı',(21.9,13.6),(24.2,15.6))
from matplotlib.patches import Patch
x.legend(handles=[Patch(color=c,label=l) for c,l in zip(RK,ET)]+[Patch(color='#c9b4bd',label='volkanik kaya'),Patch(color='#8fb4cc',label='iri ırmak')],loc='upper left',fontsize=9.5,framealpha=.92,edgecolor='none',title='Atanın yerinde dönüşüm koşulu',title_fontsize=10)
x.set_xticks([5,10,15,20,25],['5° D','10°','15°','20°','25°']);x.set_yticks([5,10,15,20],['5° K','10°','15°','20°']);x.tick_params(length=0,colors='#666',labelsize=9)
for s in x.spines.values():s.set_visible(False)
f.tight_layout(pad=.6);f.savefig(sys.argv[1])
