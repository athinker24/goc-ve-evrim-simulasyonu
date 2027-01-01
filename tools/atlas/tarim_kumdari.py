"""Kum darısının (Panicum miliaceum) yağmurla uygunluğu, atlasın ekin modeliyle: python3 tarim_kumdari.py <tarim_ilkel çıktısı> <yeni npz>. Girdiye 'kumdari' ekini eklenir, öbür ekinler aynen kalır.
Sıcaklık 15, 20, 32, 45 °C, pH 5,2 6 6,5 8,2, kısa döngü: FAO EcoCrop 8280. Döngü 8 dekad (EcoCrop 55 ile 90 gün); su katsayıları, tuz, eğim ve ıslaklık atlasın inci darısından (VARSAYIM). TALT: alt sıcaklık (15), TOPT (20)."""
import os,sys,numpy as np,tarim_ilkel as t;from multiprocessing import Pool
E=dict(t.EK.E[t.EK.KOD['dari']]);E.update(ad='Kum darısı',kod='kumdari',T=(float(os.environ.get('TALT',15)),float(os.environ.get('TOPT',20)),32,45),ph=(5.2,6,6.5,8.2),derin=75,dongu=8)
def f(s):
    i,j=t.ii[s],t.jj[s];return t.M.hesapla(t.T[:,i,j],t.P[:,i,j],t.lat[i].astype(np.float32),t.kiyi[i,j].astype(np.float32),t.Z[i,j],t.top[i,j],t.e[i,j].astype(np.float32),np.zeros(len(i),np.float32),t.g,ekinler=[E])['puan'].astype(np.float16)
if __name__=='__main__':
    print({k:v for k,v in E.items() if k not in('renk',)});Z=dict(np.load(sys.argv[1]))
    with Pool(3) as p:U=np.concatenate(p.map(f,np.array_split(np.arange(len(t.ii)),12),chunksize=1),1)
    pu=np.zeros((1,)+t.K.shape,np.float16);pu[:,t.ii,t.jj]=U;Z['puan']=np.concatenate([Z['puan'],pu]);Z['kod']=np.append(Z['kod'],'kumdari');np.savez_compressed(sys.argv[2],**Z)
