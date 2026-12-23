"""Faz ortamında her türün uygun alanı: ATLAS_GECICI içinde ortam.npz (faz_ortam.py çıktısı) ister, maske3.npz yazar (3 kat kaba).
Yeni tür: synthetoceras (onaylı soğuk orman otoburu); sınırları VARSAYIM."""
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,esle as e
DT,YF=float(os.environ.get('DUY_DT','0')),float(os.environ.get('DUY_YAGIS','1')) # duyarlılık: tür sınırlarını kaydırır
# sahibin Faz 11 kararı, Faz 10'dan başlayarak; TROPIK = aynı fazın ılık uç ortam.npz dosyası
if int(os.environ.get('FAZ','1'))>9: # ılık uçta tropik orman (1, 2) olan, soğukta hep yeşil kalan (4) ve en soğuk ayı 15,5 °C'nin altına inmeyen yer tropik orman sayılır
    q=np.load(os.environ['TROPIK'])['biom'];m=np.isin(q,(1,2))&(e.biom==4)&(e.Tk>=15.5);e.biom[m]=q[m];e.BM[m]=e.bio[e.biom[m]];print('tropik kalan orman bin km2',round(float(e.A[m].sum()*1000)))
R=e.kural(DT,YF)
R['synthetoceras']=e.B(5,6,7,8)&np.isin(e.yapi,[1,2])&(e.Tk+DT>=-24)&(e.Tk+DT<=2)&(e.Py*YF>=450)&(e.egim<25)&e.kara
FAZ=int(os.environ.get('FAZ','1'))
if FAZ>1:
    # kıyı fazın kendi denizinden; mangrov: sıcak, alçak, düz, denize yakın (eşik bugünkü mangrov alanına oturtuldu)
    su=~(e.kara|e.gol);L,_=e.nd.label(np.pad(su,1,constant_values=True));dn=(L==L[0,0])[1:-1,1:-1]
    # kapılar kapanınca okyanustan kopan iç deniz de denizdir (20 bin km2'den büyük su)
    if FAZ>4:L=L[1:-1,1:-1];b_=np.bincount(L.ravel(),e.A.ravel()*1000)>20;b_[0]=False;dn|=b_[L]
    e.kiyi=e.uz(dn);tb=float(os.environ['DENIZ']);tb=max(tb,0)
    def aday(z,km):return (e.Tk>=15)&(e.Z-tb<=z)&(e.kiyi<=km)&(e.egim<4)&(e.Py>=600)&e.kara
    e.mang=aday(float(os.environ.get('MZ','3')),float(os.environ.get('MK','8')))
    print('mangrov bin km2',float(e.A[e.mang].sum()*1000),'bugunku',float(e.A[np.isin(e.gor,[7,8])&e.kara].sum()*1000))
    y=R['synthetoceras'];R=e.kural(DT,YF);R['synthetoceras']=y
    # sahibin kararları: iki tek parmaklı at tek tür, iki sis kemirgeni tek tür; üç parmaklı at nehir ve orman kenarında
    R['step-ati-b5']=R['step-ati-b5']|R.pop('soguk-step-ati');R['11-A']=R['11-A']|R.pop('prodolichotis')
    R['uc-parmakli-at']=R['uc-parmakli-at']&((e.nz[50]<=12)|(e.uz(e.yapi==1)<=12))
    if FAZ>4: # sahibin kararı: kılıç dişli açık savanı sırtlana bırakır, orman ve ağaçlık savanda kalır; ada türleri adayla sınırlı değil
        e.ada_=e.kara.copy();y=e.kural(DT,YF);R.update({t:y[t] for t in('16-A','16-B','16-C','ada-timsahi')});R['15-G']&=e.B(2,4,16)
    if FAZ>8: # sahibin Faz 9 kararı: üç memelinin soğuk sınırı 2 °C genişler, sıcak sınırı aynı kalır
        y=e.kural(DT+2,YF);y['uc-parmakli-at']=y['uc-parmakli-at']&((e.nz[50]<=12)|(e.uz(e.yapi==1)<=12))
        for t in('proailurus','uc-parmakli-at','vishnuonyx'):R[t]=R[t]|y[t]
    # ara adanın onaylı iki yerlisi; sınırları VARSAYIM
    R['ada-kaplumbagasi']=(e.Tk>=15)&(e.Py>=400)&(e.Py<=1800)&(e.egim<25)&e.kara;R['ada-yilani']=(e.Tk>=17)&(e.Py>=400)&e.kara
    if FAZ==2 and 'KALIB' in os.environ:sys.exit()
h,w=(x//3*3 for x in e.kara.shape);k3=lambda a:a[:h,:w].reshape(h//3,3,w//3,3).astype(np.float32).mean((1,3))
A=e.A[:h,:w].reshape(h//3,3,w//3,3).sum((1,3))
np.savez_compressed(e.S+'maske3.npz',A=A,kara=k3(e.kara)>=.5,yan=e.yan[1:h:3,1:w:3],lon=e.lon[1:w:3],lat=e.lat[1:h:3],biom=e.biom[1:h:3,1:w:3],BM=k3(e.BM),**{'m_'+t:k3(m)>=.34 for t,m in R.items()})
