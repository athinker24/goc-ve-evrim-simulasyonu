"""Bir fazın deniz ortamı, 12 deniz hayvanı ile 4 balık grubunun yeri: python3 deniz_faz.py <faz>
ATLAS_REPO: atlas; ATLAS_GECICI: faz klasörleri, ik_c<faz>_<uç>.npz ve esik16.py'nin d0.45.npy'si.
Izgara 0,08 derece, 52B-54D, 74K-9G (dışarısı tek okyanus). Üçüncü değişken 'kapali': kıstak kara sayılır (sınama). Sınır değerleri TASARIM değeridir, ölçüm değil.
Deniz yüzeyi sıcaklığı = atlasın bugünkü SST'si + 0,7 x fazın dT'si (VARSAYIM, dayanak atlas-deniz-faz-01.md)."""
import os,sys,json,numpy as np
from PIL import Image
from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';A0=os.environ['ATLAS_REPO']+'/'
UC={1:{'ilik':(4.5,18),'serin':(3.0,-8)},2:{'ilik':(4.0,16),'serin':(2.5,-13)},3:{'ilik':(3.5,15),'serin':(2.0,-16)},4:{'ilik':(3.0,13),'serin':(1.0,-21)},5:{'ilik':(3.0,10),'serin':(0.0,-51)},6:{'ilik':(2.5,6),'serin':(-0.5,-53)},7:{'ilik':(2.0,5),'serin':(-1.0,-55)},8:{'ilik':(1.5,5),'serin':(-1.5,-58)},9:{'ilik':(0.0,5),'serin':(-3.0,-59)},10:{'ilik':(0.0,6),'serin':(-5.0,-95)},11:{'ilik':(0.0,6),'serin':(-6.0,-119)},12:{'ilik':(0.0,0),'serin':(-6.0,-119)},13:{'ilik':(0.0,6),'serin':(-6.0,-119)},14:{'ilik':(0.0,6),'serin':(-6.0,-119)}} if not os.environ.get("SIG") else {13:{"ilik":(0.0,6),"serin":(-6.0,-119)},14:{"ilik":(0.0,6),"serin":(-5.0,-95)},17:{"ilik":(0.0,0),"serin":(-5.0,-95)}}   # Faz 12: ilik = bugün, atlasın kendisi; serin uç Faz 11'inki; 13 ve sonrası atlas-gelecek-takvimi.md. SIG=1: dönem 14 ün sığ buzulu (f14_serin sığ uca, ik_c14 dönem 10 a bağlı ayrı ATLAS_GECICI ister)
GOC={'suzgecli-balina':'suzgecli-kis','ic-balina':'ic-kis'}      # kışlağına göçenler; ic-balina Faz 5'te ayrılan acı su türü
TATLI={'dev-mersin','uzun-burunlu-yunus','deniz-inegi','B-gocer','ic-balina','ic-kis'}|set(os.environ.get('TUZ','').split())      # TUZ: sınama için ek tür; tatlılaşan iç denizde kalabilenler (tasarım değeri)
OKY=float(os.environ.get('OKY','.7'));KIS_D=30.;E8=np.ones((3,3))
H=.08;lon=np.arange(-52,54,H);lat=np.arange(74,-9,-H);LO,LA=np.meshgrid(lon,lat);sh=LO.shape
kx=H*111.19*np.cos(np.radians(LA));ky=H*111.19;A=kx*ky/1e3   # bin km2
G=json.load(open(A0+'data/atlas.json'))['data']['regions']['global'];B=G['bounds'];K=G['dolasim']
def cek(a,kaynak,r=1):
    """kaynak: (enlem dizisi, boylam dizisi); düzenli ızgaradan bu ızgaraya"""
    la,lo=kaynak;return nd.map_coordinates(a.astype(np.float32),[(LA-la[0])/(la[1]-la[0]),(LO-lo[0])/(lo[1]-lo[0])],order=r,mode='nearest')
im=np.asarray(Image.open(A0+'data/dolasim.png').convert('RGB')).astype(np.float32).reshape(12,K['h'],K['w'],3)
sst=K['sst_lo']+(im[...,2]-1)/254*(K['sst_hi']-K['sst_lo'])
dg=(B[3]-(np.arange(K['h'])+.5)/K['h']*(B[3]-B[1]),B[0]+(np.arange(K['w'])+.5)/K['w']*(B[2]-B[0]))
KIS=(LO>-31)&(LO<-26)&(LA>29.5)&(LA<33)
nokta=lambda lo,la:(int(round((74-la)/H)),int(round((lo+52)/H)))
def yakin(m,km,ic):
    """m'den deniz (ic) içinde km kadar yayılma (sekizgen); karanın üstünden atlamaz"""
    n=max(1,km/ky);o=m&ic
    for yp,k in((E8,round(.41*n)),(None,round(.59*n))):
        if k:o=nd.binary_dilation(o,yp,iterations=k,mask=ic)
    return o
