"""147 yaşayan türün evcilleşme elemesi: python3 tarim_hayvan.py (ATLAS_REPO). Diamond 2002'nin altı engeli, atlastaki künyeye uygulanır.
Künyede olmayan: tutsaklıkta üreme (hiçbir tür için bilinmiyor). Eşikler VARSAYIM: 1,1 tondan ağır = yavaş büyür; ürkeklik 5 = panik (kayaya
tırmanan ve 15 kg altı kafes hayvanı ayrık); tehlike 5 = huysuz; ürkeklik ya da tehlike 4 = sınırda."""
import os,json
def ele(t):
    k=t['kunye'];top,kor,yav=k[1],k[3],k[6];ur,te=k[9:11];kg=t['kg'];n=[];s=[]
    if t['sinif']=='deniz':return 'olmaz',['denizde'],s
    yalniz=top.startswith('Yalnız') or (top.startswith('Çift') and kg>=15)
    if kor.startswith('A') or t['besin'].split()[0].strip(',;') in('Et','Et;','Leş','Balık','Böcek'):
        n.append('et yiyor');av=True
    else: av=False
    if kg>1100:n.append('yavaş büyür')
    if t['sinif']=='primat':n.append('yavaş ürer, tırmanır')
    if te==5:n.append('tehlikeli')
    if yalniz:n.append('yalnız yaşar')
    if t['sinif']=='kus' and ('ir yumurta' in yav or 'Çift; mey' in top):n.append('yavaş ürer ya da meyveyle gezer')
    if ur==5 and kg>=15 and 'kaya' not in kor.lower():n.append('panikler')
    if ur==4 and kg>=15:s.append('ürkek')
    if te==4:s.append('tehlikeli olabilir')
    if av and set(n)<={'et yiyor','yalnız yaşar'} and kg<=35 and te<=3 and ur<=4 and t['sinif'] in('kucuk','yirtici'):return 'kendi gelir',n,s
    return ('olmaz' if n else 'sınırda' if s else 'uygun'),n,s
if __name__=='__main__':
    T=[t for t in json.load(open(os.environ['ATLAS_REPO']+'/data/tur.json'))['turler'] if not t['sondu']];R={t['id']:ele(t) for t in T}
    print(len(T),{d:sum(r[0]==d for r in R.values()) for d in('uygun','sınırda','kendi gelir','olmaz')})
    for d in('uygun','sınırda','kendi gelir'):
        for t in T:
            if R[t['id']][0]==d:print(d,'|',t['id'],t['ad'],t['kisa'],t['kunye'][1],R[t['id']][1:])
    tek=[(t['ad'],R[t['id']][1][0]) for t in T if R[t['id']][0]=='olmaz' and len(R[t['id']][1])==1 and t['sinif']!='deniz' and not t['kunye'][3].startswith('A')];print('tek engelle elenen:',tek)
