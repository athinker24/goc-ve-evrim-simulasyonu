"""Bugünkü bir gölün yerini bir dönem ucunun buzu ne kadar örtüyor: python3 buz_gol.py <ad> ... Önce buz_ortusu.py <ad>. Göl hücreleri gol_tarih.py'nin f12_ilik çıktısından; ayrıca gölün 5 km çevresi."""
import os,sys,json,numpy as np
from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';G=np.load(S+'gol/f12_ilik.npz');L=json.loads(str(G['L']));y,x,no=G['lat'],G['lon'],G['no'];px=abs(y[1]-y[0])*111.19
for ad in sys.argv[1:]:
    z=np.load(S+f'buz_{ad}.npz');O=np.unpackbits(z['ortu'])[:np.prod(z['sekil'])].reshape(z['sekil']).astype(bool);i=np.abs(z['lat2'][:,None]-y).argmin(0);j=np.abs(z['lon2'][:,None]-x).argmin(0);B=O[np.ix_(i,j)]
    for g,(la,lo) in(('Doğu gölü',(41.9,33.)),('kuzeydoğu gölü',(59.2,32.4)),('ada gölü',(32.4,-10.8))):
        k=[n for n,q in enumerate(L) if abs(q['y']-la)<.9 and abs(q['x']-lo)<.9]
        if not k:print(ad,g,'yok');continue
        k=max(k,key=lambda n:(no==n+1).sum());m=no==k+1;print(ad,g,'hücre',int(m.sum()),'buz altında %',round(100*B[m].mean()),'5 km çevresi %',round(100*B[nd.binary_dilation(m,iterations=max(1,round(5/px)))].mean()))
