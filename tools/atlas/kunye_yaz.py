"""Deniz hayvanlarının künye taslağını okunur belge yapar: data/deniz-kunye.txt + data/gorsel/14-deniz.json, 15-deniz-ek.json -> atlas-deniz-kunye.md. python3 tools/atlas/kunye_yaz.py"""
import json,os
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');J={t['id']:t for g in('14-deniz','15-deniz-ek') for t in json.load(open(f'{K}/data/gorsel/{g}.json'))['turler']}
S=[l.rstrip('\n').split('|') for l in open(f'{K}/data/deniz-kunye.txt') if l.strip() and l[0]!='#'];assert [s[0] for s in S]==list(J) and all(len(s)==15 and all(s) for s in S)
o=['# Deniz hayvanlarının künyesi','','**Durum: TASLAK, sahibin onayını bekliyor.** Kara hayvanlarının künyesiyle aynı alanlar. Besin ve av, bugünkü yerlerin örtüşmesiyle denetlendi; gerisinin çoğu **TAHMİN** (yaşayan benzer hayvanlardan), sesler tasarım.','']
for s in S:
    b=J[s[0]]['kunye'].split(' · ');A=[('Boyu',b[0]),('Yeri',', '.join(b[1:])),('Ne yer',s[12]),('Kimi avlar',s[13]),('Düşmanı',s[14]),({'A':'Avlanması','K':'Korunması'}[s[4][0]],s[4][2:]),('Topluluğu',s[2]),('Etkin olduğu saat',s[1]),('Yurdu',s[3]),('Yavrusu',s[7]),('Ömrü ve hızı',f'{s[6]} yıl, saatte {s[5]} km'),('Sesi',s[8]),('Zayıf yanı',s[9]),('Ürkekliği',f'{s[10]} / 5'),('İnsana tehlikesi',f'{s[11]} / 5')]
    o+=[f"## {J[s[0]]['ad']}",'','| | |','|---|---|',*(f'| {a} | {v} |' for a,v in A),'']
open(f'{K}/atlas-deniz-kunye.md','w').write('\n'.join(o));print(len(S),'künye')
