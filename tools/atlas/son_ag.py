"""Yük taşıma ağı, atlasın ulaşım ızgarası (1/8 derece): son_kasaba.py ve son_yol.py okur. Birim: düz karada arabayla 1 km'nin bedeli (kg başına).
Nehir: akıntı yönünde 1/10, karşı 1/5 (Diocletianus fiyat fermanı, ORBIS); yalnız yılda AYN (6) ay açık kol: debi, çağlayan ve don atlasın ayından. Kıyı: kıyıdan KIYI (30) km içinde DNZ (1/10: kıyı kayığı, nehir gibi; fermandaki gemi 1/50, denizcilik adımının işi; VARSAYIM). Kayık yalnız tarım ya da sürü yapılan yere ERZAK (300) km'den yakın kıyıda gider (YAYIL: tarim_yayil çıktısı; VARSAYIM). Göl 1/5. Yükleme BIN (5) km.
Kara çarpanı: 1/eğim çarpanı x örtü (açık 1, orman 1,25, çıplak 1,25, kum 3, sulak 2,5; VARSAYIM); buz ve 3.000 m üstü kapalı."""
import os,sys,numpy as np;from scipy import ndimage as nd
R=os.environ['ATLAS_REPO'];sys.path[:0]=[R+'/uretim/ulasim',R+'/uretim/ortak'];import json,kural as KR
E=lambda k,d:float(os.environ.get(k,d));DNZ,KIYI,AYN,BIN,DAG,ERZ=E('DNZ',1/10),E('KIYI',30),E('AYN',6),E('BIN',5),E('DAG',3000),E('ERZAK',300)
h=KR.Hucreler.oku(R+'/data',json.load(open(R+'/data/atlas.json'))['data']['regions']['global'])
H,W,N=h.H,h.W,h.H*h.W;lat,lon=h.lat,h.lon;kara=h.sinif>=2
O=np.load(os.environ['ATLAS_GECICI']+'/ortam.npz');zi=np.abs(O['lat'][:,None]-lat).argmin(0);zj=np.abs(O['lon'][:,None]-lon).argmin(0)
Z=nd.uniform_filter(np.where(O['kara'],np.maximum(O['Z'],0),0).astype(np.float32),3)[np.ix_(zi,zj)].ravel()
car=np.zeros(N);[car.__setitem__(h.sinif==KR.SINIF_KOD[k],v) for k,v in dict(acik=1,kapali=1.25,ciplak=1.25,kum=3,sulak=2.5).items()]
gk=kara&(car>0)&(Z<DAG);car=np.where(gk,car/np.maximum(h.egim,.05),np.inf)
acik=sum(((h.bit2>>a)&1) for a in range(12))>=AYN;deniz=h.sinif==KR.SINIF_KOD['deniz'];gol=h.sinif==KR.SINIF_KOD['gol'];KK=kara.reshape(H,W)
yakin=(nd.distance_transform_edt(~KK,sampling=(13.9,13.9*np.cos(np.radians(45))))<=KIYI+14).ravel()
if os.environ.get('YAYIL'):
    _Y=np.load(os.environ['YAYIL']);_t=_Y['K']&(np.minimum(_Y['tc'],_Y['tp'])<=8000);_m=np.zeros((H,W),bool);_i,_j=np.nonzero(_t);_m[np.abs(lat[:,None]-_Y['la'][_i]).argmin(0),np.abs(lon[:,None]-_Y['lo'][_j]).argmin(0)]=True
    _e=nd.distance_transform_edt(~_m,return_distances=False,return_indices=True);_L,_O=lat[:,None]-lat[_e[0]],(lon[None]-lon[_e[1]])*np.cos(np.radians(lat))[:,None];yakin&=(np.hypot(_L,_O)*111.2<=ERZ).ravel()
