"""Taş istemeyen bir özellik doğudan bütün eve ne kadar sürede yayılıyor: python3 insan_dalga.py <dönem> <ilik|serin> <dışarıda kuşak kazancı %, virgülle> [UZ km (10)]
insan_yontan.py'nin karışması; özellik yontanın yerinde %70 yaygın başlar, orada kuşakta %1 kazandırır, dışarıda verilen kadar. Yazılan: yörede %50'yi geçtiği bin yıl ve dönem sonundaki pay."""
import os,sys,numpy as np;from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';F,u=sys.argv[1:3];uz=float(sys.argv[4]) if len(sys.argv)>4 else 10
Z=np.load(S+f'insan/yontma{F}{"_ilik" if u=="ilik" else ""}.npz');f,B=Z['f'],Z['B'];n=3;h=(f.shape[0]//n*n,f.shape[1]//n*n);K=lambda x:x[:h[0],:h[1]].reshape(h[0]//n,n,h[1]//n,n).sum((1,3))
N=K(f);Y=K(f*B)/np.maximum(N,1e-9);LO,LA=np.meshgrid(Z['lon'],Z['lat']);lo,la=K(LO)/9,K(LA)/9;hc=3*abs(Z['lat'][0]-Z['lat'][1])*111.2;W=7;m=.5*uz**2/2*4/((W*W-1)/12*hc**2);U=lambda x:nd.uniform_filter(x,W,mode='constant');pp=np.maximum(U(N),1e-12)
YR={'yontan':Y,'orta':(1-Y)*(lo>13)*(lo<19)*(la<16.6),'batı':(1-Y)*(lo<13)*(la<16.6),'kuzey':(1-Y)*(la>16.6),'güneydoğu':(1-Y)*(la<7.7)*(lo>17)}
for sc in map(float,sys.argv[3].split(',')):
    p=np.where(N>0,.7*Y,0.);g={};q=4*(.01*Y+sc/100*(1-Y));E=np.exp(q)
    for i in range(3300):
        p=(1-m)*p+m*U(N*p)/pp;p=np.where(N>0,p*E/(1-p+p*E),0)
        if i%20==19:
            for k,w in YR.items():
                o=float((p*N*w).sum()/max((N*w).sum(),1e-9))
                if o>=.5:g.setdefault(k,(i+1)/10)
    print(F,u,'uz',uz,'dışarıda %',sc,'| 50% bin yıl',g,'| son pay %',{k:round(100*float((p*N*w).sum()/max((N*w).sum(),1e-9))) for k,w in YR.items()},flush=True)
