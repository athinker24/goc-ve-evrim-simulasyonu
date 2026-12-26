"""Kıyı ayısı daha uzağa yüzebilse nereye yerleşir: python3 deniz_yuzme.py <faz> <km>  (batı topluluğundan 9 çevrim; doğu ayrı yazılır)"""
import sys
faz,km=sys.argv[1],float(sys.argv[2]);sys.argv=['x'];exec(open(__file__.replace('yuzme.py','faz.py')).read().split('if __name__')[0])
z=np.load(S+f'deniz_f{faz}.npz');O={u:{'d':z[u+'_d']} for u in('serin','ilik')};t='kolponomos';g=z['ilik|'+t]
R={}
for i in range(18):
    u=('serin','ilik')[i%2];m=z[f'{u}|u|{t}'];dz=z[u+'_deniz'];L,_=nd.label(m,E8);k=np.unique(L[yakin(yakin(g,30,dz|g),km,dz)&m]);g=np.isin(L,k[k>0]);R[u]=g
for u in R:
    a=lambda q:round(alan(t,u,R[u]&q));print(faz,int(km),'km',u,'batı kıyısı',a(LO<-38),'batı koyu',a((LO>=-38)&(LO<-20)),'iç deniz',a(z['ici']|z['ic']),'doğu',a((LO>18)&~z['ici']),'kuzey 56+',a(LA>56),'toplam',a(LO<99),flush=True)
L,n=nd.label(z['ilik|u|'+t],E8)
if km==100:
    al=[(round(alan(t,'ilik',L==i),1),round(LO[L==i].mean(),1),round(LA[L==i].mean(),1),bool((z['ilik|'+t]&(L==i)).any())) for i in np.argsort(-np.bincount(L.ravel())[1:])[:12]+1]
    print('ılık uygun kümeler (alan, boylam, enlem, dolu):',al)