Image.MAX_IMAGE_PIXELS=None
def taban():
    """derinlik: içeride d0.45.npy, pencere dışında atlasın derinlik haritası; kara 0"""
    r=np.asarray(Image.open(A0+'data/derinlik.png'))[...,0]/255.;k=np.asarray(Image.open(A0+'data/doku.png').convert('RGB').resize(r.shape[::-1],Image.BOX))[...,0]
    g=lambda n,x,y,i:(x+(i+.5)*(y-x)/n);kn=(g(r.shape[0],B[3],B[1],np.arange(2)),g(r.shape[1],B[0],B[2],np.arange(2)))
    dis=np.where(cek(k,kn)>=128,0,np.maximum(cek(r,kn)**2*7000,1));f=np.load(S+'d0.45.npy');fn=(np.array([65,64.97]),np.array([-45,-44.97]))
    return np.where((np.abs(LO)<44.3)&(LA<64.8)&(LA>-2.1),cek(f,fn,0),dis)
def agizlar():
    """su.json'da denize dökülen, 1000 m3/s üstü ırmakların ağzı"""
    m=np.zeros(sh,bool);N=json.load(open(A0+'data/su.json'))['nehirler'];P=[np.array(n['p']).reshape(-1,2).cumsum(0) for n in N];tum={tuple(q) for p in P for q in p[:-1].tolist()}
    for n,p in zip(N,P):
        if n['Q']>=1000 and tuple(p[-1].tolist()) not in tum:m[nokta(*p[-1]/100)]=1
    return m
def agiz_kaydir(deniz):
    """ağzı en yakın denize taşır (deniz çekilince ırmak açılan tabanda uzar); 500 km'den uzaksa atar"""
    u,ix=nd.distance_transform_edt(~deniz,return_indices=True);q=agizlar()&(u*ky<500);m=np.zeros(sh,bool);m[ix[0][q],ix[1][q]]=1;return m
def ortam(faz,uc,kistak):
    dT,sl=UC[faz][uc];z=np.load(S+{(12,'ilik'):'f12_bugun',(12,'serin'):'f11_serin'}.get((faz,uc),f'f{faz}_{uc}')+'/ortam.npz');kn=(z['lat'],z['lon'])
    d0=taban();icr=(np.abs(LO)<43.3)&(LA<64.8)&(LA>-2.1);kara=np.where(icr,cek(z['kara'],kn,0)>.5,d0<=0);gol=icr&(cek(z['gol'],kn,0)>.5);Z=np.where(icr,cek(z['Z'],kn),0)
    deniz=~kara&~gol&((d0<=0)|(d0+sl>0));d=np.where(d0>0,d0+sl,np.maximum(sl-Z,1));d=np.where(deniz,np.maximum(d,1),0)
    if not kistak:deniz&=~(KIS&(d0<=0))
    if kistak:d=np.where(KIS&deniz&(d0<=0),KIS_D+sl,d)
    deniz&=d>0;L,_=nd.label(deniz);tat=np.zeros(sh,bool)
    if sl<-45:tat=L==L[nokta(-1.2,31.4)];assert not tat[nokta(33,8)]   # okyanustan kopan iç deniz
    deniz=(L==L[nokta(33,8)])|tat
    if sl<-60 and not os.environ.get('ICALCAK'):                 # uzun kopuşta iç deniz eşiğe (-45 m) kadar dolar, okyanusla alçalmaz; ICALCAK=1 sınama
        q=np.load(S+'f10_orta45/ortam.npz');kq=(q['lat'],q['lon'])
        m=icr&(cek(q['kara'],kq,0)<=.5)&(cek(q['gol'],kq,0)<=.5)&((d0<=0)|(d0>45))&~(KIS&(d0<=0));L,_=nd.label(m);y=L==L[nokta(-1.2,31.4)]
        assert not y[nokta(33,8)] and not (y&deniz&~tat).any()
        print('iç deniz -45 m:',round(A[y].sum()),'okyanusla alçalsa',round(A[tat].sum()));tat=y;deniz=deniz|y;d=np.where(y,np.where(d0>0,d0-45,np.maximum(-45-cek(q['Z'],kq),1)),d)
    k,s=cek(sst.min(0),dg)+OKY*dT,cek(sst.max(0),dg)+OKY*dT
    k,s=np.maximum(k,-1.9),np.maximum(s,-1.9)   # deniz suyu donma noktasının altına inmez
    i=np.load(S+f'ik_c{min(faz,11)}_{uc}.npz');kn=(i['lat'],i['lon'])              # kıyıdan açığa Ekman taşınımı, m2/s
    uz=nd.gaussian_filter((~deniz).astype(np.float32),5);gy,gx=np.gradient(uz);n=np.hypot(gx,gy)+1e-9;f=1.4584e-4*np.sin(np.radians(LA));ac=np.abs(LA)>5
    U=np.zeros(sh,np.float32)
    for m in range(12):
        u,v=cek(i['U'][m],kn),cek(i['V'][m],kn);t=1.2*1.3e-3*np.hypot(u,v)
        U+=np.where(ac,(t*v*(-gx/n)+-t*u*(gy/n))/(1025*np.where(ac,f,1)),0)/12
    ky_=nd.distance_transform_edt(deniz)*8
    return dict(deniz=deniz,d=d,k=k,s=s,kiyi=ky_,U=np.where(deniz&(ky_<150),U,0),yuk=deniz&(ky_<150)&(U>.6),tat=tat,agiz=yakin(agiz_kaydir(deniz),150,deniz))
