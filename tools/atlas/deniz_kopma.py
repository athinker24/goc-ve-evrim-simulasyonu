"""Kıstak kara olursa iç denizdekiler dışarı, dışarıdakiler içeri geçebilir mi: python3 deniz_kopma.py <faz>
Önce deniz_faz.py <faz> ve deniz_faz.py <faz> kapali. Bir yakadaki hayvanlar silinir, 9 çevrim yayılınca silinen yakaya varan alan yazılır."""
import sys
faz=sys.argv[1];sys.argv=['x'];exec(open(__file__.replace('kopma','faz')).read().split('if __name__')[0])
z=np.load(S+f'deniz_f{faz}.npz');h=np.load(S+f'deniz_f{faz}_kapali.npz') if int(faz)<4 else z;I={'serin':h['ic'],'ilik':h['ici']}
for t in('suzgecli-balina','uzun-burunlu-yunus','deniz-inegi','mors-disli-yunus','disli-avci-balina','dev-kopekbaligi'):
    km=BAS[t][1];s=[]
    for ice in(1,0):
        g=z['ilik|'+t]&(I['ilik'] if ice else ~I['ilik'])&~KIS;bas=A[g].sum()
        for i in range(18):
            u=('serin','ilik')[i%2];m=h[f'{u}|u|{t}'];dz=h[u+'_deniz'];L,_=nd.label(m,E8);k=np.unique(L[yakin(yakin(g,30,dz|g),km,dz)&m]);g=np.isin(L,k[k>0])
            if t=='suzgecli-balina':
                k_=h[u+'_k'];w=h[u+'|u|suzgecli-kis']&yakin(g,3500,dz&(k_<=24)&(k_>=-1));k=np.unique(L[yakin(w,600,dz)&m]);g|=np.isin(L,k[k>0])
        s.append('%s %.0f -> karşı yakada %.0f'%('içten dışa' if ice else 'dıştan içe',bas,A[g&(~I['ilik'] if ice else I['ilik'])].sum()))
    print('%-20s'%t,' | '.join(s),flush=True)
