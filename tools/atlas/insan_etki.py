"""KULLANILMIYOR (sahibinin kararı: insan çağında hiçbir tür sönmedi, insan-48). İnsanın kara hayvanlarına etkisi: python3 insan_etki.py. Önce GECICI=50 insan_dunya.py (ana ve EK_AD=_s20). Hiçbir hayvan kaydını değiştirmez, yalnız hesaplar.
Her 10 km gözde: av ölümü h = r*(yöre) x insan yoğunluğu/0,12 x s; üreme r = 1,5 W^-0,36 (Caughley ve Krebs 1983). h >= r ise orada kalmaz, değilse K(1 - h/r).
r*: Yeryüzü'nde 44 kg üstü kaybın payından (p): ağırlıklar 44 ile 7000 kg arasında üstel eşit dağılmış sayılırsa yok olan en hafifin r'si. ev p .18 (Afrika; kaynaklar .05 ile .21), karşı kıta .35 (Avrasya), kuzey ve ada .80 (Amerikalar, Avustralya). VARSAYIM: atanın yaşadığı yer o kıtaya benzer.
İnsan yoğunluğu: insan_dunya sayısı ortancası 0,12/km2 olacak biçimde ölçeklenir. Birey: faz_denetim.py'nin ölçüsü. Yırtıcı ve leşçi: avının kalan payı kadar. Sonuç iki uçtan (bugün, son buzul) küçüğü."""
import os,sys,json,numpy as np;from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';SP=json.load(open(os.environ['TUR_REPO']+'/data/species.json'))
SP['synthetoceras']=dict(ad='Synthetoceras',kademe='buyuk-otobur',kutle_kg=[300,400]);SP['ada-kaplumbagasi']=dict(ad='Ada kaplumbağası',kademe='surungen-otobur',kutle_kg=[120,180]);SP['ada-yilani']=dict(ad='Ada yılanı',kademe='surungen',kutle_kg=[15,25])
Y=np.load(S+'f17_yayilim.npz');O=json.load(open(S+'f17_yayilim.json'));sh=tuple(Y['sh']);g=lambda k:np.unpackbits(Y[k])[:sh[0]*sh[1]].reshape(sh).astype(bool)
ts=[t for t in O if 'n_'+t in Y.files];ks=[k[3:] for k in Y.files if k.startswith('kn_')];kg=lambda t:float(np.mean(SP[t.split('@')[0]]['kutle_kg']));kd=lambda t:SP[t.split('@')[0]]['kademe'];rs=lambda p:1.5*(7000*np.exp(-p*np.log(7000/44)))**-.36
UCMAZ=('bathornis','15-F','16-C');LES=('gyps-melitensis',);YERDE=('paradolichopithecus','13-primat','15-primat')
et=lambda t:'etobur' in kd(t)
def r_s(t):
    W=kg(t);r=1.5*W**-.36;k=kd(t)
    if 'primat' in k:return .2*r,(1. if t.split('@')[0] in YERDE else .25) # yünlü maymun 0,14 (Robinson ve Redford)
    if t=='ada-kaplumbagasi':return .05,1.
    if k=='surungen':return .5*r,.25
    return r,1.
D={u:np.load(S+f) for u,f in(('n','f17_bugun/maske3.npz'),('c','f17_serin/maske3.npz'))};LO,LA=np.meshgrid(D['n']['lon'],D['n']['lat'])
def birey(t,u,q):
    m=kg(t);A=D[u]['A']*1e3;BB=D[u]['BM']*A*1e3
    if m<21.5 or 'primat' in kd(t):return A*1e3*(.26 if et(t) else 7.7*(m/11)**-.75)*q
    return BB*.6*.009/m*(3 if kd(t)=='surungen' else 1)*q if et(t) or kd(t)=='surungen' else BB*.1/m*q
