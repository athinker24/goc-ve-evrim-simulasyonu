"""Göl hayvanları görseli: üstte yer, altta 12 dönem. ATLAS_REPO, ATLAS_GECICI (içinden koşulur); python3 gol_ciz.py <çıktı.png>"""
import json,os,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
from gol_izle import oku,K as YER
A=os.environ['ATLAS_REPO'];z,L=oku('f12_ilik');la,lo=z['lat'],z['lon'];zz=z['z'].astype(float)
W=1400;mu,al,ye,so=(236,239,242),(57,135,229),(201,133,0),(165,175,184);bg=(20,24,29)
F=lambda n,b='':ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%b,n)
s=(W-60)/92;x0,x1,y0,y1=-36,56,-2,66;X=np.linspace(x0,x1,int(92*s));Y=np.linspace(y1,y0,int(68*s));h=len(Y)
iy=np.abs(la[:,None]-Y).argmin(0);ix=np.abs(lo[:,None]-X).argmin(0);e=zz[iy][:,ix];gy,gx=np.gradient(e);g=np.clip(1-(gx+gy)/1500,.8,1.2)[...,None]
im=np.where((e>=0)[...,None],np.array([58,66,68])*g+np.clip(e/5000,0,1)[...,None]*30,np.array([13,20,28]))
im[(z['no'][iy][:,ix]>0)]=[120,175,235]
I=Image.new('RGB',(W,h+1330),bg);d=ImageDraw.Draw(I);d.text((30,24),'Altı göl hayvanı: bugünkü yeri',font=F(40,'-Bold'),fill=mu);T0=90
I.paste(Image.fromarray(np.clip(im,0,255).astype(np.uint8)),(30,T0));P=lambda y,x:(30+(x-x0)*s,T0+(y1-y)*s)
def et(y,x,ad,alt,dx,dy,c=al):
    p=P(y,x);q=(p[0]+dx,p[1]+dy);w=max(d.textlength(ad,F(26,'-Bold')),d.textlength(alt,F(22)))
    d.line([p,(q[0]+(0 if dx>0 else w),q[1]+30)],fill=mu,width=2);d.ellipse([p[0]-8,p[1]-8,p[0]+8,p[1]+8],fill=c,outline=mu,width=2)
    d.rectangle([q[0]-8,q[1]-4,q[0]+w+8,q[1]+62],fill=bg);d.text(q,ad,font=F(26,'-Bold'),fill=mu);d.text((q[0],q[1]+32),alt,font=F(22),fill=so)
et(10.5,-20.8,'Tropik tuz gölü','Yüzen flamingo',60,-105)
et(9.6,-18.7,'Tropik tatlı göl','Keseli avcı, dalgıç kuş, kaplumbağa',90,30)
et(41.9,33,'Doğu gölü ve ırmağı','Dev semender',-60,95)
et(37.6,18,'53 yazlık göl','Dev kuğu, yazın',-330,60)
et(32.4,-10.8,'Ada gölü','Dev kuğu, kışın',-250,-120,ye)
yy=T0+h+40;d.text((30,yy),'On iki dönem',font=F(40,'-Bold'),fill=mu);yy+=60
for x,c,t in((30,al,'gölünde rahat'),(300,ye,'zorda ya da başka yerde')):d.rounded_rectangle([x,yy+4,x+28,yy+32],6,fill=c);d.text((x+40,yy+3),t,font=F(24),fill=mu)
yy+=48;d.text((30,yy),'Her kutunun üstü ılık, altı buzul ucu. 1. dönem 4 milyon yıl önce, 12. dönem bugün.',font=F(24),fill=so);yy+=44
cw=(W-60)/12
for f in range(12):d.text((30+cw*(f+.5),yy),str(f+1),font=F(24,'-Bold'),fill=mu,anchor='ma')
yy+=38;O={(f,u):oku('f%d_%s'%(min(f,11) if u=='serin' else f,u)) for f in range(1,13) for u in('ilik','serin')}
def gol(k,f,u):
    y,x,r=YER[k];return [g for g in O[f,u][1] if abs(g['y']-y)<r and abs(g['x']-x)<r][0]
i,j=np.abs(la-46.8).argmin(),np.abs(lo-40.3).argmin()
def kugu(f,u):
    n=sum(0<g['donuk']<=7 for g in O[f,u][1]);return str(n) if n else 'ada',n>0
SA=[('Yüzen flamingo','tuz gölü, bin km²',lambda f,u:('%.0f'%(gol('tuz',f,u)['alan']/1e3),True)),
 ('Keseli su avcısı ve uçamayan dalgıç kuş','tatlı göl, bin km²',lambda f,u:('%.0f'%(gol('tatli',f,u)['alan']/1e3),True)),
 ('Boynuz kabuklu kaplumbağa','tatlı gölde en sıcak ay, °C',lambda f,u:('%.0f'%gol('tatli',f,u)['yaz'],gol('tatli',f,u)['yaz']>=18)),
 ('Dev solungaçlı semender','aşağı ırmakta en sıcak ay, °C; göl yalnız son dönemde var',lambda f,u:('%.0f'%O[f,u][0]['T'][:,i,j].max(),(f,u)==(12,'ilik'))),
 ('Dev kuğu','yavru büyütecek kadar buzsuz göl sayısı; ada: hepsi ada gölünde',kugu)]
for ad,alt,fn in SA:
    d.text((30,yy),ad,font=F(28,'-Bold'),fill=mu);d.text((30+d.textlength(ad,F(28,'-Bold'))+18,yy+5),alt,font=F(22),fill=so);yy+=42
    for k,u in enumerate(('ilik','serin')):
        for f in range(1,13):
            t,iyi=fn(f,u);a=30+cw*(f-1)+2;d.rounded_rectangle([a,yy+k*56,a+cw-4,yy+k*56+52],6,fill=al if iyi else ye);d.text((a+cw/2-2,yy+k*56+26),t,font=F(26,'-Bold'),fill=(255,255,255) if iyi else (15,15,15),anchor='mm')
    yy+=134
I=I.crop((0,0,W,yy+50));d=ImageDraw.Draw(I);d.text((30,yy),'Buzul ucu, o dönemin en soğuk anı. Kaplumbağanın 18 °C sınırı varsayım.',font=F(22),fill=so);I.save(sys.argv[1])
