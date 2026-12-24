"""Faz 12 görseli. ATLAS_GECICI içinde f11_ ve f12_yayilim.npz ile iki fazın ortam.npz dosyalarını ister, faz12.png yazar."""
import os,numpy as np
from scipy import ndimage as nd
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Patch
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';Z1,Z=np.load(S+'f11_yayilim.npz'),np.load(S+'f12_yayilim.npz');C=np.load(S+'f12_serin/maske3.npz')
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
O,O1=json.load(open(S+'f12_yayilim.json')),json.load(open(S+'f11_yayilim.json'));G=Z['gc']
LO,LA=np.meshgrid(lon,lat)
fig,ax=plt.subplots(2,2,figsize=(15,12.8),facecolor='white');ax=ax.ravel();E8=np.ones((3,3))
B=np.load(S+'f12_bugun/maske3.npz')['kara'];gn=Z['gn'];bu=lambda m:nd.binary_dilation(m,E8)
a=ax[0];zemin(a,'Elasmotherium ikiye ayrıldı','Bugünkü yerleri; aralarındaki boşluğu 700 bin yıldır aşamıyorlar',B,(-34,46,36,65));e=g('n_elasmotherium');k_=g('kn_elasmotherium@kuzey');gu=g('i_elasmotherium',Z1)&(LO<5)&(LA<50);koy(a,e&~k_&~gu,H);koy(a,k_,M);koy(a,gu,K)
leg(a,[(H,f'Ana topluluk: {km(e&~k_&~gu)}'),(M,f'Kuzey topluluğu, yeni tür: {km(k_)}'),(K,f'Güney cebi, söndü: Faz 11 yeri {km(gu)}')],1)
a=ax[1];zemin(a,'Ada kendi türlerini veriyor','Bugün; ada 11 bin yıldır yine kopuk',B,(-20,-2,24,38));p_,q,s_=g('n_pachyrukhos')&(gn==3),g('n_12-A')&(gn==3),g('n_spirocerus')&(gn==3);koy(a,p_&s_,Y);koy(a,p_&~s_,'#9be3d5');koy(a,q,T)
leg(a,[(Y,f'Pachyrukhos (yeni tür) ve Spirocerus birlikte: {km(p_&s_)}'),('#9be3d5',f'Yalnız Pachyrukhos: {km(p_&~s_)}'),(T,f'Çöl kemirgeni 12-A, yeni tür: {km(q)}')],1)
a=ax[2];ts=[x[2:] for x in Z.files if x.startswith('n_') and '@' not in x];n=sum(g('n_'+t).astype(int) for t in ts);zemin(a,'Bugün nerede kaç tür var','Aynı yeri kullanan tür soyu sayısı',B,(ext[0],ext[1],ext[2],ext[3]))
cm=matplotlib.colors.LinearSegmentedColormap.from_list('x',['#eaf2fd','#257de0','#0b2f66']);im=a.imshow(np.where(B,n,np.nan),extent=ext,aspect=1.18,cmap=cm,vmin=0,vmax=int(np.percentile(n[B],99.5)),interpolation='nearest');cb=fig.colorbar(im,ax=a,orientation='horizontal',fraction=.035,pad=.03,shrink=.6,ticks=[0,5,10,15]);cb.outline.set_visible(False);cb.ax.tick_params(labelsize=10.5,length=0)
a=ax[3];L=[('toplu-otlayici','Toplu otlayıcı'),('step-ati-b5','Bozkır atı'),('dev-deve','Dev deve'),('homotherium','Homotherium'),('15-F','Koşucu avcı kuş 15-F'),('dev-varanid','Dev varanid'),('14-E','Meyveci 14-E'),('mamut','Mamut')]
for i,(t,l) in enumerate(L):
    c,v=O[t]['c'],O[t]['n'];y=len(L)-i;a.plot([c,v],[y,y],color='#ccc',lw=3,zorder=1);a.scatter([c],[y],s=70,color=M,zorder=2);a.scatter([v],[y],s=70,color=T,zorder=2)
    x0,x1=sorted((c,v));a.text(x1+60,y,f'{x1:.0f}',va='center',fontsize=10.5);a.text(x0-60,y,f'{x0:.0f}',va='center',ha='right',fontsize=10.5)
a.set_yticks(range(len(L),0,-1));a.set_yticklabels([l for _,l in L],fontsize=11);a.set_xlim(-330,2950);a.set_ylim(.4,len(L)+.6);[z.set_visible(False) for z in a.spines.values()];a.tick_params(length=0);a.set_xticks([])
a.scatter([],[],color=M,s=70,label='Son buzul');a.scatter([],[],color=T,s=70,label='Bugün');a.legend(loc='upper left',bbox_to_anchor=(-.02,.0),ncol=2,fontsize=11,frameon=False)
for x,y_,f,q,c in(('Bozkır ve savan bugün yine geniş',25,15,'bold','#191919'),('Tutulan yer, bin km²',8,10.8,'normal','#666')):a.annotate(x,(0,1),xycoords='axes fraction',xytext=(0,y_),textcoords='offset points',fontsize=f,fontweight=q,color=c)
fig.subplots_adjust(left=.03,right=.98,top=.95,bottom=.06,hspace=.3,wspace=.1);p=a.get_position();a.set_position([p.x0+.09,p.y0+.03,p.width-.09,p.height-.03])
fig.savefig(S+'faz12.png',dpi=110)
