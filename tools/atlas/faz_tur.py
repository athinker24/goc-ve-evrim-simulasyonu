"""Faz ortamında her türün uygun alanı: ATLAS_GECICI içinde ortam.npz (faz_ortam.py çıktısı) ister, maske3.npz yazar (3 kat kaba).
Yeni tür: synthetoceras (onaylı soğuk orman otoburu); sınırları VARSAYIM."""
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,esle as e
R=e.kural()
R['synthetoceras']=e.B(5,6,7,8)&np.isin(e.yapi,[1,2])&(e.Tk>=-24)&(e.Tk<=2)&(e.Py>=450)&(e.egim<25)&e.kara
h,w=(x//3*3 for x in e.kara.shape);k3=lambda a:a[:h,:w].reshape(h//3,3,w//3,3).astype(np.float32).mean((1,3))
A=e.A[:h,:w].reshape(h//3,3,w//3,3).sum((1,3))
np.savez_compressed(e.S+'maske3.npz',A=A,kara=k3(e.kara)>=.5,yan=e.yan[1:h:3,1:w:3],lon=e.lon[1:w:3],lat=e.lat[1:h:3],biom=e.biom[1:h:3,1:w:3],BM=k3(e.BM),**{'m_'+t:k3(m)>=.34 for t,m in R.items()})
