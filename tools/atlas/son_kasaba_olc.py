"""Kasaba ve yol ölçümleri: python3 son_kasaba_olc.py <fazla.npz> <kasaba.npz> <yol.npz>"""
import sys,numpy as np,son_ag as g;from scipy import ndimage as nd
Z,C,R=(np.load(x) for x in sys.argv[1:4]);k=R['k'];P,h,lo,la,dg=(C[q][k] for q in('P','h','lo','la','dg'));D=R['D']
nh=np.zeros(g.N,bool);nh[g._a[g.NA>=g.AYN]]=True;nh[g._b[g.NA>=g.AYN]]=True;f=lambda m,r:nd.binary_dilation(m.reshape(g.H,g.W),np.ones((3,3)),iterations=r).ravel()[dg]
N=f(nh,1);S=f(g.deniz&g.acik,1);print('kasaba',len(k),'nehirde %d kıyıda %d ikisi de değil %d'%(N.sum(),(S&~N).sum(),(~S&~N).sum()),'20 bin+:',(P>=2e4).sum(),'nehirde',N[P>=2e4].sum(),'kıyıda',(S&~N)[P>=2e4].sum(),'kıyı+nehir',(S&N)[P>=2e4].sum())
n=Z['n2000'];print('halk: kasaba, en büyük bin, kentli %',{a:(int((h==a).sum()),round(float(P[h==a].max(initial=0))/1e3),round(100*float(C['P'][C['h']==a].sum()/n[Z['halk']==a].sum()),1)) for a in range(1,13)})
u=np.where(np.isfinite(D)&(D>0),np.outer(P,P)/np.maximum(D,20)**2,0);H=np.array([[u[np.ix_(h==a,h==b)].sum() for b in range(1,13)] for a in range(1,13)]);H=100*H/H.sum();print('halk içi %.0f'%np.trace(H),sorted([(round(float(2*H[a,b]),1),a+1,b+1) for a in range(12) for b in range(a+1,12)],reverse=True)[:10])
for a in(1,7,8,10,11,12):print(a,'en ucuz komşu',sorted([(round(float(D[np.ix_(h==a,h==b)].min())),b) for b in range(1,13) if b!=a and (h==b).any()])[:3])
t=C['P']>=1500
for i in np.argsort(-P)[:8]:print('  %.1f D %.1f K h%d %.0f bin nehir %d kıyı %d'%(lo[i],la[i],h[i],P[i]/1e3,N[i],S[i]))
