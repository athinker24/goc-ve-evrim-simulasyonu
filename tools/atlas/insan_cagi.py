"""İnsan çağının hayvan listesi (dönem 17 sonu): python3 insan_cagi.py -> veri-donem/insan/insan-cagi.json
Kimlik ve ad atlasın data/tur.json'undan (yalnız okunur). Kopuk kol atlasta ayrı tür: ana türün sayısından düşülür. Kayıplar elle yazılı, çünkü sahibinin kararı (insan-47); hesapla uyuşmayanı bağırır.
durum: sondu | agir-azaldi (yarıdan az) | azaldi (%90'dan az) | ayni | sayilmadi (av hesabı yapılmadı)"""
import os,json,insan_etki as e
KAYIP=['hexaprotodon-b7','hyaenodon','uc-parmakli-at','sivatherium','huracan','14-B','sivatherium-dogu','huracan-dogu','boselaphin-b7-dogu','sarkastodon-guneydogu'];ESKI=['16-B','plesiogulo']
T=json.load(open(os.environ['ATLAS_REPO']+'/data/tur.json'))['turler'];R=e.kos('dunya17.npz');L=[];say={}
AT={t.get('id') or t['kimlik'] for t in T};kar={k:k.replace('@','-') for k in e.ks if k.replace('@','-') in AT}
for t in T:
    i=t['id'] if 'id' in t else t['kimlik']
    if i in ESKI:continue
    kol=[k for k,v in kar.items() if v==i];key='k:'+kol[0] if kol else i if i in e.ts else i.replace('gece-ara','gece@ara');x=dict(id=i,ad=t['ad'])
    if key in R:
        v={}
        for u,(a,b,*_) in R[key].items():
            for k in kar:
                if not kol and k.split('@')[0]==i and 'k:'+k in R and u in R['k:'+k]:a-=R['k:'+k][u][0];b-=R['k:'+k][u][1]
            assert a>-1 and b>-1,(i,u,a,b);v[u]=(max(a,0),max(b,0))
        a,b=min(x[0] for x in v.values()),min(x[1] for x in v.values());x.update(insansiz=round(a),insanla=round(b))
        p=b/max(a,1);h=a>=1000>b
        if h!=(i in KAYIP):print('UYUŞMUYOR',i,round(a),round(b))
        if a<1000 or b<1000:print('1000 altı',i,round(a),round(b),'kayıp' if i in KAYIP else 'KAYIP DEĞİL')
        x['durum']='sondu' if i in KAYIP else 'agir-azaldi' if p<.5 else 'azaldi' if p<.9 else 'ayni'
    else:x['durum']='sayilmadi';assert i not in KAYIP
    if i=='14-B' or i in KAYIP:x['neden']='av bitti' if i in('hyaenodon','huracan','huracan-dogu','sarkastodon-guneydogu') else 'avlandı'
    say[x['durum']]=say.get(x['durum'],0)+1;L.append(x)
print(len(L),say)
json.dump(dict(ne='İnsan çağının hayvan listesi: dönem 17 sonu, bugünden 1650 bin yıl sonra. Atlasın bugünkü listesi DEĞİLDİR. Üretici: tools/atlas/insan_cagi.py; karar: insan-47-hayvanlara-etki.md',karar=dict(kayip='sahibi onayladı',orman_insansisi='yaşıyor, insan avlamıyor'),sayi=say,turler=L),open(os.environ['TUR_REPO']+'/veri-donem/insan/insan-cagi.json','w'),ensure_ascii=False,indent=0)
