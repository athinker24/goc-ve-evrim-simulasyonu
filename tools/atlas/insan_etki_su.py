"""İnsanın deniz, göl ve kuş türlerine etkisi: python3 insan_etki_su.py [av katı] [çıktı]. Kara hayvanları insan_etki.py'de; burası onun saymadığı 44 tür.
Kıyı ve göl insanı: yoğunluk Binford'un balığa dayanan (balık payı %35 ve üstü) topluluklarının ortancası, en soğuk aya göre (KB); 30 km içinde insan yaşıyorsa. Av ölümü h = r*(yöre) x H/0,12 x YP x s; kalan 1 - h/r.
YP .5: kıyı insanının besininin çoğu balık ve kabuklu. s: türün ele geçme kolaylığı. Üçü gerçek olaya oturtuldu: Chendytes (uçamayan deniz ördeği, r~.4, 8 bin yılda söndü: s=1), foklar (dayandı: s<=.27), Steller deniz ineği (insan olan kıyılarda silindi: s>=.09). Öbür s ve r'ler VARSAYIM. Tekne yok: açık deniz hayvanına s=0, sahanlık balinasına .01 (karaya vuran)."""
import os,sys,json,numpy as np;from scipy import ndimage as nd
import insan_etki as e
S=e.S;T={t['id']:t for t in json.load(open(os.environ['ATLAS_REPO']+'/data/tur.json'))['turler']}
KB=([-30,-15,-5,5,15,30],[.011,.048,.134,.588,.214,.395]);YP=.5
# kimlik: (r, s, deniz dosyası adı ya da None)
D={'avci-mors':(.12,.2,'avci-mors'),'kiyi-ayisi':(.15,.3,'kolponomos'),'desmostylus':(.06,.2,'desmostylus'),'uzun-boyunlu-fok':(.12,.2,'uzun-boyunlu-fok'),'deniz-tembeli':(.1,.1,'deniz-tembeli'),'deniz-inegi':(.03,.15,'deniz-inegi'),
'bati-balinasi':(.04,.01,'suzgecli-balina'),'dogu-balinasi':(.04,.01,'suzgecli-balina'),'aci-su-balinasi':(.04,.01,'ic-balina'),'mors-disli-yunus':(.04,.02,'mors-disli-yunus'),'uzun-burunlu-yunus':(.04,.02,'uzun-burunlu-yunus'),'dev-mersin':(.06,.1,'dev-mersin'),'disli-avci-balina':(.04,0,'disli-avci-balina'),'dev-kopekbaligi':(.05,0,'dev-kopekbaligi'),
'kiyi-ahtapotu':(2.,1,'Y'),'dev-ahtapot':(1.,0,'Y'),'yelkenli-ahtapot':(2.,0,'Y'),'duz-kabuklu':(.2,0,'Y'),'sarmal-kabuklu':(.1,.05,'Y'),'dev-kaplumbaga':(.05,.05,'Y'),'kutuk-zambagi':(1.,0,'Y'),'suzgecli-zirhli':(.5,0,'Y'),'deniz-akrebi':(.3,.3,'Y')}
GO={'yuzen-flamingo':(.1,.3),'keseli-su-avcisi':(.45,.5),'ucamayan-dalgic':(.4,1),'boynuz-kaplumbaga':(.05,.3),'dev-semender':(.15,.3),'dev-kugu':(.25,.3)}
KU={'11-E':(.25,1,0),'pelagornis-b1':(.06,.15,0),'pelagornis-chilensis':(.06,.15,0),'13-F':(.15,.1,0),'b5-step-kusu':(.2,.3,.5),'dev-kuzgun':(.3,.1,.33),'b1-kucuk-kus':(1.,0,0),'leptoptilos':(.15,.2,0),'dev-eagle-owl':(.2,.1,.5),'pithecophaga':(.08,.1,.5),'14-G':(.08,.1,.5),'14-G-dogu':(.12,.1,.5),'boynuzgaga':(.08,.15,0),'14-F':(.12,.15,0),'14-F-dogu':(.12,.15,0)} # r, s, sayılan ava bağlı pay
KIYIKUS={'11-E','pelagornis-b1','pelagornis-chilensis','13-F'}
SEYYAH={'avci-mors','uzun-boyunlu-fok','dev-kaplumbaga'} # karaya gelir: yerinin açığı da en yakın kıyının insanını görür
lon=np.arange(-52,54,.08);lat=np.arange(74,-9,-.08);LO,LA=np.meshgrid(lon,lat);DA=(.08*111.19)**2*np.cos(np.radians(LA)) # km2
def insan(Z,b,u,Q):
    """kara ızgarasında kıyı insanının r* ile çarpılmış av baskısı (s=1, YP içinde), insan yoksa 0"""
    TK=Z['Tk' if u=='n' else 'serin_Tk'];k=e.D[u]['kara']>0;yer=Z[b+'_yer'];yk=nd.distance_transform_edt(~yer)*10.3<=30
    G=np.where(e.Y['gn' if u=='n' else 'gc']==0,e.Y['gn'],e.Y['gn' if u=='n' else 'gc']);bas=np.where((G==1)&(e.LA<24)&(e.LO>4),e.rs(.18),np.where((G==2)|(G==5),e.rs(.35),e.rs(.8)))
    return k,np.where(k&yk,Q*bas*np.interp(TK,*KB)/.12*YP,0.)
