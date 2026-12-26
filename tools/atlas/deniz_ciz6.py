"""Deniz Fazı 6 görseli: python3 deniz_ciz6.py (önce deniz_faz.py 6). Çıktı ATLAS_GECICI/deniz6.png"""
_d=__file__;_k=open(_d.replace('ciz6','ciz3')).read().split("ic=e['ici']")[0].replace('deniz_f3_kapali','deniz_f6').replace('deniz_f3.','deniz_f6.').replace('__file__',"_d.replace('ciz6','ciz3')")
exec(_k)
dn=z['ilik_deniz'];i=lambda t:z['ilik|'+t]
q=har(0,'Yeni tür: iç denizin acı su balinası',[(i('suzgecli-balina')|i('suzgecli-kis'),DOLU),((i('ic-balina')|i('ic-kis'))&z['ici'],MOR)])
leg(90+bh+22,[(MOR,'Acı su balinası'),(DOLU,'Okyanustaki akrabası')])
y=bh+190;s=lambda u:z[u+'_deniz']&(z[u+'_d']<=200)&(z[u+'_k']>=12)&~z[u+'_tat']
q=har(y,'Dev köpekbalığının yavru büyüttüğü kıyılar',[(s('ilik'),(120,190,235)),(s('serin'),(255,92,92))])
leg(y+90+bh+22,[((120,190,235),'Yalnız sıcak dönemde'),((255,92,92),'Buzulda da')])
P.save(S+'deniz6.png')
