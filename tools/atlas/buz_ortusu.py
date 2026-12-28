"""Bir dönem ucunun iklimiyle kıta buzu ve dağ buzulu: python3 buz_ortusu.py <ad> <ik dosyası> <deniz m> [bin yıl (25)] [en güney enlem (30)]
Atlasın buz modeli (uretim/buzul: buzul.sia, izler.kos) aynen; yalnız kuzey yarısı koşulur. ATLAS_REPO: atlasın kopyası (yazılmaz). Çıktı: ATLAS_GECICI/buz_<ad>.npz: H (kaba, m), ortu (ince, dağ buzulu dahil)."""
import os,sys,time,numpy as np
A=os.environ['ATLAS_REPO'];S=os.environ['ATLAS_GECICI']+'/';sys.path.insert(0,A+'/uretim/buzul')
import izler;import buzul as B,kita_buzu as K
ad,ik,dz=sys.argv[1],S+sys.argv[2],float(sys.argv[3]);yil=int(1000*float(sys.argv[4])) if len(sys.argv)>4 else 25000;gu=float(sys.argv[5]) if len(sys.argv)>5 else 30
z,lat,lon=B.arazi(dz);T,P=B.iklim_indir(ik,lat,lon);k=K.KABA;la=lat[:len(lat)//k*k].reshape(-1,k).mean(1);lo=lon[:len(lon)//k*k].reshape(-1,k).mean(1);zk,Tk,Pk=map(K.kucult,(z,T,P));n=int((la>gu).sum())
t=time.time();H,Hm=B.sia(zk[:n],Tk[:,:n],Pk[:,:n],la[:n],lo,yil,kayit=1000);print(ad,'süre sn',round(time.time()-t))
Hk=np.zeros_like(zk);Hk[:n]=Hm;p=S+f'_kita_{ad}.npz';np.savez(p,H=Hk.astype(np.float32),lat=la,lon=lo,kaba=np.int32(k))
izler.KITA=p;f=B.iklim_indir;B.iklim_indir=lambda _,a,b:f(ik,a,b);r=izler.kos('6e22',dz);os.remove(p)
w=np.cos(np.radians(la))[:,None]*np.ones_like(zk);d=lambda y,x:(float(Hk[np.abs(la-y).argmin(),np.abs(lo-x).argmin()]),bool(r['ortu'][np.abs(lat-y).argmin(),np.abs(lon-x).argmin()]))
print(ad,'kıta buzu kabaca milyon km2',round(float((w*(Hk>10)).sum()*(la[0]-la[1])*(lo[1]-lo[0])*111.19**2/1e6),2),'| Doğu gölü (kalınlık m, buzlu)',d(41.9,33.),'kuzeydoğu gölü',d(59.2,32.4))
np.savez_compressed(S+f'buz_{ad}.npz',H=Hk,lat=la,lon=lo,ortu=np.packbits(r['ortu']),sekil=np.array(r['ortu'].shape),lat2=lat,lon2=lon)
