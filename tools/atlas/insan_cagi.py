"""Atlasın bugünü = insan çağı: 147 türün hepsi yaşıyor (sahibinin kararı, insan-48). python3 insan_cagi.py -> veri-donem/insan/insan-cagi.json
Atlasın data/tur.json'u yalnız okunur. Av hesabı (insan_etki, insan_etki_su, insan_cagi_hepsi) kullanılmıyor."""
import os,json
T=json.load(open(os.environ['ATLAS_REPO']+'/data/tur.json'))['turler'];L=[dict(id=t['id'],ad=t['ad'],sinif=t['sinif'],durum='yasiyor') for t in T if not t['sondu']]
assert len(L)==147,len(L)
json.dump(dict(ne='Atlasın bugünü, insan çağı: hiçbir tür insan yüzünden sönmedi. Yerler atlasın bugünkü yerleri. Üretici: tools/atlas/insan_cagi.py',karar='insan-48-insan-cagi-listesi.md',orman_insansisi='yaşıyor',turler=L),open(os.environ['TUR_REPO']+'/veri-donem/insan/insan-cagi.json','w'),ensure_ascii=False,indent=0);print(len(L))
