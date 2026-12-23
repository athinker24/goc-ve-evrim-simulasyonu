"""Faz 9 görseli. ATLAS_GECICI içinde f8_ ve f9_yayilim.npz ile iki fazın ortam.npz dosyalarını ister, faz9.png yazar."""
import os,numpy as np
from scipy import ndimage as nd
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';Z1,Z=np.load(S+'f8_yayilim.npz'),np.load(S+'f9_yayilim.npz');C=np.load(S+'f9_serin/maske3.npz')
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
O,O1=json.load(open(S+'f9_yayilim.json')),json.load(open(S+'f8_yayilim.json'));G=Z['gc']
LO,LA=np.meshgrid(lon,lat)
fig,ax=plt.subplots(2,2,figsize=(15,12.8),facecolor='white');ax=ax.ravel()
def kutu(m,p):y,x=np.where(m);return lon[x.min()]-p,lon[x.max()]+p,lat[y.max()]-p,lat[y.min()]+p
bz=lambda f:(lambda z:(z['biom'][1::3,1::3][:sh[0],:sh[1]]==11))(np.load(S+f'{f}_serin/ortam.npz'));w=(-45,45,28,65);e,y=bz('f8'),bz('f9');D=LA>28
a=ax[0];zemin(a,'Bozkır parçalandı','Serin uç; yitirilenin çoğunu kuzey ormanı (tayga) aldı',ki,w);koy(a,e&~y&D,'#f9c9ae');koy(a,y&D,Y);leg(a,[(Y,f'Faz 9 bozkırı: {km(y&D)}'),('#f9c9ae',f'Yitirilen: {km(e&~y&D)}')],1)
a=ax[1];zemin(a,'Bozkır atı yarıya indi','Serin uç; dev deve, toplu otlayıcı ve Homotherium da böyle',ki,w);e,y=g('c_step-ati-b5',Z1),g('c_step-ati-b5');koy(a,e,'#f9c9ae');koy(a,y,M);leg(a,[('#f9c9ae',f'Faz 8: {km(e)}'),(M,f'Faz 9: {km(y)}')],1)
a=ax[2];o=nd.binary_dilation(g('i_dev-nehir-timsahi',Z1)|g('c_dev-nehir-timsahi',Z1),iterations=3);y,z=(np.load(S+f'f9_{u}/maske3.npz')['m_dev-nehir-timsahi']&o for u in('ilik','serin'));zemin(a,'Dev nehir timsahı söndü','Güneybatı; Faz 9 ikliminin ona bıraktığı yer, büyütülerek çizildi',ki,kutu(y|z,9));koy(a,nd.binary_dilation(y),H);koy(a,nd.binary_dilation(z),K);leg(a,[(H,f'Ilık uç: {km(y)}, kabaca 1700 hayvanlık'),(K,f'Serin uç: {km(z)}, kabaca 120 hayvanlık')],1)
a=ax[3];T_=[('proailurus','Proailurus',106),('uc-parmakli-at','Üç parmaklı at',53),('vishnuonyx','Vishnuonyx',41)] # son sayı: uyumsuz koşu
for i,(t,l,u) in enumerate(T_):
    for j,(v,c) in enumerate(((O1[t]['c'],'#cccccc'),(u,K),(O[t]['c'],Y))):a.bar(i+(j-1)*.27,v,.25,color=c);a.text(i+(j-1)*.27,v+3,f'{v:.0f}',ha='center',fontsize=11)
a.set_xticks(range(3),[x[1] for x in T_],fontsize=11);[a.spines[z].set_visible(False) for z in('top','right')];a.set_ylabel('Serin uçtaki yer, bin km²',fontsize=11);a.set_ylim(0,235)
a.legend(handles=[Patch(color=c,label=l) for c,l in(('#cccccc','Faz 8'),(K,'Faz 9, uyum olmadan'),(Y,'Faz 9, 2 °C soğuğa uyumla'))],loc='upper right',frameon=False,fontsize=11)
for x,y_,f,q,c in(('Üç memeli soğuğa uyum sağladı',25,15,'bold','#191919'),('Kalın kürk, yaklaşık yüzde 10 iri beden',8,10.8,'normal','#666')):a.annotate(x,(0,1),xycoords='axes fraction',xytext=(0,y_),textcoords='offset points',fontsize=f,fontweight=q,color=c)
fig.subplots_adjust(left=.03,right=.98,top=.95,bottom=.09,hspace=.32,wspace=.1);p=a.get_position();a.set_position([p.x0+.02,p.y0+.03,p.width-.02,p.height-.03])
fig.savefig(S+'faz9.png',dpi=110)
