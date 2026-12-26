"""Batı ve doğu kolları kuzeyden (ya da başka yoldan) buluşabiliyor mu: python3 deniz_kol.py <faz>  (KAT: sıçrama katı, sınama)
Bir kol silinir, öbürü 9 çevrim yayılır; silinen yakada tuttuğu alan yazılır. Doğu: 18D'nin doğusu; batı: 18D'nin batısı, 56K'nin güneyi, iç deniz hariç."""
import sys
faz=sys.argv[1];sys.argv=['x'];exec(open(__file__.replace('kol.py','faz.py')).read().split('if __name__')[0])
z=np.load(S+f'deniz_f{faz}.npz');KAT=float(os.environ.get('KAT','1'));DO=LO>18;BA=(LO<-20)&(LA<56)&~z['ici']&~z['ic']
for t in('suzgecli-balina','kolponomos','avci-mors','mors-disli-yunus'):
    km=BAS[t][1]*KAT;s=[]
    for ad,kol,obur in(('doğudan batıya',DO,BA),('batıdan doğuya',BA,DO)):
        g=z['ilik|'+t]&kol;bas=A[g].sum()
        for i in range(18):
            u=('serin','ilik')[i%2];m=z[f'{u}|u|{t}'];dz=z[u+'_deniz'];L,_=nd.label(m,E8);k=np.unique(L[yakin(yakin(g,30,dz|g),km,dz)&m]);g=np.isin(L,k[k>0])
            if t in GOC and int(faz)>1:
                k_=z[u+'_k'];w=z[u+'|u|suzgecli-kis']&yakin(g,3500*KAT,dz&(k_<=24)&(k_>=-1));k=np.unique(L[yakin(w,600*KAT,dz)&m]);g|=np.isin(L,k[k>0])
        s.append(f'{ad} {bas:.0f} -> {A[g&obur].sum():.0f}')
    print(faz,'%-18s'%t,' | '.join(s),flush=True)
