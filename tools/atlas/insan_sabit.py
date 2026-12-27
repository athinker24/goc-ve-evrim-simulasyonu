"""İnsan sınamasının dönemden bağımsız katmanları, ince ızgarada: python3 insan_sabit.py. ATLAS_REPO (data/), ATLAS_GECICI (ortam.npz) ister; insan_sabit.npz yazar.
dq: ırmağın en kurak ayındaki debi (m3/s). volk/kuv: volkanik kayaya, kuvarslı kayaya (gnays, şist, granit, kuvarsit) uzaklık km.
cakil: ırmağın son volkanik kayadan beri aldığı yol (km); kollar birleşince en kısası geçer. Irmaklar bugünkü (VARSAYIM: dönemlerde aynı)."""
import os,json,heapq,numpy as np
from scipy import ndimage as nd
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
S=os.environ['ATLAS_GECICI']+'/';D=os.environ['ATLAS_REPO']+'/data/';j=lambda p:json.load(open(D+p))
E=np.load(S+'ortam.npz');lat,lon=E['lat'],E['lon'];h,w=E['kara'].shape;LO,LA=np.meshgrid(lon,lat);dkm=(lat[0]-lat[1])*111.195
def al(p,k):
    a=np.array(Image.open(D+p));a=a if a.ndim==3 else a[...,None];b=j(k)['kesit'];H,W=a.shape[:2]
    return a[np.clip(((b[3]-LA)/(b[3]-b[1])*H).astype(int),0,H-1),np.clip(((LO-b[0])/(b[2]-b[0])*W).astype(int),0,W-1)]
kaya=al('kaya_veri.png','kaya.json')[...,0];vk=np.isin(kaya,(11,12,13));uz=lambda m:(nd.distance_transform_edt(~m)*dkm).astype(np.float32)
t1=al('tehlike_veri.png','tehlike.json').astype(int);t2=al('tehlike_veri2.png','tehlike.json').astype(int)
dq=np.zeros((h,w),np.float32);ck=np.full((h,w),9999.,np.float32);K=[]
for r in j('su.json')['nehirler']:
    xy=np.cumsum(np.asarray(r['p'],float).reshape(-1,2),0)/100;q=10**(np.asarray(r['q'],float)/10);m=min(r.get('r') or [100]*12)/100
    c=np.r_[0,np.cumsum(np.hypot(np.diff(xy[:,0])*np.cos(np.radians(xy[:-1,1])),np.diff(xy[:,1]))*111.2)];n=max(2,int(c[-1]/1.5)+1);s=np.linspace(0,c[-1],n)
    i=np.round((lat[0]-np.interp(s,c,xy[:,1]))/(lat[0]-lat[1])).astype(int);k=np.round((np.interp(s,c,xy[:,0])-lon[0])/(lon[1]-lon[0])).astype(int);ok=(i>=0)&(i<h)&(k>=0)&(k<w)
    if ok.sum()<2:continue
    i,k,s=i[ok],k[ok],s[ok];d=np.interp(s,c,np.resize(q,len(c)) if len(q)!=len(c) else q)*m;np.maximum.at(dq,(i,k),d);y=np.r_[True,(np.diff(i)!=0)|(np.diff(k)!=0)];_,ilk=np.unique(i*w+k,return_index=True);y&=np.isin(np.arange(len(i)),ilk);K.append((i[y],k[y],s[y])) # her hücre kolda bir kez, yoksa mesafe turdan tura kısalır
# çakıl: kol içinde akış yönünde, kollar arası ortak hücrede; değişim bitene dek yinele
n=0
while True:
    es=ck.copy()
    for i,k,s in K:
        g=np.minimum(ck[i,k],np.where(vk[i,k],0,9999));g=np.minimum.accumulate(g-s)+s;np.minimum.at(ck,(i,k),g.astype(np.float32))
        u=ck[max(i[-1]-1,0):i[-1]+2,max(k[-1]-1,0):k[-1]+2];nb=dq[max(i[-1]-1,0):i[-1]+2,max(k[-1]-1,0):k[-1]+2]>dq[i[-1],k[-1]];u[nb]=np.minimum(u[nb],g[-1]+3) # ağız komşu hücredeki daha büyük kola dökülür
    n+=1
    if np.abs(es-ck).max()<1 or n>400:break
print('tur',n,'ırmak hücresi',(dq>0).sum(),'en kurak ay m3/s p10 50 90',np.percentile(dq[dq>0],[10,50,90]).round(2),'çakıl <=150 km pay',(ck[dq>0]<=150).mean().round(3))
np.savez_compressed(S+'insan_sabit.npz',dq=dq,volk=uz(vk),kuv=uz(np.isin(kaya,(1,2,3,4))),cakil=ck,kaya=kaya,volkan=(t1[...,0]//6%6).astype(np.uint8),yangin=t2[...,0].astype(np.uint8))
