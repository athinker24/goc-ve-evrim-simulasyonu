"""Kıstaktaki iki kanal hattı ve kesitleri: python3 deniz_kanal_ciz.py <png>"""
import sys;from unittest import mock
src=open(__file__.replace('_ciz','')).read().split("t=lo[:,None]")[0].split("for ad,d,u in")[0];exec(src)
import matplotlib.pyplot as plt
A=yol(0);C=yol(20);f,(x,y)=plt.subplots(2,1,figsize=(7.2,9),dpi=180,height_ratios=(2.1,1))
W=np.where(q==0,Z,np.nan);im=x.pcolormesh(lo,la,W,cmap='YlOrBr',vmin=0,vmax=400,shading='nearest');x.set_facecolor('#b5d0df');x.set_aspect(1.15);r=slice(None)
for (p,z,km),c,n in((A,'#8c1d18','kısa hat'),(C,'#0b3c6f','alçak hat')):
    x.plot([lo[b] for a,b in p],[la[a] for a,b in p],color=c,lw=2.6);d=np.r_[0,np.cumsum([np.hypot((p[t+1][0]-p[t][0])*dy,(p[t+1][1]-p[t][1])*dx) for t in range(len(p)-1)])];y.plot(d,z,color=c,lw=2,label='%s: %.0f km, en yüksek %.0f m'%(n,km,z.max()));print(n,'50 m üstü %.0f km, 20 m üstü %.0f km'%(3.5*(z>50).sum(),3.5*(z>20).sum()))
x.set_xlim(-31,-25);x.set_ylim(28,32.2);x.set_xticks([]);x.set_yticks([]);x.text(-26.3,28.95,'iç deniz',ha='center',fontsize=10);x.text(-30.1,31.3,'okyanus',ha='center',fontsize=10);x.set_title('Kıstak: kanal nereden geçebilir',loc='left',fontsize=13,fontweight='bold');f.colorbar(im,ax=x,shrink=.6,label='yükseklik, m')
y.legend(frameon=False,fontsize=9);y.set_xlabel('iç denizden uzaklık, km');y.set_ylabel('yükseklik, m');y.spines[['top','right']].set_visible(False);f.savefig(sys.argv[1],bbox_inches='tight')
