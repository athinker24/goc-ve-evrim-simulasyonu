"""Faz 5 görseli. ATLAS_GECICI içinde f4_ ve f5_yayilim.npz ister, faz5.png yazar."""
import os,numpy as np
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';Z1,Z=np.load(S+'f4_yayilim.npz'),np.load(S+'f5_yayilim.npz');C=np.load(S+'f5_serin/maske3.npz')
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
O,O1=json.load(open(S+'f5_yayilim.json')),json.load(open(S+'f4_yayilim.json'));G=Z['gc']
fig,ax=plt.subplots(2,2,figsize=(15,12.8),facecolor='white');ax=ax.ravel()
E=np.load(S+'f5_serin/ortam.npz');n_=[x*3 for x in A.shape];sa=E['sahan'][1:n_[0]:3,1:n_[1]:3];C4=np.load(S+'f4_serin/maske3.npz')['kara']
w=(-45,45,-2.9,65)
a=ax[0];zemin(a,'Deniz 51 m alçaldı, kıyılar kara oldu','İç deniz okyanustan kopuyor; ada ve güney kapısı ilk kez kara',ki,w);koy(a,sa&ki,T);leg(a,[(T,f'Açılan deniz tabanı: {km(sa&ki)}')])
for t,x,y,u,v in(('Güney kapısı',21,-1.2,8,9),('Ada',-3,22,-10,29),('Kıstak',-41.5,22.3,-29,31)):a.annotate(t,(u,v),(x,y),fontsize=11,fontweight='bold',color='#191919',ha='center' if t!='Kıstak' else 'left',arrowprops=dict(arrowstyle='-',color='#191919',lw=1.1))
def yeni(t,q):return g('c_'+t)&(G==q)
a=ax[1];zemin(a,'Büyük kıtadan güneybatıya','Serin dönem sonu; açılan kapılardan geçenler',ki,(-45,14,-2.9,42))
m=yeni('dev-asya-civeti',2);n=yeni('paradolichopithecus',2);r=yeni('protocyon',2)
koy(a,m|n,H);koy(a,r&~(m|n),'#f9c9ae');koy(a,r&(m|n),K);koy(a,yeni('spirocerus',2)|yeni('pachyrukhos',2),'#00b796')
leg(a,[(H,'Civet ve dev papionin'),('#f9c9ae','Protocyon'),(K,'Üçü birlikte'),('#00b796','Spirocerus, Pachyrukhos')])
a=ax[2];zemin(a,'Güneybatıdan büyük kıtaya','Serin dönem sonu; açılan kapılardan geçenler',ki,(-34,45,-2.9,47))
m=yeni('15-C',1);n=yeni('15-primat',1)|yeni('15-primat-gece',1);r=yeni('13-E',1)|yeni('13-D',1)|yeni('13-primat',1)
koy(a,m,'#f9c9ae');koy(a,n,H);koy(a,m&n,M);koy(a,r,'#00b796');leg(a,[('#f9c9ae','Savan otlayıcısı'),(H,'İki güney primatı'),(M,'İkisi birlikte'),('#00b796','Akdeniz tipi çalılığın üç türü')])
a=ax[3];zemin(a,'Ada yalnızlığını yitirdi','Yerlilerin yeri ve anakaradan gelen iki yırtıcı',ki,(-22,3,20,41))
ye=np.logical_or.reduce([g('c_'+t) for t in('16-A','16-C')])&(G==3);y=(yeni('pachycrocuta',3)|yeni('protocyon',3))
koy(a,ye&~y,'#00b796');koy(a,y&~ye,'#f9c9ae');koy(a,ye&y,K);leg(a,[('#00b796',f'Yırtıcısız: {km(ye&~y)}'),(K,f'Yerli ve yırtıcı birlikte: {km(ye&y)}'),('#f9c9ae',f'Yalnız yırtıcı: {km(y&~ye)}')],1)
fig.subplots_adjust(left=.02,right=.98,top=.95,bottom=.07,hspace=.27,wspace=.06);fig.savefig(S+'faz5.png',dpi=110)
