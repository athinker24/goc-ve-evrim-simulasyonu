"""Leş atayı ne kadar besler: python3 insan_les.py <dönem>. Önce insan_donem.py, insan_alet.py. Yalnız yontulabilen taşa ulaşan ata (keskin parça şart).
Leş eti = otobur kütlesi x yıllık ölüm OLUM x yenebilir pay YEN; ataya düşen pay PAY (VARSAYIM, sınanır). Gerek: 36 kg beden, günde KCAL; et 1500 kcal/kg."""
import os,sys,re,subprocess,numpy as np
F=int(sys.argv[1]);S=os.environ['ATLAS_GECICI']+'/';sys.argv=['x',str(F)];os.environ.pop('CIZ',None)
kod=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'insan_alet.py')).read().split("        if u=='serin' and os.environ.get('CIZ')")[0]
kod+="""        al=k(e['A'])*1000
        for n in('kuzeydoğu','batı'):
            b,c,d,f=YO[n];q=(lx>b)&(lx<c)&(ly>d)&(ly<f)&vk&les&A
            for ad,z in(('hepsi',q),('sırtlan var',q&sr),('sırtlan yok',q&~sr)):
                if not z.any():continue
                yo=float(N[z].sum()/al[z].sum());bm=float(np.average(BM[z],weights=al[z]));ger=yo*1400*365/1500;print('   LEŞ',n,ad,'alan',round(float(al[z].sum())),'yoğunluk',round(yo,2),'otobur',round(bm),'leş eti kg/km2/yıl',[round(bm*o*.5) for o in(.05,.1,.15)],'ata gereği et karşılığı',round(ger),'payı %1/5/20 olursa besinin yüzdesi',[round(100*bm*.1*.5*p/ger,1) for p in(.01,.05,.2)])
"""
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));exec(compile(kod.replace('os.path.dirname(os.path.abspath(__file__))','sys.path[0]'),'alet','exec'))
