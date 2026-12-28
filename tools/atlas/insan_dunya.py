"""İnsanın dünyası, 10 km ızgara, bütün atlas: FAZ=17 python3 insan_dunya.py. Önce dönem 16 (insan_donem.py, insan_kapi.py) ve f17 yayılımı.
Durumlar: ılık çağ, buzul (son buzul, sığ), bugün (0 m). Dönem boyunca sırayla: ılık, buzul, ılık, buzul, bugün.
Yaşanır yer: beslenme yoğunluğu >= ENDUS (0,01/km2), en soğuk ay >= SOGUK, tatlı su (dere, qk >= 0,05 m3/s) SU_KM içinde ya da kurak ay <= 4 ya da kışın kar (ateşle eritilir); kışın üç ay bitki durursa bitki payı sıfıra iner (insan_besin'in tabanı burada geçersiz), buzul değil. Geçiş: yaşanır yerden en çok ADIM km; açık deniz en çok DENIZ km (0: karadan).
GECICI (mm): geçerken, en yağışlı ayı bu kadar yağan yerin ve yılın bir bölümünde akan derenin (qo >= 0,05) suyu da sayılır; yerleşmeye yetmez. Besin: insan_besin (KOK katı), ormanda ORMAN payı, ölen otoburun ET payı, beden KUTLE. Yırtıcı ölümü GECE_C, GUN_C ile. DENE=16: ata kuralıyla, dönem 16'nın yerinde sayı denetimi. GERCEK=1: soğukta (en soğuk ay 0 °C altı) yoğunluk Binford'un avcı toplayıcılarından (339 topluluk, CRAN binford 0.1.0; balık payı %35 altı olanların ortancası, -35'te av payı %50 üstü olanlar): BIN. Av da sınırlar: yıllık av ölümünün yenebilir yarısının AVP payı, kişi başı 2200 kcal'ın %70'i. SOGUK o zaman -37 (Yukagir, kayıtlı en soğuk topluluk). BINK: eğrinin katı. K0: model yoğunluğunu 0,12/km2 ortancaya indiren kat.
Deniz ürünleri ve tarım yok. Hepsi VARSAYIM; çıktı insan/dunya<FAZ><EK>.npz."""
import os,sys,json,numpy as np;Y0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Y0);from scipy import ndimage as nd
import insan_besin as be,insan_yirtici as yi
v=lambda k,d:float(os.environ.get(k,d));S=os.environ['ATLAS_GECICI']+'/';F=int(v('FAZ',17));EK=os.environ.get('EK_AD','');E8=np.ones((3,3));KF=(v('KUTLE',62)/36)**-.75;DEN=int(v('DENE',0));GR=v('GERCEK',0);K0=.273;BIN=([-35,-25,-15,-5,0],[.0045,.0093,.0264,.0581,.12]);PF=DEN or F
yi.PAY['A'].update({'15-G':.03,'14-D':.03,'15-E':.002,'15-F':.01,'14-G':.006})
for k in yi.PAY['A']:yi.PAY['A'][k]*=yi.GECE.get(k,.5)*v('GECE_C',.25)+(1-yi.GECE.get(k,.5))*v('GUN_C',.4)
X=np.load(S+'insan_sabit.npz');ay=be.ayarla();dt=nd.distance_transform_edt
def oku(kl,on):
    e=np.load(S+f'f{PF}_{kl}/ortam.npz');M=np.load(S+f'f{PF}_{kl}/maske3.npz');Y=np.load(S+f'f{PF}_yayilim.npz');sh=M['A'].shape;c=lambda x:x[...,1::3,1::3][...,:sh[0],:sh[1]]
    la,lo=M['lat'],M['lon'];km=abs(la[0]-la[1])*111.195;kara=M['kara'].astype(bool);P,T=c(e['P']).astype(np.float32),c(e['T']).astype(np.float32);bi,ku=c(e['biom']),c(e['kurak']);dq=X['dq'];D_=np.load(S+'insan/dunya/dere_'+{'ilik':'f12_ilik','bugun':'f12_bugun','serin':'f10_serin'}[kl]+'.npz') if PF==17 else np.load(S+'insan/dunya/dere_'+('f12_ilik' if kl=='ilik' else 'f12_serin')+'.npz');su=(dq>=.5)|(e['gol']>0)|(D_['qk']>=.05);kf=abs(e['lat'][0]-e['lat'][1])*111.195
    d=c(dt(~su)*kf);r=be.yog(P,T,bi,ku,d<2,ay,rakip=.25,kok=.15*v('KOK',1.5));al=M['A']*1000;or_=np.isin(bi,(1,4))
    a=np.nan_to_num(r['A'])*np.clip(r['ya']/.05,0,1)*np.where(or_,v('ORMAN',.5),1)*KF;et=M['BM']*.05*v('ET',.15)*1500/(1400*365)*KF*np.where(or_,.3,1);y=a+et
    Tk=c(e['Tk'])
    if GR:y=np.where(Tk<0,np.minimum(np.interp(Tk,*BIN)*v('BINK',1),a*K0+M['BM']*.05*v('AVP',.4)*1500/(2200*365*.7))/K0,y)
    gsu=kara&((c(dt(~(su|(D_['qo']>=.05)))*kf)<=v('SU_KM',20))|(P.max(0)>=v('GECICI',1e9)));kar_=(Tk<0)&(P.sum(0)>=150);uy=kara&(Tk>=v('SOGUK',-10))&((d<=v('SU_KM',20))|(ku<=4)|kar_)&(y>=v('ENDUS',.01))&(c(e['biom'])!=0)
    m0=sum(p*np.unpackbits(Y[on+n])[:sh[0]*sh[1]].reshape(sh).astype(np.float32) for n,p in yi.PAY['A'].items() if on+n in Y.files);C=None
    return dict(la=la,lo=lo,km=km,kara=kara,uy=uy,y=y,al=al,m0=m0,et=et,bi=bi,Tk=Tk,d=d,ku=ku,kar=kar_,gsu=gsu&(Tk>=v('SOGUK',-10)) if v('GECICI',1e9)<1e8 else uy)
