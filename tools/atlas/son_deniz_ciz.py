"""Deniz yolları haritası ve boğazın payı: python3 son_deniz_ciz.py <yol.npz> <kasaba.npz> <yayil> <png>"""
import sys,os,numpy as np,matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.collections import LineCollection;from matplotlib.lines import Line2D;from matplotlib.patches import Patch
B=os.environ['ATLAS_GECICI'];R,C,Y=(np.load(x) for x in sys.argv[1:4]);O=np.load(B+'/ortam.npz');Q=np.load(B+'/icdeniz.npz')['f'];D=O['deniz'].astype(bool);la,lo=O['lat'],O['lon'];ex=(lo[0],lo[-1],la[-1],la[0])
_P=O['P'].astype(np.float32);o=_P[3:9].sum(0)/np.maximum(_P.sum(0),1e-6);col=O['kara'].astype(bool)&(_P.sum(0)<5*(2*O['T'].astype(np.float32).mean(0)+np.where(o>=.7,28,np.where(o<=.3,0,14))))
q=np.full(D.shape+(3,),to_rgb('#dbe7ee'));q[D&(Q==1)]=to_rgb('#b5d0df');q[~D]=to_rgb('#ece8df');q[col]=to_rgb('#e3cf9c');q[O['kara'].astype(bool)&(O['Z']>=3000)]=to_rgb('#a39a93')
f,x=plt.subplots(figsize=(7.2,7.2),dpi=200);x.imshow(q[::2,::2],extent=ex,aspect=1.22,interpolation='nearest');S=np.stack([np.c_[R['x1'],R['y1']],np.c_[R['x2'],R['y2']]],1);w=R['f'];es=np.quantile(w[R['tur']==0],.6)
for z,c in((1,'#2f6fb0'),(0,'#8a5a44'),(2,'#0b3c6f')):
    g=(R['tur']==z)&(w>=es);x.add_collection(LineCollection(S[g],colors=c,linewidths=np.clip(.25+.5*np.log10(w[g]/es),.25,2.6),capstyle='round',zorder=3))
P=C['P']
for a,b,s in((5e3,2e4,9),(2e4,1e5,34),(1e5,1e9,130)):g=(P>=a)&(P<b);x.scatter(C['lo'][g],C['la'][g],s=s,c='#222',edgecolors='white',linewidths=.5,zorder=5)
for a,b,t,dx,dy in((7,9.6,'Boğaz\n15 ve 20 km',14,-9.3),(-29,30.4,'Kıstak\n80 ile 95 km, çöl',-3,-9)):x.annotate(t,(a,b),(a+dx,b+dy),fontsize=9,fontweight='bold',ha='center',color='#8c1d18',arrowprops=dict(arrowstyle='-|>',color='#8c1d18',lw=1.2),zorder=8,bbox=dict(boxstyle='round,pad=.25',fc='white',ec='#8c1d18',lw=.6,alpha=.92))
HM={1:(17,9),2:(-13,13),3:(-31,10),4:(-10,31),5:(-38,26),6:(-36,36),7:(20,35.9),8:(3,48.5),9:(12,57),10:(-29,44),11:(-6,46.5),12:(30,45)}
for h,(a,b) in HM.items():x.text(a,b,str(h),ha='center',va='center',fontsize=8,fontweight='bold',color='#333',bbox=dict(boxstyle='circle,pad=.18',fc='white',ec='#777',lw=.5),zorder=6)
x.set_xlim(ex[:2]);x.set_ylim(ex[2:]);x.axis('off');x.set_title('2.000 yıl önce deniz yolları ve kasabalar',loc='left',fontsize=13,fontweight='bold')
x.legend(handles=[Patch(color='#b5d0df',label='iç deniz'),Line2D([],[],color='#0b3c6f',lw=2,label='deniz yolu'),Patch(color='#e3cf9c',label='çöl'),Line2D([],[],color='#2f6fb0',lw=1.5,label='nehir yolu'),Patch(color='#a39a93',label='3.000 m üstü'),Line2D([],[],color='#8a5a44',lw=1.5,label='kara yolu'),Line2D([],[],marker='o',ls='',ms=11,mfc='#222',mec='white',label='209 bin'),Line2D([],[],marker='o',ls='',ms=6,mfc='#222',mec='white',label='20 bin üstü'),Line2D([],[],marker='o',ls='',ms=3.5,mfc='#222',mec='white',label='5 ile 20 bin')],loc='upper center',bbox_to_anchor=(.5,.01),ncol=5,fontsize=8,frameon=False)
f.savefig(sys.argv[4],bbox_inches='tight',pad_inches=.1)
den=R['tur']==2;km=R['km'];xm=(R['x1']+R['x2'])/2;ym=(R['y1']+R['y2'])/2;by=den&(np.abs(ym-9.5)<.6)&(((xm>5)&(xm<6.4))|((xm>7.9)&(xm<8.6)));print('boğazdaki en yoğun kenar',w[by].max() if by.any() else 0,'denizdeki ortanca',np.median(w[den]),'en yoğun',w[den].max())
