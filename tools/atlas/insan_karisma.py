"""İki kıtanın toplulukları kapı açılışlarında ne kadar karışıyor: python3 insan_karisma.py <kapi eki> <bir eşin yurt değiştirme uzaklığı km> [birlikte geçen kuşak payı]. Önce insan_kapi.py (DAV=1).
Kuşakta (25 yıl) bireylerin yarısı komşu topluluğa geçer (dişiler; VARSAYIM, şempanzede olduğu gibi). Ata izi f: dönem başında evindeki 1, karşıdaki 0. ACILIS: açılış sayısı. TAKVIM: eşit çevrim yerine gerçek takvim, kapalı:açık bin yıl, virgülle. 11 km ızgara, 100 yıllık adım; kapı kapalıyken iki yaka ayrı."""
import os,sys,numpy as np;from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';Z=np.load(S+f'insan/kapi{os.environ.get("FAZ","7")}{sys.argv[1]}.npz');uz=float(sys.argv[2]);kar=Z['kar'];n=3;h=(kar.shape[0]//n*n,kar.shape[1]//n*n);T=lambda x:x[:h[0],:h[1]].reshape(h[0]//n,n,h[1]//n,n).sum((1,3))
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
TK=[tuple(float(q) for q in x.split(':')) for x in os.environ['TAKVIM'].split(',')] if os.environ.get('TAKVIM') else None # kapalı:açık bin yıl
ACS=len(TK) if TK else int(os.environ.get('ACILIS','9'))
for c in range(ACS):
    if TK: # açılıştan önceki kapanış
        for _ in range(int(TK[c][0]*1000/pas)):
            a,b=adim(f,A['ilik'][0]),adim(f,A['ilik'][1]);f=np.where(A['ilik'][0]>0,a,np.where(A['ilik'][1]>0,b,f))
    e=A['ilik'];y=A['acik'];f2=[tasi(f,e[0],y[0]),tasi(f,e[1],y[1])];f=np.where(y[0]>0,f2[0],np.where(y[1]>0,f2[1],f));B=y[0]+y[1];gec=0.
    for _ in range(int((TK[c][1]*1000 if TK else 7000)/pas)):f=adim(f,B)
    g=[tasi(f,y[i],e[i]) for i in(0,1)];f=np.where(e[0]>0,g[0],np.where(e[1]>0,g[1],f))
    for _ in range(0 if TK else int(29700/pas)):
        a,b=adim(f,e[0]),adim(f,e[1]);f=np.where(e[0]>0,a,np.where(e[1]>0,b,f))
    if c in(0,ACS//2,ACS-1):yaz(f'{c+1}. açılıştan sonra')
if os.environ.get('CIZ'): # son ılık çağda evden gelen soy haritası; doğu, pencere dışı (16 D) çizilmez
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import ListedColormap,BoundaryNorm,to_rgb
    ka=Z['kara'][:h[0],:h[1]];N=(Z['N']>0)[:h[0],:h[1]];g=np.kron(f,np.ones((n,n)))*100;zem=np.full(ka.shape+(3,),to_rgb('#dbe7ee'));zem[ka]=to_rgb('#efece5');C=['#f6c78b','#d99a6c','#a9828a','#5f7f95','#33566e'];nr=BoundaryNorm([0,1,10,50,90,100],5)
    plt.rcParams['font.family']='DejaVu Sans';fg,x=plt.subplots(figsize=(7.2,3.9),dpi=200);ex=(Z['lo'][0],Z['lo'][h[1]-1],Z['la'][h[0]-1],Z['la'][0]);x.imshow(zem,extent=ex,aspect=1.03,interpolation='nearest');im=x.imshow(np.ma.masked_where(~N,g),extent=ex,aspect=1.03,cmap=ListedColormap(C),norm=nr,interpolation='nearest');x.set_xlim(-39,15.5);x.set_ylim(1,25)
    x.annotate('Güney kapısı',(8.2,9.4),(6,18),fontsize=10,ha='center',arrowprops=dict(arrowstyle='-',lw=1),bbox=dict(fc='white',ec='none',alpha=.93,pad=2.5));c=fg.colorbar(im,ax=x,orientation='horizontal',fraction=.05,pad=.1,aspect=42);c.set_ticks([0,1,10,50,90,100],labels=['0','%1','%10','%50','%90','%100']);c.set_label('atanın soyunda evden gelen pay',fontsize=10);c.outline.set_visible(False)
    x.set_xticks([-30,-15,0,15],['30° B','15° B','0°','15° D']);x.set_yticks([5,15,25],['5° K','15°','25°']);x.tick_params(length=0,colors='#555');[k.set_visible(False) for k in x.spines.values()];x.set_title(f'{ACS} kapı açılışından sonra iki kıta ne kadar karıştı',loc='left',fontsize=12.5,weight='bold');fg.savefig(os.environ['CIZ'],bbox_inches='tight',pad_inches=.12)
