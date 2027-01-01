"""Tarımdan önceki nüfusa nehir ve göl balıkçılığı: python3 insan_nehir_balik.py <tarim_yayil çıktısı> <soğuk ekin zarfı npz> <png>. Ayar: QN 200 (m3/s), KM 15, KIYI 0 (1: deniz kıyısı da), CIK (yeni nüfusun npz yolu, tarim_yayil.py BALIK okur).
Yoğunluk: Binford'un balığa dayanan topluluklarının ortancası, en soğuk aya göre (insan_etki_su.py'deki KB). İnsan yaşayan ve suya KM'den yakın yerde eski yoğunluktan büyükse o alınır (VARSAYIM). Resmin sol paneli soğuk kuşağın yabani ekinleri."""
import os,sys,json,numpy as np;from scipy import ndimage as nd
E=lambda k,d:float(os.environ.get(k,d));QN,KM,KY=E('QN',200),E('KM',15),E('KIYI',0)
KB=([-30,-15,-5,5,15,30],[.011,.048,.134,.588,.214,.395]);D=np.load('veri-donem/insan/d17-dunya.npz');la,lo,N=D['lat'],D['lon'],D['bin_birey'].astype(float)*1e3;LO,LA=np.meshgrid(lo,la);h_=abs(la[1]-la[0])*111.195;A=np.cos(np.radians(LA))*h_**2
O=np.load(os.environ['ATLAS_GECICI']+'/ortam.npz');i=np.abs(O['lat'][:,None]-la).argmin(0);j=np.abs(O['lon'][:,None]-lo).argmin(0);Tk=O['Tk'][np.ix_(i,j)].astype(float);kara=O['kara'][np.ix_(i,j)].astype(bool);gol=O['gol'][np.ix_(i,j)]>0
k=np.load(sys.argv[1]);hk=k['halk'][np.ix_(np.abs(k['la'][:,None]-la).argmin(0),np.abs(k['lo'][:,None]-lo).argmin(0))];hv=(LO>-13.2)&(LO<-4.75)&(LA>40.6)&(LA<54.8)
su=gol.copy()
for v in json.load(open(os.environ['ATLAS_REPO']+'/data/su.json'))['nehirler']:
    xy=np.cumsum(np.asarray(v['p'],float).reshape(-1,2),0)/100;q=10**(np.asarray(v['q'],float)/10);m=min(len(q),len(xy))
    for a in range(m-1):
        if q[a]<QN:continue
        n=max(2,int(np.hypot(*(xy[a+1]-xy[a]))/.05)+1);x,y=np.linspace(xy[a,0],xy[a+1,0],n),np.linspace(xy[a,1],xy[a+1,1],n);r=np.round((la[0]-y)/(la[0]-la[1])).astype(int);c=np.round((x-lo[0])/(lo[1]-lo[0])).astype(int);o=(r>=0)&(r<len(la))&(c>=0)&(c<len(lo));su[r[o],c[o]]=True
if KY:su|=~kara
yak=nd.distance_transform_edt(~su)*h_<=KM;yas=N>0;Y=np.where(yas&yak,np.maximum(N,np.interp(Tk,*KB)*A),N)
if 'CIK' in os.environ:np.savez_compressed(os.environ['CIK'],bin_birey=(Y/1e3).astype(np.float32))
def yaz(ad,m):print(f"{ad:8s} eski {N[m].sum()/1e3:5.0f} bin ({100*N[m].sum()/A[m&yas].sum():.1f}/100 km2) -> {Y[m].sum()/1e3:5.0f} ({100*Y[m].sum()/A[m&yas].sum():.1f})  x{Y[m].sum()/max(N[m].sum(),1):.2f}")
yaz('dünya',yas);yaz('havza',hv&yas)
for x in range(1,12):yaz('halk %d'%x,(hk==x)&yas)
if len(sys.argv)>3:
    import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
    f,X=plt.subplots(2,1,figsize=(7.2,15.6),dpi=170,gridspec_kw=dict(hspace=.2));B=np.load(sys.argv[2]);bl,bo=B['lat'],B['lon'];bi=np.abs(bl[:,None]-la).argmin(0);bj=np.abs(bo[:,None]-lo).argmin(0);g=lambda e:B[e][np.ix_(bi,bj)]
    nb=sum(g(e).astype(int) for e in('apios','aycicegi','iva','kabak','kazayagi','yabanipirinc','yerelmasi'));nd_=g('soya')&g('kumdari');HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37.5,38),7:(20,35),8:(3,46),9:(12,57),10:(-26,47)}
    yg=100*Y/A;L=[[(nb>=2,'#f0d78c','2 ya da 3 batı ekini'),(nb>=4,'#d08a2e','4 ya da 5 batı ekini'),(nd_,'#7b3f98','soya ve kum darısı birlikte')],[(yas&(yg<5),'#d9e6c8','5’ten az'),(yas&(yg>=5)&(yg<15),'#8fbf87','5 ile 15'),(yas&(yg>=15)&(yg<40),'#2f7d4f','15 ile 40'),(yas&(yg>=40),'#b5342b','40’tan çok')]]
    for x,l,b in zip(X,L,['Soğuğa dayanan ekinlerin yabani yeri','Tarımdan önce 100 km²’de kişi, nehir balığıyla']):
        q=np.full(kara.shape+(3,),to_rgb('#dbe7ee'));q[kara]=to_rgb('#efece5')
        for m,c,_ in l:q[m&kara]=to_rgb(c)
        x.imshow(q,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.22,interpolation='nearest');x.axis('off');x.set_title(b,loc='left',fontsize=13.5,fontweight='bold');x.plot([-12.9,-10.6,-5.2,-4.2,-6.6,-12.6,-12.9],[46,54.3,54.3,51,42.6,42.9,46],'--',color='#c0202a',lw=1.5)
        for h,(a,c) in HM.items():x.text(a,c,str(h),ha='center',va='center',fontsize=8,fontweight='bold',color='white',bbox=dict(boxstyle='circle,pad=.22',fc='#222',ec='white',lw=.7))
        x.legend(handles=[Patch(color=c,label=s) for _,c,s in l],loc='upper center',bbox_to_anchor=(.5,0),ncol=2,fontsize=9.5,frameon=False)
    f.savefig(sys.argv[3],bbox_inches='tight',pad_inches=.15)
