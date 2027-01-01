"""Yabani ekin akrabalarının GBIF kayıtlarını indirir: python3 -I tarim_yabani_indir.py <ekin> <dizin>. Kutular atanın doğal alanına kabaca çizildi (VARSAYIM)."""
import json,urllib.request,sys,time
from concurrent.futures import ThreadPoolExecutor as P
# ekin: [(GBIF anahtari, lat0,lat1,lon0,lon1)] yabani atanin dogal alani (kutu)
B=dict(nad=(28,42,32,50),afr=(-36,20,-18,52),med=(28,46,-10,48),dka=(25,50,-105,-68),das=(30,54,100,146))
TUR={
'bugday':[(7387585,)+B['nad'],(4932502,)+B['nad'],(4154355,)+B['nad']],
'arpa':[(2706075,28,42,32,62)],
'cavdar':[(4121006,)+B['nad'],(4121049,30,45,20,52)],
'yulaf':[(2705286,)+B['med']],
'misir':[(5678457,14,23,-107,-95)],
'celtik':[(2703463,-10,30,68,125)],
'sorgum':[(4108497,-5,18,-18,45)],
'dari':[(5828202,10,26,-18,38)],
'patates':[(3799175,-24,-5,-80,-62),(3799794,-28,-5,-80,-62),(8095649,-24,-5,-80,-62)],
'tpatates':[(4267463,-5,24,-106,-58)],
'manyok':[(3061012,-20,8,-72,-40)],
'yam':[(2754460,-8,13,-18,35),(2754610,3,14,-18,42)],
'nohut':[(2947370,)+B['nad'],(5634168,)+B['nad']],
'bezelye':[(5347847,28,43,24,50),(7930703,)+B['nad']],
'borulce':[(8568521,)+B['afr'],(3970138,)+B['afr']],
'pamuk':[(3933869,-30,-10,10,42),(3152661,14,26,-98,-74)],
'keten':[(2873896,30,46,-10,50)],
'zeytin':[(8028262,)+B['med'],(5830164,)+B['med']],
'uzum':[(5832702,34,49,-10,55)],
'hurma':[(6109699,12,33,34,62)],
'muz':[(2762680,-10,28,90,150),(2762950,5,30,80,125)],
'seker':[(2703923,-12,3,125,155),(2703935,-12,30,68,155)],
# soğuk ve ılık karasal kuşağın ekinleri (ek: doğu Kuzey Amerika ile doğu Asya)
'soya':[(5359662,)+B['das']],
'kumdari':[(5289684,)+B['das']],
'aycicegi':[(9206251,)+B['dka']],
'kabak':[(7740257,)+B['dka'],(8555531,)+B['dka'],(7778456,)+B['dka']],
'iva':[(5402627,)+B['dka']],
'kazayagi':[(3083920,)+B['dka']],
'yerelmasi':[(3119175,)+B['dka']],
'apios':[(2966796,)+B['dka']],
'yabanipirinc':[(2703230,)+B['dka']]}
U='https://api.gbif.org/v1/occurrence/search?'
def al(a):
    k,l0,l1,o0,o1,of=a
    u=U+f'taxonKey={k}&hasCoordinate=true&hasGeospatialIssue=false&decimalLatitude={l0},{l1}&decimalLongitude={o0},{o1}&limit=300&offset={of}'
    for d in range(4):
        try:
            r=json.load(urllib.request.urlopen(u,timeout=50))
            return r['count'],[(x['decimalLatitude'],x['decimalLongitude'],x.get('coordinateUncertaintyInMeters') or 0,x.get('establishmentMeans','') if isinstance(x.get('establishmentMeans',''),str) else '',x.get('basisOfRecord'),x['species'] if 'species' in x else '') for x in r['results']]
        except Exception as e: time.sleep(2+d*3)
    return -1,[]
import os
e=sys.argv[1]; yol=sys.argv[2]+'/'+e+'.json'
if os.path.exists(yol): sys.exit()
R=[];C=[]
for k,l0,l1,o0,o1 in TUR[e]:
    c,r=al((k,l0,l1,o0,o1,0)); C.append(c)
    if c<=1500:
        R+=r
        for of in range(300,c,300): R+=al((k,l0,l1,o0,o1,of))[1]
    else:   # cok kayit: derin sayfa cok yavas; kutu 12 boylam dilimine bolunur, her dilimden 300
        d=(o1-o0)/12
        with P(4) as p:
            for c2,r2 in p.map(al,[(k,l0,l1,o0+m*d,o0+(m+1)*d,0) for m in range(12)]): R+=r2; C.append(c2)
if min(C)<0: print(e,'HATA',C)
else: json.dump(R,open(yol,'w')); print(e,C,len(R))