DAR={'kolponomos':20,'desmostylus':30,'deniz-inegi':20,'deniz-tembeli':35};DARP=float(os.environ.get('DARP','.1'));DPAY={}   # DPAY: şerit payı farklı olan tür
def alan(t,u,m):
    """bin km2; dik kıyıda kareden dar sığ şerit, karenin DARP payı sayılır"""
    return float((A*np.where((t in DAR)&(O[u]['d']>DAR.get(t,0)),DPAY.get(t,DARP),1))[m].sum())
def turler(o,faz=1):
    dn,d,k,s,c=(o[x] for x in('deniz','d','k','s','kiyi'));p=lambda a,x,y:(a>=x)&(a<=y)
    sig=lambda l:(d<=l)|(c<=9)                                    # sığ şerit her kıyıda var, kareden dar olsa da
    yk=yakin(o['yuk'],150,dn);ag=o['agiz']
    M={
     'avci-mors':dn&(d<=200)&p(k,-3,10)&(s<=16),'kolponomos':dn&sig(DAR['kolponomos'])&p(k,1,14),
     'desmostylus':dn&sig(30)&p(k,4,17),'suzgecli-balina':dn&(d<=200)&p(k,0,15)&(s<=20),
     'uzun-boyunlu-fok':yk&(d<=200)&p(k,12,28),'deniz-tembeli':yk&sig(20 if faz<3 else 35)&(k>=17),
     'deniz-inegi':dn&sig(20)&(k>=18)&(s<=36),'mors-disli-yunus':dn&(d<=60)&(k>=16)&(s<=33),
     'uzun-burunlu-yunus':dn&(d<=200)&p(k,9,27)&(s<=34),'dev-mersin':ag&(d<=100)&p(k,-3,17),
     'disli-avci-balina':dn&(d>200)&(k>=8),'dev-kopekbaligi':dn&(d>50)&(k>=12),
     'suzgecli-kis':dn&(d<=1000)&p(k,17,24),      # süzgeçli balinanın kışlağı, Faz 2'den başlayarak (sahibin kararı)
     'B-hamsi':(yk&(d<=500)&p(k,10,27)),'B-ringa':dn&(d<=300)&p(k,-3,10)&(s<=16),
     'B-orkinos':dn&(d>200)&(s>=20),'B-gocer':ag&p(k,-3,16)}
    M['ic-balina'],M['ic-kis']=M['suzgecli-balina'],M['suzgecli-kis']
    return {t:m if t in TATLI else m&~o['tat'] for t,m in M.items()}
# başlangıç yöresi (batı, doğu, güney, kuzey; içindeki en büyük uygun parça), aşabildiği elverişsiz su (km). İkisi de VARSAYIM
BT,GB,IC,OK=(-52,-30,40,66),(-46,-28,-3,28),(-24,16,14,44),(-52,54,-9,40)
BAS={'avci-mors':(BT,300),'kolponomos':(BT,100),'desmostylus':(BT,150),'suzgecli-balina':(BT,600),'uzun-boyunlu-fok':(GB,300),
 'deniz-tembeli':(GB,75),'deniz-inegi':((14,40,-3,40),300),'mors-disli-yunus':(GB,150),'uzun-burunlu-yunus':(IC,300),'dev-mersin':(IC,300),
 'disli-avci-balina':(OK,2000),'dev-kopekbaligi':(OK,2000),'B-hamsi':(GB,600),'B-ringa':(BT,600),'B-orkinos':(OK,2000),'B-gocer':(IC,300),'ic-balina':(IC,600)}
