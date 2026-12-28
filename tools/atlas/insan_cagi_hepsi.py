"""147 atlas türünün hepsi, insandan sonra (öneri): python3 insan_cagi_hepsi.py [av katı] -> insan-cagi-hesap.json (yalnız katsız koşuda). Kara: insan_etki, deniz/göl/kuş: insan_etki_su, ikisi de yeni soğuk kuralıyla (dunya17_g).
Söndü: 1000 ve üstünden 1000'in altına iner ve yarıdan azı kalır. Balık ve omurgasızda birey sayısı güvenilmez: yalnız kalan pay (%2 altı) sayılır. Göl hayvanında sayı = göl alanı x aynı yoğunluk kuralı."""
import os,sys,json,insan_etki as e,insan_etki_su as w
Q=float(sys.argv[1]) if len(sys.argv)>1 else 1.;R=e.kos('dunya17_g.npz',Q=Q);W=w.kos(Q=Q);AT=w.T;L=[];OMG={'dev-mersin','dev-kopekbaligi','kiyi-ahtapotu','dev-ahtapot','yelkenli-ahtapot','duz-kabuklu','sarmal-kabuklu','kutuk-zambagi','suzgecli-zirhli','deniz-akrebi','dev-semender'}
kar={k:k.replace('@','-') for k in e.ks if k.replace('@','-') in AT}
for i,t in AT.items():
    if t['sondu']:print('atlasta sönmüş, atlandı',i);continue
    kol=[k for k,v in kar.items() if v==i];key='k:'+kol[0] if kol else i if i in e.ts else i.replace('gece-ara','gece@ara');v={}
    if i in W:
        for u,x in W[i].items():
            if u=='not':continue
            n=x[1] if i not in w.GO else x[0]*1e3*(7.7 if i=='boynuz-kaplumbaga' else .26)*max(t['kg']/11,1)**-.75;v[u]=(n,n*x[2]/max(x[1],1e-9))
    else:
        for u,(a,b,*_) in R[key].items():
            for k in kar:
                if not kol and k.split('@')[0]==i and 'k:'+k in R and u in R['k:'+k]:a-=R['k:'+k][u][0];b-=R['k:'+k][u][1]
            v[u]=(max(a,0),max(b,0))
    a,b=min(x[0] for x in v.values()),min(x[1] for x in v.values());p=min(b/max(a,1),1);x=dict(id=i,ad=t['ad'],sinif=t['sinif'],insansiz=round(a),insanla=round(b),kalan=round(p,3))
    if i in OMG:x['sayi_guvenilmez']=1
    s=p<.02 if i in OMG else a>=1000>b and p<.5;x['durum']='sondu' if s else 'agir-azaldi' if p<.5 else 'azaldi' if p<.9 else 'ayni';L.append(x)
n={};[n.__setitem__(x['durum'],n.get(x['durum'],0)+1) for x in L];c={}
for x in L:c.setdefault(x['sinif'],{}).setdefault(x['durum'],[]).append(x['ad'])
print(Q,len(L),n,'SÖNEN',[x['ad'] for x in L if x['durum']=='sondu'])
if Q==1:
    print({k:{d:len(y) for d,y in v.items()} for k,v in c.items()});print('zayıf',[(x['ad'],x['insansiz'],x['insanla']) for x in L if x['insanla']<1500 and x['durum']!='sondu'])
    json.dump(dict(ne='İnsanın av baskısı hesabı, KULLANILMIYOR: sahibinin kararıyla hiçbir tür sönmedi; geçerli liste insan-cagi.json. Üretici: tools/atlas/insan_cagi_hepsi.py; insan-50',sayi=n,turler=L),open(os.environ['TUR_REPO']+'/veri-donem/insan/insan-cagi-hesap.json','w'),ensure_ascii=False,indent=0)
