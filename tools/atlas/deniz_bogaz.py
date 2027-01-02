"""İç deniz ve boğazlar: python3 deniz_bogaz.py <geçici dizin>. 3,7 km ızgarada denizi genişliğe göre ayırır; iç deniz ile okyanus arasındaki geçitlerin yeri, genişliği, derinliği yok (atlasın derinliği ayrı)."""
import sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from scipy import ndimage as nd
B=sys.argv[1];O=np.load(B+'/ortam.npz');D=O['deniz'].astype(bool);la,lo=O['lat'],O['lon'];km=3.67;d=nd.distance_transform_edt(D,sampling=(km,km*.95))
pt=lambda a,o:(np.abs(la-a).argmin(),np.abs(lo-o).argmin());ic,dis=pt(33,-2),pt(0,10);print('iç',D[ic],'dış',D[dis])
for w in range(4,400,4):
    L=nd.label(d>w/2)[0]
    if L[ic]!=L[dis] or L[ic]==0:break
print('iç deniz ile okyanus en geniş geçişte yaklaşık',w,'km');s=np.bincount(L.ravel())
# iç deniz: o genişlikte ayrılan parça, sonra iki parçaya en yakınlıkla bütün deniz
A=L==L[ic];C=L==L[dis];print('iç deniz milyon km2 %.2f'%((A*np.cos(np.radians(la))[:,None]).sum()*3.67**2/1e6))
m=np.zeros(D.shape,int);m[A]=1;m[C]=2
from collections import deque
# ağırlıksız yayılma, deniz içinden
f=m.copy()
for _ in range(600):
    g=nd.maximum_filter(np.where(f==1,1,0),3);h=nd.maximum_filter(np.where(f==2,1,0),3);y=D&(f==0);n=f.copy();n[y&(g>0)]=1;n[y&(g==0)&(h>0)]=2
    if (n==f).all():break
    f=n
f[D&(f==0)]=2 # kırpılmış haritanın öbür kıyıları: hepsi okyanus
sin=(f==1)&(nd.maximum_filter(np.where(f==2,1,0),3)>0);Lb,nb=nd.label(nd.binary_dilation(sin,np.ones((9,9))))
for q in range(1,nb+1):
    z=sin&(Lb==q);i,j=np.nonzero(z);print('geçit %.1f D %.1f K, %d hücre, genişlik ~%.0f km'%(lo[j].mean(),la[i].mean(),len(i),2*d[z].max()))
np.savez_compressed(B+'/icdeniz.npz',f=f.astype(np.uint8),la=la,lo=lo)
i,j=np.nonzero(sin);c,e=int(i.mean()),int(j.mean());z=110;fg,x=plt.subplots(1,2,figsize=(13,6.5));x[0].imshow(np.where(D,f,0)[::3,::3],extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.2);x[1].imshow(np.where(D,-500-500*(f==2),np.maximum(O['Z'],0))[c-z:c+z,e-z:e+z],cmap='terrain',vmin=-1000,vmax=3000,extent=(lo[e-z],lo[e+z],la[c+z],la[c-z]));fg.savefig(B+'/bogaz.png',dpi=70,bbox_inches='tight')
