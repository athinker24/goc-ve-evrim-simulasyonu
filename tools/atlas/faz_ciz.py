"""Faz 1 görseli ve boğaz geçişlerinin karşı kıyıdaki yayılımı."""
import os,json,numpy as np
from scipy import ndimage as nd
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';Z=np.load(S+'f1_yayilim.npz');I,C=np.load(S+'f1_ilik/maske3.npz'),np.load(S+'f1_serin/maske3.npz')
sh=tuple(Z['sh']);A=I['A']*1000;g=lambda k:np.unpackbits(Z[k])[:A.size].reshape(sh).astype(bool);E8=np.ones((3,3))
lon,lat=I['lon'],I['lat'];LO,LA=np.meshgrid(lon,lat);px=(lat[0]-lat[1])*111.2;G={'i':Z['gi'],'c':Z['gc']};D={'i':I,'c':C}
def gecis(t,k,km,N):
    """ara adaya çıkar, karşı kıtaya kapıdan (7D 9,5K) en yakın uygun kıyı parçasından girer, 18 yarım dönem yayılır"""
    d=np.hypot((LO-7)*np.cos(np.radians(9.5)),LA-9.5)*111.2;o=None;it=max(1,round(km/px))
    for s in range(18):
        q='ci'[s%2];u=D[q]['m_'+t]&(G[q]==k)&D[q]['kara'];L,n=nd.label(u,E8)
        r=(d<=150)&u if o is None else nd.binary_dilation(o,E8,iterations=it,mask=(G[q]==k)|o)&u
        ok=np.unique(L[r]);r=np.isin(L,ok[ok>0]);o=r if r.any() else None
        if o is None:print(t,'karsi kiyida 150 km icinde uygun yer yok');return np.zeros(sh,bool),C['m_'+t]&(G['c']==5)
        if s==0:print(t,'ilk ayak %d bin km2'%A[o].sum())
        if q=='c':cc=o
        else:ii=o
    ar=C['m_'+t]&(G['c']==5)
    print(t,'karsi kitada ilik %.0f serin %.0f bin km2, ara ada %.0f; birey serin %.0f'%(A[ii].sum(),A[cc].sum(),A[ar].sum(),N(cc)))
    return cc,ar
SPK=[k[2:] for k in C.files if k[:2]=='m_']
ste=gecis('stegodon',2,300,lambda m:(C['BM']*A*1e3*m).sum()*.1/2500);pri=gecis('15-primat-gece',1,30,lambda m:A[m].sum()*1e3*.05)
for x in('14-B','15-D','15-C','15-G','14-D','14-E'):print('stegodon yeni alani ile ortak',x,round(float(A[g('c_'+x)&ste[0]].sum()/A[g('c_'+x)].sum()),2))
for t in('stegodon','15-primat-gece'):print(t,'ara ada ilik/serin',*(round(float(A[D[q]['m_'+t]&(G[q]==5)].sum())) for q in'ic'))
for x in SPK:
    if A[C['m_'+x]&(G['c']==5)].sum()>10 and A[I['m_'+x]&(G['i']==5)].sum()>10:print('ara adada yer bulan',x,round(float(A[C['m_'+x]&(G['c']==5)].sum())))
ext=[lon[0],lon[-1],lat[-1],lat[0]]
def zemin(a,b,alt,kara,kes=None):
    m=np.full(sh+(3,),(.93,.95,.97));m[kara]=(.86,.86,.86);a.imshow(m,extent=ext,aspect=1.18,interpolation='nearest')
    a.set_xticks([]);a.set_yticks([]);[z.set_visible(False) for z in a.spines.values()]
    if kes:a.set_xlim(kes[0],kes[1]);a.set_ylim(kes[2],kes[3])
    a.set_anchor('NW');[a.annotate(t,(0,1),xycoords='axes fraction',xytext=(0,y),textcoords='offset points',fontsize=f,fontweight=w_,color=c) for t,y,f,w_,c in((b,25,15,'bold','#191919'),(alt,8,10.8,'normal','#666'))]
def koy(a,m,c):
    im=np.zeros(sh+(4,));im[m]=matplotlib.colors.to_rgba(c);a.imshow(im,extent=ext,aspect=1.18,interpolation='nearest')
def leg(a,h,n=3):a.legend(handles=[Patch(color=c,label=l) for c,l in h],loc='upper left',bbox_to_anchor=(-.012,-.005),ncol=n,fontsize=11,frameon=False)
km=lambda m:(lambda v:f'{v/1000:.1f} milyon km²'.replace('.',',') if v>=950 else f'{v:.0f} bin km²')(A[m].sum())
M,T,Y,K,P='#257de0','#f47230','#00b796','#dc3c3d','#6a4ce2'
fig,ax=plt.subplots(2,2,figsize=(15,13.2),facecolor='white',gridspec_kw=dict(height_ratios=[1.28,1]));ax=ax.ravel()
a=ax[0];ki=C['kara'];zemin(a,'Üç ayrı kara','Kıstak daha deniz, ada kopuk, güney kapısında 19 ve 10 km su var',ki)
for k,c in((1,M),(2,T),(3,P),(5,K)):koy(a,(G['c']==k)&ki,c)
leg(a,[(M,'Büyük kıta'),(T,'Güneybatı kıtası'),(P,'Ada'),(K,'Boğazdaki ara ada')],4)
a=ax[1];w=(-39,26,-2,41);zemin(a,'Boğazı geçen iki tür','Stegodon yüzerek karşı kıtaya, gece primatı salla yalnız ara adaya',ki,w)
sh0=g('c_stegodon');koy(a,sh0,'#a9cdf6');koy(a,ste[0],M);koy(a,ste[1]|pri[1],'#191919')
a.annotate('Ara ada: ikisi de',xy=(6.9,9.4),xytext=(9,2),fontsize=11,fontweight='bold',color='#191919',arrowprops=dict(arrowstyle='-',color='#191919',lw=1.2))
leg(a,[('#a9cdf6',f'Stegodon, evi: {km(sh0)}'),(M,f'Stegodon, yeni yeri: {km(ste[0])}'),('#191919',f'Ara ada: {km(ste[1]|pri[1])}')],2)
a=ax[2];w=(-5,45,36,62);zemin(a,'Üç at, tek bozkır','Aynı otu yiyen üç at aynı düzlükte buluşuyor',ki,w)
e,b,u=g('c_step-ati-b5'),g('c_soguk-step-ati'),g('c_uc-parmakli-at')
koy(a,e|b,M);koy(a,(e|b)&u,T);koy(a,u&~(e|b),Y)
leg(a,[(M,f'Yalnız iki tek parmaklı at: {km((e|b)&~u)}'),(T,f'Üçü birden: {km((e|b)&u)}'),(Y,f'Yalnız üç parmaklı: {km(u&~(e|b))}')],2)
a=ax[3];w=(-45,-8,13.5,33);zemin(a,'İki sis kemirgeni, tek kıyı','Güneybatının sis çölü: aynı beden, aynı yiyecek',ki,w)
p,n=g('c_prodolichotis'),g('c_11-A');koy(a,p&~n,Y);koy(a,n&~p,M);koy(a,p&n,T)
leg(a,[(T,f'İkisi birden: {km(p&n)}'),(M,f'Yalnız sis vahası kemirgeni: {km(n&~p)}'),(Y,f'Yalnız Prodolichotis: {km(p&~n)}')],2)
fig.subplots_adjust(left=.02,right=.98,top=.95,bottom=.05,hspace=.24,wspace=.06);fig.savefig(S+'faz1.png',dpi=110)