def ara(faz,O,ici,sl):
    """İki uç arasında bir düzey: kıyı bir anda değil adım adım çekilir, kıyı hayvanı onunla kayar"""
    a,b=O['ilik'],O['serin'];s0,s1=UC[faz]['ilik'][1],UC[faz]['serin'][1];w=(s0-sl)/(s0-s1);d=a['d']+sl-s0;dn=a['deniz']&(d>0);tat=np.zeros(sh,bool)
    if sl<-45:tat=b['tat'];dn=dn&~ici|tat;d=np.where(tat,b['d'],d)
    dn=dn|(b['deniz']&~b['tat']);L,_=nd.label(dn);dn=(L==L[nokta(33,8)])|tat|(L==L[nokta(-1.2,31.4)])   # çekilirken geride kalan su birikintileri deniz değil
    d=np.where(dn,np.maximum(d,1),0);ky_=nd.distance_transform_edt(dn)*8
    return dict(deniz=dn,d=d,k=a['k']+w*(b['k']-a['k']),s=a['s']+w*(b['s']-a['s']),kiyi=ky_,yuk=dn&(ky_<150)&(a['yuk']|b['yuk']),tat=tat,agiz=yakin(agiz_kaydir(dn),150,dn))
def bol(o,kistak):
    """yöre: 1 batı/dış okyanus, 2 iç deniz (güney ağzının kuzeyi, kıstağın doğusu), 3 kuzey ve doğu"""
    dn=o['deniz'].copy();dn[KIS]=0
    dn[(LA>8.2)&(LA<10.6)&(LO>3.5)&(LO<10.5)]=0;L,_=nd.label(dn);ic=L==L[nokta(-1.2,31.4)]
    return ic
