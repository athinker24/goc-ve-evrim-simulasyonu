"""Volkan ve iklim oynaklığı: python3 insan_oynak.py; önce f1_{ilik,serin,kuru,yas}/ortam.npz ve insan_dere.py. Belge insan-11-volkan-oynaklik.md"""
import os,sys,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import insan_arazi as a,insan_besin as b;from insan_ayrilma import oku as koru;from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';ay=b.ayarla();D={}
UC=tuple(os.environ.get('UCLAR','ilik,serin,kuru,yas').split(','))
for u in UC:
    o=a.oku(u,S);e=np.load(S+f'f1_{u}/ortam.npz');la,lo=e['lat'],e['lon'];s=np.ix_((la<24)&(la>0),(lo>5)&(lo<25));al=e['A'][s]*1000;P=e['P'][(slice(None),)+s].astype(np.float32);T=e['T'][(slice(None),)+s].astype(np.float32);LO,LA=np.meshgrid(o['lo'],o['la'])
    C=np.isin(o['bi'],(1,2,4))&(e['Tk'][s]>=8)&(P.sum(0)>=1100)&o['kara'];z=b.yog(P,T,o['bi'],e['kurak'][s],o['d']<2,ay);D[u]=dict(A=o['A'],C=C,z=z,al=al)
    kd=(LO>19.5)&(LA>8.4)&(LA<16.6);gd=(LO>17)&(LO<20)&(LA>2.5)&(LA<7.7);ge=o['yas'];G=a.ag(o,ge);
    from scipy.sparse.csgraph import connected_components
    _,lab=connected_components(G,directed=False);lab=lab.reshape(ge.shape);bas=lab.ravel()[a.en_yakin(o,ge,a.YER['güneydoğu'])];kdb=lab.ravel()[a.en_yakin(o,ge,a.YER['kuzeydoğu'])];f=lambda M,z:(round(float((al*M).sum())),round(float((al*z*M).sum()),0))
    print(u,'ata alan, besin bin',f(o['A'],z['A']),'güneydoğu',f(o['A']&gd,z['A']),'kuzeydoğu',f(o['A']&kd,z['A']),'| orman KD',f(C&kd,z['C']),'GD',f(C&(LA<8.4)&(LO>15),z['C']),'| kuzeydoğu yolu',bas==kdb)
al=D[UC[0]]['al'];h=lambda x,y,t:round(100*float((al*(D[x][t]&D[y][t])).sum()/(al*(D[x][t]|D[y][t])).sum()))
for t in'AC':print(t,'ortak pay % ilk ikisi',h(UC[0],UC[1],t),'son ikisi',h(UC[-2],UC[-1],t),'hepsinde',round(100*float((al*np.logical_and.reduce([D[u][t] for u in D])).sum()/(al*D.get('serin',D[UC[0]])[t]).sum())))
if 'serin' not in D:sys.exit()
X=np.load(S+'insan_sabit.npz')['volkan'];e=np.load(S+'f1_serin/ortam.npz');v=X[s];yo=np.array([0,.0022,.005,.018,.058,.13])  # volkan/1000 km2: kuralın eşik aralıklarının ortası
k=e['kara'][s];n=float((yo[v]*al)[k].sum());print('beklenen volkan',round(n),'dünya payı',round(n/1209,3));kd=(LO>19.5)&(LA>8.4)&(LA<16.6)
for t,m in(('ata',D['serin']['A']),('ata kuzeydoğu',D['serin']['A']&kd),('ata güneydoğu',D['serin']['A']&gd),('orman insansısı KD',D['serin']['C']&kd)):print('  ',t,'sınıf 4-5 pay %',round(100*float(al[m&(v>=4)].sum()/al[m].sum())),'bölgedeki volkan',round(float((yo[v]*al)[kd if 'KD' in t or 'kuzey' in t else gd if 'güney' in t else k].sum())))
X2=np.load(S+'insan_sabit.npz')['volk'][s];m=D['serin']['A'];z=D['serin']['z']['A'];print('volkanik kayaya 13 km içinde ata payı %',round(100*float(al[m&(X2<=13)].sum()/al[m].sum())),'yoğunluk içinde/dışında',round(float(np.average(z[m&(X2<=13)],weights=al[m&(X2<=13)])),2),round(float(np.average(z[m&(X2>13)],weights=al[m&(X2>13)])),2))
