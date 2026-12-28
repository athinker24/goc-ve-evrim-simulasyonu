"""Faz 1 yayılımı: iki iklim ucu 9 kez değişir; tür, uygun parçaya karadan en çok sıçrama uzaklığı kadar boşlukla geçer.
Sıçrama (km, kilitli) D-skorundan: 0-3 30, 4-6 75, 7-9 150, 10+ 300. Faz 1 başlangıcı: türün iki uçta da uygun kalan en büyük parçası; sonraki fazlar önceki fazın sonundan başlar.
Boğazı geçen topluluklar EK içinde. Ortam değişkeni FAZ (yoksa 1).
Faz 12 ve 17 son buzuldan bugünkü atlasa (f<N>_bugun) bir adımla biter; npz'de n_/kn_, json'da n. Faz 13 bugünkü yerlerden başlar.
Faz 5'ten başlayarak ada ve güney kapısı da serin uçta kara olabilir: bütün türler tek alanda yayılır, Stegodon'un üç topluluğu tek tür sayılır.
Faz 4'ten başlayarak Köprü Kıstağı kara (yurt kodu 4): iki kıtanın türleri ikisinde de yayılabilir. Pachycrocuta, avının yaşadığı çölü 300 km'ye kadar aşar."""
import os,json,sys,numpy as np
from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';SP=json.load(open(os.environ['TUR_REPO']+'/data/species.json'))
FAZ=int(os.environ.get('FAZ','1'));F=f'f{FAZ}_';I,C=(np.load(S+F+a+'/maske3.npz') for a in('ilik','serin'))
ON=np.load(S+f'f{FAZ-1}_yayilim.npz') if FAZ>1 else None
if FAZ==13: # gelecek bugünkü yerlerden başlar
    ON={**{k:ON[k] for k in ON.files if k[:2] not in('c_','n_','kc','kn')},**{k.replace('n_','c_',1):ON[k] for k in ON.files if k[:2] in('n_','kn')}};ON=type('Y',(dict,),dict(files=property(list)))(ON)
EK={} if FAZ==1 else {'15-primat-gece@ara':('15-primat-gece',5)} if FAZ>4 else {'stegodon@gb':('stegodon',2),'stegodon@ara':('stegodon',5),'15-primat-gece@ara':('15-primat-gece',5)}
A=I['A']*1000;LO,LA=np.meshgrid(I['lon'],I['lat']);px=(I['lat'][0]-I['lat'][1])*111.2;E8=np.ones((3,3));yan=C['yan']
SP['synthetoceras']=dict(ad='Soğuk orman Synthetoceras\'ı',kademe='buyuk-otobur',kutle_kg=[300,400],nesil_yil=7,koken_bolge=1,ilk_faz=0,d_skor=6,e_skor=6)
SP['ada-kaplumbagasi']=dict(ad='Boynuzlu kara kaplumbağası',kademe='surungen-otobur',kutle_kg=[120,180],nesil_yil=25,koken_bolge='ara',ilk_faz=0,d_skor=1,e_skor=4)
SP['ada-yilani']=dict(ad='Boğucu ada yılanı',kademe='surungen',kutle_kg=[15,25],nesil_yil=6,koken_bolge='ara',ilk_faz=0,d_skor=1,e_skor=4)
# VARSAYIM, sahibin kararı (24 Aralık): sekiz tür soğuk dönemleri buzul sığınağında atlatır. Sığınak, hesabın yetersiz kaldığı fazdan
# bir önceki fazın serin yeridir; o fazdan başlayarak serin uca eklenir. json'da c sığınakla, cd sığınaksız.
SIG={'hexaprotodon-b7':(9,'c_',''),'dev-nehir-timsahi':(9,'c_',''),'euceratherium':(10,'c_',''),'13-C':(10,'c_',''),'hyaenodon':(10,'c_',''),
    'dorcatherium':(11,'c_',''),'sivatherium':(11,'kc_','@dogu'),'kolobin-primat':(11,'kc_','@dogu')}
