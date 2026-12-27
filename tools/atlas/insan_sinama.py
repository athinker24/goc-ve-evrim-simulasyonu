"""Ata adaylarını dönüşüm etkenleriyle sınar: python3 insan_sinama.py <f1_ilik ...>. Önce insan_sabit.py. Çıktı sinama/<ad>.json ve .npz (ATLAS_GECICI).
Bütün eşikler VARSAYIM, dayanakları insan-02-ata-sinamasi.md. Ortam: KURAK_SU (bu kadar ya da az kurak ayda dere her yerde var), SU_KM, CAKIL_KM, TAS_KM, EK_AD."""
import os,sys,re,json,numpy as np
from scipy import ndimage as nd
e=lambda k,d:float(os.environ.get(k,d));S=os.environ['ATLAS_GECICI']+'/';KS,SK,CK,TK=e('KURAK_SU',4),e('SU_KM',10),e('CAKIL_KM',150),e('TAS_KM',13);EK=os.environ.get('EK_AD','')
os.makedirs(S+'sinama',exist_ok=True);X=np.load(S+'insan_sabit.npz');X={k:X[k] for k in X.files};E8=np.ones((3,3))
def dere(ad,z):
    """DERE=1: insan_dere.py'nin (KITA=1) kurak ayda 50 l/s üstü dereleri; bugün f12_bugun"""
    m=np.zeros(z['kara'].shape,bool)
    if os.environ.get('DERE'):
        D=np.load(S+f'insan/kita/dere_{ad}.npz');la,lo=z['lat'],z['lon'];m[np.ix_((la<45)&(la>-2),(lo>-20)&(lo<48))]=D['qk']>=.05
    return m
for ad in sys.argv[1:]:
    z=np.load(f'{S}{ad}/ortam.npz');z={k:z[k] for k in z.files if k not in('T','P')};M=np.load(f'{S}{ad}/maske3.npz');f=int(re.match(r'f(\d+)',ad)[1]);u=ad.split('_')[1];Y=np.load(f'{S}f{f}_yayilim.npz')
    b=z['biom'].copy();kara=z['kara'];dkm=(z['lat'][0]-z['lat'][1])*111.195;uz=lambda m:nd.distance_transform_edt(~m)*dkm;pc=2*round(10/dkm)+1;ort=lambda m:nd.uniform_filter(m.astype(np.float32),pc)
    if f>9:
        t=np.load(f'{S}f{f}_ilik/ortam.npz')['biom'];m=np.isin(t,(1,2))&(b==4)&(z['Tk']>=15.5);b[m]=t[m]
    B=lambda *a:np.isin(b,a);k=lambda x:z['Tk']>=x;P=z['Py'];dr=dere(ad,z);iri=(uz((X['dq']>=.5)|z['gol']|dr)<=SK);su=iri|(z['kurak']<=KS)
    aday={'A':B(2,3,16)&k(10)&(P>=700)&su,'B':B(3,16,9)&k(4)&(P>=500)&su,'C':B(1,2,4)&k(8)&(P>=1100),'D':B(1,2)&k(14)&(P>=1400)}
    # ağaçlık karışık: 10 km çevrede hem kapalı hem açık örtü en az yüzde 20
    kp=ort((z['yapi']==1)&kara);ac=ort((z['yapi']>=2)&kara);ov=ort(z['egim']<8);tp=ort(z['egim']>=20)
    tas_v=(X['volk']<=TK)|(uz((X['cakil']<=CK)&(X['dq']>0))<=SK);tas_k=X['kuv']<=TK
    h,w=(x//3*3 for x in kara.shape);k3=lambda a:a[:h,:w].reshape(h//3,3,w//3,3).astype(np.float32).mean((1,3));A=M['A']*1000;sh=A.shape
    g=Y[{'ilik':'gi','serin':'gc','bugun':'gn'}[u]]==1;on={'ilik':'i_','serin':'c_','bugun':'n_'}[u];tur=lambda t:np.unpackbits(Y[on+t])[:A.size].reshape(sh).astype(bool) if on+t in Y.files else np.zeros(sh,bool)
    yr=tur('pachycrocuta').astype(int)+tur('megantereon')+tur('huracan')+tur('homotherium')+tur('hyaenodon');BM=M['BM']
    kos={'mozaik':k3((kp>=.2)&(ac>=.2))>=.5,'kurak':k3((z['kurak']>=5)&(z['kurak']<=8))>=.5,'les':(yr>=1)&(BM>=1500),'tas':k3(tas_v)>=.5,'engebe':k3((ov>=.2)&(tp>=.1))>=.5,'yangin':k3(X['yangin']>=3)>=.5}
    r={};c=dict(BM=BM.astype(np.float32),yr=yr.astype(np.uint8),**{'k_'+a:np.packbits(m) for a,m in kos.items()})
    for a,m in aday.items():
        m=(k3(m&kara)>=.34)&M['kara']&g;L,_=nd.label(nd.binary_dilation(m,E8,iterations=2),E8);L[~m]=0;v=np.bincount(L.ravel(),A.ravel());v[0]=0;T=max(float(A[m].sum()),1e-9);q=lambda x:round(100*float(A[x&m].sum())/T)
        say=sum(x.astype(int) for x in kos.values());kd=k3(z['kurak'].astype(float)*kara)
        r[a]=dict(alan=round(T),parca=round(float(v.max())),kurak_ort=float(np.median(kd[m])) if m.any() else None,av=round(float(np.average(BM[m],weights=A[m]))) if m.any() else None,yirtici2=q(yr>=2),rakip=q(tur('paradolichopithecus')),kuvars=q(k3(tas_k)>=.5),volkan=q(k3(X['volkan']>=4)>=.5),iri_su=q(k3(iri)>=.34),dort=round(float(A[m&(say>=4)].sum())),bes=round(float(A[m&(say>=5)].sum())),**{x:q(n) for x,n in kos.items()});c['m_'+a]=np.packbits(m)
    np.savez_compressed(f'{S}sinama/{ad}{EK}.npz',**c);json.dump(r,open(f'{S}sinama/{ad}{EK}.json','w'))
