"""Deniz Fazı 5 görseli: python3 deniz_ciz5.py (önce deniz_faz.py 5; balina için OKY=.7 TUZ="suzgecli-balina suzgecli-kis"). Çıktı ATLAS_GECICI/deniz5.png"""
_d=__file__;_k=open(_d.replace('ciz5','ciz3')).read().split("ic=e['ici']")[0].replace('deniz_f3_kapali','deniz_f5.7').replace('deniz_f3.','deniz_f5.').replace('__file__',"_d.replace('ciz5','ciz3')")
exec(_k)
GRI=(112,116,104);acik=z['ilik_deniz']&~z['serin_deniz'];dn0=dn;s=lambda t,k=z:k['serin|'+t]
def ciz(y,bas,kat):
    global dn
    dn=z['ilik_deniz']|z['serin_deniz'];q=har(y,bas,[(acik,GRI)]+kat);dn=dn0;return q
bal=(s('suzgecli-balina',e)|s('suzgecli-kis',e))&z['serin_tat']
q=ciz(0,'Buzulda iç deniz kopuyor',[(z['serin_tat'],(38,92,110)),(bal,MOR),(s('uzun-burunlu-yunus')&z['serin_tat'],DOLU),(s('deniz-inegi')&z['serin_tat'],YES)])
x,y_=q(6.8,10);D.line((x-20,y_-20,x+20,y_+20),fill=(255,92,92),width=9);D.line((x-20,y_+20,x+20,y_-20),fill=(255,92,92),width=9)
et(q(9.5,9.5),'Kapı kapalı');leg(90+bh+22,[(DOLU,'Yunus'),(YES,'Deniz ineği'),(MOR,'Balina (kararın)'),(GRI,'Açılan taban')])
y=bh+190;sg=z['serin_deniz']&(z['serin_d']<=200)
q=ciz(y,'Sığ denizin üçte ikisi karaya dönüyor',[(sg,(120,190,235))]);leg(y+90+bh+22,[((120,190,235),'Buzulda kalan sığ deniz'),(GRI,'Açılan taban')])
P.save(S+'deniz5.png')
