"""İki kıtanın toplulukları kapı açılışlarında ne kadar karışıyor: python3 insan_karisma.py <kapi eki> <bir eşin yurt değiştirme uzaklığı km> [birlikte geçen kuşak payı]. Önce insan_kapi.py (DAV=1).
Kuşakta (25 yıl) bireylerin yarısı komşu topluluğa geçer (dişiler; VARSAYIM, şempanzede olduğu gibi). Ata izi f: dönem başında evindeki 1, karşıdaki 0. 11 km ızgara, 100 yıllık adım; kapı kapalıyken iki yaka ayrı."""
import os,sys,numpy as np;from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';Z=np.load(S+f'insan/kapi7{sys.argv[1]}.npz');uz=float(sys.argv[2]);kar=Z['kar'];n=3;h=(kar.shape[0]//n*n,kar.shape[1]//n*n);T=lambda x:x[:h[0],:h[1]].reshape(h[0]//n,n,h[1]//n,n).sum((1,3))
lo=Z['lo'][:h[1]].reshape(-1,n).mean(1);la=Z['la'][:h[0]].reshape(-1,n).mean(1);LO,LA=np.meshgrid(lo,la);W=7;pas=100;hc=3*abs(Z['la'][0]-Z['la'][1])*111.2
Vk=.5*uz**2/2*pas/25;m=min(Vk/((W*W-1)/12*hc**2),1) # eksen başına varyans
A={k:(T(a*kar),T(a*~kar)) for k,a in(('acik',Z['N_ac']),('ilik',Z['N']))};f=np.where(T((~kar)*1.)>4.5,1.,0.);U=lambda x:nd.uniform_filter(x,W,mode='constant')
def adim(f,N):
    p=U(N);g=U(N*f)/np.maximum(p,1e-12);return np.where(N>0,(1-m)*f+m*g,f)
son={}
def yaz(ad):
    k,e=A['ilik'];o=[]
    for a,b in((-45,-25),(-25,-15),(-15,-5),(-5,5),(5,16)):
        w=(LO>a)&(LO<b);o.append((f'{a}..{b}',round(100*float((k*f)[w].sum()/max(k[w].sum(),1e-9)),2) if k[w].sum()>1 else None))
    print(ad,'karşıda evden gelen soy %',o,'bütün',round(100*float((k*f).sum()/k.sum()),2),'| evde karşıdan gelen %, batı kenarı (lon<12)',round(100*(1-float((e*f)[LO<12].sum()/e[LO<12].sum())),2))
# çekildikleri yerde de iz kalsın: boşalan karede f komşudan doldurulur
def tasi(f,eski,yeni):
    r=(yeni>0)&(eski<=0)
    if r.any():
        d,i=nd.distance_transform_edt(eski<=0,return_indices=True);f=f.copy();f[r]=f[i[0][r],i[1][r]]
    return f
for c in range(9):
    e=A['ilik'];y=A['acik'];f2=[tasi(f,e[0],y[0]),tasi(f,e[1],y[1])];f=np.where(y[0]>0,f2[0],np.where(y[1]>0,f2[1],f));B=y[0]+y[1];gec=0.
    for _ in range(int(7000/pas)):f=adim(f,B)
    g=[tasi(f,y[i],e[i]) for i in(0,1)];f=np.where(e[0]>0,g[0],np.where(e[1]>0,g[1],f))
    for _ in range(int(29700/pas)):
        a,b=adim(f,e[0]),adim(f,e[1]);f=np.where(e[0]>0,a,np.where(e[1]>0,b,f))
    if c in(0,4,8):yaz(f'{c+1}. açılıştan sonra')
