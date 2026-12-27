"""Karşı kıtadaki ata Köprü Kıstağı'na ulaşır mı: FAZ=7 ADIM_A=29.1 SU=1.165 python3 insan_kistak.py <kapi eki, ör. _d7>. Her iki uçta: kuzeydeki uygun yer, kıstaktaki uygun yer, açık arazi adımı kaç km olursa bağlanır, engelin ortamı."""
import os,sys,numpy as np;Y0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Y0);GB=True;M_=open(os.path.join(Y0,'insan_donem.py')).read()
exec(compile("import"+M_.split('"""',2)[2].split("import",1)[1].split('YO={')[0]+"def oku"+M_.split("def oku")[1].split("O={u:oku")[0],'donem','exec'))
Z=np.load(S+f'insan/kapi{F}{sys.argv[1]}.npz');Y=np.load(S+f'f{F}_yayilim.npz')
for u in('ilik','serin'):
    q=oku(u);LO,LA=np.meshgrid(q['lo'],q['la']);m=(Z['b_'] if u=='ilik' else Z['b_ac'])&Z['kar'];al=q['al'];G,ser=q['gec']['A'];U=q['uy']['A'];kis=(np.load(S+f'f{F}_{u}/maske3.npz')['A'].shape and Y['gi' if u=='ilik' else 'gc'][np.ix_(q['ia'],q['ib'])]==4)
    # kıstak hayvan betiklerinde ayrı bölge (4); atanın karası sayılmıyor, burada geçilebilir alınır
    dx=nd.distance_transform_edt(~((U|ser)&G))*q['km'];kara=q['kara'];d=nd.distance_transform_edt(~m)*q['km'];kyk=nd.binary_dilation(kis,E8,iterations=8)&q['bk']&kara;K=U&(LA>LA[m].max()+.3)
    print(u,'atanın en kuzeyi',LA[m].max().round(1),'| daha kuzeyde uygun yer bin km2',round(float(al[K].sum())),'enlem',np.percentile(LA[K],[5,50,95]).round(1) if K.any() else '-','| kıstağın dibine kuş uçuşu km',round(float(d[kyk].min())) if kyk.any() else round(float(d[kis].min())))
    for ad in list(range(29,100,5))+[120,160,200,300,400,600,900]:
        L,_=nd.label(G&(dx<=ad/2),E8);t=np.isin(L,np.setdiff1d(np.unique(L[m]),0));r=(round(float(al[t&K].sum())),bool((t&kyk).any()));
        if ad==29 or r!=eski:print('   adım',ad,'km: kuzeyde eklenen uygun bin km2, kıstak dibine varıyor mu',r)
        eski=r
    L,_=nd.label((kara&q['bk']),E8);t=np.isin(L,np.setdiff1d(np.unique(L[m]),0));print('   kesintisiz kara kıstağın dibine kadar',bool((t&kyk).any()))
    X=np.load(S+f'f{F}_{u}/ortam.npz');s=np.ix_((X['lat']<35)&(X['lat']>-2),(X['lon']>-45)&(X['lon']<16));w=kara&(LA>25)&(LA<30)&(LO>-36)&(LO<-22);print('   25-30K: biyom',{int(i):round(100*float((w&(X['biom'][s]==i)).sum()/w.sum())) for i in np.unique(X['biom'][s][w])},'yağış',np.percentile(X['Py'][s][w],[10,50,90]).round(),'en soğuk ay/ort',np.percentile(X['Tk'][s][w],[10,50,90]).round(1),'kurak ay',np.median(X['kurak'][s][w]))
    for ad,x in(('Tk<10',X['Tk'][s]<10),('Py<700',X['Py'][s]<700),('geçit kuralı dışı',~G)):print('     ',ad,round(100*float((w&x).sum()/w.sum())),'%',end='')
    print()
