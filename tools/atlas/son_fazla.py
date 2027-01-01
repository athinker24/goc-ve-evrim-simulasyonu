"""Yıllara göre sürekli tarımla yaşayan kişi: python3 son_fazla.py <yayil çıktısı> <çıktı.npz>; 6.000 ile 0 yıl önce, 250 yılda bir (tarim_son.py'nin nüfus döngüsü)."""
import sys,numpy as np,tarim_nufus as t
N=t.av*t.A;o={};dt=50
for y in range(10000,-1,-dt):
    C=t.guc(y);N=np.where(C>0,C/(1+(np.maximum(C/np.maximum(N,1e-9),1e-9)-1)*np.exp(-t.R*dt)),N);sul=np.minimum(N,(t.sut>=y)*t.va*t.DSU*t.sp/70);b=(t.tar>=y)&((t.sab>=y)|(t.setli>=y));s=np.where(b,N,sul)
    if y<=6000 and y%250==0:o[f's{y}']=s.astype(np.float32);o[f'n{y}']=N.astype(np.float32)
np.savez_compressed(sys.argv[2],K=t.K,la=t.la,lo=t.lo,halk=t.halk,A=t.A,**o);print({y:round(float(o[f's{y}'].sum()/1e6),2) for y in(6000,5000,4000,3000,2000,0)})
