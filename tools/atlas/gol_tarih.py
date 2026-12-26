"""Atlasın göl hesabı (uretim/su: akim.py, gol.py) bir dönem ucunun iklimiyle. Atlasa yazmaz.
ATLAS_REPO: atlasın KOPYASI; uretim/buzul içine _iklim_6e22.npz (son buzul iklimi, ik_buzul.npz) konur. ATLAS_GECICI; python3 gol_tarih.py <ad> <ik_dosyası> <deniz m> [yağış çarpanı]  →  ATLAS_GECICI/gol/<ad>.npz"""
import os,sys,io,json,contextlib,numpy as np
A=os.environ['ATLAS_REPO'];S=os.environ['ATLAS_GECICI']+'/';sys.path.insert(0,A+'/uretim/su')
import akim,gol,duzelt,uret_su as U
ad,ik,dz=sys.argv[1],sys.argv[2],float(sys.argv[3]);f=float(sys.argv[4]) if len(sys.argv)>4 else 1.
p=S+ik
if f!=1:
    b=dict(np.load(p));b['P']=b['P']*f;p=S+f'gol/_{ad}.npz';np.savez(p,**b)
d=akim.hesapla(p,dz)
if f!=1:os.remove(p)
z=d['z'].astype(float);la,lo=d['lat'],d['lon'];zr=duzelt.yumusat(z);zr,kim=duzelt.buzul_golleri(zr,la,lo) if ad.startswith('f12_ilik') else (zr,np.zeros(z.shape,int))
al=(6371e3*np.radians(abs(la[1]-la[0])))*(6371e3*np.radians(lo[1]-lo[0])*np.cos(np.radians(la)))[:,None]*np.ones_like(z)
with contextlib.redirect_stdout(io.StringIO()):sv,G,_=gol.coz(zr,z<0,d['R'],d['P'],d['Egol'],al,U.ASINMA,U.ASINMA_Q)
nx=z.shape[1];kf=kim.ravel();no=np.zeros(z.size,np.uint16);L=[]
for g in sorted(G,key=lambda g:-g['alan_km2']):
    h=g['hucreler'];bz=(kf[h]>0).any()
    if g['alan_km2']<(100 if bz else 300):continue
    i,j=h//nx,h%nx;T=d['Tay'][:,i,j].mean(1);no[h]=len(L)+1
    L.append(dict(y=round(float(la[i].mean()),2),x=round(float(lo[j].mean()),2),alan=round(g['alan_km2']),derin=round(g['derin_m']),sev=round(g['seviye']),tuz=not g['cikisli'],buzul=bool(bz),kis=round(float(T.min()),1),yaz=round(float(T.max()),1),donuk=int((T<0).sum()),kar=round(float(d['buzul'].ravel()[h].mean()),2),
     P=round(float(d['P'].ravel()[h].mean())),E=round(float(d['Egol'].ravel()[h].mean())),giren=round(g['giren_km3_yil'],2),fazla=round(g['fazla_km3_yil'],2)))
np.savez_compressed(S+f'gol/{ad}.npz',no=no.reshape(z.shape),lat=la,lon=lo,L=json.dumps(L),z=z.astype(np.int16),T=d['Tay'].astype(np.float32),kar=d['buzul'])
print(ad,len(L),'göl;',' | '.join('%(alan)d km2 %(derin)d m %(y).1f,%(x).1f tuz%(tuz)d'%g for g in L[:9]))
