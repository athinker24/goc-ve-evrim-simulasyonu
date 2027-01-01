"""Atlasa verilecek ilk tarım, halk yurdu ve orman kaybı: python3 atlas_ilk_tarim.py <yayil.npz> <yayil.txt> <nufus.npz> <son.npz> <son.txt>
Çıktı veri-donem/insan/ilk-tarim.npz (22 km ızgara) ve ilk-tarim.json. Atlas `uretim/insan/ilk_tarim.py --kaynak` ile alır. 2.000 yıl öncesinden sonrası verilmez: o simülasyon sürüyor."""
import sys,os,re,ast,json,numpy as np;from scipy import ndimage as nd
Y,N,S=(np.load(sys.argv[i]) for i in(1,3,4));ty,ts=(open(sys.argv[i]).read() for i in(2,5))
K,la,lo,h=Y['K'],Y['la'],Y['lo'],Y['halk'];A=N['A'];LO,LA=np.meshgrid(lo,la);PK=[('KB',8600),('GB',7000),('GO',5100),('GD',3600),('KD',6000)];SP=['KB','GD','KD'];ad=[p for p,_ in PK]
tc,tp=Y['tc'],Y['tp'];V=np.stack([Y['t'+p] for p in SP]).argmin(0);suru=tp<tc;pak=np.where(suru,np.array([ad.index(p) for p in SP])[V],Y['ilk'])
yil=10000-np.minimum(tc,tp);yil=np.where(K&np.isfinite(yil)&(yil>=2000),yil,0);var=yil>0
src=np.stack([K&(Y['t'+p]==10000-t) for p,t in PK]);o=S['orm'];a2=np.where(o,S['a2'],np.nan);a3=None
np.savez_compressed('veri-donem/insan/ilk-tarim.npz',la=la,lo=lo,kara=K,halk=np.where(K,h,0).astype(np.uint8),yil=np.round(yil).astype(np.int16),paket=np.where(var,pak+1,0).astype(np.uint8),suru=(suru&var),kaynak=np.where(src.any(0),src.argmax(0)+1,0).astype(np.uint8),acik=np.where(o,a2,-1).astype(np.float32),N0=N['n10000'],N2=N['n2000'],A=A.astype(np.float32))
m=[]
for i,(p,t) in enumerate(PK):
    s=src[i];L,c=nd.label(nd.distance_transform_edt(~s)*22.02<=100,np.ones((3,3)));say=np.bincount(L[s],minlength=c+1);k=s&(L==say.argmax());y0,x0=LA[k].mean(),LO[k].mean();c_=np.argwhere(k);z=c_[np.hypot(la[c_[:,0]]-y0,lo[c_[:,1]]-x0).argmin()]
    r=var&(pak==i);buy=[q for q in np.argsort(-say) if say[q]>=.15*s.sum()];n=N['n10000'];g1=max(y for y in range(0,10001,1000) if y<=t-1000)
    m.append(dict(id=p,yil=t,m=[round(float(lo[z[1]]),2),round(float(la[z[0]]),2)],halk=int(np.bincount(h[s]).argmax()),alan=round(float(A[s].sum()/1e3)),kisi=round(float(n[s].sum()/1e3)),yer=len(buy),alan2=round(float(A[r].sum()/1e3)),kisi2=round(float(N['n2000'][r].sum()/1e3))))
yay=[]
for y in(8000,7000,6000,5000,4000,3000,2000):yay.append([y,round(float(100*A[var&(yil>=y)].sum()/A[K].sum())),round(float(N[f'n{y}'].sum()/1e6),1)])
var_={int(r[0]):r[1] for r in re.findall(r'^ ?(\d+) \|[^|]*\|\s*(\S+) \(',ty,re.M)};buy=ast.literal_eval(re.search(r'büyük ölçeğe geçiş \(yıl önce\): (\{.*\})',ts)[1])
O=np.load(os.environ['ATLAS_GECICI']+'/ortam.npz');i=np.abs(O['lat'][:,None]-la).argmin(0);j=np.abs(O['lon'][:,None]-lo).argmin(0);T=O['T'][:,i][:,:,j].astype(float);bm=Y['bm'];hk=[]
for x in range(1,13):
    q=K&(h==x);w=(N['n10000']*q)[q];tt=np.array([np.average(T[a][q],weights=w) for a in range(12)]);g=q&var;f=var_[x];f=0 if f=='yok' or int(f)<2000 else int(round(int(f)/100)*100);b=buy.get(x,0)
    gp=np.bincount(pak[g],weights=N['n2000'][g],minlength=5);print(x,'biyom',[(int(c),round(float(v))) for c,v in sorted(zip(range(20),100*np.bincount(bm[q],weights=w,minlength=20)/w.sum()),key=lambda z:-z[1])[:4]])
    d=q&o;hk.append(dict(n=x,alan=round(float(A[q].sum()/1e3)),once=float(w.sum()/1e3),sonra=float(N['n2000'][q].sum()/1e3),kis=round(float(tt.min())),yaz=round(float(tt.max())),varis=f,paket=ad[gp.argmax()] if f else '',buyuk=b if b>=2000 else 0,orman=round(float(100*(a2*A)[d].sum()/A[d].sum()),1)))
TUR={'Tropikal':(1,2),'Ilıman':(4,5),'Serin karışık':(6,),'Tayga':(7,),'Kuru ağaçlık':(16,)};or_=[[k,round(float(A[K&o&np.isin(bm,v)].sum()/1e3)),round(float(100*(a2*A)[K&o&np.isin(bm,v)].sum()/A[K&o&np.isin(bm,v)].sum()),1)] for k,v in TUR.items()]
J=dict(ne='tools/atlas/atlas_ilk_tarim.py',merkezler=m,yayilma=yay,halklar=hk,orman=dict(pay=round(float(100*(a2*A)[o].sum()/A[o].sum()),1),acilan=round(float((a2*A)[o].sum()/1e3)),turler=or_))
json.dump(J,open('veri-donem/insan/ilk-tarim.json','w'),ensure_ascii=False,indent=0);print(json.dumps(J,ensure_ascii=False))
v=a2[o];print('orman sınıfları %',[(e,round(float(100*A[o][v>=e].sum()/A[o].sum()),1)) for e in(0,.01,.03,.05,.1,.15,.2,.3,.5)],'büyük harita',S['a2'].shape)
