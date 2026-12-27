"""Yontan doğuda diş ve beyin: python3 insan_yontan.py <dönem>. Önce insan_et.py. (1) yılın en yoksul üç ayında yiyecek, yıl ortalamasının ne kadarı; (2) yontanın işine yarayan bir özellik, aletsiz komşularla karışırken doğuda kalabiliyor mu; (3) büyüyen beynin günlük bedeli.
(2): 11 km ızgara, 100 yıllık adım, kuşakta yarı bireyin UZ km (10) uzağa gitmesi (VARSAYIM). Özellik yontanın yerinde kuşak başına +s, başka yerde -s kazandırır; %1 ile başlar."""
import os,sys,numpy as np;from scipy import ndimage as nd;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import insan_besin as be
S=os.environ['ATLAS_GECICI']+'/';F=sys.argv[1];ay=be.ayarla();X=np.load(S+'insan_sabit.npz')
for u,ek in(('ilik','_ilik'),('serin','')):
    Z=np.load(S+f'insan/yontma{F}{ek}.npz');e=np.load(S+f'f{F}_{u}/ortam.npz');s=np.ix_(np.abs(e['lat'][:,None]-Z['lat']).argmin(0),np.abs(e['lon'][:,None]-Z['lon']).argmin(0));P=e['P'][(slice(None),)+s].astype(np.float32);T=e['T'][(slice(None),)+s].astype(np.float32);z=be.yog(P,T,e['biom'][s],e['kurak'][s],X['dq'][s]>=.5,ay);B,f=Z['B'],Z['f'];LO=np.meshgrid(Z['lon'],Z['lat'])[0];top=z['f']+z['u']
    for ad,w in(('yontan',B),('aletsiz batı',~B&(LO<13)),('aletsiz kuzey',~B&(np.meshgrid(Z['lon'],Z['lat'])[1]>16.6))):
        g=f*w/(f*w).sum();print(u,ad,'bin',round(float((f*w).sum())),'yoksul üç ay / yıl ortalaması %',round(100*float((z['ya']/np.maximum(top.mean(0),1e-9)*g).sum())),'yoksul üç ay yiyeceği (göreli)',round(float((z['ya']*g).sum()),3))
    if u=='ilik':
        n=3;h=(f.shape[0]//n*n,f.shape[1]//n*n);K=lambda x:x[:h[0],:h[1]].reshape(h[0]//n,n,h[1]//n,n).sum((1,3));N=K(f);Y=K(f*B)/np.maximum(N,1e-9);lo=K(LO)/9;la=K(np.meshgrid(Z['lon'],Z['lat'])[1])/9;hc=3*abs(Z['lat'][0]-Z['lat'][1])*111.2;W=7
        for uz in(10,20):
            m=.5*uz**2/2*4/((W*W-1)/12*hc**2);U=lambda x:nd.uniform_filter(x,W,mode='constant');pp=np.maximum(U(N),1e-12)
            for sc in(.0005,.001,.005,.01):
                p=np.where(N>0,.01,0.);o=[]
                for i in range(6600):
                    p=(1-m)*p+m*U(N*p)/pp;q=4*sc*(2*Y-1);p=np.where(N>0,p*np.exp(q)/(1-p+p*np.exp(q)),0)
                    if i in(3299,6599):o.append([round(100*float((p*N*w).sum()/(N*w).sum())) for w in(Y,(1-Y)*(lo<13),(1-Y)*(la>16.6))])
                if os.environ.get('CIZ') and uz==10 and sc==.001:
                    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import ListedColormap,BoundaryNorm,to_rgb
                    ka=np.load(S+f'f{F}_ilik/ortam.npz')['kara'][s];la_,lo_=Z['lat'],Z['lon'];zem=np.full(ka.shape+(3,),to_rgb('#dbe7ee'));zem[ka]=to_rgb('#efece5');g=np.kron(p,np.ones((n,n)))*100;A_=(f>0)[:h[0],:h[1]];ex=(lo_[0],lo_[-1],la_[-1],la_[0]);e2=(lo_[0],lo_[h[1]-1],la_[h[0]-1],la_[0]);plt.rcParams['font.family']='DejaVu Sans'
                    fg,x=plt.subplots(figsize=(6.4,7.4),dpi=200);x.imshow(zem,extent=ex,aspect=1.02,interpolation='nearest');im=x.imshow(np.ma.masked_where(~A_,g),extent=e2,aspect=1.02,cmap=ListedColormap(['#5f7f95','#eed0a0','#e08a4f','#b0330f']),norm=BoundaryNorm([0,10,50,90,100],4),interpolation='nearest');x.set_xlim(6,25);x.set_ylim(2,23)
                    c=fg.colorbar(im,ax=x,orientation='horizontal',fraction=.035,pad=.06,aspect=36);c.set_ticks([0,10,50,90,100],labels=['0','%10','%50','%90','%100']);c.set_label('yontanın işine yarayan özelliği taşıyanlar',fontsize=10);c.outline.set_visible(False)
                    for t_,q_ in(('batı: aletsiz',(9.2,12.6)),('kuzey kıyısı:\naletsiz',(17.6,20.5)),('yontan doğu',(12.6,3.2))):x.text(*q_,t_,fontsize=10.5,ha='center')
                    x.set_xticks([10,15,20],['10° D','15°','20°']);x.set_yticks([5,10,15,20],['5° K','10°','15°','20°']);x.tick_params(length=0,colors='#555');[k_.set_visible(False) for k_ in x.spines.values()];x.set_title('Dönem 8: doğuya özgü bir özellik doğuda kalıyor',loc='left',fontsize=12.5,weight='bold');fg.savefig(os.environ['CIZ'],bbox_inches='tight',pad_inches=.12)
                print('  eş',uz,'km, kuşakta kazanç %',100*sc,'| özelliğin payı % (yontan, batı, kuzey): bir dönem sonra',o[0],'iki dönem',o[1])
for bk in(.05,.1,.15,.25):print('beyin +%',round(100*bk),'=',round(380*bk),'g, erişkinde günde kcal',round(380*bk*300/1400,1),'günlük 1400 kcal in %',round(100*380*bk*300/1400/1400,2))
