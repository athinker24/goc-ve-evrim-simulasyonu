"""Kapı ve kıstakla ikiye ayrılan yerlerde yaşayan türler hangi deniz düzeyinde bağlanıyor, deniz o düzeyin üstünde aralıksız kaç bin yıl kalıyor: python3 iki_yaka.py <yayılımın dönemi> [en uzun nesil, yıl]
Çift: iki yakanın ikisinde de iki uçta en az 10 bin km2 tutan tür. Her düzeyde uygun yerler sıçrama kadar boşlukla zincirlenir; memeli yalnız karadan geçer. x2: sıçrama iki kat."""
import os,sys,json,numpy as np
from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';F=sys.argv[1];NN=float(sys.argv[2]) if len(sys.argv)>2 else 3;SP=json.load(open(os.environ.get('TUR_REPO','.')+'/data/species.json'));E8=np.ones((3,3))
sic=lambda d:30 if d<=3 else 75 if d<=6 else 150 if d<=9 else 300
D=[('ilik',6),('orta25',-25),('orta45',-45),('orta55',-55),('orta75',-75),('serin',-119)];Z=np.load(S+f'f{F}_yayilim.npz');M={k:np.load(S+f'f{F}_{k}/maske3.npz') for k,_ in D};A=M['ilik']['A']*1e3;la=M['ilik']['lat'];px=abs(la[1]-la[0])*111.2
u=lambda k:np.unpackbits(Z[k])[:A.size].reshape(A.shape).astype(bool);g={'i':Z['gi'],'c':Z['gc']}
sl=np.load(S+'sl_gelecek.npy');AD={1:'büyük kıta',2:'karşı kıta',3:'ada',5:'ara ada'}
def sure(h,a,b): # [a,b) içinde deniz h'nin üstünde aralıksız en uzun; b'den önce bitenler, a'dan önce başlayanlar bütünüyle sayılır
    e=np.diff(np.r_[0,(sl>h).astype(int),0]);return max([int(q-p) for p,q in zip(np.where(e==1)[0],np.where(e==-1)[0]) if q>a and q<=b],default=0)
for t,s in SP.items():
    if 'i_'+t not in Z.files or not s.get('nesil_yil') or s['nesil_yil']>NN:continue
    i,c=u('i_'+t),u('c_'+t);kus='kus' in s['kademe'];Y=[q for q in AD if min(A[i&(g['i']==q)].sum(),A[c&(g['c']==q)].sum())>=10]
    for n,a in enumerate(Y):
        for b in Y[n+1:]:
            o=[]
            for kat in(1,2):
                it=max(1,round(sic(s['d_skor'])*kat/px));z=None
                for k,h in D:
                    ka=M[k]['kara'];m=M[k]['m_'+t]&ka;m=(i if k=='ilik' else c&m if k=='serin' else m)
                    w=nd.binary_dilation(m,E8,iterations=(it+1)//2,mask=None if kus else ka|m);L,_=nd.label(w,E8);x,y=(np.unique(L[u('i_'+t)&(g['i']==q)&m]) for q in(a,b));x,y=x[x>0],y[y>0]
                    if np.intersect1d(x,y).size:z=h;break
                o.append(z)
            # bağın kurulduğu düzey, bir önceki sınanan düzeyle arasında: süre iki sınırla
            r=[]
            for z in o:
                if z is None:r.append('hiç bağlanmıyor');continue
                if z==6:r.append('hep bağlı');continue
                h=[x for _,x in D];p=h[h.index(z)-1];q=lambda x0,x1:'%.0f-%.0f'%(sure(p if p<6 else -1,x0,x1)/s['nesil_yil'],sure(z,x0,x1)/s['nesil_yil']);r.append(f'{p}..{z} m | bin nesil D13 {q(0,330)} D14 {q(330,660)}')
            print(f"{t} {s['ad']} | {AD[a]} / {AD[b]} | nesil {s['nesil_yil']} | {r[0]} || x2: {r[1]}")
