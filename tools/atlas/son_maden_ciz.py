"""Maden haritaları: python3 son_maden_ciz.py <maden.npz> <nüfus.npz> <demir.png> <yatak.png>. 1: demir nereye ne zaman varıyor. 2: 2.000 yıl önce işlenebilen bakır, kalay, demir yatakları."""
import sys,os,numpy as np,matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch;from matplotlib.lines import Line2D
M,N=np.load(sys.argv[1]),np.load(sys.argv[2]);K,la,lo,t=M['K'],M['la'],M['lo'],M['tfe'];ex=(lo[0],lo[-1],la[-1],la[0]);cift=np.nan_to_num(N['n0'])/np.maximum(N['A'],1e-9)
HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37.5,38),7:(20,35.9),8:(3,48.5),9:(12,57),10:(-26,47),11:(-6,46.5),12:(30,45)}
def zemin(bas,renk='#ece8df'):
    f,x=plt.subplots(figsize=(7.2,7.2),dpi=200);q=np.full(K.shape+(3,),to_rgb('#dbe7ee'));q[K]=to_rgb(renk);x.set_title(bas,loc='left',fontsize=13,fontweight='bold');x.axis('off');return f,x,q
def bitir(f,x,q,ad,h,n):
    q[M['dag']&K]=to_rgb('#a39a93');x.imshow(q,extent=ex,aspect=1.22,interpolation='nearest')
    for y in HM:x.contour(lo,la,np.where(K,M['halk']==y,np.nan),[.5],colors='#555',linewidths=.45)
    for y,(a,b) in HM.items():x.text(a,b,str(y),ha='center',va='center',fontsize=8,fontweight='bold',color='#333',bbox=dict(boxstyle='circle,pad=.18',fc='white',ec='#777',lw=.5),zorder=6)
    x.set_xlim(ex[:2]);x.set_ylim(ex[2:]);x.legend(handles=h,loc='upper center',bbox_to_anchor=(.5,.01),ncol=n,fontsize=9,frameon=False);f.savefig(ad,bbox_inches='tight',pad_inches=.1)
f,x,q=zemin('Demir ne zaman varıyor (yıl önce)')
S=[(2000,9999,'#08306b','2.000 öncesinden eski'),(1500,2000,'#2e6fb0','2.000 ile 1.500'),(1000,1500,'#74a9d8','1.500 ile 1.000'),(0,1000,'#c0d8ec','1.000\'den yeni')]
for a,b,c,_ in S:q[K&(t>=a)&(t<b)&(t>0)]=to_rgb(c)
i=M['bagim'][0];x.scatter(M['mo'][i],M['ma'][i],marker='*',s=150,c='#f2b632',edgecolors='#333',linewidths=.6,zorder=7)
bitir(f,x,q,sys.argv[3],[Patch(color=c,label=l) for _,_,c,l in S]+[Line2D([],[],marker='*',ls='',ms=11,mfc='#f2b632',mec='#333',label='ilk bakır, tunç ve demir'),Patch(color='#a39a93',label='3.000 m üstü')],3)
f,x,q=zemin('2.000 yıl önce işlenebilen yataklar');D=[(('supergen','vms','skarn','tortul_cu','porfiri'),'#c8571b','o','bakır'),(('kalay','plaser_sn'),'#5b3fa0','s','kalay'),(('bataklik_fe','algoma','bif'),'#1f1f1f','^','demir')]
for tt,c,m,_ in D:g=np.isin(M['T'],tt)&M['isl'];x.scatter(M['mo'][g],M['ma'][g],s=8+9*M['boy'][g],c=c,marker=m,edgecolors='white',linewidths=.5,zorder=5)
L=K&(np.nan_to_num(M['fe'],nan=9)==0);q[L]=to_rgb('#d9cdb8')
bitir(f,x,q,sys.argv[4],[Line2D([],[],marker=m,ls='',ms=7,mfc=c,mec='white',label=l) for _,c,m,l in D]+[Patch(color='#d9cdb8',label='laterit demiri, yerel'),Patch(color='#a39a93',label='3.000 m üstü')],3)
