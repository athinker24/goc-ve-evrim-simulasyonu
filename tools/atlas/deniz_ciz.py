"""Deniz fazının görseli: python3 deniz_ciz.py <faz> (önce deniz_faz.py). Çıktı ATLAS_GECICI/deniz<faz>.png"""
import os,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
S=os.environ['ATLAS_GECICI']+'/';F=int(sys.argv[1]);z=np.load(S+f'deniz_f{F}.npz')
AD=[('avci-mors','Avcı mors'),('suzgecli-balina','Küçük süzgeçli balina'),('kolponomos','Kıyı ayısı (Kolponomos)'),('desmostylus','Desmostylus'),
 ('uzun-boyunlu-fok','Uzun boyunlu fok'),('deniz-tembeli','Deniz tembel hayvanı'),('deniz-inegi','Deniz ineği'),('mors-disli-yunus','Mors dişli yunus'),
 ('dev-mersin','Dev mersin balığı'),('disli-avci-balina','Dişli avcı balina'),('dev-kopekbaligi','Dev köpekbalığı')]
f=lambda n,b=0:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),n)
r0,r1,c0,c1=60,970,60,1240                                    # 0,08 derece: 69,2K-3,6G ve 47,2B-47,2D
KARA,SU,DOLU,BOS=(52,58,62),(18,42,66),(255,176,72),(104,132,156)
def har(t,w):
    dn=z['serin_deniz'];m=np.full(dn.shape+(3,),SU,np.uint8);m[~dn]=KARA
    d=z['serin|'+t]|z['ilik|'+t];u=(z['serin|u|'+t]|z['ilik|u|'+t])&~d
    from scipy import ndimage as nd
    e=nd.binary_dilation if t in('kolponomos','deniz-tembeli','desmostylus','deniz-inegi','dev-mersin','uzun-boyunlu-fok') else None
    if e:d,u=e(d,iterations=4),e(u,iterations=4)              # dar kıyı şeritleri küçük haritada görünsün
    m[u&dn]=BOS;m[d&dn]=DOLU;m[d&~dn]=KARA;m=m[r0:r1,c0:c1];return Image.fromarray(m).resize((w,round(w*m.shape[0]/m.shape[1])),Image.LANCZOS)
W=1560;kw=730;kh=round(kw*910/1180);bh=round(1500*910/1180);H=90+bh+130+6*(kh+92)+30
P=Image.new('RGB',(W,H),(12,16,20));D=ImageDraw.Draw(P);yaz=lambda p,s,n,b=0,c=(236,240,244):D.text(p,s,c,f(n,b))
yaz((30,22),'Uzun burunlu yunus kıstaktan okyanusa çıkıyor',42,1);P.paste(har('uzun-burunlu-yunus',1500),(30,90))
q=lambda lo,la:(30+((lo+52)/.08-c0)/(c1-c0)*1500,90+((74-la)/.08-r0)/(r1-r0)*bh)
def ok(a,b):
    D.line((*a,*b),fill=(255,255,255),width=9);v=np.array(b)-a;v=v/np.hypot(*v);n=np.array((-v[1],v[0]));b=np.array(b);D.polygon([tuple(b+v*22),tuple(b-v*8+n*20),tuple(b-v*8-n*20)],fill=(255,255,255))
def et(p,s):
    x=D.textbbox(p,s,f(30,1));D.rounded_rectangle((x[0]-10,x[1]-8,x[2]+10,x[3]+9),8,fill=(12,16,20));yaz(p,s,30,1)
ok(q(-23.5,28),q(-32.5,31.6));et(q(-20,29.6),'Kıstak daha su');et(q(9.5,9),'Güney ağzı: ona fazla sıcak');et(q(-9,34),'Evi: iç deniz')
y=90+bh+22
for i,(c,s) in enumerate(((DOLU,'Yaşadığı yer'),(BOS,'Uygun ama ulaşamadığı yer'))):D.rectangle((30+i*400,y,62+i*400,y+32),fill=c);yaz((76+i*400,y-2),s,28)
y+=84
for i,(t,a) in enumerate(AD):
    x=30+(i%2)*770;yy=y+(i//2)*(kh+92);yaz((x,yy),a,32,1);P.paste(har(t,kw),(x,yy+48))
P.save(S+f'deniz{F}.png')
