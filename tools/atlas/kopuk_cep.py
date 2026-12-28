"""Bir kopuk cebin türün kalanına her deniz düzeyindeki uzaklığı: python3 kopuk_cep.py <faz> <tür> <en alçak enlem> <en yüksek enlem> <en batı boylam> <en doğu boylam> [ada]
Uygun yerlerin hepsi sayılır (tutulanlar değil); uzaklık kara üstünden ölçülür. İlk çift: sıçrama zinciriyle ana topluluğa ulaşmak için gereken en uzun tek adım; sıçramadan kısaysa cep kopuk değildir."""
import os,sys,numpy as np
from scipy import ndimage as nd
F,t=sys.argv[1:3];y0,y1,x0,x1=map(float,sys.argv[3:7]);S=os.environ['ATLAS_GECICI']+'/';E8=np.ones((3,3))
for k in('ilik','orta25','orta45','orta55','orta75','serin'):
    M=np.load(S+f'f{F}_{k}/maske3.npz');A=M['A']*1e3;la,lo=M['lat'],M['lon'];px=abs(la[1]-la[0])*111.2;LO,LA=np.meshgrid(lo,la);d=M['m_'+t]&M['kara'];kara=M['kara']
    if 'ada' in sys.argv:d&=(LA>24)&(LA<38)&(LO>-19)&(LO<-2)&~M['m_protocyon']
    h=d&(LA>y0)&(LA<y1)&(LO>x0)&(LO<x1);L,_=nd.label(d,E8);a=np.bincount(np.where(h,0,L).ravel(),A.ravel());a[0]=0;ana=(L==a.argmax())&~h
    if not h.any():print(t,k,'cepte yer yok');continue
    w=d.copy();q=0;tek=None
    while q<60:
        l,_=nd.label(w,E8);g=np.unique(l[h]);p=np.isin(np.unique(l[ana]),g).any()
        if p:tek=round(2*q*px);break
        q+=1;w=nd.binary_dilation(w,E8,mask=kara|d)
    print(f'{t} {k}: cep {A[h].sum():.0f}, ana {a.max():.0f} bin km2, gereken en uzun adım {tek} km')