AVT=([-25,-15,-5,0],[68/35,74.5/35,45/35,1.]) # soğukta besinin av payı / genel ortanca (Binford)
def kos(dos,Q=1.,P=(.18,.35,.8),ver=False):
    Z=np.load(S+'insan/'+dos);R={};kal_={}
    for u,b in(('n','bugun'),('c','serin')):
        al=np.maximum(D[u]['A']*1e3,1e-9);H=Z[b+'_N']/al;TK=Z['Tk' if u=='n' else 'serin_Tk'] if 'serin_Tk' in Z.files else None;H=H*.273 if TK is not None else H*.12/np.median(H[Z[b+'_yer']]);H=H*(np.interp(TK,*AVT) if TK is not None else 1);H=nd.uniform_filter(H,3);G=Y['gn' if u=='n' else 'gc'];G0=Y['gn'];G=np.where(G==0,G0,G);bas=np.where((G==1)&(LA<24)&(LO>4),rs(P[0]),np.where((G==2)|(G==5),rs(P[1]),rs(P[2])));kal={}
        for t in ts+['k:'+k for k in ks]:
            a=t[2:] if t.startswith('k:') else t;pre='k' if t.startswith('k:') else '';ky=pre+u+'_'+a
            if ky not in Y.files:continue
            q=g(ky);N0=birey(a,u,q);k=kd(a)
            if ('kus' in k and a.split('@')[0] not in UCMAZ) or et(a):kal[t]=(q,N0,None);continue
            r,s=r_s(a);h=Q*bas*H/.12*s;kal[t]=(q,N0,np.clip(1-h/r,0,1))
        for t,(q,N0,f) in list(kal.items()):
            a=t[2:] if t.startswith('k:') else t;b_=a.split('@')[0]
            if et(a) or b_ in LES:
                W=kg(a);av=[x for x in ts if x in kal and kal[x][2] is not None and not et(x) and ((kg(x)>=44) if b_ in LES else (.45*W<=kg(x)<=10*W if W>=21.5 else .1*W<=kg(x)<=3*W))]
                pay=sum(kal[x][0]*kal[x][2] for x in av) if av else np.ones(sh);top=sum(kal[x][0]*1. for x in av) if av else np.ones(sh);f=np.where(top>0,pay/np.maximum(top,1),1. if W<21.5 else np.nan)
                fo=np.nansum(N0*np.nan_to_num(f)*(~np.isnan(f)))/max(np.nansum(N0*~np.isnan(f)),1e-9) if (N0*~np.isnan(f)).sum()>0 else 1.;f=np.where(np.isnan(f),fo,f)
            if u=='n':kal_[t]=(q,f)
            if f is None:continue
            R.setdefault(t,{})[u]=(float(N0.sum()),float((N0*f).sum()),float((D[u]['A']*1e3*q).sum()),float((D[u]['A']*1e3*q*(H>.005)).sum()))
    return (R,kal_) if ver else R
if __name__=='__main__':
    print('eşik ağırlık kg (0,12 kişi/km2): ev, karşı, kuzey',[round((rs(p)/1.5)**(-1/.36)) for p in(.18,.35,.8)],'r*',[round(rs(p),3) for p in(.18,.35,.8)])
    sen={'ana':('dunya17.npz',1),'yarı':('dunya17.npz',.5),'iki kat':('dunya17.npz',2),'soğuğa çıkan':('dunya17_s20.npz',1)};T={k:kos(*v) for k,v in sen.items()};out={}
    for t in T['ana']:
        a=t[2:] if t.startswith('k:') else t;v=T['ana'][t];n0=min(x[0] for x in v.values());n={k:min(x[1] for x in T[k][t].values()) for k in sen};out[t]=dict(ad=SP[a.split('@')[0]].get('ad',a),kg=kg(a),kademe=kd(a),once=round(n0),**{k:round(x) for k,x in n.items()},insanli=round(100*v['n'][3]/max(v['n'][2],1e-9)) if 'n' in v else None)
    json.dump(out,open(S+'insan/etki17.json','w'),ensure_ascii=False,indent=0)
    for t,o in sorted(out.items(),key=lambda x:(x[1]['ana']/max(x[1]['once'],1))):print(f"{t[:26]:26s} {o['ad'][:34]:34s} {o['kg']:6.0f} kg {o['kademe'][:15]:15s} önce {o['once']:9d} ana {o['ana']:9d} %{100*o['ana']/max(o['once'],1):4.0f} | yarı {o['yarı']:8d} iki kat {o['iki kat']:8d} soğuk {o['soğuğa çıkan']:8d} | insanlı alan %{o['insanli']}")
