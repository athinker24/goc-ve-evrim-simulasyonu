import numpy as np
from scipy import ndimage as nd
S=__import__('os').environ['ATLAS_GECICI']+'/';E8=np.ones((3,3))
lon=np.arange(-45,45,.03);lat=np.arange(65,-3,-.03);LO,LA=np.meshgrid(lon,lat)
P={'G adacik-dogu':((3,14,5,13),(7,9.7),(10,11)),'G adacik-bati':((-5,9,6,13),(7,9.7),(2,10.0)),
'G tam':((-5,14,4,14),(10,11),(0,10.7)),
'Ada-buyuk kita':((-30,-4,27.2,45),(-10.7,31.5),(-25,42)),
'Ada-guneybati':((-26,-4,15,31),(-10.7,31.5),(-12,19)),
'Uclu nokta buyuk-gb (adasiz)':((-27.5,-15.7,20,45),(-25,42),(-22,21.5)),}
for sg in(.45,1.0):
    d=np.load(S+f'd{sg}.npy')
    for n,(b,p,q) in P.items():
        m=(LO>b[0])&(LO<b[1])&(LA>b[2])&(LA<b[3]);x=np.where(m,d,1e9)
        ij=lambda r:(int((65-r[1])/.03),int((r[0]+45)/.03))
        if x[ij(p)]or x[ij(q)]:print(n,'nokta denizde',x[ij(p)],x[ij(q)])
        # diger parcayi kapat: adayla gecis
        lo,hi=0,3000
        while hi-lo>.25:
            c=(lo+hi)/2;L,_=nd.label(x<=c,E8);a=L[ij(p)];lo,hi=(lo,c) if a and a==L[ij(q)] else (c,hi)
        w=[]
        for t in(30,60,120):
            dt=nd.distance_transform_edt(x<=t)*3.33;g=0
            for g in range(0,400,10):
                L,_=nd.label(dt>=max(g/2,.1),E8);
                kk=lambda r:L[ij(r)]
                if not(kk(p) and kk(p)==kk(q)):break
            w.append(g)
        print(sg,n,'esik',round(hi,1),'darbogaz km (30/60/120 m)',w)
