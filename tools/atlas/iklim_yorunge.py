"""iklim_kos.py'yi basık yörüngeyle koşar; atlas değişmez: DIS=0.0167 GUNBERI=90 python3 iklim_yorunge.py --res 0.5 --dT 3 --deniz -8 --egiklik 22.3 --cikti x.npz
GUNBERI: Güneş'e en yakın andaki Güneş boylamı (90 kuzeyin yaz gündönümü, 270 kış gündönümü; bugün 283, aylar.json). İlkbahar ılımı takvimde sabit tutulur.
Tek sına: python3 iklim_yorunge.py --sina"""
import os,sys,runpy,numpy as np
K=os.environ['ATLAS_KOPYA']+'/uretim/';sys.path[:0]=[K+'iklim',K+'ortak'];E=float(os.environ.get('DIS',.0167));W=np.radians(float(os.environ.get('GUNBERI',283)))
import motor.circulation as C
eski_sub=C.subsolar_lat
def boylam(day,w):
    """gün -> Güneş boylamı (radyan) ve (a/r)^2; Kepler"""
    ort=lambda nu:(lambda EE:EE-E*np.sin(EE))(2*np.arctan2(np.sqrt(1-E)*np.sin(nu/2),np.sqrt(1+E)*np.cos(nu/2)))
    M=ort(-W)+2*np.pi*(np.asarray(day,float)-w.northward_equinox_doy)/w.year_length_days;X=M.copy()
    for _ in range(30):X=X-(X-E*np.sin(X)-M)/(1-E*np.cos(X))
    nu=2*np.arctan2(np.sqrt(1+E)*np.sin(X/2),np.sqrt(1-E)*np.cos(X/2));return nu+W,1/(1-E*np.cos(X))**2
def subsolar(day,w):return np.degrees(np.arcsin(np.sin(np.radians(w.axial_tilt_deg))*np.sin(boylam(day,w)[0])))
C.subsolar_lat=subsolar
import motor.temperature as T
eski=T.daily_insolation;T.daily_insolation=lambda lat,day,w:eski(lat,day,w)*boylam(np.atleast_1d(day),w)[1][:,None]
if '--sina' in sys.argv:
    import uret;w=uret.dunya_yukle();g=np.arange(365.);la=np.arange(-80,81,10.);yeni=T.daily_insolation(la,g,w);T.subsolar_lat=eski_sub;e0=eski(la,g,w);print('dış',E,'günberi',round(np.degrees(W)),'daireye göre en büyük fark W/m2',np.abs(yeni-e0).max().round(3),'yıllık ort oran',(yeni.mean()/e0.mean()).round(5),'10K haziran, aralık oranı',(yeni[172,9]/e0[172,9]).round(3),(yeni[355,9]/e0[355,9]).round(3),'ılım günü boylam',np.degrees(boylam(np.array([79.]),w)[0]).round(6)%360)
else:sys.argv[0]=K+'buzul/iklim_kos.py';runpy.run_path(sys.argv[0],run_name='__main__')
