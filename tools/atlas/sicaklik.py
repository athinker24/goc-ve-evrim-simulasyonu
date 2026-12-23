"""Fazların kilitli sıcaklık kuralı (atlas-varsayimlar.md). ATLAS_GECICI içinde sl_ay.npy (ritim.py) ister.
0,9 MYÖ öncesi: Clark vd. 2024 ortalaması + 0,05 °C x (deniz - fazın ortalama denizi); sonrası: 0,05 °C x deniz. Yarım dereceye aşağı yuvarlanır."""
import os,numpy as np
FZ=[4000,3670,3340,3010,2680,2350,2020,1690,1360,1030,700,370,0]
clark=lambda t:np.where(t>=1500,4-.0015*(4000-t),np.maximum(.25-.005*(1500-t),-3.8))   # °C, t bin yıl önce
def faz_T(s,faz,deniz):
    t=np.arange(FZ[faz],FZ[faz-1])
    ham=clark(t).mean()+.05*(deniz-s[t].mean()) if FZ[faz-1]>1030 else .05*deniz        # Faz 10'dan başlayarak bugünden
    return np.floor(ham*2)/2
if __name__=='__main__':
    s=np.load(os.environ['ATLAS_GECICI']+'/sl_ay.npy');K={1:(18,-8),2:(16,-13),3:(15,-16)}
    for f in range(1,13):
        x=s[FZ[f]:FZ[f-1]];u,a=K.get(f,(round(float(x.max())),round(float(x.min()))));print(f'Faz {f}: ılık {faz_T(s,f,u):+.1f} °C, deniz {u:+d} m; serin {faz_T(s,f,a):+.1f} °C, deniz {a:+d} m')
