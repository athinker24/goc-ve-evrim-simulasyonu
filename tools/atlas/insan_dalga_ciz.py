"""Taş istemeyen özelliğin doğudan yayılma süresi, iki panel (ılık, buzul): python3 insan_dalga_ciz.py <dönem> <dışarıda kazanç %> <png>. Hesap insan_dalga.py ile aynı."""
import os,sys,numpy as np;from scipy import ndimage as nd;import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import ListedColormap,BoundaryNorm,to_rgb
S=os.environ['ATLAS_GECICI']+'/';F,sc,cik=sys.argv[1],float(sys.argv[2]),sys.argv[3];plt.rcParams['font.family']='DejaVu Sans';fg,ax=plt.subplots(1,2,figsize=(10.4,6.7),dpi=200,sharey=True)
for x,(u,ek,ad) in zip(ax,(('ilik','_ilik','Ilık çağ'),('serin','','Buzul'))):
    Z=np.load(S+f'insan/yontma{F}{ek}.npz');f,B,A=Z['f'],Z['B'],Z['A'];n=3;h=(f.shape[0]//3*3,f.shape[1]//3*3);K=lambda q:q[:h[0],:h[1]].reshape(h[0]//n,n,h[1]//n,n).sum((1,3))
    N=K(f);Y=K(f*B)/np.maximum(N,1e-9);hc=3*abs(Z['lat'][0]-Z['lat'][1])*111.2;m=.5*100/2*4/(4*hc**2);U=lambda q:nd.uniform_filter(q,7,mode='constant');pp=np.maximum(U(N),1e-12);p=np.where(N>0,.7*Y,0.);E=np.exp(4*(.01*Y+sc/100*(1-Y)));t=np.full(N.shape,999.)
    for i in range(3300):
        p=(1-m)*p+m*U(N*p)/pp;p=np.where(N>0,p*E/(1-p+p*E),0);t[(p>=.5)&(t>998)]=(i+1)/10
    e=np.load(S+f'f{F}_{u}/ortam.npz');ka=e['kara'][np.ix_(np.abs(e['lat'][:,None]-Z['lat']).argmin(0),np.abs(e['lon'][:,None]-Z['lon']).argmin(0))];g=np.full(A.shape+(3,),to_rgb('#dbe7ee'));g[ka]=to_rgb('#efece5');la,lo=Z['lat'],Z['lon']
    x.imshow(g,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.02,interpolation='nearest');T=np.kron(t,np.ones((3,3)));AA=A[:h[0],:h[1]];ex=(lo[0],lo[h[1]-1],la[h[0]-1],la[0]);cm=ListedColormap(['#8f2d0c','#d2691e','#eeb06a','#f4dcb4','#5f7f95'])
    im=x.imshow(np.ma.masked_where(~AA,T),extent=ex,aspect=1.02,cmap=cm,norm=BoundaryNorm([0,5,50,150,331,1000],5),interpolation='nearest');x.set_xlim(6,25);x.set_ylim(2,23.5);x.set_xticks([10,15,20],['10° D','15°','20°']);x.set_yticks([5,10,15,20],['5° K','10°','15°','20°']);x.tick_params(length=0,colors='#555');[k.set_visible(False) for k in x.spines.values()];x.set_title(ad,loc='left',fontsize=12,weight='bold')
    x.text(17,20.6,'kuzey kıyısı',fontsize=9.5,ha='right');x.text(9.6,12.2 if u=='ilik' else 11.3,'batı',fontsize=9.5,ha='center')
from matplotlib.patches import Patch
fg.legend(handles=[Patch(color=c,label=l) for c,l in(('#8f2d0c','ilk 5 bin yılda'),('#d2691e','50 bin yılda'),('#eeb06a','150 bin yılda'),('#f4dcb4','330 bin yılda'),('#5f7f95','yalnız deniz alçalırken'))],loc='lower center',ncol=5,frameon=False,fontsize=10);fg.suptitle('Dönem 14: büyük beyin ve ortak bakım taşsız yerlere yayılırsa',x=.02,ha='left',fontsize=13.5,weight='bold');fg.tight_layout(rect=(0,.05,1,.97));fg.savefig(cik,facecolor='white')
