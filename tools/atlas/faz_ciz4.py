"""Faz 3 görseli. ATLAS_GECICI içinde f3_ ve f4_yayilim.npz ister, faz3.png yazar."""
import os,numpy as np
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';Z1,Z=np.load(S+'f3_yayilim.npz'),np.load(S+'f4_yayilim.npz');C=np.load(S+'f4_serin/maske3.npz')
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
O,O1=json.load(open(S+'f4_yayilim.json')),json.load(open(S+'f3_yayilim.json'));G=Z['gc']
AD=os.environ['DUY_SIRTLAN'] # sıçrama iki katına çıkarılmış koşunun yayılım dosyası
Y=np.load(AD);ge=np.unpackbits(Y['c_pachycrocuta'])[:A.size].reshape(A.shape).astype(bool)&(G==2)
fig,ax=plt.subplots(2,2,figsize=(15,12.8),facecolor='white');ax=ax.ravel()
a=ax[0];zemin(a,'Kıstaktan kuzeye üç çöl türü geçti','Göçebe otobur, iki ayaklı kemirgen ve dev varanid; serin dönem sonu',ki,(-40,-14,21,40))
v,o=g('c_dev-varanid'),g('c_12-A')|g('c_12-B');n=np.isin(G,(1,4));koy(a,(v|o)&(G==2),'#f9c9ae');koy(a,o&n&~v,'#00b796');koy(a,v&n,T)
leg(a,[('#f9c9ae','Eski yurtları'),('#00b796',f'Yalnız iki otobur: {km(o&n&~v)}'),(T,f'Varanid de var: {km(v&n)}')],2)
a.text(-28.9,30.6,'Kıstak',ha='center',va='center',fontsize=11,fontweight='bold',color='#191919')
a=ax[1];zemin(a,'Pachycrocuta geçerse nereye yayılır?','Önünde 240 ile 250 km çöl var; kuralı 150 km',ki,(-42,22,-9,40))
kd=g('c_15-G');p=g('c_pachycrocuta');koy(a,p,M);koy(a,ge&~kd,'#f9c9ae');koy(a,ge&kd,K);koy(a,kd&~ge&(G==2),'#00b796')
leg(a,[(M,'Şimdiki yeri'),('#f9c9ae','Geçerse alacağı yer'),(K,'Kılıç dişli metateryanla çakışan'),('#00b796','Yalnız kılıç dişli')],2)
a=ax[2];n=dict([('elasmotherium','Elasmotherium'),('mamut','Mamut'),('tossunnoria','Tossunnoria'),('dev-deve','Dev deve'),('chasmaporthetes','Chasmaporthetes'),('hexaprotodon-b7','Hexaprotodon'),('dorcatherium','Dorcatherium'),('proailurus','Proailurus'),('huracan','Huracan'),('hyaenodon','Hyaenodon'),('sivatherium','Sivatherium'),('plesiogulo','Plesiogulo')])
v=sorted(((O[t]['c']/O1[t]['c']-1)*100,b) for t,b in n.items());a.barh([b for _,b in v],[x for x,_ in v],color=[T if x<0 else M for x,_ in v],height=.66)
for j,(x,_) in enumerate(v):a.text(x+(1.5 if x>0 else -1.5),j,f'{x:+.0f}%'.replace('-','−'),va='center',ha='left' if x>0 else 'right',fontsize=11,color='#191919')
a.axvline(0,color='#999',lw=1);a.set_xlim(-76,76);a.set_xticks([]);a.tick_params(axis='y',length=0,labelsize=11.5);[z.set_visible(False) for z in a.spines.values()]
for t,y,f,q,c_ in(('Soğuma kimi büyüttü, kimi küçülttü',25,15,'bold','#191919'),('Serin uçtaki alanın Faz 3 sonuna göre değişimi, seçilmiş türler',8,10.8,'normal','#666')):a.annotate(t,(0,1),xycoords='axes fraction',xytext=(-90,y),textcoords='offset points',fontsize=f,fontweight=q,color=c_)
a=ax[3];e,y=g('c_procapra',Z1),g('c_procapra');zemin(a,'Procapra üç katına çıktı','Büyük kıtanın güneyindeki kurak yerlere sıçradı',ki,(-2,58,6,44));koy(a,e&~y,K);koy(a,y&~e,T);koy(a,y&e,M)
leg(a,[(M,f'İki fazda da: {km(y&e)}'),(T,f'Yeni: {km(y&~e)}')])
fig.subplots_adjust(left=.02,right=.98,top=.95,bottom=.05,hspace=.27,wspace=.06);ax[2].set_position([.105,.09,.37,.355]);fig.savefig(S+'faz4.png',dpi=110)
