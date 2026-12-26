"""Yeni dokuz deniz hayvanının yerinde kimler var (bugün): python3 deniz_ortusme.py  Satır: yeni hayvan; sayı: yerinin yüzde kaçında öbürü de var (kıyı 30 km, açık deniz avcısı 100 km payıyla)"""
import sys
_d=__file__;sys.argv=['x'];exec(open(_d.replace('ortusme.py','faz.py')).read().split('if __name__')[0])
z=np.load(S+'deniz_f12.npz');dn=z['ilik_deniz'];s=lambda t:z['ilik|'+t]
Y={t:np.load(S+f'deniz_yeni_{t}.npz')['ilik12'] for t in('kiyi-ahtapotu','dev-ahtapot','yelkenli-ahtapot','duz-kabuklu','sarmal-kabuklu','dev-kaplumbaga','kutuk-zambagi','suzgecli-zirhli','deniz-akrebi')}
E={t:s(t) for t in('avci-mors','kolponomos','desmostylus','uzun-boyunlu-fok','deniz-tembeli','deniz-inegi','mors-disli-yunus','uzun-burunlu-yunus','dev-mersin','disli-avci-balina','dev-kopekbaligi')}|{'suzgecli':s('suzgecli-balina'),'aci-su':s('ic-balina')}|{b:z['ilik|u|'+b] for b in('B-hamsi','B-ringa','B-orkinos','B-gocer')}|Y
P={k:yakin(m,100 if k=='disli-avci-balina' else 30,dn) for k,m in E.items()}
for t,m in Y.items():
    a=A[m].sum();print(t,'kış %.0f yaz %.0f:'%(np.average(z['ilik_k'][m],weights=A[m]),np.average(z['ilik_s'][m],weights=A[m])),' '.join(f'{k} {100*A[m&p].sum()/a:.0f}' for k,p in P.items() if k!=t and A[m&p].sum()>.05*a))
