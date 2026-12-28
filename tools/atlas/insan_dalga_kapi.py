"""Büyük beyinli biçim güney kapısından karşı kıtaya ne sürede yayılıyor: FAZ=14 TAKVIM=36:59,54:56,45:66 SONRA=14 python3 insan_dalga_kapi.py <kapi eki> <seçilim eki> [UZ km (10)] [KS: kazancın çarpanı]
Önce YAZ=.. insan_secilim.py <dönem> karsi. Pencere 45 B - 16 D. Kapı kapalıyken iki yaka ayrı ve ılık yerler, açıkken serin yerler (açık çağın yarısı ılık-serin arası olsa da serin sayılır). Doğu kenarı (13 D doğusu) hep büyük beyinli; BAS_DOSYA: önceki dönemin son payı.
Çıktı insan/dalga<FAZ><seçilim eki>.npz: p, N, lo, la, kar."""
import os,sys,numpy as np;from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';F=os.environ['FAZ'];Z=np.load(S+f'insan/kapi{F}{sys.argv[1]}.npz');W=np.load(S+f'insan/secilim{F}_karsi{sys.argv[2]}.npz');uz=float(sys.argv[3]) if len(sys.argv)>3 else 10;KS=float(sys.argv[4]) if len(sys.argv)>4 else 1
kar=Z['kar'];n=3;h=(kar.shape[0]//3*3,kar.shape[1]//3*3);T=lambda x:x[:h[0],:h[1]].reshape(h[0]//n,n,h[1]//n,n).sum((1,3));lo=Z['lo'][:h[1]].reshape(-1,n).mean(1);la=Z['la'][:h[0]].reshape(-1,n).mean(1);LO,LA=np.meshgrid(lo,la);hc=3*abs(Z['la'][0]-Z['la'][1])*111.2;M=.5*uz**2/2*4/(4*hc**2);U=lambda x:nd.uniform_filter(x,7,mode='constant')
A={'ilik':[T(Z['N']*kar),T(Z['N']*~kar)],'acik':[T(Z['N_ac'])]};SE={}
for k,N0,s in(('ilik',Z['N'],W['ilik']),('acik',Z['N_ac'],W['serin'])):SE[k]=np.exp(np.clip(4*KS/100*T(N0*s)/np.maximum(T(N0),1e-9),-1,1))
p=np.where(LO>13,1.,0.);kr=T(kar*1.)>4.5
if os.environ.get('BAS_DOSYA'):p=np.maximum(np.load(S+'insan/'+os.environ['BAS_DOSYA']+'.npz')['p'],p)
PP={k:[np.maximum(U(N),1e-12) for N in v] for k,v in A.items()};var={k:[N>0 for N in v] for k,v in A.items()}
YR=[('ev batısı',~kr&(LO<13)),('5 B - kapı',kr&(LO>-5)),('20 B - 5 B',kr&(LO<-5)&(LO>-20)),('batı ucu',kr&(LO<-20))];t=0;once=None;gec={}
def kos(k,sure):
    global p,t,once
    y=sum(var[k])>0
    if once is not None and once[0]!=k:
        r=y&~once[1]
        if r.any():_,i=nd.distance_transform_edt(~once[1],return_indices=True);p=np.where(r,p[i[0],i[1]],p)
    once=(k,y);NN=sum(A[k])
    for _ in range(int(sure*10)):
        yy=p.copy()
        for N,q,v in zip(A[k],PP[k],var[k]):yy=np.where(v,(1-M)*p+M*U(N*p)/q,yy)
        p=np.where(y,yy*SE[k]/(1-yy+yy*SE[k]),p);p[(LO>13)&y]=1;t+=.1
        if round(t*10)%10==0:
            for ad,w in YR:
                if ad not in gec and (NN*w).sum()>0 and (p*NN*w).sum()>.5*(NN*w).sum():gec[ad]=round(t,1)
def yaz(ad):
    NN=sum(A[once[0]]);print(f'  {ad} (dönemin {t:.0f}. bin yılı)',{a:round(100*float((p*NN*w).sum()/max((NN*w).sum(),1e-9))) for a,w in YR},flush=True)
print(F,'uz',uz,'kazanç x',KS)
for c,x in enumerate(os.environ['TAKVIM'].split(',')):
    k,a=map(float,x.split(':'));kos('ilik',k);kos('acik',a);yaz(f'{c+1}. açılış bitti')
kos('ilik',float(os.environ.get('SONRA','14')));yaz('dönem sonu');print('  yarısını geçtiği bin yıl',gec);NN=sum(A['ilik']);np.savez_compressed(S+f'insan/dalga{F}{sys.argv[2]}.npz',p=p,N=NN,lo=lo,la=la,kar=kr)