KARSI={'prodolichotis','pelagornis-chilensis','dev-nehir-timsahi'}
yer=lambda t:'ara' if SP[t]['koken_bolge']=='ara' else 'ada' if SP[t]['koken_bolge']==16 else 'gb' if SP[t]['koken_bolge']>=11 or t in KARSI else 'bk'
# yurt: ince ızgarada gerçekten bağlı kara. 1 büyük kıta, 2 güneybatı, 3 ada, 5 güney boğazındaki ara ada, 0 öbür adacıklar
def yurt(ad):
    E=np.load(S+F+f'{ad}/ortam.npz');k,lo,la=(E['kara']&~E['sahan'] if 'sahan' in E.files else E['kara'])|E['gol'],E['lon'],E['lat'];kis=np.ix_((la>29.5)&(la<33),(lo>-31)&(lo<-26));km=np.zeros_like(k);km[kis]=k[kis];k[kis]=False
    L,_=nd.label(k,E8);a=np.bincount(L.ravel(),E['A'].ravel());a[0]=0;o=np.argsort(-a)
    p=lambda x,y:L[np.abs(la-y).argmin(),np.abs(lo-x).argmin()]
    n={o[0]:1,o[1]:2,p(-10.7,31.5):3,p(6.9,9.6):5};print(ad,'bin km2',{v:round(float(a[q]*1000)) for q,v in n.items() if q})
    g=np.zeros(k.shape,np.uint8)
    for q,v in n.items():
        if q:g[L==q]=v
    if FAZ>3:
        for q in range(1,(M_:=nd.label(km,E8))[1]+1): # kıstağın iki kıtaya da değen parçası
            z=M_[0]==q;h=nd.binary_dilation(z,E8);g[z]=4 if (g[h]==1).any() and (g[h]==2).any() else 0
    if 'sahan' in E.files: # açılan taban en yakın karanın yurdunu alır
        ix=nd.distance_transform_edt(g==0,return_distances=False,return_indices=True);g=np.where(E['sahan'],g[tuple(ix)],g)
    return g[1:g.shape[0]//3*3:3,1:g.shape[1]//3*3:3]
gi,gc=yurt('ilik'),yurt('serin');SON=FAZ in(12,17)
if SON:N_,gn=np.load(S+F+'bugun/maske3.npz'),yurt('bugun')
kod={'bk':1,'gb':2,'ada':3,'ara':5};sic=lambda d:30 if d<=3 else 75 if d<=6 else 150 if d<=9 else 300
out={};pay=dict(gi=gi,gc=gc,**(dict(gn=gn) if SON else {}))
kapi=np.hypot((LO-7)*np.cos(np.radians(9.5)),LA-9.5)*111.2<=150
kgt=lambda t:float(np.mean(SP[t]['kutle_kg']));AV={};AVN={}
yrt=lambda t:SP[t]['kademe'].endswith('etobur') and kgt(t)>=21.5
for t,s_t,k in [(t,t,kod[yer(t)]) for t,v in sorted(SP.items(),key=lambda x:yrt(x[0])) if v['ilk_faz']==0 and 'm_'+t in I.files]+[(t,*x) for t,x in EK.items()]:
    v=SP[s_t];alan=(lambda q:q>0) if FAZ>4 else (lambda q:np.isin(q,(1,2,4))) if FAZ>3 and k in(1,2) and '@' not in t else (lambda q,k=k:q==k);Gi,Gc=alan(gi),alan(gc);i,c=I['m_'+s_t]&Gi&I['kara'],C['m_'+s_t]&Gc&C['kara'];it=max(1,round((150 if s_t=='11-E' and FAZ>2 else 75 if s_t=='mangrov-chevrotain' and FAZ>2 else sic(v['d_skor']))*float(os.environ.get('DUY_SIC','1'))/px)) # kıyı boyunca yüzenler: 11-E 150, mangrov geyiği 75 km
    if SON:h=N_['m_'+s_t]&(gn>0)&N_['kara']
    if FAZ>4: # sahibin Faz 5 kararları: ara ada yerlileri evinde kalır, atası oraya yerleşemez; Pachycrocuta adada tutunamaz; Protocyon 11-D'nin kıyı şeridine girmez
        for u_a,x_,G_,z_ in(('ilik',i,gi,I),('serin',c,gc,C),*((('bugun',h,gn,N_),) if SON else ())):
            if t in('ada-kaplumbagasi','ada-yilani','15-primat-gece@ara'):x_&=G_==5
            if t=='15-primat-gece':x_&=G_!=5
            if t=='pachycrocuta':x_&=G_!=3
            if t=='protocyon':x_&=~(z_['m_11-D']&(G_==2))
            if FAZ>5 and t=='pachycrocuta':x_&=G_!=5 # Faz 6 kararları: ara adada da tutunamaz; yer kuşu Protocyon'un yerinden silinir; Plesiogulo söner
            if FAZ>5 and t=='16-C':x_&=~z_['m_protocyon']
            if FAZ>6 and t=='mamut':x_&=LA>=51 # Faz 7 kararı: mamut kuzeyde kalır, güney bozkırı Elasmotherium'un
            if FAZ==6 and t=='plesiogulo':x_[:]=False
            if FAZ>=12 and t=='elasmotherium':x_&=~((LO<5)&(LA<50)) # Faz 12 kararı: güney cebi söndü
            if t=='ada-timsahi': # anakarada çöl ve kurak çalılık dev varanidin
                b_=np.load(S+F+u_a+'/ortam.npz')['biom'];b_=b_[1:b_.shape[0]//3*3:3,1:b_.shape[1]//3*3:3];x_&=~(np.isin(b_,(10,13,14))&(G_!=3))
    cd=c.copy() # sığınaksız serin yer
    if t in SIG and FAZ>=SIG[t][0]:
        z_=np.load(S+f'f{SIG[t][0]-1}_yayilim.npz');c=c|np.unpackbits(z_[SIG[t][1]+t+SIG[t][2]])[:A.size].reshape(A.shape).astype(bool)&(gc>0)&C['kara']
    kus='kus' in v['kademe']
    or_=i&c;base=or_ if A[or_].sum()>1 else (c if A[c].sum()>A[i].sum() else i)
    L,n=nd.label(nd.binary_dilation(base,E8,iterations=2),E8)
    if n==0: out[t]=dict(b=0);continue
    a=np.bincount(np.where(base,L,0).ravel(),A.ravel(),minlength=n+1);a[0]=0;
    if yrt(s_t): # büyük yırtıcı, avının (en az 0,45 katı kütle) en çok bulunduğu parçadan başlar
        q=np.zeros_like(base);[np.logical_or(q,m_,out=q) for x,m_ in AV.items() if yer(x)==yer(s_t) and kgt(x)>=.45*kgt(s_t)];j=np.bincount(np.where(base&q,L,0).ravel(),A.ravel(),minlength=n+1);j[0]=0;a=j if j.any() else a
    o=base&(L==a.argmax());bas=o.copy()
    if ON is not None:
        if 'c_'+t in ON.files and not(FAZ==2 and t in('mangrov-chevrotain','halic-timsahi')):o=np.logical_or.reduce([np.unpackbits(ON['c_'+x])[:A.size].reshape(A.shape).astype(bool) for x in [t]+(['stegodon@gb','stegodon@ara'] if t=='stegodon' and FAZ==5 else [])]);bas=o.copy()
        elif FAZ>5 and t not in EK:out[t]=dict(b=0);continue # önceki fazda sönen geri gelmez
        elif t in EK:o=kapi&(c if (kapi&c).any() else i);bas=o.copy()
    son=[];ilk={}
    for s in range(18):
        m,g=(i,Gi) if s%2==0 else (c,Gc)
        r=nd.binary_dilation(o,E8,iterations=it,mask=None if kus else g|o)&m
        if FAZ>3 and t=='pachycrocuta': # sahibin kararı: avı 12-B'nin yaşadığı karadan 300 km'ye kadar geçer
            r|=nd.binary_dilation(o,E8,iterations=round(300/px),mask=(AV['12-B']&g)|o)&m
        q,_=nd.label(m,E8);ok=np.unique(q[r]);ok=ok[ok>0];r=np.isin(q,ok)&m
        if not r.any(): son.append(0);break
        o=r;son.append(float(A[o].sum()))
        if FAZ>3 and k in(1,2) or FAZ>4:
            for ad,q_ in(('kistak',4),('karsi',3-k),*((('ada',3),('ara',5)) if FAZ>4 else ())):
                if A[o&((gi if s%2==0 else gc)==q_)].sum()>=1:ilk.setdefault(ad,s)
        if s%2==0: oi=o
        else: oc=o
    dur=son[-1]>0
    if SON and dur: # son buzuldan bugüne
        r=nd.binary_dilation(oc,E8,iterations=it,mask=None if kus else (gn>0)|oc)&h
        if t=='pachycrocuta':r|=nd.binary_dilation(oc,E8,iterations=round(300/px),mask=(AVN['12-B']&(gn>0))|oc)&h
        q,_=nd.label(h,E8);ok=np.unique(q[r]);on=np.isin(q,ok[ok>0])&h
    s_=lambda x:float(A[x].sum())
    f=lambda x:(lambda l:np.sort(np.bincount(l[0].ravel(),A.ravel())[1:])[::-1][:3].round().tolist() if l[1] else [])(nd.label(nd.binary_dilation(x,E8),E8))
    out[t]=dict(b=s_(bas),i=s_(oi) if dur else 0,c=s_(oc) if dur else 0,cd=s_(oc&cd) if dur else 0,ui=s_(i),uc=s_(c),ort=s_(i&c),iki=f(oi) if dur else [],serp=f(oc) if dur else [],ilk=ilk,ki={str(q):[round(s_(oi&(gi==q))),round(s_(oc&(gc==q))),round(s_(i&(gi==q))),round(s_(c&(gc==q)))] for q in(1,2,3,4,5)} if dur and FAZ>3 else {},yer=yer(s_t),kg=float(np.mean(v['kutle_kg'])))
    if dur and t==s_t and not yrt(t) and 'kus' not in v['kademe'] and 'etobur' not in v['kademe'] and v['kademe']!='surungen':AV[t]=oc;AVN[t]=on if SON else None
    if dur: pay['i_'+t],pay['c_'+t],pay['b_'+t]=map(np.packbits,(oi,oc,bas))
    if SON and dur:pay['n_'+t]=np.packbits(on);out[t].update(n=s_(on),un=s_(h),kn={str(q):round(s_(on&(gn==q))) for q in(1,2,3,4,5)})
# Faz 10 kararı: kopuk topluluklar ayrı tür. Yayılım soyun bütünüyle yürür, yeri kardeş türler sığınağına yakınlığa göre paylaşır;
# npz'de i_/c_ soyun bütünü, ki_/kc_ kardeşin payı
KD={'sivatherium@dogu':lambda:LO>22,'kolobin-primat@dogu':lambda:LO>22,'huracan@dogu':lambda:LO>22,'boselaphin-b7@dogu':lambda:LO>22,'sarkastodon@guneydogu':lambda:(LO>2.5)&(LA<43.5),
    'uc-parmakli-at@kuzeydogu':lambda:LO>30,'palaeocastor@kuzeydogu':lambda:(LO>34)&(LA>45),'proailurus@dogu':lambda:LO>25,'ada-timsahi@dogu':lambda:((LO>13.5)&(LA>8.5)|(LO>17.6)&(LA>6))&(gc==1),
    '15-primat@bk':lambda:gc==1,'15-primat@ara':lambda:gc==5,'14-F@dogu':lambda:LO>-22,'14-G@dogu':lambda:LO>-22}
if FAZ>10:KD.update({'leptomeryx@dogu':lambda:LO>-7,'16-C@guney':lambda:(LA<28)&(LO>-6.5),'protocyon@guneybati':lambda:(LO<-36)&(gc==2)}) # Faz 11
if FAZ>11:KD.update({'elasmotherium@kuzey':lambda:(LA>56)|(LO<8)&(LA>50),'12-A@ada':lambda:gc==3,'pachyrukhos@ada':lambda:gc==3}) # Faz 12
if FAZ>12:KD.update({'vulpes-alopecoides@bati':lambda:(LA>46.5)&(LA<54.5)&(LO>-19)&(LO<-10.5),'16-C@bati':lambda:LO<-12}) # Dönem 13
u_=lambda q:np.unpackbits(q)[:A.size].reshape(A.shape).astype(bool);kar={}
if FAZ>9:
    for a in dict.fromkeys(x.split('@')[0] for x in KD):
        if 'c_'+a not in pay:continue
        W_=[x for x in KD if x.split('@')[0]==a];oi,oc=u_(pay['i_'+a]),u_(pay['c_'+a]);T_=np.zeros(A.shape,np.uint8)
        eski=ON is not None and 'kc_'+W_[0] in ON.files;kok=u_(ON['c_'+a]) if eski else oc
        T_[kok]=1
        for n_,x in enumerate(W_):T_[u_(ON['kc_'+x]) if eski and 'kc_'+x in ON.files else kok&KD[x]()]=n_+2
        ix=nd.distance_transform_edt(T_==0,return_distances=False,return_indices=True);P_=T_[tuple(ix)]
        for n_,x in enumerate([a]+W_):
            y,z=oi&(P_==n_+1),oc&(P_==n_+1);kar[x]=[round(float(A[q].sum())) for q in(y,z)]
            if n_:pay['ki_'+x],pay['kc_'+x]=np.packbits(y),np.packbits(z)
            if SON:
                z=u_(pay['n_'+a])&(P_==n_+1);kar[x].append(round(float(A[z].sum())))
                if n_:pay['kn_'+x]=np.packbits(z)
        if a in out:out[a]['kardes']={x:kar[x] for x in[a]+W_}
    print('KARDES TURLER ilik/serin',kar)
json.dump(out,open(S+F+'yayilim.json','w'),ensure_ascii=False);np.savez_compressed(S+F+'yayilim.npz',sh=np.array(A.shape),**pay)
if __name__=='__main__':
    print('%-22s yer   kg | baslangic | ilik tuttu/uygun | serin tuttu/uygun | ortak'%'')
    for t,o in out.items():
        if 'i' in o:print('%-22s %-4s %6.0f | %5.0f | %5.0f/%5.0f | %5.0f/%5.0f | %5.0f'%(t,o['yer'],o['kg'],o['b'],o['i'],o['ui'],o['c'],o['uc'],o['ort']),o['iki'][:3])
        else:print(t,'YERSIZ')
    if FAZ>4:
        W={1:'büyük kıta',2:'güneybatı',3:'ada',4:'kıstak',5:'ara ada'};es=lambda t:{q for q in W if 'c_'+t in ON.files and A[np.unpackbits(ON['c_'+t])[:A.size].reshape(A.shape).astype(bool)&(gc==q)].sum()>=1}
        print('YENI YER: tür, yurdu, yer: ılık/serin tuttuğu, ılık/serin uygun')
        for t,o in out.items():
            e_=es(t)|(es('stegodon@gb')|es('stegodon@ara') if t=='stegodon' and FAZ==5 else set())
            for q in W:
                if o.get('ki') and q not in e_ and max(o['ki'][str(q)][:2])>=1:print('  %-22s'%t,o['yer'],W[q],o['ki'][str(q)],o.get('ilk'))
    if FAZ==4:
        print('KISTAK: tür, yurdu, kıstağa ve karşıya ilk vardığı yarım dönem; karşıda ılık/serin tuttuğu, ılık/serin uygun; kıstakta aynı dördü')
        for t,o in out.items():
            if o.get('ilk'):print('  %-22s'%t,o['yer'],o['ilk'],o['ki'][str({'bk':2,'gb':1}[o['yer']])],o['ki']['4'])
