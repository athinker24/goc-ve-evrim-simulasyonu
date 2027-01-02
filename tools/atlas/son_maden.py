"""Maden çağları: python3 son_maden.py <yayil> <nufus> <çıktı.npz>. Bakır, kalaylı tunç, demir nerede başlar, ne zaman nereye varır; tuz, kalay, bakır, demir, gümüş, altın taşıma bedeli (son_ag.py).
Saat: gerçekte İÖ 8500 buğday ile İS 1700 arası, Dünyam'da 8.300 ile 0 yıl önce: çarpan 0,81 (VARSAYIM). Bakır: yüzeydeki bakırın KOM (150) bedel km'si içinde çiftçi birikimi (kişi x yıl) bir eşiği aşınca; eşik, ilk yer CU0 (5450) yıl önce olacak biçimde ayarlı.
Tunç: bakırı TG (1600) yıldır bilen ve kalayı KOM içinde olan yer. Demir: bakırı DG (3050) yıldır bilen ve demir cevheri KOM içinde olan yer. Yayılma: çiftçi ya da çoban yerinde VC 1,2, VT 4, VD 5 km/yıl, boşta altıda biri; 3.000 m üstü kapalı, iki kıyıdan DENIZ (30) km içi deniz geçilir, o da hızla. VARSAYIM."""
import os,sys,json,heapq,numpy as np;os.environ.setdefault('YAYIL',sys.argv[1]);import son_ag as g;from scipy.sparse.csgraph import dijkstra;from scipy import ndimage as nd
E=lambda k,d:float(os.environ.get(k,d));KOM,CU0,TG,DG,VC,VT,VD=E('KOM',150),E('CU0',5450),E('TG',1600),E('DG',3050),E('VC',1.2),E('VT',4),E('VD',5)
Y,Nn=np.load(sys.argv[1]),np.load(sys.argv[2]);K,la,lo,halk=Y['K'],Y['la'],Y['lo'],Y['halk'];H,W=K.shape
yer=np.maximum(np.where(Y['tc']<=10000,10000-Y['tc'],-1),np.where(Y['tp']<=10000,10000-Y['tp'],-1));yl=np.arange(10000,-1,-1000);NS=np.stack([Nn[f'n{y}'] for y in yl])
def nuf(y):k=min(int((10000-y)//1000),9);a=(10000-y)/1000-k;return np.where(yer>=y,NS[k]*(1-a)+NS[k+1]*a,0)
# ağ düğümleri
ix=nd.distance_transform_edt(~g.gk.reshape(g.H,g.W),return_distances=False,return_indices=True)
def dug(a,o):i=np.abs(g.lat[:,None]-a).argmin(0);j=np.abs(g.lon[:,None]-o).argmin(0);return ix[0][i,j]*g.W+ix[1][i,j]
ki,kj=np.nonzero(K);kd=dug(la[ki],lo[kj]);G=g.graf();GT=G.T.tocsr()
M=json.load(open(g.R+'/data/maden.json'))['yataklar'];T=np.array([m[2] for m in M]);mo=np.array([m[0] for m in M]);ma=np.array([m[1] for m in M]);boy=np.array([m[3] for m in M]);md=dug(ma,mo)
SN=dict(cu=('supergen','vms','skarn','tortul_cu')+(('porfiri',) if E('PORF',1) else ()),sn=('kalay','plaser_sn'),fe=('bataklik_fe','skarn','algoma','bif','vms'),ag=('mvt','epitermal'),au=('orojenik_au','plaser_au','epitermal'),tuz=('tuz','tuzla'),pb=('mvt',))
def geri(v):o=np.full((H,W),np.nan);o[ki,kj]=v;return o
def yak(sec,lim=np.inf):
    d,_,s=dijkstra(G,directed=True,indices=np.unique(md[sec]),min_only=True,return_predecessors=True,limit=lim);return geri(d[kd]),geri(np.where(np.isfinite(d[kd]),s[kd],-1))
Zk=np.load(os.environ['ATLAS_GECICI']+'/ortam.npz');zz=nd.uniform_filter(np.where(Zk['kara'],np.maximum(Zk['Z'],0),0).astype(np.float32),5)[np.ix_(np.abs(Zk['lat'][:,None]-la).argmin(0),np.abs(Zk['lon'][:,None]-lo).argmin(0))]
dag=zz>=3000;cs=np.cos(np.radians(la));KM=22.02;kiyi=nd.distance_transform_edt(~K)*KM<=E("DENIZ",30)
ob=lambda ad:Zk[ad][np.ix_(np.abs(Zk['lat'][:,None]-la).argmin(0),np.abs(Zk['lon'][:,None]-lo).argmin(0))]
LAT=K&(ob('Tk')>=18)&(ob('Py')>=E('LATP',1000)) if E('LATERIT',1) else np.zeros((H,W),bool) # laterit demiri yerel: sıcak, yağışlı kuşak
off=nd.distance_transform_edt(~K)*KM;VDN=E('VDN',3);DNAC=None;ERZ=int(E('ERZAK',300)/KM);yer_y=nd.maximum_filter(np.where(K,yer,-1),2*ERZ+1) # erzak: 300 km içinde çiftçi
def cephe(t0,hiz,ac=None):
    """t0: kaynak yıl önce (nan yok). Varış yılı (yıl önce); -1 yok. ac: deniz hücresinin açıldığı yıl (yıl önce; son_gemi_cag.py); verilirse açık hücrede hız VDN (3) katı."""
    ac=DNAC if ac is None else ac
    t=np.where(np.isfinite(t0),-t0,np.inf);q=[(t[i,j],i,j) for i,j in np.argwhere(np.isfinite(t))];heapq.heapify(q)
    while q:
        u,i,j=heapq.heappop(q)
        if u>t[i,j] or u>0:continue
        v0=hiz if (not K[i,j]) or yer[i,j]>=-u else hiz/6
        for a in(-1,0,1):
            for c in(-1,0,1):
                x,y=i+a,j+c
                if (a or c) and 0<=x<H and 0<=y<W and not dag[x,y] and (K[x,y] or kiyi[x,y] or (ac is not None and ac[x,y]>0)):
                    sn=ac is not None and not K[x,y] and ac[x,y]>0;v=(max(u,-ac[x,y]) if sn and not kiyi[x,y] else u)+np.hypot(a,c*cs[i])*KM/(hiz*VDN if sn and ac[x,y]>=-u and yer_y[x,y]>=-u else v0)
                    if v<t[x,y]:t[x,y]=v;heapq.heappush(q,(v,x,y))
    return np.where(t<=0,-t,-1.)
if os.environ.get('ACIK'):DNAC=np.load(os.environ['ACIK'])['ac'] # ACIK: son_gemi_cag.py çıktısı; GEMI değil, o taşıma ağını da 2.000'e çeker
if __name__=='__main__':
    # her bakır yatağının çevresindeki çiftçi birikimi
    cu=np.flatnonzero(np.isin(T,SN['cu']));D=np.vstack([dijkstra(GT,directed=True,indices=md[cu[k:k+40]],limit=KOM)[:,kd] for k in range(0,len(cu),40)]);ic=np.isfinite(D).astype(np.float32)
    ys=np.arange(9000,-1,-50);top=np.zeros(len(cu));B=[]
    for y in ys:top=top+ic@nuf(y)[ki,kj]*50;B.append(top.copy())
    B=np.array(B);esik=float(os.environ.get('ESIK',0)) or B[np.abs(ys-CU0).argmin()].max();icat=np.where((B>=esik).any(0),ys[(B>=esik).argmax(0)],-1);print('eşik %.0f bin kişi yıl'%(esik/1e3))
    def kay(ids,t):
        o=np.full((H,W),np.nan)
        for k,v in zip(ids,t):
            i,j=np.abs(la-ma[k]).argmin(),np.abs(lo-mo[k]).argmin();o[i,j]=np.nanmax([o[i,j],v])
        return o
    ok=icat>0
    # gerçekten bağımsız olanlar: cephe ötekilerden daha geç varırdı; sırayla sına
    sira=sorted(np.flatnonzero(ok),key=lambda k:-icat[k]);bagim=[];var=np.full((H,W),-1.)
    for k in sira:
        i,j=np.abs(la-ma[cu[k]]).argmin(),np.abs(lo-mo[cu[k]]).argmin()
        if icat[k]>max(var[i,j],0):bagim.append(k);var=cephe(kay(cu[bagim],icat[bagim]),VC)
    print('bakırın bağımsız başlangıçları:',[(round(mo[cu[k]],1),round(ma[cu[k]],1),T[cu[k]],int(icat[k]),int(halk[np.abs(la-ma[cu[k]]).argmin(),np.abs(lo-mo[cu[k]]).argmin()])) for k in bagim]);tcu=var
    def ikinci(ad,gecik,hiz):
        dd,_=yak(np.isin(T,SN[ad]),KOM);dd=np.where(LAT,0,dd) if ad=='fe' else dd;t0=np.where(np.isfinite(dd)&(nuf(2000)>0)&(tcu-gecik>0),tcu-gecik,np.nan);return cephe(t0,hiz),t0
    tsn,k1=ikinci('sn',TG,VT);tfe,k2=ikinci('fe',DG,VD);tcu=np.maximum(tcu,np.maximum(tsn,tfe)) # tunç ve demir bilgisi bakırı da getirir
    for ad,t0,t in(('tunç',k1,tsn),('demir',k2,tfe)):
        m=np.nanmax(t0);i,j=np.argwhere(t0==m)[0];print(ad,'ilk %.0f yıl önce %.1f D %.1f K halk %d'%(m,lo[j],la[i],halk[i,j]))
    n2=np.nan_to_num(Nn['n2000']);uz={}
    d0=dijkstra(GT,directed=True,indices=np.unique(md),limit=100)[:,kd];u=np.unique(md);nn=(nuf(2000)[ki,kj]*np.isfinite(d0)).sum(1);isl=nn[np.searchsorted(u,md)]>=500;print('2.000 yıl önce çevresinde 500 çiftçi olan yatak',isl.sum(),'/',len(T))
    for ad,tt in SN.items():uz[ad],uz['k_'+ad]=yak(np.isin(T,tt)&isl)
    uz['fe_yatak']=uz['fe'].copy();uz['fe']=np.where(LAT,0,uz['fe'])
    dz=np.flatnonzero(g.gk&(nd.binary_dilation((g.deniz&g.acik).reshape(g.H,g.W),np.ones((3,3))).ravel()));md_=md;md=dz;uz['tuz_yatak']=uz['tuz'];uz['tuz_deniz']=yak(np.ones(len(dz),bool))[0];md=md_;uz['tuz']=np.fmin(uz['tuz_yatak'],uz['tuz_deniz'])
    ort=lambda v,w:(lambda o:v[o][np.searchsorted(np.cumsum(w[o]),w.sum()/2)])(np.argsort(v)) if w.sum()>0 else np.nan
    print('halk | bakır | tunç | demir (nüfusun ortancası) | 2.000de bilen % cu sn fe | bedel: cu sn fe ag au tuz | iş yatağı')
    say=lambda ad,h:int((np.isin(T,SN[ad])&isl&(mh==h)).sum());mh=np.array([halk[np.abs(la-a).argmin(),np.abs(lo-o).argmin()] for a,o in zip(ma,mo)])
    for h in list(range(1,13))+[0]:
        m=K&((halk==h)|(h==0))&(yer>=2000)
        m=m if n2[m].sum()>0 else K&(halk==h);w=n2[m]
        print(h,*['%5d'%ort(t[m],w) for t in(tcu,tsn,tfe)],'|',*['%3d'%(100*w[t[m]>=2000].sum()/w.sum()) for t in(tcu,tsn,tfe)],'|',*['%5.0f'%ort(np.nan_to_num(uz[a][m],posinf=9999),w) for a in('cu','sn','fe','ag','au','tuz')],'|',*[f'{a}:{say(a,h)}' for a in('cu','sn','fe','ag','au','tuz')] if h else '')
    hd={int(d):int(h) for d,h in zip(md,mh)}
    for a in('cu','sn'):
        print('kaynak',a,{h:dict(sorted(((k,v) for k,v in {q:round(100*n2[m&(KH==q)].sum()/n2[m].sum()) for q in range(1,13)}.items() if v>4),key=lambda x:-x[1])) for h in range(1,13) for m in [K&(halk==h)&(yer>=2000)] if n2[m].sum()>0 for KH in [np.vectorize(lambda q:hd.get(int(q),0) if np.isfinite(q) else 0)(uz['k_'+a])]})
    print('tuz: denizden ucuz olan nüfus % {:.0f}'.format(100*n2[(uz['tuz_deniz']<uz['tuz_yatak'])].sum()/n2.sum()),'600den uzak nüfus %',{h:round(100*n2[(halk==h)&(uz['tuz']>600)].sum()/n2[halk==h].sum()) for h in range(1,13)},'laterit bin km2',round(float(Y['A'][LAT].sum())))
    for y in(5000,4000,3000,2500,2000,1500,1000,500,0):
        N=nuf(y);print(y,'bilen nüfus % cu sn fe',*['%3.0f'%(100*N[t>=max(y,.1)].sum()/N.sum()) for t in(tcu,tsn,tfe)],'çiftçi %.1f milyon'%(N.sum()/1e6))
    np.savez_compressed(sys.argv[3],tcu=tcu,tsn=tsn,tfe=tfe,isl=isl,T=T,mo=mo,ma=ma,boy=boy,mh=mh,bagim=cu[bagim],icat=icat[bagim],K=K,la=la,lo=lo,halk=halk,dag=dag,**uz)
