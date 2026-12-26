"""Deniz Fazı 10 görseli: python3 deniz_ciz10.py (önce deniz_faz.py 10). Çıktı ATLAS_GECICI/deniz10.png"""
_d=__file__;_k=open(_d.replace('ciz10','ciz3')).read().split("ic=e['ici']")[0].replace('deniz_f3_kapali','deniz_f10').replace('deniz_f3.','deniz_f10.').replace('__file__',"_d.replace('ciz10','ciz3')")
exec(_k)
s=lambda t:z['serin|'+t];T=z['serin_tat'];GRI=(112,116,104);MAV=(120,190,235)
dn=z['ilik_deniz']|z['serin_deniz']
q=har(0,'Kapalı iç deniz artık tatlı su',[(z['ilik_deniz']&~z['serin_deniz'],GRI),(T,(38,92,110)),((s('ic-balina')|s('ic-kis'))&T,MOR),(s('uzun-burunlu-yunus')&T,DOLU),(s('deniz-inegi')&T,YES)])
leg(90+bh+22,[(DOLU,'Yunus'),(YES,'Deniz ineği'),(MOR,'Balina (kararın)'),(GRI,'Açılan taban')])
y=bh+190;D.rectangle((0,y,W,P.height),fill=(12,16,20));D.text((30,y+22),'Buzuldaki yeri, 9. döneme göre',font=f(40,1),fill=(236,240,244))
# deniz_faz.py çıktısından, dolu yer, serin uç, bin km2: (Faz 9, Faz 10)
V=[('Avcı mors',443,350),('Dişli avcı balina',31061,30492),('Dev köpekbalığı',30174,29517),('Uzun burunlu yunus',1576,1532),('Desmostylus',79,40),('Uzun boyunlu fok',107,83),('Batı balinası',252,182),('Kıyı ayısı',58,35),('Deniz ineği',242,175),('Mors dişli yunus',283,164),('Deniz tembel hayvanı',26,18)]
V.sort(key=lambda v:v[2]/v[1])
for i,(t,b,c) in enumerate(V):
    yy=y+110+i*78;p=round(100*(1-c/b));D.text((30,yy+8),t,font=f(34,0),fill=(236,240,244));w=max(round(p*14),8)
    D.rounded_rectangle((520,yy+4,520+w,yy+54),8,fill=DOLU if p>=35 else MAV);D.text((536+w,yy+8),f'%{p} daha dar',font=f(34,1),fill=(236,240,244))
P=P.crop((0,0,W,y+110+len(V)*78+30));P.save(S+'deniz10.png')
