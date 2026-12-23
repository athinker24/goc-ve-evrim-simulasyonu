"""Faz 2 görseli. ATLAS_GECICI içinde f1_ ve f2_yayilim.npz, f2_serin/ortam.npz ister, faz2.png yazar."""
import os,numpy as np
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';Z1,Z=np.load(S+'f1_yayilim.npz'),np.load(S+'f2_yayilim.npz');C=np.load(S+'f2_serin/maske3.npz');E=np.load(S+'f2_serin/ortam.npz')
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
fig,ax=plt.subplots(2,2,figsize=(15,12.2),facecolor='white');ax=ax.ravel()
a=ax[0];zemin(a,'Mamut yayılıyor','Serin dönemlerin sonu: Faz 1 ile Faz 2 arasında kazandığı yer',ki,(-10,45,35,65))
e,y=g('c_mamut',Z1),g('c_mamut');koy(a,y&~e,T);koy(a,y&e,M);koy(a,e&~y,K)
leg(a,[(M,f'İki fazda da: {km(y&e)}'),(T,f'Yeni kazandığı: {km(y&~e)}'),(K,f'Kaybettiği: {km(e&~y)}')])
a=ax[1];zemin(a,'Aynı ormanda üç dev','Stegodon, yerli dev otobur ve yüksek tarayıcı',ki,(-39,12,-2,28))
s,b,d=g('c_stegodon@gb'),g('c_14-B'),g('c_15-D');koy(a,s,H);koy(a,(s&d)&~b,Y);koy(a,(s&b)&~d,M);koy(a,s&b&d,T)
leg(a,[(H,f'Yalnız Stegodon: {km(s&~b&~d)}'),(T,f'Üçü birden: {km(s&b&d)}'),(Y,f'Stegodon ve yüksek tarayıcı: {km(s&d&~b)}')])
a=ax[2];zemin(a,'Üç parmaklı at kenara çekildi','Nehre ya da orman kenarına 12 km içinde kalan otlaklar',ki,(-5,38,33.5,56))
u0,u=g('c_uc-parmakli-at',Z1),g('c_uc-parmakli-at');koy(a,u0&~u,H);koy(a,u,M)
leg(a,[(H,f'Bıraktığı: {km(u0&~u)}'),(M,f'Yeni yeri: {km(u)}')])
a=ax[3];lo,la=E['lon'],E['lat'];q=np.ix_((la>5)&(la<14.5),(lo>-1)&(lo<14.5));k=(E['kara']|E['gol'])[q];lo,la=lo[(lo>-1)&(lo<14.5)],la[(la>5)&(la<14.5)]
from scipy import ndimage as nd
L,_=nd.label(k,np.ones((3,3)));ada=L==L[np.abs(la-9.6).argmin(),np.abs(lo-6.9).argmin()];e2=[lo[0],lo[-1],la[-1],la[0]]
zemin(a,'Ara ada: gece primatının yeni evi','Deniz −13 m iken en dar yerler; ılık dönemde boğazlar genişler',k,(-1,14.5,5,14.5),e2,1.01);koy(a,ada,T,e2,1.01)
for t,xy,xt in(('10 km su',(5.2,9.15),(1.2,6.6)),('18 km su',(8.35,9.9),(9.6,13.6))):a.annotate(t,xy=xy,xytext=xt,fontsize=12,fontweight='bold',color='#191919',arrowprops=dict(arrowstyle='-',color='#191919',lw=1.2))
a.text(-.7,10.3,'Güneybatı kıtası',fontsize=11);a.text(10.6,9.5,'Büyük kıta',fontsize=11);leg(a,[(T,'Ara ada: 43 bin km²')])
fig.subplots_adjust(left=.02,right=.98,top=.95,bottom=.05,hspace=.27,wspace=.06);fig.savefig(S+'faz2.png',dpi=110)
for x in('c_stegodon@gb','c_14-B','c_15-D'):print(x,km(g(x)))
