"""Kasabalar: python3 son_kasaba.py <fazla.npz> <bedel öneki> <çıktı.npz>. Harris ve Wilson 1978 pazar modeli (Bevan ve Wilson 2013 yerleşim sıralamasında kullandı): i'deki çiftçinin fazlası j kasabasına P_j^ALF x exp(-bedel/MEN) ile orantılı akar, kasaba gelen kadar büyür.
Ayar: FAZ (fazla, sürekli tarımla yaşayanların payı, 0.05), ALF 1.1, MEN 40 (düz karada araba km'si). Hepsi VARSAYIM. 5.500 yıl öncesinden 500 yıllık adımlarla, kasaba önceki büyüklüğünden başlar: eski kasaba üstünlüğünü korur."""
import os,sys,numpy as np;from scipy.sparse import csr_matrix
E=lambda k,d:float(os.environ.get(k,d));FAZ,ALF,MEN=E('FAZ',.05),E('ALF',1.1),E('MEN',40)
Z=np.load(sys.argv[1]);b=[np.load(f'{sys.argv[2]}{k}.npz') for k in range(3)];i,j,n=b[0]['i'],b[0]['j'],int(b[0]['n'])
M=csr_matrix((np.exp(-np.concatenate([x['u'] for x in b])/MEN).astype(np.float32),(np.concatenate([x['s'] for x in b]),np.concatenate([x['t'] for x in b]))),(n,n));MT=M.T.tocsr()
if os.environ.get('BEDEL2'): # GYIL (2500) yıl öncesinden sonra gemili bedel
    _c=[np.load(f"{os.environ['BEDEL2']}{k}.npz") for k in range(3)];assert (_c[0]['i']==i).all();M2=csr_matrix((np.exp(-np.concatenate([x['u'] for x in _c])/MEN).astype(np.float32),(np.concatenate([x['s'] for x in _c]),np.concatenate([x['t'] for x in _c]))),(n,n))
P=np.zeros(n);ilk=np.full(n,-1);o={}
for y in range(5500,1999,-500):
    if os.environ.get('BEDEL2') and y<=E('GYIL',2500):M=M2;MT=M2.T.tocsr()
    O=Z[f's{y}'][i,j]*FAZ;P=np.maximum(P,1.);son=P
    for k in range(400):
        a=P**ALF;T=a*(MT@(O/np.maximum(M@a,1e-12)));P=np.maximum(.5*P+.5*T,1e-3)
        if k%20==19:
            if np.abs(P-son).sum()<.003*P.sum():break
            son=P
    ilk[(ilk<0)&(P>=2000)]=y;o[y]=P.copy()
if __name__=='__main__':
    la,lo,h=Z['la'][i],Z['lo'][j],Z['halk'][i,j];print('nüfus',Z['n2000'].sum()/1e6,'kentli %',100*P.sum()/Z['n2000'].sum(),'iter',k)
    for y in o:q=o[y];print(y,'1.000+:',(q>=1000).sum(),'5.000+:',(q>=5000).sum(),'10.000+:',(q>=10000).sum(),'en büyük %.1f bin'%(q.max()/1e3),'%.1f/%.1f h%d'%(lo[q.argmax()],la[q.argmax()],h[q.argmax()]))
    for r in np.argsort(-P)[:20]:print('  %.1f D %.1f K halk %d, %.1f bin, 2.000 kişiyi geçtiği yıl %d'%(lo[r],la[r],h[r],P[r]/1e3,ilk[r]))
    print('halk: 1.000+ kasaba sayısı, kentli bin',{x:(int(((P>=1000)&(h==x)).sum()),round(P[(P>=1000)&(h==x)].sum()/1e3)) for x in range(1,13)})
    s=np.sort(P)[::-1];s=s[s>=1000];print('sıra büyüklük eğimi %.2f'%np.polyfit(np.log(np.arange(len(s))+.5),np.log(s),1)[0]);np.savez_compressed(sys.argv[3],P=P,la=la,lo=lo,h=h,ilk=ilk,dg=b[0]['dg'],**{f'p{y}':v for y,v in o.items()})
