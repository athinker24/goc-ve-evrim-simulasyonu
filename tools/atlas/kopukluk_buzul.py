"""Buzul boyunca kopukluk: ılıkta bitişik olup deniz -45 (ya da -25) m'nin altındayken ayrılan topluluklar.
python3 tools/atlas/kopukluk_buzul.py <faz> <-45 altında en uzun süre> <-25 altında en uzun süre> (bin yıl). Dördüncü ve beşinci sayı (isteğe bağlı): deniz -55 m'nin üstünde en uzun süre (ılıkta kopanlar; f<N>_orta55 ister) ve dört düzeyde birden kopuk geçen toplam süre. f<N>_orta25 ve f<N>_orta45 maskelerini ister.
Yazılan ayrımlar: iki topluluk da her düzeyde en az 10 bin km2, en az 20 bin nesil kopuk. * = sıçrama iki katına çıkınca da ayrı. Kardeş türler ayrı ayrı bakılır."""
import json,os,sys,numpy as np
from scipy import ndimage as nd
F=int(sys.argv[1]);S=os.environ['ATLAS_GECICI']+'/';SP=json.load(open(os.environ.get('TUR_REPO','.')+'/data/species.json'));E8=np.ones((3,3))
sic=lambda d:30 if d<=3 else 75 if d<=6 else 150 if d<=9 else 300
Z=np.load(S+f'f{F}_yayilim.npz');M={k:np.load(S+f'f{F}_{k}/maske3.npz') for k in('ilik','orta25','orta45','serin')+(('orta55',) if len(sys.argv)>5 else ())};A=M['ilik']['A']*1e3;la,lo=M['ilik']['lat'],M['ilik']['lon'];px=abs(la[1]-la[0])*111.2
u=lambda k:np.unpackbits(Z[k])[:A.size].reshape(A.shape).astype(bool)
kr=[x[3:] for x in Z.files if x.startswith('ki_')]
for K,sure in((('orta45','serin'),float(sys.argv[2])),(('orta25','orta45','serin'),float(sys.argv[3])),*((((('ilik','orta25','orta45','orta55'),float(sys.argv[4])),(('ilik','orta25','orta45','serin'),float(sys.argv[5])))) if len(sys.argv)>5 else ())):
    print('düzeyler',K,'süre',sure,'bin yıl')
    for t in sorted([x for x in SP if 'i_'+x in Z.files]+kr):
        a=t.split('@')[0];n=SP[a]['nesil_yil']
        if sure/n<20:continue
        if '@' in t:i,c=u('ki_'+t),u('kc_'+t)
        else:i,c=u('i_'+a),u('c_'+a);b=[x for x in kr if x.split('@')[0]==a];[(np.logical_and(i,~u('ki_'+x),out=i),np.logical_and(c,~u('kc_'+x),out=c)) for x in b]
        s=sic(SP[a]['d_skor']);it=max(1,round(s/px));o=i|c;y=nd.binary_dilation(o,E8,iterations=it)
        if any(x.split('@')[0]==a for x in kr):
            d=u('i_'+a)|u('c_'+a);y&=~(d&~o)
        V=[c if k=='serin' else i if k=='ilik' else M[k]['m_'+a]&M[k]['kara']&y for k in K];ka=np.logical_or.reduce([M[k]['kara'] for k in K]);m=np.logical_or.reduce(V)
        lb,_=nd.label(nd.binary_dilation(m,E8,iterations=(it+1)//2,mask=ka|m),E8);lb*=m
        al=[np.bincount(lb.ravel(),(A*v).ravel(),lb.max()+1) for v in V];mn=np.min(al,0);mn[0]=0;J=[j for j in np.argsort(-al[-1]) if mn[j]>=10][:4]
        if len(J)<2:continue
        w=m.copy();out={};q=0
        while len(out)<len(J)-1 and q<60:
            q+=1;w=nd.binary_dilation(w,E8,mask=ka|m);l2,_=nd.label(w,E8)
            for j in J[1:]:
                if j not in out and l2[lb==j][0]==l2[lb==J[0]][0]:out[j]=2*q*px
        for j in J[1:]:
            d=out.get(j,2*q*px);r,x=np.where(lb==j);print(' ',t,f'{sure/n:.1f} bin nesil','/'.join(f'{v[j]:.0f}' for v in al),f'@{la[r].mean():.0f},{lo[x].mean():.0f}','ılıkta %.0f'%(A*i*(lb==j)).sum(),f'gereken sıçrama {d:.0f}'+('*' if d>=2*s else ''))
