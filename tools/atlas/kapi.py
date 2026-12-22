import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ciz.py')).read().split('import matplotlib;')[0])
R=json.load(open(S+'sinif_son.json'));lon,lat=E['lon'],E['lat'];LO,LA=np.meshgrid(lon,lat)
# guney gecidi: kistak kesilince ana kara ikiye ayriliyor mu
k=kara.copy();kis=(LO>-31)&(LO<-26)&(LA>29.5)&(LA<33);k[kis]=False
L,n=nd.label(k,np.ones((3,3)));a=np.bincount(L.ravel(),A.ravel());a[0]=0;o=np.argsort(-a)[:4];print('kistaksiz parcalar',a[o])
bb=L==o[0];sw=np.isin(L,[o[1]])
g=(LO>-5)&(LO<14)&(LA>0)&(LA<16)
kx=np.cos(np.radians(10));
P1=np.argwhere(bb&g&~nd.binary_erosion(bb));P2=np.argwhere(sw&g&~nd.binary_erosion(sw))
from scipy.spatial import cKDTree
sc=np.array([abs(lat[0]-lat[1])*111.2,(lon[1]-lon[0])*111.2*kx])
if len(P1) and len(P2):
    d,i=cKDTree(P1*sc).query(P2*sc);j=d.argmin();print('en dar deniz km',d[j],lon[P2[j][1]],lat[P2[j][0]],lon[P1[i[j]][1]],lat[P1[i[j]][0]])
    q=np.zeros(sh,bool);print('adacik parca', [(a[l]*1e6) for l in np.unique(L[g&(LA<11)&(LA>7)&(LO>4)&(LO<10)]) if l])
from PIL import Image
# kistak gecisi: 100 km bosluk, guney kapisi kapali
hz=E['Z'];
for ad,ac in(('kistak',(slice(None),)),):pass
gn=(LA<20);res={'kistak':[],'guney':[]}
for t in SP:
    if grup(t)=='ada' or R[t]['cb']<50: continue
    for kap in res:
        reg=(~gn if kap=='kistak' else gn)&kara
        # her yakadaki uygun alanin gecide uzakligi
        q=nd.binary_dilation(M[t][::4,::4],iterations=4)&(reg[::4,::4])
        if kap=='guney': q=nd.binary_dilation(M[t][::4,::4],iterations=4)&gn[::4,::4]
        l,_=nd.label(q,np.ones((3,3)));y=yan[::4,::4];m4=M[t][::4,::4]
        if (set(l[(y>0)&(y<=2)&m4])&set(l[(y==3)&m4]))-{0}:res[kap].append(t)
for a_,b_ in res.items():print(a_,len(b_),b_)
print('kistak cevresi biyom',np.bincount(E['biom'][kis&kara]),'yagis',np.median(E['Py'][kis&kara]),'Tk',np.median(E['Tk'][kis&kara]))
