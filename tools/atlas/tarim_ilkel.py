"""Ekinlerin yağmurla uygunluğu, 11 km ızgarada: python3 tarim_ilkel.py <çıktı.npz>. Atlasın kendi ekin modeli (uretim/tarim/ekin.py), sulama yok.
Atlasın yayındaki yağmur haritasıyla (data/tarim_yagmur.png, en iyi ekinin puanı) karşılaştırılır. ~1-2 dk."""
import os,sys,numpy as np;from PIL import Image;from scipy import ndimage as nd;from multiprocessing import Pool
R=os.environ['ATLAS_REPO']
for d in('ortak','tarim'):sys.path.insert(0,f'{R}/uretim/{d}')
import tarim as tr,ekin as M,ekinler as EK
a=3;O=np.load(os.environ['ATLAS_GECICI']+'/ortam.npz')
def blok(x,w):
    h,g=(x.shape[-2]//a)*a,(x.shape[-1]//a)*a;s=x.shape[:-2]+(h//a,a,g//a,a);return (x[...,:h,:g]*w[:h,:g]).reshape(s).sum((-3,-1))/np.maximum(w[:h,:g].reshape(s[-4:]).sum((-3,-1)),1e-9)
kr=O['kara'];w=kr.astype(np.float32);pay=blok(w,np.ones_like(w));K=pay>=.5;lat,lon=O['lat'][a//2::a][:K.shape[0]],O['lon'][a//2::a][:K.shape[1]]
Z=blok(O['Z'],w);T=blok(O['T'].astype(np.float32),w);P=blok(O['P'].astype(np.float32),w)
e=nd.gaussian_filter(np.hypot(*np.gradient(np.maximum(Z,0))),2)*9.8/11
top=np.array(Image.open(R+'/data/toprak_veri.png'))[...,0][a//2::a,a//2::a][:K.shape[0],:K.shape[1]];kiyi=nd.distance_transform_edt(K)*11
ii,jj=np.nonzero(K&(top!=15)&(top>0));g=tr.gezegen()
def f(s):
    i,j=ii[s],jj[s];return M.hesapla(T[:,i,j],P[:,i,j],lat[i].astype(np.float32),kiyi[i,j].astype(np.float32),Z[i,j],top[i,j],e[i,j].astype(np.float32),np.zeros(len(i),np.float32),g)['puan'].astype(np.float16)
if __name__=='__main__':
    with Pool(3) as p:U=np.concatenate(p.map(f,np.array_split(np.arange(len(ii)),24),chunksize=1),1)
    pu=np.zeros((len(EK.EKINLER),)+K.shape,np.float16);pu[:,ii,jj]=U
    np.savez_compressed(sys.argv[1],puan=pu,kod=[x['kod'] for x in EK.EKINLER],K=K,lat=lat,lon=lon,top=top,egim=e.astype(np.float32),Z=Z)
    y=np.array(Image.open(R+'/data/tarim_yagmur.png')).astype(float)[a//2::a,a//2::a][:K.shape[0],:K.shape[1]]-1;m=pu.max(0).astype(float)*100;o=K&(y>=0)&(y<=100)&(top>0);print('atlasla: r=%.3f, ort. fark %.1f puan, |fark| %.1f'%(np.corrcoef(m[o],y[o])[0,1],(m[o]-y[o]).mean(),abs(m[o]-y[o]).mean()),o.sum())