def nuf(q,m):
    K=q['al']*q['y']*m;N=yi.denge(K,np.maximum(q['m0']-yi.TABAN,0),yi.artis(ilk=v('ILK',18.9),ara=v('ARA',3.80)),yil=2000);return N
def yuru(q,m,den):
    """m'den ulaşılan yaşanır yer: kara köprüleri ADIM/2 ile, deniz DENIZ/2 ile genişletilerek"""
    g=q['kara']&(dt(~(q['uy']|q['gsu']))*q['km']<=v('ADIM',100)/2);h=(g if not den else g|(~q['kara']&(dt(~g)*q['km']<=den/2+.1)));s=m&g
    if not s.any():s=nd.binary_dilation(m,E8,iterations=3)&g
    L,_=nd.label(h,E8);k=np.unique(L[s]);k=k[k>0];return np.isin(L,k)&q['uy']
if DEN:DU={'ilik':oku('ilik','i_'),'serin':oku('serin','c_')}
else:DU={'ilik':oku('ilik','i_'),'serin':oku('serin','c_'),'bugun':oku('bugun','n_')}
q=DU['ilik'];la,lo=q['la'],q['lo'];LO,LA=np.meshgrid(lo,la);bas=np.zeros(LO.shape,bool)
def koy(f,k,kr=None):
    Z=np.load(S+f'insan/{f}.npz');x,y=(Z['lat'],Z['lon']) if 'lat' in Z.files else (Z['la'],Z['lo']);a=Z[k]&(Z[kr] if kr else True);i=np.abs(x[:,None]-la).argmin(0);j=np.abs(y[:,None]-lo).argmin(0);ok=(np.abs(x[i]-la)<.06)[:,None]&(np.abs(y[j]-lo)<.06)[None];return a[np.ix_(i,j)]&ok
B={'ilik':koy('d16','i_A')|koy('kapi16_kurk','b_','kar'),'serin':koy('d16','c_A')|koy('kapi16_kurk','b_ac','kar')};bas=B['ilik']
if DEN:
    for u,q in DU.items():
        m=B[u]&q['kara'];N=nuf(q,m);kar=koy('kapi16_kurk','b_' if u=='ilik' else 'b_ac','kar');print('denetim',u,'ev bin',round(float(N[m&~kar].sum())),'karşı',round(float(N[m&kar].sum())),'alan',round(float(q['al'][m].sum())))
    sys.exit()
def bolge(q):
    M=np.load(S+'f12_yayilim.npz')['gn'];return {'büyük kıta':M==1,'karşı kıta':M==2,'ada (KB)':M==3,'kıstak':M==4,'ara ada':M==5,'öbür':M==0}
BO=bolge(q);R={}
for den in [float(x) for x in os.environ.get('DENIZ','0,30,100').split(',')]:
    m=bas;iz=[]
    for k in('ilik','serin','ilik','serin','bugun'):
        q=DU[k]
        if iz:m=nd.binary_dilation(m,E8,iterations=2)
        m=yuru(q,m,den);iz.append((k,round(float(q['al'][m].sum()))))
    print('deniz',den,'alan bin km2',iz)
    for k in('bugun','serin'):
        q=DU[k];mm=yuru(q,m,den) if k!='bugun' else m;N=nuf(q,mm);t=q['al'];R[den,k]=(mm,N);print('  ',k,'yaşanan',round(float(t[mm].sum())),'/ yaşanır',round(float(t[q['uy']].sum())),'/ kara',round(float(t[q['kara']].sum())),'nüfus bin',round(float(N.sum())),'yoğunluk/km2',round(float(N.sum()/t[mm].sum()),2),'et payı %',round(100*float((q['et']*t*mm).sum()/(q['y']*t*mm).sum())))
        print('     ',{b:(round(float(t[mm&w].sum())),round(float(N[w].sum()))) for b,w in BO.items()})
        z=N/np.maximum(t,1e-9);print('      yoğunluk ortancası (yaşanan alan)',round(float(np.median(z[mm])),3),'biyom başına bin',{int(b):round(float(N[q['bi']==b].sum())) for b in np.unique(q['bi'][mm])})
        ek=q['kara']&~mm;print('      boş kara: soğuk',round(float(t[ek&(q['Tk']<v('SOGUK',-10))].sum())),'yiyeceği az',round(float(t[ek&(q['y']<v('ENDUS',.01))&(q['Tk']>=v('SOGUK',-10))].sum())),'susuz',round(float(t[ek&(q['d']>v('SU_KM',20))&(q['ku']>4)&~q['kar']&(q['Tk']>=v('SOGUK',-10))].sum())),'yaşanır ama ulaşılmayan',round(float(t[q['uy']&~mm].sum())))
den=v('SECIM',30);np.savez_compressed(S+f'insan/dunya{F}{EK}.npz',la=la,lo=lo,**{f'{k}_{a}':x for k in('bugun','serin') for a,x in zip(('yer','N'),R[den,k])},uy_bugun=DU['bugun']['uy'],uy_serin=DU['serin']['uy'],kara=DU['bugun']['kara'],al=DU['bugun']['al'],Tk=DU['bugun']['Tk'],bi=DU['bugun']['bi'],buz_kara=DU['serin']['kara'],serin_Tk=DU['serin']['Tk'],ulasilmaz=DU['bugun']['uy']&~R[den,'bugun'][0])
