"""Deniz Fazı 8 görseli: python3 deniz_ciz8.py (önce deniz_faz.py 5 ve 8). Çıktı ATLAS_GECICI/deniz8.png"""
_d=__file__;_k=open(_d.replace('ciz8','ciz3')).read().split("ic=e['ici']")[0].replace('deniz_f3_kapali','deniz_f8').replace('deniz_f3.','deniz_f8.').replace('__file__',"_d.replace('ciz8','ciz3')")
exec(_k)
from scipy import ndimage as nd
dn=z['ilik_deniz'];g=lambda m:nd.binary_dilation(m,iterations=5)
a=z['ilik|kolponomos'];q=har(0,'Kıyı ayısı batı kıyısında sıkışık',[(g(z['ilik|u|kolponomos']&~a),(120,190,235)),(g(a),DOLU)])
leg(90+bh+22,[(DOLU,'Yaşadığı yer'),((120,190,235),'Uygun ama ulaşamıyor')])
y=bh+190;D.rectangle((0,y,W,P.height),fill=(12,16,20));D.text((30,y+22),'Buzuldaki yeri, 5. döneme göre',font=f(40,1),fill=(236,240,244))
# deniz_faz.py çıktısından, dolu yer, serin uç, bin km2: (Faz 5, Faz 8)
V=[('Avcı mors',468,445),('Dişli avcı balina',31770,31436),('Dev köpekbalığı',30872,30530),('Uzun burunlu yunus',1843,1659),('Desmostylus',93,83),('Uzun boyunlu fok',122,109),('Batı balinası',281,250),('Kıyı ayısı',63.4,55.1),('Deniz ineği',298,257),('Mors dişli yunus',371,305),('Deniz tembel hayvanı',42,33),('Doğu balinası',46,36)]
V.sort(key=lambda v:v[2]/v[1])
for i,(t,b,s) in enumerate(V):
    yy=y+110+i*78;p=round(100*(s/b-1));D.text((30,yy+8),t,font=f(34,0),fill=(236,240,244));w=round(-p*32)
    D.rounded_rectangle((520,yy+4,520+max(w,8),yy+54),8,fill=DOLU if p<=-15 else (120,190,235));D.text((536+max(w,8),yy+8),f'%{-p} daha dar',font=f(34,1),fill=(236,240,244))
P=P.crop((0,0,W,y+110+len(V)*78+30));P.save(S+'deniz8.png')
