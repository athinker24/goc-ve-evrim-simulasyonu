"""Tarım merkezlerinin tarımdan önceki nüfusu: python3 tarim_merkez.py <tarim_yabani çıktısı>. Nüfus insan-49 (atlasın insan haritası, 1,65 milyon).
Yurt: önerilen ekinlerinden en az EN kadarının bir arada bittiği yer; çevre: 200 km'ye kadar (VARSAYIM: bir mevsimde gidip dönülebilen yol)."""
import os,sys,json,numpy as np;from scipy import ndimage as nd
import tarim_yabani_kume as k;from tarim_yabani_ciz import YURT,TR
Z=np.load('veri-donem/insan/d17-dunya.npz');V=Z['bin_birey'];la,lo=Z['lat'],Z['lon'];C=1
if V.ndim==1:
    v=np.zeros(np.prod(Z['sekil']));m=np.unpackbits(Z['yer'])[:v.size].astype(bool) if Z['yer'].dtype==np.uint8 and Z['yer'].size<v.size else Z['yer'].ravel().astype(bool);v[m]=V;V=v
V=np.asarray(V,float).reshape(tuple(int(x) for x in Z['sekil']));print('kaynak toplam bin',V.sum())
V*=1650/V.sum()
i=np.abs(la[:,None]-k.la).argmin(0);j=np.abs(lo[:,None]-k.lo).argmin(0);dA=np.cos(np.radians(la))[:,None]*(abs(la[1]-la[0])*111.195)**2*np.ones((1,len(lo)))/1e3
Y=(V/dA)[np.ix_(i,j)]*k.Z['kara'] # kisi/km2
ort=(Y*k.A).sum()/k.A[Y>0].sum()
if __name__=='__main__':
    print('dünya ort. (yaşanan yer) kişi/100km2 %.1f'%(100*ort))
    for ad,h,_,es in YURT:
        n=sum((k.Z[e]&(k.halk==h)).astype(int) for e in es.split())
        for EN in(2,3,4,6):
            m=n>=EN
            if m.sum()<30:continue
            c=(nd.distance_transform_edt(~m)*k.km<=200)&k.Z['kara'];print(f"{ad:20s} en az {EN}: {k.A[m].sum():6.0f} bin km2, {100*(Y*k.A)[m].sum()/k.A[m].sum():5.1f} kişi/100km2, {(Y*k.A)[m].sum():5.1f} bin kişi; 200 km çevre {(Y*k.A)[c].sum():6.1f} bin kişi, yoğunluk {100*(Y*k.A)[c].sum()/k.A[c].sum():.1f}")
    for h in k.HM:m=(k.halk==h)&(Y>0);print('halk',h,'%.0f bin, %.1f/100km2'%((Y*k.A)[m].sum(),100*(Y*k.A)[m].sum()/k.A[m].sum()))
