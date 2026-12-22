import json,base64,numpy as np
from PIL import Image
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
K=__import__('os').environ['ATLAS_REPO']+'/data/'
im=lambda f:np.array(Image.open(K+f))
G=json.load(open(K+'atlas.json'))['data']['regions']['global']
W,H=G['w'],G['h'];X0,Y0,X1,Y1=G['bounds']
kes=json.load(open(K+'bitki.json'))['kesit']
bv=im('bitki_veri.png');h,w=bv.shape[:2]
lon=kes[0]+(np.arange(w)+.5)*(kes[2]-kes[0])/w; lat=kes[3]-(np.arange(h)+.5)*(kes[3]-kes[1])/h
dkm=(kes[3]-kes[1])/h*111.195
A=(dkm*dkm*np.cos(np.radians(lat)))[:,None]*np.ones((1,w))/1e6  # milyon km2
LO,LA=np.meshgrid(lon,lat)
biom=bv[...,0]&31; yapi=bv[...,0]>>5
kara=biom>0
gv=im('gorunum_veri.png'); gor=gv[...,0]; sekil=gv[...,1]>>3
top=im('hayvan_veri.png')[...,0]
def orn(a,order=0):
    hh,ww=a.shape
    return nd.map_coordinates(a,[(Y1-LA)/(Y1-Y0)*hh-.5,(LO-X0)/(X1-X0)*ww-.5],order=order,mode='nearest')
yk=im('yukseklik.png').astype(np.float32); Z=orn((yk/255)**2*G['doku']['yukseklik_ust'])
b=lambda s:np.frombuffer(base64.b64decode(s),np.uint8)
land=np.unpackbits(b(G['land']))[:W*H].astype(bool)
n=G['aylik']['n']
_,yak=nd.distance_transform_edt(~land.reshape(H,W),return_indices=True)
def ay(k):
    o=G['aylik'][k];x=(b(o['data']).reshape(12,n).astype(np.float32)-1)/254
    if o['olcek']=='kok':x=x*x
    v=o['lo']+x*(o['hi']-o['lo']);out=[]
    for m in range(12):
        g=np.zeros(W*H,np.float32);g[land]=v[m];g=g.reshape(H,W)[tuple(yak)];out.append(orn(g,1))
    return np.array(out,np.float32)
T=ay('T');P=ay('P')
elevk=(G['elev']['lo']+(b(G['elev']['data']).astype(np.float32)-1)/254*(G['elev']['hi']-G['elev']['lo'])).reshape(H,W)[tuple(yak)]
T+=(orn(elevk,1)-Z)[None]*G_l if (G_l:=5.2/1000) else 0
Tk,Ts,Ty=T.min(0),T.max(0),T.mean(0);Py=P.sum(0);kurak=(P<np.maximum(2*T,0)).sum(0)
# egim: m/km
gy,gx=np.gradient(nd.gaussian_filter(Z,1));egim=np.hypot(gy/dkm,gx/(dkm*np.cos(np.radians(LA))))
# nehir
S=json.load(open(K+'su.json'))
Q=np.zeros((h,w),np.float32)
def ij(lo,la): return ((kes[3]-la)/(kes[3]-kes[1])*h).astype(int),((lo-kes[0])/(kes[2]-kes[0])*w).astype(int)
for r in S['nehirler']:
    p=np.cumsum(np.array(r['p'],float).reshape(-1,2),0)/100
    q=np.array(r['q'],float)
    for i in range(len(p)-1):
        m=int(max(abs(p[i+1]-p[i]).max()/.015,1))+1
        t=np.linspace(0,1,m);xy=p[i]+(p[i+1]-p[i])*t[:,None];a,c=ij(xy[:,0],xy[:,1])
        ok=(a>=0)&(a<h)&(c>=0)&(c<w);np.maximum.at(Q,(a[ok],c[ok]),q[min(i,len(q)-1)])
gol=~kara&(orn(land.reshape(H,W).astype(np.float32))>.5)
def gen(m,km): return nd.distance_transform_edt(~m)*dkm<=km if m.any() else m
# deniz: gol olmayan su, cerceveye bagli
su=~kara; L,_=nd.label(np.pad(su,1,constant_values=True)); deniz=(L==L[0,0])[1:-1,1:-1]
gol=su&~deniz
# deniz sicakligi (yillik), 40 km'lik kiyi
d=G['dolasim'];dd=im('dolasim.png')[...,2].reshape(12,d['h'],d['w']).astype(np.float32)
sst=d['sst_lo']+(dd-1)/254*(d['sst_hi']-d['sst_lo']);sst[dd==0]=np.nan
sy=np.nanmean(sst,0);sm=np.nanmin(sst,0)
def orns(a):
    bad=np.isnan(a);
    if bad.any(): a=a[tuple(nd.distance_transform_edt(bad,return_indices=True)[1])]
    return orn(a,1)
SST=orns(sy)
kiyi=nd.distance_transform_edt(~deniz)*dkm
parca,np_=nd.label(kara|gol,np.ones((3,3)))
np.savez_compressed(__import__('os').environ['ATLAS_GECICI']+'/ortam.npz',**dict(A=A.astype(np.float32),lon=lon,lat=lat,biom=biom,yapi=yapi,gor=gor,sekil=sekil,top=top,Z=Z.astype(np.float32),Tk=Tk,Ts=Ts,Ty=Ty,Py=Py,kurak=kurak.astype(np.uint8),egim=egim.astype(np.float32),Q=Q,gol=gol,deniz=deniz,SST=SST.astype(np.float32),kiyi=kiyi.astype(np.float32),parca=parca,kara=kara,T=T.astype(np.float16),P=P.astype(np.float16)))
