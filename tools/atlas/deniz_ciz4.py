"""Deniz Fazı 4 görseli: python3 deniz_ciz4.py (önce deniz_faz.py 4). Çıktı ATLAS_GECICI/deniz4.png"""
_d=__file__;_k=open(_d.replace('ciz4','ciz3')).read().split("ic=e['ici']")[0].replace('deniz_f3_kapali','deniz_f4').replace('deniz_f3.','deniz_f4.').replace('__file__',"_d.replace('ciz4','ciz3')")
exec(_k)
ic=z['ici']|z['ic'];b=g('suzgecli-balina')|g('suzgecli-kis')
q=har(0,'Kıstak kapandı: balinalar ikiye ayrıldı',[(b&~ic,DOLU),(b&ic,YES)])
et(q(-38,34.2),'Kıstak artık kara');leg(90+bh+22,[(DOLU,'Okyanustakiler'),(YES,'İç denizdekiler, mahsur')])
y=bh+190;s,i=z['serin|kolponomos']|z['serin|desmostylus'],z['ilik|kolponomos']|z['ilik|desmostylus']
q=har(y,'Kıyı ayısı ile Desmostylus sıcakta daralıyor',[(s,MOR),(i,DOLU)],3)
et(q(-34,50),'Yalnız batı kıyısı');leg(y+90+bh+22,[(DOLU,'Sıcak dönemde de var'),(MOR,'Yalnız serin dönemde')])
P.save(S+'deniz4.png')