su=acik&(gol|(deniz&yakin));cs=np.where(gol,.2,DNZ)
if os.environ.get('COL'): # çöl (Köppen BW) kara çarpanı COL kat
    _T=O['T'].astype(np.float32);_P=O['P'].astype(np.float32);_o=_P[3:9].sum(0)/np.maximum(_P.sum(0),1e-6);_b=O['kara']&(_P.sum(0)<5*(2*_T.mean(0)+np.where(_o>=.7,28,np.where(_o<=.3,0,14))));car=np.where(_b[np.ix_(zi,zj)].ravel(),car*E('COL',3),car)
if os.environ.get('GEMI'): # son_gemi_cag.py: YIL yıl önce gemi bilinen deniz GDZ (1/25; Roma 1/50), yelken bilinen deniz kayık bedeliyle
    _g=np.load(os.environ['GEMI']);_y=E('YIL',2000);_i,_j=(np.abs(a[:,None]-b).argmin(0) for a,b in((_g['la'],lat),(_g['lo'],lon)));_m=lambda a:a[np.ix_(_i,_j)].ravel();_ge=_m(_g['gG'])>=_y;_ac=_m(_g['ac'])
    _ic=np.zeros((H,W),bool);_ic[np.ix_((lat<=_g['la'][0])&(lat>=_g['la'][-1]),(lon>=_g['lo'][0])&(lon<=_g['lo'][-1]))]=True;_ic=_ic.ravel();su=acik&(gol|(deniz&_ic&(yakin|_ge|((_ac>=_y)&(_ac<9e4)))));cs=np.where(gol,.2,np.where(_ge&_ic,E('GDZ',1/25),DNZ))
def graf(kcar=car):
    """kcar: kara çarpanı (yol açıldıkça düşer). Düğüm: hücreler, sonra nehir düğümleri."""
    s,t,km,_,_=KR.kenarlar((gk|su).reshape(H,W),lat,lon);a=np.where(gk,kcar,cs);u=km*(a[s]+a[t])/2;u[gk[s]!=gk[t]]=km[gk[s]!=gk[t]]/2*np.where(gk[s],a[s],a[t])[gk[s]!=gk[t]]+BIN
    NE=h.nehir;hc=np.asarray(NE['hucre']);p,q=np.asarray(NE['a']),np.asarray(NE['b']);k2=np.asarray(NE['km'])/100;ok=NA>=AYN
    hk=np.flatnonzero(gk[hc]);S=[s,N+p[ok],N+q[ok],hc[hk],N+hk];T=[t,N+q[ok],N+p[ok],N+hk,hc[hk]];U=[u,k2[ok]*.1,k2[ok]*.2,np.full(len(hk),BIN/2),np.full(len(hk),BIN/2)]
    b=[(k,w) for k,w,_,_ in NE['bag'] if su[w]];bk=np.array([x[0] for x in b]);bw=np.array([x[1] for x in b]);S+=[N+bk,bw];T+=[bw,N+bk];U+=[np.full(len(b),BIN/2)]*2
    s,t,u=map(np.concatenate,(S,T,U));o=np.lexsort((u,t,s));s,t,u=s[o],t[o],u[o];i=np.r_[True,(s[1:]!=s[:-1])|(t[1:]!=t[:-1])];return KR.graf(s[i],t[i],np.maximum(u[i],1e-3),N+len(hc))
NE=h.nehir;_r=np.array([(NE['rejim'][k] or [100]*12) for k in NE.get('rej',NE['kol'])],float)/100;_Q=np.asarray(NE['q'],float)[:,None]*_r;_hc=np.asarray(NE['hucre']);_a,_b=_hc[np.asarray(NE['a'])],_hc[np.asarray(NE['b'])]
NA=sum(((_Q[:,m]>=KR.NEHIR_Q)&(KR.akis_hizi(_Q[:,m],np.asarray(NE['s'])/1e6)<=KR.NEHIR_V_UST)&(((h.bit2[_a]>>m)&1)==1)&(((h.bit2[_b]>>m)&1)==1)).astype(int) for m in range(12))
if __name__=='__main__':print('açık nehir km',round((np.asarray(NE['km'])/100)[NA>=AYN].sum()),'hepsi',round(np.asarray(NE['km']).sum()/100),'kıyı suyu hücre',int((su&deniz).sum()))
