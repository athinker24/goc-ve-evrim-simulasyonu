"""Kasabaların işi: python3 son_zanaat.py <maden.npz> <kasaba.npz> <ekin puanları ilkelk.npz> <nüfus.npz> <yayil> <çıktı.npz>. 2.000 yıl önce 1.500 kişiden büyük kasabalar.
İş, hammaddesi YK (100) bedel km'sinden yakın olandır: bakır ya da tunç, demir (bilen yerde), altın ve gümüş, tuz, pamuk (puan 30 üstü, yağmurla; 2'nin ekin takımı varmışsa), keten (puan 60 üstü; 6'nın takımı varmışsa). Öne çıkan iş: kasabanın yakınlığı (1 - bedel/YK) bölü bütün kasabaların ortalaması; her yerde olan iş öne çıkmaz. Çömlek, deri, ahşap her kasabada var. Yakacak: demir kişi başı 1,5 kg/yıl, 82.500 ton için 27.000 km2 baltalık. VARSAYIM."""
import os,sys,numpy as np
M,C,U,Nn,V=(np.load(x) for x in sys.argv[1:6]);YK=float(os.environ.get('YK',100));k=np.flatnonzero(C['P']>=1500);P,la,lo,h=(C[q][k] for q in('P','la','lo','h'))
i=np.abs(M['la'][:,None]-la).argmin(0);j=np.abs(M['lo'][:,None]-lo).argmin(0);y=lambda a:np.clip(1-np.nan_to_num(M[a][i,j],nan=1e9,posinf=1e9)/YK,0,1)
kd=list(U['kod']);u=U['puan'];a=2;H2,W2=u.shape[1]//2*2,u.shape[2]//2*2;pu=lambda e:u[kd.index(e),:H2,:W2].astype(np.float32).reshape(H2//2,2,W2//2,2).mean((1,3))
assert pu('pamuk').shape==M['K'].shape
var=lambda t:V[t][i,j]<=8000
pm,kt=np.clip((pu('pamuk')[i,j]-.3)/.2,0,1)*var('tGO'),np.clip((pu('keten')[i,j]-.6)/.2,0,1)*var('tKB')
Y=np.stack([y('cu')*(M['tcu'][i,j]>=2000),y('sn')*(M['tcu'][i,j]>=2000),y('fe')*(M['tfe'][i,j]>=2000),np.maximum(y('au'),y('ag')),y('tuz_yatak'),y('tuz_deniz'),pm,kt],1);AD=['bakır','kalay','demir','altın ve gümüş','kaya ve göl tuzu','deniz tuzu','pamuk','keten']
s=Y/np.maximum(Y.mean(0),.02);s[Y<.15]=0;en=np.where(s.max(1)>0,s.argmax(1),-1)
print('kasaba',len(k),{AD[t]:(int((en==t).sum()),int((Y[:,t]>=.15).sum())) for t in range(8)},'yok',(en<0).sum(),'(öne çıkan, yapabilen)')
for x in range(1,13):
    m=h==x
    if m.any():print(x,m.sum(),{AD[t]:int((Y[m,t]>=.15).sum()) for t in range(8)})
tunc=(Y[:,0]>0)&(Y[:,1]>0);print('bakırı da kalayı da yakın kasaba:',[(round(float(lo[q]),1),round(float(la[q]),1),int(h[q]),int(P[q])) for q in np.flatnonzero(tunc)])
for q in np.argsort(-P)[:12]:print('  %.1f D %.1f K h%d %.0f bin:'%(lo[q],la[q],h[q],P[q]/1e3),', '.join(AD[t] for t in np.argsort(-s[q]) if s[q,t]>0))
n2,n0=np.nan_to_num(Nn['n2000']),np.nan_to_num(Nn['n0']);f=27000/82500
for ad,n,t in(('2.000 yıl önce',n2,2000),('bugün, 46 milyon',n0,0)):b=(n*(M['tfe']>=max(t,1e-9))).sum()*1.5e-3;print(ad,'demir ton %.0f baltalık km2 %.0f'%(b,b*f))
print('150 milyonda baltalık km2 %.0f, karanın %%%.2f'%(150e6*1.5e-3*f,100*150e6*1.5e-3*f/(Nn['A'][Nn['K']].sum()*(1e3 if Nn['A'].max()<50 else 1))))
np.savez(sys.argv[6],en=en,P=P,la=la,lo=lo,h=h,Y=Y)