def yog(t):
    m=T[t]['kg'];ot=t in('desmostylus','deniz-tembeli','deniz-inegi')
    return .02 if 'balinasi' in t else (7.7 if ot else .26)*(m/11)**-.75
def kos(dos='dunya17_g.npz',Q=1.):
    Z=np.load(S+'insan/'+dos);R={};M=np.load(S+'sig17/deniz_f17.npz');KR,kal=e.kos(dos,Q=Q,ver=True)
    for u,b,U in(('n','bugun','ilik'),('c','serin','serin')):
        k,h=insan(Z,b,u,Q);la,lo=e.LA[:,0],e.LO[0];dy,(iy,ix)=nd.distance_transform_edt(~k,return_indices=True)
        fi=np.clip(np.round((LA-la[0])/(la[1]-la[0])).astype(int),0,len(la)-1);fj=np.clip(np.round((LO-lo[0])/(lo[1]-lo[0])).astype(int),0,len(lo)-1);hd=h[iy[fi,fj],ix[fi,fj]];uz=dy[fi,fj]*10.3
        for t,(r,s,f) in D.items():
            q=M[f'{U}|{f}'] if f!='Y' else np.load(S+f'sig17/deniz_yeni_{t}_17.npz')[U+'17'];q=q>0
            if t=='bati-balinasi':q=q&(LO<0)
            if t=='dogu-balinasi':q=q&(LO>=0)
            hh=hd*s*(1 if t in SEYYAH else (uz<=12));n=DA*q*yog(t);R.setdefault(t,{})[u]=(float((DA*q).sum()/1e3),float(n.sum()),float((n*np.clip(1-hh/r,0,1)).sum()))
        for t,(r,s,p) in KU.items():
            a=t.replace('-dogu','@dogu');q=e.g(('k' if '@' in a else '')+u+'_'+a)
            if '@' not in a:
                for kk in e.ks:
                    if kk==a+'@dogu':q=q&~e.g('k'+u+'_'+kk)
            A=e.D[u]['A']*1e6;H=Z[b+'_N']/np.maximum(e.D[u]['A']*1e3,1e-9)*.273;G=e.Y['gn'];bas=np.where((G==1)&(e.LA<24)&(e.LO>4),e.rs(.18),np.where((G==2)|(G==5),e.rs(.35),e.rs(.8)))
            hh=(h if t in KIYIKUS else Q*bas*H/.12)*s;av=1.
            if p:
                W=T[t]['kg'];L=[x for x in kal if ':' not in x and kal[x][1] is not None and not e.et(x) and (e.kg(x)>=44 if t=='dev-kuzgun' else .1*W<=e.kg(x)<=4*W)];top=sum(kal[x][0]*1. for x in L);av=np.where(top>0,sum(kal[x][0]*kal[x][1] for x in L)/np.maximum(top,1),1.);av=1-p+p*av
            m=T[t]['kg'];n=A*q*.26*(1 if m<11 else (m/11)**-.75);R.setdefault(t,{})[u]=(float((A*q).sum()/1e3),float(n.sum()),float((n*np.clip(1-hh/r,0,1)*av).sum()))
        if u=='n':
            for t,(r,s) in GO.items():
                o=[]
                for x,y in T[t]['goller']:
                    i,j=np.abs(la-y).argmin(),np.abs(lo-x).argmin();w=(slice(max(i-4,0),i+5),slice(max(j-4,0),j+5));o.append(h[w].max())
                hh=np.array(o)*s;f=float(np.clip(1-hh/r,0,1).mean());a=T[t]['alanlar'][-1];R[t]={'n':(a,1.,f)};R[t]['not']=[round(float((np.array(o)==0).mean()),2)]
    return R
if __name__=='__main__':
    Q=float(sys.argv[1]) if len(sys.argv)>1 else 1.;R=kos(Q=Q);O={}
    for t,v in R.items():
        w={k:x for k,x in v.items() if k!='not'};u=min(w,key=lambda k:w[k][2]);O[t]=dict(ad=T[t]['ad'],alan=[round(x[0],1) for x in w.values()],once=min(x[1] for x in w.values()),sonra=min(x[2] for x in w.values()),pay=round(min(x[2]/max(x[1],1e-9) for x in w.values()),3))
        print(f"{t:22s} {T[t]['ad'][:30]:30s} atlas {T[t]['alanlar'][-2:]} bizde {O[t]['alan']} önce {O[t]['once']:12.0f} sonra {O[t]['sonra']:12.0f} pay {O[t]['pay']} {v.get('not','')}")
    if len(sys.argv)>2:json.dump(O,open(sys.argv[2],'w'),ensure_ascii=False)
