"""Dokuz yeni deniz hayvanının (balık ve memeli dışı) on iki fazlık tarihi: python3 deniz_yeni.py <tür>  Önce deniz_faz.py 1..12 (ortamlar oradan).
Çıktı: her faz dolu yer ve topluluklar. Topluluk: bir iklim çevriminin hiçbir düzeyinde buluşamayan parçalar. KM: sıçrama katı (sınama). Sınırlar, başlangıç yöresi ve sıçrama VARSAYIM."""
import sys
_t=sys.argv[1];_d=__file__;sys.argv=['x'];exec(open(_d.replace('yeni.py','faz.py')).read().split('if __name__')[0])
KM=float(os.environ.get('KM','1'));SOG=float(os.environ.get('SOG','.7'))-.7;DOGU=(18,54,20,56);EK=os.environ.get('EK','')   # SOG: deniz soğuması çarpanı sınaması; EK: çıktı dosyası eki. Gelecek: BASF=13 SONF=13 EK=_13 (önceki dönemin dosyasından sürer)
# başlangıç yöresi, aşabildiği elverişsiz su (km; yavrusu akıntıyla sürüklenenlerde uzun), nesil (yıl)
YENI={'kiyi-ahtapotu':(BT,300,1.5),'dev-ahtapot':(BT,600,5),'yelkenli-ahtapot':(OK,2000,1),'duz-kabuklu':(BT,300,12),'sarmal-kabuklu':(GB,300,12),
 'dev-kaplumbaga':((-52,54,-9,30),2000,25),'kutuk-zambagi':(OK,2000,8),'suzgecli-zirhli':(BT,2000,10),'deniz-akrebi':(IC,150,8)}
def uygun(t,o):
    dn,d,k,s,c=(o[x] for x in('deniz','d','k','s','kiyi'));p=lambda a,x,y:(a>=x)&(a<=y);o_=dn&~o['tat']
    return {'kiyi-ahtapotu':lambda:o_&((d<=60)|(c<=9))&p(k,8,20),'dev-ahtapot':lambda:o_&(d>150)&(c<400)&p(k,4,16),'yelkenli-ahtapot':lambda:o_&(d>200)&(k>=17),
     'duz-kabuklu':lambda:o_&p(d,60,500)&p(k,6,18),'sarmal-kabuklu':lambda:o_&p(d,30,300)&(k>=18),'dev-kaplumbaga':lambda:o_&(s>=20)&(k>=14)&(c<600),
     'kutuk-zambagi':lambda:o_&(d>100)&p(k,8,24)&(c<700),'suzgecli-zirhli':lambda:o_&(d>100)&p(k,-2,12),'deniz-akrebi':lambda:dn&o['agiz']&(d<=40)&p(k,3,20)}[t]()   # akrep tatlı suya dayanır
def alan2(t,o,m):return float((A*np.where((o['d']>60) if t=='kiyi-ahtapotu' else False,.1,1))[m].sum())
def yore(m,ici):
    q=A*m;n=q.sum();r={'iç deniz':q[ici].sum(),'batı':q[(LO<-20)&(LA>=28)&~ici].sum(),'güneybatı':q[(LO<-20)&(LA<28)&~ici].sum(),'güney':q[(LO>=-20)&(LO<18)&(LA<28)&~ici].sum(),'doğu':q[(LO>=18)&(LA<56)&~ici].sum()}
    r['kuzey']=n-sum(r.values());return ' '.join(f'{a} %{100*b/n:.0f}' for a,b in r.items() if b>.03*n)
