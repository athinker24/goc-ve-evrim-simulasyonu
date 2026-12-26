"""Deniz Fazı 9 görseli: python3 deniz_ciz9.py (önce deniz_faz.py 9). Çıktı ATLAS_GECICI/deniz9.png"""
_d=__file__;_k=open(_d.replace('ciz9','ciz3')).read().split("ic=e['ici']")[0].replace('deniz_f3_kapali','deniz_f9').replace('deniz_f3.','deniz_f9.').replace('__file__',"_d.replace('ciz9','ciz3')")
exec(_k)
from scipy import ndimage as nd
dn=z['ilik_deniz'];MAV=(120,190,235);g=lambda m:nd.binary_dilation(m,iterations=5)
har(0,'Avcı mors kuzeyi dolaşabiliyor',[(z['ilik|avci-mors'],MAV),(z['serin|avci-mors'],DOLU)]);leg(90+bh+22,[(DOLU,'Buzulda da'),(MAV,'Yalnız sıcak dönemde')])
y=bh+190;a,b=z['ilik|deniz-tembeli'],z['serin|deniz-tembeli']
dn=dn|z['serin_deniz'];har(y,'Deniz tembel hayvanı güneybatıya sıkışıyor',[(g(a),MAV),(g(b),DOLU)]);leg(y+90+bh+22,[(DOLU,'Buzulda'),(MAV,'Sıcak dönemde')])
P.save(S+'deniz9.png')
