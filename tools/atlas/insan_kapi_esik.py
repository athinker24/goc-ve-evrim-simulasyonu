"""Güney kapısı ata için hangi sayıda açılıyor: FAZ=5 [TABAN_EN=46] [DERE_EK=_t1] python3 insan_kapi_esik.py. Önce KITA=gb insan_dere.py ve insan_donem.py. Eşikler: açık arazi adımı, sudan uzaklık; bir de orman insansısının adımı."""
import os,sys,numpy as np;Y0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Y0);os.environ.setdefault('FAZ','5');GB=True;M_=open(os.path.join(Y0,'insan_donem.py')).read()
exec(compile("import"+M_.split('"""',2)[2].split("import",1)[1].split('YO={')[0]+"def oku"+M_.split("def oku")[1].split("O={u:oku")[0],'donem','exec'))
q=oku('serin');la,lo,km=q['la'],q['lo'],q['km'];LO,LA=np.meshgrid(lo,la);Z=np.load(S+f'insan/d{F}.npz')
i=np.abs(Z['lat'][:,None]-la).argmin(0);j=np.abs(Z['lon'][:,None]-lo).argmin(0);ok=(np.abs(Z['lat'][i]-la)<.02)[:,None]&(np.abs(Z['lon'][j]-lo)<.02)[None]
e=np.load(S+f'f{F}_serin/ortam.npz');s=np.ix_((e['lat']<35)&(e['lat']>-2),(e['lon']>-45)&(e['lon']<16));bi,ku,Tk,Py=[e[k][s] for k in('biom','kurak','Tk','Py')];D=np.load(S+f'insan/gb/dere_f{F}_serin{DK}.npz');dq=np.load(S+'insan_sabit.npz')['dq'][s];d=nd.distance_transform_edt(~((dq>=.5)|e['gol'][s]|(D['qk']>=DE)))*km
bati=(LO<2)&(LO>-6)&(LA<12);dogu=(LO>10)&(LA<12)
def acik(U,ser,G,ad,m):
    b=(U|ser)&G;L,_=nd.label(G&(nd.distance_transform_edt(~b)*km<=ad/2),E8);return bool((set(np.unique(L[U&m&dogu]))&set(np.unique(L[U&bati])))-{0})
def ilk(f,x):return next((k for k in x if f(k)),'>%g'%x[-1])
G,ser=q['gec']['A'];U=q['uy']['A'];m=Z['c_A'][np.ix_(i,j)]&ok;print('deniz -%g'%v('TABAN_EN',51),DK or 'olağan dere','| ata: adım eşiği km',ilk(lambda a:acik(U,ser,G,a,m),range(20,101,1)),'| sudan uzaklık eşiği km',ilk(lambda w:acik(np.isin(bi,(2,3,16))&(Tk>=10)&(Py>=700)&((d<=w)|(ku<=4))&G,ser,G,25,m),range(8,31)),end=' ')
G,ser=q['gec']['C'];m=Z['c_C'][np.ix_(i,j)]&ok;print('| orman insansısı adım eşiği km',ilk(lambda a:acik(q['uy']['C'],ser,G,a,m),list(range(3,61,2))+[80,120,200]))
# beden değişiminin yüzde kaçı yetiyor: BEDEN="adım,su çarpanı" tam değişimin değerleri (ör. 29.1,1.165); yolun her onda biri sınanır
if os.environ.get('BEDEN'):
    A1,S1=map(float,os.environ['BEDEN'].split(','));yas=(e['P'][(slice(None),)+s]>=50).sum(0);kara=q['kara'];irm=dq>=300;m=Z['c_A'][np.ix_(i,j)]&ok;r=[]
    for f in range(0,11):
        ad,su=25+(A1-25)*f/10,1+(S1-1)*f/10;G=((d<=12.5*su)|(ku<=4)|(yas>=2))&kara&~irm&(Tk>=4)&q['bk'];U=np.isin(bi,(2,3,16))&(Tk>=10)&(Py>=700)&((d<=10*su)|(ku<=4))&G;r.append((f*10,round(ad,1),round(10*su,1),acik(U,np.isin(bi,(1,2,4))&G,G,ad,m)))
    print('beden',os.environ['BEDEN'],r)
