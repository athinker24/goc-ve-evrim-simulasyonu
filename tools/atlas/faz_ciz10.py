"""Faz 10 görseli. ATLAS_GECICI içinde f9_ ve f10_yayilim.npz ile iki fazın ortam.npz dosyalarını ister, faz10.png yazar."""
import os,numpy as np
from scipy import ndimage as nd
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';Z1,Z=np.load(S+'f9_yayilim.npz'),np.load(S+'f10_yayilim.npz');C=np.load(S+'f10_serin/maske3.npz')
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
O,O1=json.load(open(S+'f10_yayilim.json')),json.load(open(S+'f9_yayilim.json'));G=Z['gc']
LO,LA=np.meshgrid(lon,lat)
fig,ax=plt.subplots(2,2,figsize=(15,12.8),facecolor='white');ax=ax.ravel();E8=np.ones((3,3));w=(-32,45,18,65)
def ayri(t,su,ad,a,k1,k2,ek,w=w): # iki uçta tutulan yerin birleşimi, boylama göre iki topluluk
    m=g('i_'+t)|g('c_'+t);d=m&ek;zemin(a,ad,su,ki,w);koy(a,m&~ek,k1);koy(a,d,k2);return m&~ek,d
LO=np.repeat(lon[None],sh[0],0)
a=ax[0];x,y=ayri('sivatherium','Çizilen Sivatherium; kolobin, Huracan ve boselaphin de aynı yerden ayrı','Güney ormanı dört türü ikiye böldü',a,M,K,LO>22);leg(a,[(M,f'Batı türü: {km(x)}'),(K,f'Doğu türü: {km(y)}')],1)
a=ax[1];x,y=ayri('sarkastodon','Güneydoğudaki topluluk Faz 8\'den beri kopuk','Sarkastodon iki türe ayrıldı',a,H,T,(LA<43)&(LO>1.5)&(LO<45));leg(a,[(H,f'Kuzey ve batı: {km(x)}'),(T,f'Güneydoğu: {km(y)}')],1)
a=ax[2];c=g('c_palaeocastor');e=c&(LO>34)&(LA>45);q=g('c_proailurus');zemin(a,'Buzul küçükleri sığınaklara böldü','Serin uç; yerler büyütülerek çizildi',ki,(-20,45,28,58));bu=lambda m:nd.binary_dilation(m,E8)
for m,k in((c&~e,Y),(e,'#191919'),(q&(LO<25),H),(q&(LO>=25),K)):koy(a,bu(m),k)
leg(a,[(Y,f'Palaeocastor, ana: {km(c&~e)}'),('#191919',f'Palaeocastor, kuzeydoğu: {km(e)}'),(H,f'Proailurus, batı: {km(q&(LO<25))}'),(K,f'Proailurus, doğu: {km(q&(LO>=25))}')],1)
# son faz değerleri (0,09; 7,4; 0,6) sönme kararından önceki koşudan
a=ax[3];J=[json.load(open(S+f'f{f}_yayilim.json')) for f in(6,7,8,9,10)]
for t,l,c,n,sn in(('euceratherium','Euceratherium',K,23,.09),('hyaenodon','Hyaenodon',M,349,7.4),('13-C','13-C',Y,149,.6)):
    v=[j[t]['c'] for j in J[:4]]+[sn];a.plot((6,7,8,9,10),v,color=c,lw=2.2,marker='o',ms=5);a.annotate(f'{l}: {n} hayvan',(10,v[-1]),xytext=(9,0),textcoords='offset points',color=c,fontsize=11,va='center')
a.set_yscale('log');a.set_yticks((.1,1,10,100,1000),('0,1','1','10','100','1000'));a.set_xticks((6,7,8,9,10));a.set_xlim(5.9,12);[a.spines[z].set_visible(False) for z in('top','right')];a.set_xlabel('Faz',fontsize=11);a.set_ylabel('Serin uçtaki yer, bin km² (on kat aralıklı)',fontsize=11)
for x,y_,f,q,c in(('Üç tür ilk derin buzulda söndü',25,15,'bold','#191919'),('Serin uçta kabaca kaç hayvan kaldığı yanında',8,10.8,'normal','#666')):a.annotate(x,(0,1),xycoords='axes fraction',xytext=(0,y_),textcoords='offset points',fontsize=f,fontweight=q,color=c)
fig.subplots_adjust(left=.03,right=.98,top=.95,bottom=.09,hspace=.32,wspace=.1);p=a.get_position();a.set_position([p.x0+.02,p.y0+.03,p.width-.02,p.height-.03])
fig.savefig(S+'faz10.png',dpi=110)
