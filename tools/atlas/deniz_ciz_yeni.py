"""Dokuz yeni deniz hayvanı: bugünkü ve son buzuldaki yer. python3 deniz_ciz_yeni.py (önce deniz_yeni.py her tür için) -> ATLAS_GECICI/deniz_yeni.png"""
import os,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
AD=[('kiyi-ahtapotu','Kıyı ahtapotu'),('dev-ahtapot','Dev avcı ahtapot'),('yelkenli-ahtapot','Yelkenli ahtapot'),('duz-kabuklu','Düz kabuklu'),('sarmal-kabuklu','Sarmal kabuklu'),('dev-kaplumbaga','Dev deniz kaplumbağası'),('kutuk-zambagi','Kütük zambağı'),('suzgecli-zirhli','Süzgeçli zırhlı'),('deniz-akrebi','Deniz akrebi')]
z=np.load(S+'deniz_f12.npz');dn=z['ilik_deniz'];h,w=dn.shape;W=700;H=round(h*W/w)
R=[((233,150,60),'yalnız bugün'),((160,30,40),'hem bugün hem son buzulda'),((70,90,170),'yalnız son buzulda')]
im=Image.new('RGB',(W*2+60,(H+54)*5+10),'#f6f1e4');dr=ImageDraw.Draw(im)
for i,(t,ad) in enumerate(AD):
    y=np.load(S+f'deniz_yeni_{t}.npz');b=nd.binary_dilation(y['ilik12'],iterations=3)&dn;s=nd.binary_dilation(y['serin12'],iterations=3)
    c=np.zeros((h,w,3),np.uint8);c[:]=(196,184,154);c[dn]=(216,229,234)
    for m,(r,_) in zip((b&~s,b&s,s&~b),R):c[m]=r
    x,yy=20+(i%2)*(W+20),6+(i//2)*(H+54);dr.text((x,yy+8),ad,fill='#2a2a2a',font=f(28));im.paste(Image.fromarray(c).resize((W,H),Image.LANCZOS),(x,yy+46))
x,yy=W+60,6+4*(H+54)+140
for r,a in R:dr.rectangle((x,yy,x+44,yy+34),fill=r);dr.text((x+62,yy),a,fill='#2a2a2a',font=f(28));yy+=64
im.save(S+'deniz_yeni.png')
