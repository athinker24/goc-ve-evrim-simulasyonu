"""Doğu gölünden denize ırmak yolu ve kuğuya uygun yazlık göller. ATLAS_REPO: atlasın kopyası; ATLAS_GECICI içinden koşulur."""
import sys,json,os,numpy as np;A=os.environ['ATLAS_REPO']
sys.path[:0]=[A+'/uretim/su',A+'/uretim/buzul']
import nehir,duzelt,izler
from scipy import ndimage as nd
from gol_izle import oku
z,L=oku('f12_ilik');la,lo=z['lat'],z['lon'];nx=len(lo);zz=z['z'].astype(float);no=z['no']
zr=duzelt.yumusat(zz);zr,_=duzelt.buzul_golleri(zr,la,lo);sev=np.full(zz.shape,np.nan)
for i,g in enumerate(L):sev[no==i+1]=g['sev']
kap=np.isin(no,[i+1 for i,g in enumerate(L) if g['tuz']])
al,_=nehir.yonlendir(zr,zz<0,sev,kap)
def yol(c):
    r=[c]
    while al[c]>=0 and len(r)<20000:
        c=int(al[c]);r.append(c)
        if zz.flat[c]<0:break
    return r
D=[i for i,g in enumerate(L) if abs(g['y']-41.86)<.1 and abs(g['x']-32.94)<.1][0]+1
r=np.array(yol(int(np.where(no.ravel()==D)[0][0])));i,j=r//nx,r%nx
d=np.r_[0,np.cumsum(np.hypot(np.diff(la[i])*111.2,np.diff(lo[j])*111.2*np.cos(np.radians(la[i][1:]))))]
B=izler.kos('6e22',izler.DENIZ_DUSUS)['ortu'];s,_=oku('f11_serin');T=s['T']
print('Doğu gölünden denize km',round(d[-1]),'ağız',la[i[-1]].round(1),lo[j[-1]].round(1))
for q in range(0,len(r),max(1,len(r)//14)):print(round(d[q]),la[i[q]].round(1),lo[j[q]].round(1),'kot',int(zz.flat[r[q]]),'buz',bool(B.flat[r[q]]),'buzulda kış/yaz',T[:,i[q],j[q]].min().round(1),T[:,i[q],j[q]].max().round(1),'donuk',int((T[:,i[q],j[q]]<0).sum()),'bugün',z['T'][:,i[q],j[q]].min().round(1),z['T'][:,i[q],j[q]].max().round(1))
sb=set(r.tolist());ag=int(r[-1]);H=[]
for k,g in enumerate(L):
    y=yol(int(np.where(no.ravel()==k+1)[0][0]))
    if sb&set(y[:-1]) :H.append((g['y'],g['x'],g['alan'],g['donuk']))
print('aynı ırmak ağındaki göller',H)
o=[g for g in L if g['buzul']];from collections import Counter
print('oyuk göl donuk ay',Counter(g['donuk'] for g in o),'toplam',len(o),sum(g['alan'] for g in o))
def km(a,b,c,e):
    a,b,c,e=map(np.radians,(a,b,c,e));return 6371*np.arccos(np.sin(a)*np.sin(c)+np.cos(a)*np.cos(c)*np.cos(b-e))
u=[km(g['y'],g['x'],32.4,-10.8) for g in o if g['donuk']<=7];print('plato gölüne km',np.percentile(u,[0,50,100]).round())
for f in(1,5,8,9,10,11):
    for uu in('ilik','serin'):
        _,l=oku(f'f{f}_{uu}');q=[g for g in l if 0<g['donuk']<=7 and g['yaz']>=8];print(f,uu,'kuğuya uygun yazlık göl',len(q),sum(g['alan'] for g in q))
print('bugün yazlık',sum(0<g['donuk']<=7 for g in L),sum(g['alan'] for g in L if 0<g['donuk']<=7))
for g in json.load(open(A+'/uretim/su/su.json'))['goller']:
    if g['cikis'][0]=='y' or abs(g['enlem_boylam'][0]-9.64)<.1:print(g)
