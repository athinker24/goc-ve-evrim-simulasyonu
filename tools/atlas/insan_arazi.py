"""Arazinin atayı geçirdiği yollar: python3 insan_arazi.py [ilik|serin]. Önce insan_sabit.py, insan_yayil.py, insan_dere.py. Belge insan-09-arazi.md.
Maliyet = uzaklık x eğim çarpanı (Tobler: exp(3,5 x eğim)) x sık orman çarpanı. Susuz ve büyük ırmaklı yer geçilmez."""
import os,sys,json,numpy as np
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
v=lambda k,d:float(os.environ.get(k,d));SU,ORM,EGK,IRM,GOL,DERE=v('SU_KM',12.5),v('ORMAN_CARP',1.3),v('EGIM_KAT',3.5),v('IRMAK',300),v('GOLET_MM',50),v('DERE',.05)
YER={'güneydoğu':(18.6,6.2),'kuzeydoğu':(21.1,10.1),'batı':(10.3,9.1),'kuzeydoğu ucu':(22.,14.5),'kuzey iç':(14.6,12.8)}
def oku(u,S):
    e=np.load(S+f'f1_{u}/ortam.npz');la,lo=e['lat'],e['lon'];a,b=(la<24)&(la>0),(lo>5)&(lo<25);s=np.ix_(a,b);X=np.load(S+'insan_sabit.npz');dq=X['dq'][s];P=e['P'][(slice(None),)+s].astype(np.float32);kara=e['kara'][s];km=(la[0]-la[1])*111.195
    DR=np.load(S+f'insan/dere_f1_{u}'+os.environ.get('DERE_EK','')+'.npz');qk=DR['qk'][np.ix_((DR['la']<24)&(DR['la']>0),(DR['lo']>5)&(DR['lo']<25))];irm=(dq>=.5)|e['gol'][s]|(qk>=DERE);d=nd.distance_transform_edt(~irm)*km;ku=e['kurak'][s];yas=(P>=GOL).sum(0)            # göletli ay sayısı
    su_kurak=(d<=SU)|(ku<=4);su_yas=su_kurak|(yas>=2);bi=e['biom'][s];orman=np.isin(bi,(1,2,4));A=np.isin(bi,(2,3,16))&(e['Tk'][s]>=10)&(e['Py'][s]>=700)&((d<=10)|(ku<=4))&kara
    c=np.exp(EGK*e['egim'][s]/100)*np.where(orman,ORM,1.)
    return dict(la=la[a],lo=lo[b],km=km,kara=kara,c=c,kurak=su_kurak&kara&(dq<IRM)&(e['Tk'][s]>=4),yas=su_yas&kara&(dq<IRM)&(e['Tk'][s]>=4),A=A,orman=orman&kara,Z=e['Z'][s],egim=e['egim'][s],bi=bi,d=d)
def ag(o,g):
    h,w=g.shape;I=np.arange(h*w).reshape(h,w);r=[];s=[];x=[]
    for dy,dx in((0,1),(1,0),(1,1),(1,-1)):
        a=(slice(0,h-dy),slice(max(0,-dx),w-max(0,dx)));b=(slice(dy,h),slice(max(0,dx),w+min(0,dx)));m=g[a]&g[b];q=np.cos(np.radians(9));L=o['km']*np.hypot(dy,dx*q);r.append(I[a][m]);s.append(I[b][m]);x.append((L*(o['c'][a]+o['c'][b])/2)[m])
    r,s,x=map(np.concatenate,(r,s,x));return coo_matrix((x,(r,s)),shape=(h*w,)*2).tocsr()
def en_yakin(o,g,p):
    LO,LA=np.meshgrid(o['lo'],o['la']);return int(np.where(g,(LO-p[0])**2+(LA-p[1])**2,9e9).argmin())
def yol(pr,j):
    y=[j]
    while pr[y[-1]]>=0:y.append(pr[y[-1]])
    return np.array(y[::-1])
def ozet(o,y):
    h,w=o['kara'].shape;r,c=np.divmod(y,w);L=o['km']*np.hypot(np.diff(r),np.diff(c)*.988);B=(o['A']|o['orman'])[r,c];en=k=0.
    for q,b in zip(L,B[1:]):k=0. if b else k+q;en=max(en,k)
    return dict(km=round(float(L.sum())),en_yuksek=round(float(o['Z'][r,c].max())),egim90=round(float(np.percentile(o['egim'][r,c],90))),orman=round(float(100*o['orman'][r,c].mean())),yasanir=round(float(100*o['A'][r,c].mean())),besinsiz_km=round(en),geçiş=[(round(float(o['lo'][c[i]]),1),round(float(o['la'][r[i]]),1),int(o['Z'][r[i],c[i]])) for i in np.linspace(0,len(y)-1,9).astype(int)])
if __name__=='__main__':
    S=os.environ['ATLAS_GECICI']+'/'
    for u in sys.argv[1:] or ('serin',):
        o=oku(u,S)
        for mev in('kurak','yas'):
            g=o[mev];G=ag(o,g);b=en_yakin(o,g,YER['güneydoğu']);D,pr=dijkstra(G,directed=False,indices=b,return_predecessors=True);al=np.load(S+f'f1_{u}/ortam.npz')['A']
            print(u,mev,'mevsim; geçilir kara payı %',round(100*g.sum()/o['kara'].sum()),'güneydoğudan ulaşılan %',round(100*np.isfinite(D).sum()/o['kara'].sum()),'ulaşılan en kuzey',round(float(o['la'][np.where(np.isfinite(D).reshape(g.shape).any(1))[0][0]]),1),'atanın yerinden ulaşılamayan %',round(100*(o['A']&~np.isfinite(D).reshape(g.shape)).sum()/o['A'].sum()))
            sak={}
            for n,p in list(YER.items())[1:]:
                j=en_yakin(o,g,p)
                if not np.isfinite(D[j]):print('   ',n,'ULAŞILMAZ');continue
                y=yol(pr,j);E=dijkstra(G,directed=False,indices=j);k=(D+E<=1.05*D[j]).reshape(g.shape);print('   ',n,'maliyet',round(D[j]),ozet(o,y),'yüzde 5 pahalı kuşak bin km2',round(k.sum()*o['km']**2/1000));sak[n]=(y,k)
            np.savez_compressed(S+f'insan/arazi_{u}_{mev}.npz',D=np.where(np.isfinite(D),D,-1).reshape(g.shape).astype(np.float32),g=g,A=o['A'],orman=o['orman'],kara=o['kara'],Z=o['Z'],la=o['la'],lo=o['lo'],**{'y_'+n:q[0] for n,q in sak.items()},**{'k_'+n:q[1] for n,q in sak.items()})
