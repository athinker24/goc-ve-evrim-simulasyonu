"""Faz 3 görseli. ATLAS_GECICI içinde f2_ ve f3_yayilim.npz ister, faz3.png yazar."""
import os,numpy as np
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';Z1,Z=np.load(S+'f2_yayilim.npz'),np.load(S+'f3_yayilim.npz');C=np.load(S+'f3_serin/maske3.npz')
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
O,O1=json.load(open(S+'f3_yayilim.json')),json.load(open(S+'f2_yayilim.json'));I=np.load(S+'f3_ilik/maske3.npz')
fig,ax=plt.subplots(2,2,figsize=(15,12.8),facecolor='white');ax=ax.ravel()
a=ax[0];w=(-40,-14,21,40);zemin(a,'Kıstağın iki ucunda bekleyenler','Aradaki kara Faz 4 başında doğacak; şimdi deniz',ki,w)
kuz,gun=g('c_pachycrocuta')|g('c_toxodon')|g('c_hyaenodon')|g('c_bathornis'),g('c_dev-varanid')|g('c_12-A')|g('c_12-B')
koy(a,kuz,M);koy(a,gun,T);a.text(-28.4,31.6,'Kıstak\n(deniz)',ha='center',va='center',fontsize=11,fontweight='bold',color='#191919')
leg(a,[(M,'Sırtlan, Hyaenodon, Toxodon, Bathornis'),(T,'Dev varanid ve iki çöl otoburu')],1)
a=ax[1];zemin(a,'Elasmotherium güneyde kalıcı oldu','Mavi yer iki uçta da dolu, açık yer yalnız serin dönemde',ki,(-10,45,35,65))
i,c=g('i_elasmotherium'),g('c_elasmotherium');koy(a,c&~i,H);koy(a,c&i,M);leg(a,[(M,f'Sürekli yeri: {km(c&i)}'),(H,f'Yalnız serinde: {km(c&~i)}')])
a=ax[2];n=dict([('elasmotherium','Elasmotherium'),('mamut','Mamut'),('procapra','Procapra'),('tossunnoria','Tossunnoria'),('hexaprotodon-b7','Hexaprotodon'),('dorcatherium','Dorcatherium'),('proailurus','Proailurus'),('vishnuonyx','Vishnuonyx'),('dev-varanid','Dev varanid'),('15-F','Koşucu avcı kuş'),('sarkastodon','Sarkastodon')])
v=sorted(((O[t]['c']/O1[t]['c']-1)*100,b) for t,b in n.items());a.barh([b for _,b in v],[x for x,_ in v],color=[T if x<0 else M for x,_ in v],height=.66)
for j,(x,_) in enumerate(v):a.text(x+(.7 if x>0 else -.7),j,f'{x:+.0f}%'.replace('-','−'),va='center',ha='left' if x>0 else 'right',fontsize=11,color='#191919')
a.axvline(0,color='#999',lw=1);a.set_xlim(-27,30);a.set_xticks([]);a.tick_params(axis='y',length=0,labelsize=11.5);[z.set_visible(False) for z in a.spines.values()]
for t,y,f,q,c_ in(('Soğuma kimi büyüttü, kimi küçülttü',25,15,'bold','#191919'),('Serin uçtaki alanın Faz 2 sonuna göre değişimi, seçilmiş türler',8,10.8,'normal','#666')):a.annotate(t,(0,1),xycoords='axes fraction',xytext=(-90,y),textcoords='offset points',fontsize=f,fontweight=q,color=c_)
a.set_position([.105,.08,.37,.37])
a=ax[3];zemin(a,'Üç parmaklı at eriyor mu?','Nehir ve orman kenarındaki şeridi',ki,(-5,38,33.5,56));e,y=g('c_uc-parmakli-at',Z1),g('c_uc-parmakli-at')
koy(a,e&~y,T);koy(a,y,M);leg(a,[(M,f'Faz 3 sonu: {km(y)}'),(T,f'Kaybettiği: {km(e&~y)}')])
fig.subplots_adjust(left=.02,right=.98,top=.95,bottom=.05,hspace=.27,wspace=.06);a=ax[2];a.set_position([.105,.09,.37,.355]);fig.savefig(S+'faz3.png',dpi=110)
BM=C['BM']
for t,m in(('uc-parmakli-at',225),('elasmotherium',4000),('mamut',7000),('hexaprotodon-b7',1000),('ada-kaplumbagasi',150)):
    for D,q in((C,'c_'),(I,'i_')):print(t,q,'kaba kapasite, tek otobur gibi yuzde 10 pay',round(float((D['BM']*A*1e3*g(q+t)).sum()*.1/m)))
z=(lat<51)[:,None]&i&c;print('elas guney kalici birey',round(float((BM*A*1e3*z).sum()*.1/4000)));z=(lat<51)[:,None]&g('i_mamut')&g('c_mamut');print('mamut',round(float((BM*A*1e3*z).sum()*.1/7000)))
