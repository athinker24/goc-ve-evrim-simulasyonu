"""Taş istemeyen bir özellik, deniz -45 ile -55 m arasındayken açılan yoldan kuzey kıyısına ne sürede geçer: FAZ=12 ... python3 insan_kuzey_gecis.py <orta45|orta55>. Ana evde herkes taşır, kuzeyde kimse; insan_yontan.py'nin karışması. Ortam değişkenleri insan_kuzey_duzey.py gibi."""
import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'insan_kuzey_duzey.py')).read().split('for u in ucl')[0]);u=ucl[0]
q=oku(u);LO,LA=np.meshgrid(q['lo'],q['la']);w=np.ix_((q['la']<26)&(q['la']>0),(q['lo']>4)&(q['lo']<26));m=q['uy']['A'][w];f=np.nan_to_num(q['yo']['A'][w])*q['al'][w]*m;lo_,la_=LO[w],LA[w];n=3;h=(f.shape[0]//3*3,f.shape[1]//3*3);K=lambda x:x[:h[0],:h[1]].reshape(h[0]//n,n,h[1]//n,n).sum((1,3))
N=K(f);la=K(la_)/9;W=7;hc=11.;M=.5*100/2*4/((W*W-1)/12*hc**2);U=lambda x:nd.uniform_filter(x,W,mode='constant');pp=np.maximum(U(N),1e-12);k=la>16.6
for sc in(0,.1,.5,2):
    p=np.where((N>0)&~k,1.,0);E=np.exp(4*sc/100);r={}
    for i in range(600):
        p=(1-M)*p+M*U(N*p)/pp;p=np.where(N>0,p*E/(1-p+p*E),0);o=float((p*N*k).sum()/(N*k).sum())
        for h_ in(.01,.1,.5):
            if o>=h_:r.setdefault(h_,(i+1)/10)
    print(u,'kazanç %/kuşak',sc,'kuzeyde payın geçtiği bin yıl',r,flush=True)
