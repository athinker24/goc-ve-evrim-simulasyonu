"""Deniz Fazı 12 görseli, bugünkü kadro: python3 deniz_ciz12.py (önce deniz_faz.py 12). Çıktı ATLAS_GECICI/deniz12.png"""
_d=__file__;_k=open(_d.replace('ciz12','ciz3')).read().split("ic=e['ici']")[0].replace('deniz_f3_kapali','deniz_f12').replace('deniz_f3.','deniz_f12.').replace('__file__',"_d.replace('ciz12','ciz3')")
exec(_k)
from scipy import ndimage as nd
LOK=np.meshgrid(np.arange(-52,54,.08),np.arange(74,-9,-.08))[0];dn=z['ilik_deniz'];s=lambda t:z['ilik|'+t];I=z['ici'];b=s('suzgecli-balina')&~I
K=[('Avcı mors',s('avci-mors'),1),('Kıyı ayısı',s('kolponomos'),4),('Desmostylus',s('desmostylus'),4),('Uzun boyunlu fok',s('uzun-boyunlu-fok'),3),('Deniz tembel hayvanı',s('deniz-tembeli'),5),('Deniz ineği',s('deniz-inegi'),4),('Batı balinası',b&(LOK<0),2),('Doğu balinası',b&(LOK>0),2),('Acı su balinası',s('ic-balina'),2),('Mors dişli yunus',s('mors-disli-yunus'),2),('Uzun burunlu yunus',s('uzun-burunlu-yunus'),0),('Dev mersin balığı',s('dev-mersin'),4),('Dişli avcı balina',s('disli-avci-balina'),0),('Dev köpekbalığı',s('dev-kopekbaligi'),0)]
kw=735;kh=round(kw*(r1-r0)/(c1-c0));P=Image.new('RGB',(W,100+7*(kh+76)+10),(12,16,20));D=ImageDraw.Draw(P);D.text((30,22),'Denizin bugünkü hayvanları (turuncu: yaşadığı yer)',font=f(40,1),fill=(236,240,244))
for i,(ad,m,g) in enumerate(K):
    x,y=30+(i%2)*765,100+(i//2)*(kh+76);q=np.full(dn.shape+(3,),SU,np.uint8);q[(nd.binary_dilation(m,iterations=g) if g else m)&dn]=DOLU;q[~dn]=KARA
    D.text((x,y),ad,font=f(34,1),fill=(236,240,244));P.paste(Image.fromarray(q[r0:r1,c0:c1]).resize((kw,kh),Image.LANCZOS),(x,y+50))
P.save(S+'deniz12.png')
