"""Batı ve doğu kolları kuzeyden (ya da başka yoldan) buluşabiliyor mu: python3 deniz_kol.py <faz>  (KAT: sıçrama katı, sınama)
Bir kol silinir, öbürü 9 çevrim yayılır; silinen yakada tuttuğu alan yazılır. Doğu: 18D'nin doğusu; batı: 18D'nin batısı, 56K'nin güneyi, iç deniz hariç."""
import sys
faz=sys.argv[1];sys.argv=['x'];exec(open(__file__.replace('kol.py','faz.py')).read().split('if __name__')[0])
z=np.load(S+f'deniz_f{faz}.npz');KAT=float(os.environ.get('KAT','1'));DO=LO>18;BA=(LO<-20)&(LA<56)&~z['ici']&~z['ic']
fz=int(faz);fz>=11 and (DAR.update(kolponomos=40),DPAY.update(kolponomos=.2));O={u:{x:z[f'{u}_{x}'] for x in('deniz','d','k','s','yuk','agiz','tat')}|{'kiyi':nd.distance_transform_edt(z[u+'_deniz'])*8} for u in('ilik','serin')}
AR=[x for x in(-20,-44,-70,-95) if x>UC[fz]['serin'][1]+5] if fz>=5 else []      # kıyı adım adım çekilir (deniz_faz.ara)
M_={u:{q[8 if u=='serin' else 7:]:z[q] for q in z.files if q.startswith(u+'|u|')} for u in('ilik','serin')}
for x in AR:O[x]=ara(fz,O,z['ici'],x);M_[x]=turler(O[x],fz)
TUM=[*AR,'serin',*AR[::-1],'ilik']
for t in('suzgecli-balina','kolponomos','avci-mors','mors-disli-yunus'):
    km=BAS[t][1]*KAT;s=[]
    for ad,kol,obur in(('doğudan batıya',DO,BA),('batıdan doğuya',BA,DO)):
        g=z['ilik|'+t]&kol;bas=A[g].sum()
        for i in range(9*len(TUM)):
            u=TUM[i%len(TUM)];m,dz=M_[u][t],O[u]['deniz'];L,_=nd.label(m,E8);k=np.unique(L[yakin(yakin(g,30,dz|g),km,dz)&m]);g=np.isin(L,k[k>0])
            if t in GOC and int(faz)>1:
                k_=O[u]['k'];w=M_[u]['suzgecli-kis']&yakin(g,3500*KAT,dz&(k_<=24)&(k_>=-1));k=np.unique(L[yakin(w,600*KAT,dz)&m]);g|=np.isin(L,k[k>0])
        s.append(f'{ad} {bas:.0f} -> {A[g&obur].sum():.0f}')
    print(faz,'%-18s'%t,' | '.join(s),flush=True)
