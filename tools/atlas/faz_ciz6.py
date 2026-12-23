"""Faz 6 görseli. ATLAS_GECICI içinde f5_ ve f6_yayilim.npz ister, faz6.png yazar."""
import os,numpy as np
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';Z1,Z=np.load(S+'f5_yayilim.npz'),np.load(S+'f6_yayilim.npz');C=np.load(S+'f6_serin/maske3.npz')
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
O,O1=json.load(open(S+'f6_yayilim.json')),json.load(open(S+'f5_yayilim.json'));G=Z['gc']
LO,LA=np.meshgrid(lon,lat)
fig,ax=plt.subplots(2,2,figsize=(15,12.8),facecolor='white');ax=ax.ravel()
a=ax[0];zemin(a,'Ada: kuş Protocyonsuz yere çekildi','Serin uç; uçamayan yer kuşu ile Protocyon',ki,(-22,3,20,41))
k,p=g('c_16-C')&(G==3),g('c_protocyon')&(G==3);koy(a,p,'#f9c9ae');koy(a,k,'#00b796');leg(a,[('#00b796',f'Kuş: {km(k)}'),('#f9c9ae',f'Protocyon: {km(p)}')],1)
a=ax[1];zemin(a,'Ada: çölün göçebesi geldi','Serin uç; göçebe artiodaktil ile dev varanid',ki,(-22,3,20,41))
n,v=g('c_12-B')&(G==3),g('c_dev-varanid')&(G==3);koy(a,n&~v,'#f9c9ae');koy(a,v&~n,H);koy(a,n&v,K);leg(a,[('#f9c9ae',f'Göçebe artiodaktil: {km(n&~v)}'),(H,f'Dev varanid: {km(v&~n)}'),(K,f'İkisi: {km(n&v)}')],1)
a=ax[2];zemin(a,'Ara ada: yerliler iki yırtıcıyla kaldı','Serin uç; Protocyon ve dev Asya civeti, sırtlan yok',ki,(-2,17,3,18))
y=np.logical_or.reduce([g('c_'+t) for t in('ada-kaplumbagasi','ada-yilani','15-primat-gece@ara')])&(G==5);koy(a,y,K);leg(a,[(K,f'Üç yerlinin yeri: {km(y)}')],1)
a=ax[3];pi,pc=(g(k+'plesiogulo',Z1) for k in('i_','c_'));yy,xx=np.where(pi|pc);x0,x1,y0,y1=LO[yy,xx].min()-6,LO[yy,xx].max()+6,LA[yy,xx].min()-5,LA[yy,xx].max()+5
zemin(a,'Plesiogulo söndü','Faz 5 sonundaki son yerleri, büyük kıta',ki,(x0,x1,y0,y1));koy(a,pi,'#f9c9ae');koy(a,pc,K);leg(a,[('#f9c9ae',f'Ilık uç: {km(pi)}'),(K,f'Serin uç: {km(pc)}')],1)
fig.subplots_adjust(left=.02,right=.98,top=.95,bottom=.08,hspace=.3,wspace=.06);fig.savefig(S+'faz6.png',dpi=110)
