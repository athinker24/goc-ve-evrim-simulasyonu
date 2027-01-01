"""Halkların güncel yurdu: python3 halk_kunye.py <yayil> <nufus>. Kişiye göre ağırlıklı iklim (tarımdan önceki nüfus), alan, nüfus, tarım tarihi. Sıcaklık atlasın bugünkü iklimi."""
import sys,os,numpy as np
Y,N=(np.load(x) for x in sys.argv[1:3]);O=np.load(os.environ['ATLAS_GECICI']+'/ortam.npz');la,lo,h,K=Y['la'],Y['lo'],Y['halk'],Y['K'];i=np.abs(O['lat'][:,None]-la).argmin(0);j=np.abs(O['lon'][:,None]-lo).argmin(0)
T=O['T'][:,i][:,:,j].astype(float);P=O['P'][:,i][:,:,j].astype(float).sum(0);Z=O['Z'][i][:,j];LO,LA=np.meshgrid(lo,la);S=np.sort(T,0);kis,yaz=S[:3].mean(0),S[-3:].mean(0);n=N['n10000']
print('halk | bin km2 | önce bin | 2.000 yıl önce bin | ağırlık merkezi | kış | yaz | yağış | yükseklik')
for x in range(1,h.max()+1):
    q=K&(h==x);w=n*q*np.isfinite(kis);o=lambda v:np.nansum(v*w)/w.sum();print(f"{x} | {N['A'][q].sum()/1e3:.0f} | {n[q].sum()/1e3:.0f} | {N['n2000'][q].sum()/1e3:.0f} | {o(LO):.1f} D {o(LA):.1f} K | {o(kis):.1f} | {o(yaz):.1f} | {o(P):.0f} | {o(Z):.0f}")
