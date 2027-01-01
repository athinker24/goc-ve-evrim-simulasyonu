"""Havza gibi atlanmış başka yer var mı: python3 dunya_denetim.py <tarim_yayil çıktısı> <tarim_nufus çıktısı> <tarim_ilkel çıktısı>. Bütün dünya aynı ölçüyle taranır.
1 Merkezine uzak kalabalık: halk merkezine YOL km'den uzak (1200) hücreler, bitişik öbekler. 2 Denizle ayrılmış pay: halkın, merkezinin kara parçası dışındaki nüfusu. 3 Ekilebilir ama ekilmeyen yer: puan >= 40, 2.000 yıl önce tarla ya da sürü yok.
4 Darı: kuzeybatı takımının puanı 20'nin altında, darınınki üstünde olan yer. 5 Yeni merkez adayı: eklenince ortalama uzaklığı en çok azaltan yerler (nüfus ağırlıklı)."""
import os,sys,numpy as np;from scipy import ndimage as nd
Z=np.load(sys.argv[1]);N=np.load(sys.argv[2]);I=np.load(sys.argv[3]);K,la,lo,hk,A,bm=(Z[x] for x in('K','la','lo','halk','A','bm'));A=A*1e3;LO,LA=np.meshgrid(lo,la);r=np.radians;YOL=float(os.environ.get('YOL',1200))
HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37,39),7:(20,35),8:(3,46),9:(12,57),10:(-26,47),11:(-9.5,45.5)}
if 'H12' in os.environ:HM[12]=tuple(float(x) for x in os.environ['H12'].split(','))
uz=lambda x,y:6371*np.arccos(np.clip(np.sin(r(LA))*np.sin(r(y))+np.cos(r(LA))*np.cos(r(y))*np.cos(r(LO-x)),-1,1))
D=np.stack([uz(*m) for m in HM.values()]);d=D.min(0)
if os.environ.get('ENGEL')=='1': # kişinin kendi halkının merkezine, dağdan dolaşan bedelli uzaklık
    import engel;D=engel.bolusum(HM,K,la,lo);d=np.where(K,np.take_along_axis(D,np.clip(hk-1,0,11)[None],0)[0],0);print('merkezine yol bulunmayan nüfus, bin',{k:round(float(v[K&~np.isfinite(d)].sum()/1e3),2) for k,v in N.items() if k in('n10000','n2000')});d=np.where(np.isfinite(d),d,0);P={'tarımdan önce':N['n10000'],'2.000 yıl önce':N['n2000'],'modelin bugünü':N['n0']};sek=np.ones((3,3))
for ad,n in P.items():
    print(f"\n{ad}: merkezine ortalama uzaklık {(d*n).sum()/n.sum():.0f} km; halk başına",{h:int((d*n)[hk==h].sum()/n[hk==h].sum()) for h in HM})
    L,m=nd.label(K&(d>YOL)&(n>0),sek);p=nd.sum(n,L,range(1,m+1))
    for i in np.argsort(-p)[:6]+1:
        g=L==i;w=n*g;print(f"  {w.sum()/1e3:6.0f} bin ({100*w.sum()/n.sum():.1f}%) {A[g].sum()/1e3:5.0f} bin km2, ağırlık {(LO*w).sum()/w.sum():.1f} D {(LA*w).sum()/w.sum():.1f} K, kutu {LO[g].min():.0f}..{LO[g].max():.0f} / {LA[g].min():.0f}..{LA[g].max():.0f}, halk",{h:int(100*w[hk==h].sum()/w.sum()) for h in HM if w[hk==h].sum()>.03*w.sum()})
    # aday merkez: 1.5 derecelik aday ızgara
    t=(d*n).sum();son=[]
    for y in np.arange(-2,64,1.5):
        for x in np.arange(-44,44,1.5):
            i,j=np.abs(la-y).argmin(),np.abs(lo-x).argmin()
            if K[i,j]:
                e=uz(x,y);b=e<d;son.append(((d-e)[b]*n[b]).sum()/t*100);son[-1]=(son[-1],x,y,n[b].sum()/1e3)
    son.sort(reverse=True);sc=[]
    for s in son:
        if all(np.hypot(s[1]-q[1],s[2]-q[2])>8 for q in sc):sc.append(s)
        if len(sc)==4:break
    print('  yeni merkez olsa en çok kazandıran:',' | '.join(f'{x:.1f}/{y:.1f} kazanç %{g:.1f}, {p:.0f} bin kişi' for g,x,y,p in sc))
L,m=nd.label(K,sek);print('\nkara parçaları ve halk payı (2.000 yıl önce):');n=P['2.000 yıl önce'];en=np.argsort(-nd.sum(A,L,range(1,m+1)))[:8]+1
for h,(x,y) in HM.items():
    i,j=np.abs(la-y).argmin(),np.abs(lo-x).argmin();e=L[i,j] or L[tuple(q[i,j] for q in nd.distance_transform_edt(L==0,return_distances=False,return_indices=True))];g=hk==h;print(f"  {h}: kendi karasında {n[g&(L==e)].sum()/1e3:.0f}, denizin öte yanında {n[g&(L!=e)].sum()/1e3:.0f} bin; tarımdan önce {P['tarımdan önce'][g&(L!=e)].sum()/1e3:.0f} bin")
print('kara parçaları',[(f"{A[L==i].sum()/1e3:.0f} bin km2",f"{(LO[L==i]).mean():.0f}/{LA[L==i].mean():.0f}",f"{n[L==i].sum()/1e3:.0f} bin") for i in en])
S=np.max([Z['s'+p] for p in('KB','GB','GO','GD')+(('KD',) if 'sKD' in Z else ())],0);tu=np.minimum(Z['tc'],Z['tp']);b=K&(S>=40)&(tu>8000);print('puan>=40 ama 2.000 yıl önce ekilmemiş: %.0f bin km2; bunun insansızı %.0f'%(A[b].sum()/1e3,A[b&(Z['yog']==0)].sum()/1e3))
L2,m=nd.label(b,sek);p=nd.sum(A,L2,range(1,m+1))
for i in np.argsort(-p)[:8]+1:g=L2==i;print(f"  {A[g].sum()/1e3:.0f} bin km2, {LO[g].mean():.1f} D {LA[g].mean():.1f} K, halk {np.bincount(hk[g]).argmax()}, biyom {np.bincount(bm[g]).argmax()}, varış {np.nanmedian(np.where(np.isfinite(tu[g]),10000-tu[g],-99999)):.0f} yıl önce, eski yoğunluk {Z['yog'][g].mean():.1f}")
kod=[str(x) for x in I['kod']];k2=I['K'];H,W=K.shape;f=lambda x:x[:H*2,:W*2].astype(np.float32).reshape(H,2,W,2).mean((1,3));da=f(I['puan'][kod.index('dari')])/np.maximum(f(k2),.01)*100*K;q=K&(da>=20)&(Z['sKB']<20);print('darı yeni yer açar mı: %.0f bin km2'%(A[q].sum()/1e3),{h:round(A[q&(hk==h)].sum()/1e3) for h in HM if A[q&(hk==h)].sum()>1e3})
