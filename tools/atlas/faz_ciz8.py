"""Faz 8 görseli. ATLAS_GECICI içinde f7_ ve f8_yayilim.npz (çizgi grafik için f4_ ile f6_yayilim.json da) ister, faz8.png yazar."""
import os,numpy as np
from scipy import ndimage as nd
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';Z1,Z=np.load(S+'f7_yayilim.npz'),np.load(S+'f8_yayilim.npz');C=np.load(S+'f8_serin/maske3.npz')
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
O,O1=json.load(open(S+'f8_yayilim.json')),json.load(open(S+'f7_yayilim.json'));G=Z['gc']
LO,LA=np.meshgrid(lon,lat)
fig,ax=plt.subplots(2,2,figsize=(15,12.8),facecolor='white');ax=ax.ravel()
def kutu(m,p):y,x=np.where(m);return lon[x.min()]-p,lon[x.max()]+p,lat[y.max()]-p,lat[y.min()]+p
a=ax[0];m,h_=g('c_mangrov-chevrotain'),g('c_halic-timsahi');zemin(a,'Mangrov geyiği timsahla iç içe','Serin uç; büyük kıtanın güney kıyısı, yerler büyütülerek çizildi',ki,(5,40,-2.9,29))
koy(a,nd.binary_dilation(h_,iterations=2),'#f9c9ae');koy(a,nd.binary_dilation(m,iterations=2),K);leg(a,[('#f9c9ae',f'Haliç timsahı: {km(h_)}'),(K,f'Mangrov geyiği, hepsi timsahlı: {km(m)}')],1)
a=ax[1];y,z=g('i_hexaprotodon-b7'),g('c_hexaprotodon-b7');zemin(a,'Hexaprotodon son taşkın ovasında','Büyük kıta, iç denizin doğusu',ki,kutu(y|z,8));koy(a,y,H);koy(a,z,K);leg(a,[(H,f'Ilık uç: {km(y)}'),(K,f'Serin uç: {km(z)}')],1)
a=ax[2];zemin(a,'Elasmotherium bozkırı doldurdu','Serin uç',ki,(-45,45,20,65));e,y=g('c_elasmotherium',Z1),g('c_elasmotherium');koy(a,y,H);koy(a,e&y,Y);leg(a,[(Y,f'Faz 7: {km(e)}'),(H,f'Faz 8: {km(y)}')],1)
a=ax[3];J=[json.load(open(S+f'f{f}_yayilim.json')) for f in(4,5,6,7,8)]
for t,l,c,dy in(('hyaenodon','Hyaenodon',K,6),('proailurus','Proailurus',M,-4),('uc-parmakli-at','Üç parmaklı at','#191919',0),('vishnuonyx','Vishnuonyx',Y,6),('hexaprotodon-b7','Hexaprotodon',T,-3)):
    v=[100*j[t]['c']/J[0][t]['c'] for j in J];a.plot((4,5,6,7,8),v,color=c,lw=2.2,marker='o',ms=5);a.annotate(f'{l} {v[-1]:.0f}',(8,v[-1]),xytext=(9,dy*2),textcoords='offset points',color=c,fontsize=11,va='center')
a.set_xticks((4,5,6,7,8));a.set_xlim(3.9,9.5);a.set_ylim(0,105);[a.spines[z].set_visible(False) for z in('top','right')];a.set_xlabel('Faz',fontsize=11);a.set_ylabel('Serin uçtaki yer, Faz 4 = 100',fontsize=11)
for x,y_,f,q,c in(('Beş tür her fazda biraz daha daralıyor',25,15,'bold','#191919'),('Ilıman ormanın, ılık bozkırın ve ırmakların hayvanları',8,10.8,'normal','#666')):a.annotate(x,(0,1),xycoords='axes fraction',xytext=(0,y_),textcoords='offset points',fontsize=f,fontweight=q,color=c)
fig.subplots_adjust(left=.03,right=.98,top=.95,bottom=.09,hspace=.32,wspace=.1);p=a.get_position();a.set_position([p.x0+.02,p.y0+.03,p.width-.02,p.height-.03])
fig.savefig(S+'faz8.png',dpi=110)
