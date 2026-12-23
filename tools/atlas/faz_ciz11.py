"""Faz 11 görseli. ATLAS_GECICI içinde f10_ ve f11_yayilim.npz ile iki fazın ortam.npz dosyalarını ister, faz11.png yazar."""
import os,numpy as np
from scipy import ndimage as nd
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';Z1,Z=np.load(S+'f10_yayilim.npz'),np.load(S+'f11_yayilim.npz');C=np.load(S+'f11_serin/maske3.npz')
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
O,O1=json.load(open(S+'f11_yayilim.json')),json.load(open(S+'f10_yayilim.json'));G=Z['gc']
LO,LA=np.meshgrid(lon,lat)
fig,ax=plt.subplots(2,2,figsize=(15,12.8),facecolor='white');ax=ax.ravel();E8=np.ones((3,3))
C_=np.load(S+'f11_serin/maske3.npz');bz=np.load(S+'f11_serin/ortam.npz')['biom'][1::3,1::3][:sh[0],:sh[1]]
a=ax[0];y=g('c_14-F');n=(bz==4)&C_['kara']&(LA<12)&(lon[None]<0);zemin(a,'Yağmur ormanı küçüldü ama duruyor','Serin uç, güneybatının ekvatoru',ki,(-42,2,-6,16));koy(a,n&~y,'#f9c9ae');koy(a,y,Y);leg(a,[(Y,f'Tropik orman türlerinin tutunduğu yer: {km(y)}'),('#f9c9ae',f'Onlara fazla serin nemli orman: {km(n&~y)}')],1)
a=ax[1];w=(-20,-2,24,38);A3=(np.load(S+'f11_yayilim.npz')['gc']==3);p=(g('c_spirocerus')|g('c_pachyrukhos'))&A3;q=g('c_16-A')&A3;zemin(a,'Adaya iki yeni otobur yerleşti','Serin uç',ki,w);koy(a,q&~p,H);koy(a,p&~q,Y);koy(a,p&q,K)
leg(a,[(H,f'Yalnız yerli cüce artiodaktil: {km(q&~p)}'),(Y,f'Yalnız gelenler: {km(p&~q)}'),(K,f'İkisi birlikte: {km(p&q)}')],1)
a=ax[2];x=g('kc_uc-parmakli-at@kuzeydogu');v=g('c_uc-parmakli-at')&~x;e=g('kc_sivatherium@dogu',Z1);zemin(a,'Doğunun yeni türleri tükeniyor','Serin uç; yerler büyütülerek çizildi',ki,(-5,47,28,56));bu=lambda m:nd.binary_dilation(m,E8);koy(a,bu(e),'#f9c9ae');koy(a,bu(v),H);koy(a,bu(x),K)
leg(a,[('#f9c9ae',f'Doğu Sivatherium ve kolobininin Faz 10 yeri: {km(e)}, şimdi 0'),(K,f'Kuzeydoğu üç parmaklı atı: {km(x)}, kabaca 490 hayvan'),(H,f'Atası: {km(v)}, kabaca 1100 hayvan')],1)
a=ax[3];J=[json.load(open(S+f'f{f}_yayilim.json')) for f in(7,8,9,10,11)]
for t,l,c,dy in(('mamut','Mamut',M,0),('elasmotherium','Elasmotherium',Y,0),('dev-deve','Dev deve','#191919',9),('step-ati-b5','Bozkır atı',T,-3),('toplu-otlayici','Toplu otlayıcı',K,0)):
    v=[j[t]['c'] for j in J];a.plot((7,8,9,10,11),v,color=c,lw=2.2,marker='o',ms=5);a.annotate(f'{l} {v[-1]:.0f}',(11,v[-1]),xytext=(9,dy),textcoords='offset points',color=c,fontsize=11,va='center')
a.set_xticks((7,8,9,10,11));a.set_xlim(6.9,12.6);a.set_ylim(0,None);[a.spines[z].set_visible(False) for z in('top','right')];a.set_xlabel('Faz',fontsize=11);a.set_ylabel('Serin uçtaki yer, bin km²',fontsize=11)
for x,y_,f,q,c in(('Soğuk bozkırı mamuta bırakıyor',25,15,'bold','#191919'),('Serin dönemdeki yer',8,10.8,'normal','#666')):a.annotate(x,(0,1),xycoords='axes fraction',xytext=(0,y_),textcoords='offset points',fontsize=f,fontweight=q,color=c)
fig.subplots_adjust(left=.03,right=.98,top=.95,bottom=.09,hspace=.32,wspace=.1);p=a.get_position();a.set_position([p.x0+.02,p.y0+.03,p.width-.02,p.height-.03])
fig.savefig(S+'faz11.png',dpi=110)
