"""Aday hayvan hangi halkın, hangi ekin yurdunun yanında: python3 tarim_hayvan_yer.py <tarim_yabani çıktısı> [id ...]. Yer: atlasın bugünkü tür haritası."""
import os,sys,json,numpy as np
R=os.environ['ATLAS_REPO']+'/uretim/hayvan/tur/';aid=sys.argv[2:];sys.argv=sys.argv[:2]
import tarim_yabani_kume as k
Z=np.load(R+'yerler.npz');sh=tuple(int(x) for x in Z['sh']);n=sh[0]*sh[1];N=17;K=Z['kesit']
M={str(i):np.unpackbits(b)[N*n:(N+1)*n].reshape(sh).astype(bool) for i,b in zip(Z['kimlik'],Z['yer'])}
lat=K[3]-(np.arange(sh[0])+.5)*(K[3]-K[1])/sh[0];lon=K[0]+(np.arange(sh[1])+.5)*(K[2]-K[0])/sh[1]
i=np.abs(lat[:,None]-k.la).argmin(0);j=np.abs(lon[:,None]-k.lo).argmin(0);ix=np.ix_(i,j)
yer=lambda t:M[t][ix]&k.Z['kara']
# ekin yurdu: önerilen ekinlerinden en az ikisinin bittiği yer (hurma ve darıda biri)
from tarim_yabani_ciz import YURT,TR
YUR={h:(sum((k.Z[e]&(k.halk==h)).astype(int) for e in es.split())>=(2 if h!=4 else 1)) for _,h,_,es in YURT}
if __name__=='__main__':
    for t in aid or M:
        y=yer(t);h=np.bincount(k.halk[y],k.A[y],11);print(f"{t:26s}{h.sum():7.0f} | "+' '.join(f'{q}:{h[q]:.0f}' for q in range(1,11) if h[q]>=10)+' || ekin yurdunun %si: '+' '.join(f'{q}:{100*k.A[y&m].sum()/k.A[m].sum():.0f}' for q,m in YUR.items()))
