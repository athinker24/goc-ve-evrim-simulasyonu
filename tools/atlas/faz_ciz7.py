"""Faz 7 görseli. ATLAS_GECICI içinde f6_ ve f7_yayilim.npz ister, faz7.png yazar."""
import os,numpy as np
from scipy import ndimage as nd
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';Z1,Z=np.load(S+'f6_yayilim.npz'),np.load(S+'f7_yayilim.npz');C=np.load(S+'f7_serin/maske3.npz')
sh=tuple(Z['sh']);A=C['A']*1000;g=lambda k,z=Z:np.unpackbits(z[k])[:A.size].reshape(sh).astype(bool)
lon,lat=C['lon'],C['lat'];ext=[lon[0],lon[-1],lat[-1],lat[0]]
def zemin(a,b,alt,kara,w,e=ext,asp=1.18):
    m=np.full(kara.shape+(3,),(.93,.95,.97));m[kara]=(.86,.86,.86);a.imshow(m,extent=e,aspect=asp,interpolation='nearest')
    a.set_xticks([]);a.set_yticks([]);[z.set_visible(False) for z in a.spines.values()];a.set_xlim(w[0],w[1]);a.set_ylim(w[2],w[3]);a.set_anchor('NW')
    for t,y,f,q,c in((b,25,15,'bold','#191919'),(alt,8,10.8,'normal','#666')):a.annotate(t,(0,1),xycoords='axes fraction',xytext=(0,y),textcoords='offset points',fontsize=f,fontweight=q,color=c)
def koy(a,m,c,e=ext,asp=1.18):
    im=np.zeros(m.shape+(4,));im[m]=matplotlib.colors.to_rgba(c);a.imshow(im,extent=e,aspect=asp,interpolation='nearest')
def leg(a,h,n=2):a.legend(handles=[Patch(color=c,label=l) for c,l in h],loc='upper left',bbox_to_anchor=(-.012,-.005),ncol=n,fontsize=11,frameon=False)
km=lambda m:(lambda v:f'{v/1000:.1f} milyon km²'.replace('.',',') if v>=950 else f'{v:.0f} bin km²')(A[m].sum())
M,T,Y,K,H='#257de0','#f47230','#00b796','#dc3c3d','#a9cdf6';ki=C['kara']
import json
O,O1=json.load(open(S+'f7_yayilim.json')),json.load(open(S+'f6_yayilim.json'));G=Z['gc']
LO,LA=np.meshgrid(lon,lat)
fig,ax=plt.subplots(2,2,figsize=(15,12.8),facecolor='white');ax=ax.ravel()
def eski(k):return g(k,Z1)
a=ax[0];zemin(a,'Haliç timsahı büyük kıtaya ulaştı','Serin uç; 600 kg, ırmak ağzı ve mangrov kıyısı',ki,(-22,45,-2.9,45))
n=g('c_halic-timsahi');n1=n&(G==1);gn=nd.binary_dilation(n1,iterations=2);go=nd.binary_dilation(n&~n1,iterations=2)
koy(a,go,'#00b796');koy(a,gn,K);leg(a,[('#00b796',f'Güneybatı ve ara ada: {km(n&~n1)}'),(K,f'Yeni, büyük kıta: {km(n1)}')],1)
a=ax[1];zemin(a,'Göçebe artiodaktil adada yayıldı','Serin uç; çölün göçebesi',ki,(-22,3,20,41))
e,y=eski('c_12-B')&(Z1['gc']==3),g('c_12-B')&(G==3);koy(a,y,'#f9c9ae');koy(a,e&y,K);leg(a,[(K,f'Faz 6: {km(e)}'),('#f9c9ae',f'Faz 7: {km(y)}')],1)
a=ax[2];zemin(a,'Mamut kuzeyde, Elasmotherium güneyde','Serin uç; 51. enlem sınır',ki,(-45,45,20,65))
m,el=g('c_mamut'),g('c_elasmotherium');koy(a,m,M);koy(a,el,Y);koy(a,m&el,K);leg(a,[(M,f'Mamut: {km(m)}'),(Y,f'Elasmotherium: {km(el)}'),(K,f'İkisi, yalnız kuzeyde: {km(m&el)}')],1)
a=ax[3];s=np.load(S+'sl_ay.npy');t=np.arange(1690,2020);a.plot(t/1000,s[t],color='#191919',lw=1.3)
for e,c,l in((-25,'#00b796','Kıstağın iki yakası bağlı (−25 m ve altı)'),(-45,K,'Güney kapısı açık (−45 m ve altı)')):a.fill_between(t/1000,s[t],e,where=s[t]<=e,color=c,alpha=.85,lw=0,label=l)
a.set_xlim(2.02,1.69);a.set_ylim(-60,12);[a.spines[z].set_visible(False) for z in('top','right')];a.xaxis.set_major_formatter(lambda v,_:f'{v:.2f}'.replace('.',','));a.set_xlabel('Milyon yıl önce',fontsize=11);a.set_ylabel('Deniz düzeyi, m',fontsize=11)
for x,y_,f,q,c in(('Kapılar yeni türe fırsat vermiyor',25,15,'bold','#191919'),('En uzun kopukluk: kıstakta 19, güneyde 30 bin yıl',8,10.8,'normal','#666')):a.annotate(x,(0,1),xycoords='axes fraction',xytext=(0,y_),textcoords='offset points',fontsize=f,fontweight=q,color=c)
a.legend(loc='upper left',bbox_to_anchor=(-.012,-.11),frameon=False,fontsize=11);p=a.get_position()
fig.subplots_adjust(left=.03,right=.98,top=.95,bottom=.09,hspace=.32,wspace=.1);p=a.get_position();a.set_position([p.x0+.02,p.y0+.09,p.width-.02,p.height-.09])
fig.savefig(S+'faz7.png',dpi=110)
