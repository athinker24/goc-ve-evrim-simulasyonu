"""Kuzeydoğudaki kopuk orman parçası: ana ormana hangi açık arazi eşiğinde bağlanıyor? python3 insan_kopuk.py <f1_ilik ...>. Önce KITA=1 insan_dere.py.
Ortam: GAL (dere boyu ormanı eşiği, m3/s), PY (orman yağış eşiği, mm). Her uç için: ormanlar arasında aşılması gereken en geniş açıklık (dar boğaz), aradaki örtü, parçanın alanı. SU=1: deniz boğazı ayrıca yazılır."""
import os,sys,numpy as np;from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';E8=np.ones((3,3));GAL,PY=float(os.environ.get('GAL',.2)),float(os.environ.get('PY',1100))
for ad in sys.argv[1:]:
    e=np.load(S+ad+'/ortam.npz');la,lo=e['lat'],e['lon'];K=(la<45)&(la>-2),(lo>-20)&(lo<48);D=np.load(S+f'insan/kita/dere_{ad}.npz');dq=np.load(S+'insan_sabit.npz')['dq'][np.ix_(*K)];w=(la[K[0]]>6)&(la[K[0]]<18),(lo[K[1]]>16)&(lo[K[1]]<26);s=np.ix_(*w);q=lambda k:e[k][np.ix_(*K)][s]
    LA,LO=la[K[0]][w[0]],lo[K[1]][w[1]];km=(la[0]-la[1])*111.195;kara=q('kara');bi=q('biom');irm=dq[s]>=300;Py=q('Py');Tk=q('Tk');al=q('A')*1000
    G=kara&~irm&(Tk>=4);C=np.isin(bi,(1,2,4))&(Tk>=8)&(Py>=PY)&G;ser=(D['qk'][s]>=GAL)&(Py>=700)&G;b=C|ser;d=nd.distance_transform_edt(~b)*km
    X,Y=np.meshgrid(LO,LA);ti=C&(X>21.6)&(X<23.6)&(Y>8.8)&(Y<11.4);ta=C&(X>20)&(X<23)&(Y>13)&(Y<16)
    def bagli(ad_):
        L,_=nd.label(G&(d<=max(ad_/2,1)),E8);n=np.bincount(L[ti],minlength=L.max()+1);n[0]=0;m=np.bincount(L[ta],minlength=L.max()+1);m[0]=0;return n.argmax()==m.argmax(),float(al[ti&(L==n.argmax())].sum())
    r=next((a for a in np.arange(2,120,1.) if bagli(a)[0]),None);L,_=nd.label(G&(d<=2.5),E8);n=np.bincount(L[ti],minlength=L.max()+1);n[0]=0;P=(L==n.argmax())&C
    # dar boğazın yeri: eşikte bağlayan hücreler
    yer='-'
    if r and r>2:
        n1=G&(d<=(r-1)/2);L1,_=nd.label(n1,E8);a1=np.bincount(L1[ti],minlength=L1.max()+1);a1[0]=0;p1=L1==a1.argmax();L2,_=nd.label(G&(d<=r/2),E8);yen=(G&(d<=r/2))&~n1&nd.binary_dilation(p1,E8,iterations=2)&nd.binary_dilation(n1&~p1&(L2==np.bincount(L2[p1]).argmax()),E8,iterations=2)
        if yen.any():y,x=np.argwhere(yen).mean(0).astype(int);v,c=np.unique(bi[max(y-4,0):y+5,x-4:x+5][kara[max(y-4,0):y+5,x-4:x+5]],return_counts=True);yer=f'{LO[x]:.1f}D {LA[y]:.1f}K biyom {dict(zip(v.tolist(),c.tolist()))} yağış {Py[y,x]:.0f}'
    print(ad,'parça bin km2',round(float(al[P].sum()),1),'bağlanma eşiği km',r,'dar boğaz',yer)