if __name__=='__main__':
    faz=int(sys.argv[1]);faz>=11 and (DAR.update(kolponomos=40),DPAY.update(kolponomos=.2))   # kıyı ayısı 40 m'ye dalar (sahibin kararı)
    kis=faz<=3 and 'kapali' not in sys.argv;O={u:ortam(faz,u,kis) for u in('ilik','serin')};T={u:turler(O[u],faz) for u in O};ic=O['serin']['tat'] if O['serin']['tat'].any() else bol(O['serin'],kis);ici=bol(O['ilik'],kis);R={}
    for u,o in O.items():
        q=o['deniz'];print(u,'deniz',round(A[q].sum()),'sığ (<200 m)',round(A[q&(o['d']<=200)].sum()),'<=20 m',round(A[q&(o['d']<=20)].sum()),'yükselen',round(A[o['yuk']].sum()),'ic deniz',round(A[{'serin':ic,'ilik':ici}[u]].sum()),'kıstak bağlı',nd.label(q)[0][nokta(-28.5,31)]>0,'ağız',nd.label(o['agiz'],E8)[1])
        for ad,m in(('batı koyu',(LO>-37)&(LO<-31)&(LA>30)&(LA<33)),('kıstak',KIS),('kıstağın doğusu',(LO>-26)&(LO<-20)&(LA>25)&(LA<31)),('güney ağzı',(LA>9)&(LA<14)&(LO>0)&(LO<7)),('iç kuzey',(LO>-15)&(LO<0)&(LA>38)&(LA<42)),('güneybatı kıyısı',(LO>-43)&(LO<-36)&(LA>5)&(LA<20)),('batı 50K',(LO<-38)&(LA>49)&(LA<51))):
            m=m&q;print('  ',ad,'kış %.0f yaz %.0f derinlik %.0f'%(o['k'][m].mean(),o['s'][m].mean(),np.median(o['d'][m])) if m.any() else 'su yok')
    ON=None if faz==1 else np.load(S+f'deniz_f{faz-1}.npz')
    if faz==6:ON=dict(ON);ON['ilik|ic-balina']=(q:=np.load(S+'deniz_f5.7.npz'))['ilik|suzgecli-balina']&q['ici']   # Faz 5'in balina sınamasından
    if faz<6:BAS.pop('ic-balina',None)
    AR=[x for x in(-20,-44,-70,-95) if x>UC[faz]['serin'][1]+5] if faz>=5 and not os.environ.get('ARASIZ') else []
    for x in AR:O[x]=ara(faz,O,ici,x);T[x]=turler(O[x],faz)
    TUM=[*AR,'serin',*AR[::-1],'ilik']
    for t,(kt,km) in ((t,v) for t,v in BAS.items() if t in os.environ.get('TUR',' '.join(BAS)).split()):   # TUR: yalnız bu türler (sınama)
        g=None if ON is None else ON['ilik|'+t];bas=None if g is None else alan(t,'ilik',g)
        son=None
        for i in range(9*len(TUM)):                               # 9 iklim çevrimi: ara düzeylerden serin uca iniş ve dönüş; yer değişmez olunca durur
            u=TUM[i%len(TUM)];m=T[u][t];L,n=nd.label(m,E8)
            if g is None:
                if not n:break
                kp=nd.sum(A*((LO>kt[0])&(LO<kt[1])&(LA>kt[2])&(LA<kt[3])),L,range(1,n+1));g=L==1+int(np.argmax(kp));bas=alan(t,u,g)
                if kp.max()<=0:g=None;break
            else:
                k=np.unique(L[yakin(yakin(g,30,O[u]['deniz']|g),km,O[u]['deniz'])&m]);g=np.isin(L,k[k>0])
                if t in GOC and faz>1:                # kışın 3500 km'ye kadar göçer; baharda kışlağın 600 km yakınındaki yazlığa da döner
                    dz=O[u]['deniz'];w=T[u][GOC[t]]&yakin(g,3500,dz&(O[u]['k']<=24)&(O[u]['k']>=-1));R[GOC[t],u]=w
                    k=np.unique(L[yakin(w,600,dz)&m]);g|=np.isin(L,k[k>0])
            if t=='kolponomos' and faz>=5:g=g&(LO<18)                # doğu kolu Faz 5'te söndü (sahibin kararı)
            R[t,u]=g
            if u=='ilik':
                if son is not None and (son==g).all():break
                son=g
        if g is None:print(t,'YER YOK');continue
        f=lambda u,x:round(alan(t,u,R[t,u]&x));print('%-20s bas %6d | uygun serin %6d ılık %6d | dolu serin %6d (iç deniz %5d) ılık %6d (iç %5d)'%(t,bas,alan(t,'serin',T['serin'][t]),alan(t,'ilik',T['ilik'][t]),f('serin',True),f('serin',ic),f('ilik',True),f('ilik',ici)))
    for x in AR:del O[x],T[x]
    R={k:v for k,v in R.items() if k[1] in O}
    if faz>1:
        for ks,u in((ks,u) for ks in GOC.values() for u in O if (ks,u) in R and ('dev-kopekbaligi',u) in R):
            w=R[ks,u];x=O[u];i={'serin':ic,'ilik':ici}[u];print(u,ks,'kışlak',round(A[w].sum()),'iç denizde',round(A[w&i].sum()),*(f'{t} ile ortak {A[w&R[t,u]].sum():.0f}' for t in('disli-avci-balina','dev-kopekbaligi','uzun-burunlu-yunus')))
    if faz>1:
        for u in O:
            a,b=R['deniz-tembeli',u],R['deniz-inegi',u];print(u,'tembel',round(alan('deniz-tembeli',u,a)),'ineksiz',round(alan('deniz-tembeli',u,a&~b)))
    for u in O:
        m=O[u]['deniz']&~O[u]['tat']&(O[u]['d']<=200)&(O[u]['k']>=12);print(u,'köpekbalığının ılık sığ yavru sahası',round(A[m].sum()),'iç denizde',round(A[m&(ic if u=='serin' else ici)].sum()))
    for t in('deniz-tembeli','kolponomos'):
        a,b=R[t,'serin'],R[t,'ilik'];q=nd.distance_transform_edt(~a)*ky;b.any() and print(t,'ılık uçtaki yerin serin uçtakine uzaklığı km: ortanca %.0f en çok %.0f'%(np.median(q[b]) if b.any() else 0,q[b].max() if b.any() else 0))
    np.savez_compressed(S+f'deniz_f{faz}{"" if kis or faz>3 else "_kapali"}{os.environ.get("OKY","")}.npz',**{f'{u}|{t}':g for (t,u),g in R.items()},**{f'{u}|u|{t}':m for u in T for t,m in T[u].items()},**{f'{u}_{x}':O[u][x] for u in O for x in('deniz','d','k','s','yuk','agiz','tat')},ic=ic,ici=ici)