def kos(t):
    kt,km,ne=YENI[t];km*=KM;kt={'dogu':DOGU,'ic':IC,'gb':GB}.get(os.environ.get('YORE'),kt);g=None;eski=None;C={}
    B_=int(os.environ.get('BASF','1'))
    if B_>1:z=np.load(S+f'deniz_yeni_{t}{"" if B_==13 else "_%d"%(B_-1)}.npz');g,eski=z[f'ilik{B_-1}'],z[f'top{B_-1}']   # BASF: tarihe bu dönemden başla
    for faz in range(B_,int(os.environ.get('SONF','12'))+1):
        z=np.load(S+f'deniz_f{faz}.npz');ici=z['ici'];O={u:{x:z[f'{u}_{x}'] for x in('deniz','d','k','s','yuk','agiz','tat')}|{'kiyi':nd.distance_transform_edt(z[u+'_deniz'])*8} for u in('ilik','serin')}
        for u in O:                                              # eski fazların kaydı donma sınırından önceydi
            for x in 'ks':O[u][x]=np.maximum(O[u][x]+SOG*UC[faz][u][0],-1.9)
        AR=[x for x in(-20,-44,-70,-95) if x>UC[faz]['serin'][1]+5] if faz>=5 else []
        for x in AR:O[x]=ara(faz,O,ici,x)
        TUM=[*AR,'serin',*AR[::-1],'ilik'];M={u:uygun(t,O[u]) for u in O};LB={u:nd.label(M[u],E8) for u in O};G={};son=None
        if g is None:
            L,n=LB['ilik'];kp=nd.sum(A*((LO>kt[0])&(LO<kt[1])&(LA>kt[2])&(LA<kt[3])),L,range(1,n+1));g=L==1+int(np.argmax(kp))
        for i in range(12*len(TUM)):
            u=TUM[i%len(TUM)];dz=O[u]['deniz'];L=LB[u][0];k=np.unique(L[yakin(yakin(g,30,dz|g),km,dz)&M[u]]);g=np.isin(L,k[k>0]);G[i%len(TUM)]=g
            if not g.any():print(faz,t,'SÖNDÜ',u,flush=True);return
            if u=='ilik':
                if son is not None and (son==g).all():break
                son=g
        # topluluklar: çevrimin her düzeyi, km/2 genişletilmiş parçalar; üst üste binen parçalar birleşir
        F=[nd.label(yakin(G[i],km/2,O[TUM[i]]['deniz']),E8) for i in range(len(TUM))];bas=np.cumsum([0]+[f[1] for f in F]);P=list(range(bas[-1]+1))
        def kok(a):
            while P[a]!=a:P[a]=P[P[a]];a=P[a]
            return a
        for i in range(len(F)):
            a,b=F[i][0],F[(i+1)%len(F)][0];q=(a>0)&(b>0)
            for x,y in np.unique(np.stack([a[q],b[q]],1),axis=0):P[kok(x-1+bas[i])]=kok(y-1+bas[(i+1)%len(F)])
        for i in range(len(F)):                                  # gerçek sıçramalar: bir topluluğun km içinde vardığı parça onunla birdir
            j=(i+1)%len(F);R=np.array([0]+[kok(x+bas[i])+1 for x in range(F[i][1])])[F[i][0]]*G[i];rs=[x for x in np.unique(R) if x]
            if len({kok(x+bas[j]) for x in range(F[j][1])}|{x-1 for x in rs})<2:continue
            dz=O[TUM[j]]['deniz']
            for x in rs:
                for y in np.unique(F[j][0][yakin(yakin(R==x,30,dz|G[i]),km,dz)&G[j]]):
                    if y:P[kok(y-1+bas[j])]=kok(x-1)
        L=F[-1][0];kk=np.array([0]+[kok(j+bas[-2])+1 for j in range(F[-1][1])]);top=np.where(g,kk[L],0);si=TUM.index('serin');ts=np.where(G[si],np.array([0]+[kok(j+bas[si])+1 for j in range(F[si][1])])[F[si][0]],0)
        r=[]
        for c in np.unique(top[top>0]):
            m=top==c;a=alan2(t,O['ilik'],m)
            if a<1:continue
            es='' if eski is None else ' önce '+','.join(str(int(x)) for x in np.unique(eski[m]) if x and A[m&(eski==x)].sum()>.02*A[m].sum())
            r.append((a,c,f'    [{c}] ılık {a:.0f} serin {alan2(t,O["serin"],ts==c):.0f}: {yore(m,ici)}{es}'))
        print(f'{faz} {t} dolu ılık {alan2(t,O["ilik"],g):.0f} serin {alan2(t,O["serin"],G[si]):.0f} | uygun {alan2(t,O["ilik"],M["ilik"]):.0f}/{alan2(t,O["serin"],M["serin"]):.0f} | serin iç deniz {A[G[si]&(z["ic"])].sum():.0f}')
        print('\n'.join(x[2] for x in sorted(r,reverse=True)[:6]),flush=True);eski=top;C[f'ilik{faz}']=g;C[f'serin{faz}']=G[si];C[f'top{faz}']=top
    np.savez_compressed(S+f'deniz_yeni_{t}{EK}.npz',**C)
kos(_t)
