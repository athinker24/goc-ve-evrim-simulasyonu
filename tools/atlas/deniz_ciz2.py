"""Deniz Fazı 2 görseli: python3 deniz_ciz2.py (önce deniz_faz.py 1 ve 2). Çıktı ATLAS_GECICI/deniz2.png"""
import sys,numpy as np
from scipy import ndimage as nd
sys.argv=['x','1'];exec(open(__file__.replace('ciz2','ciz')).read().split('W=1560')[0])
e=np.load(S+'deniz_f1.npz');z=np.load(S+'deniz_f2.npz');g=lambda t,k=z:k['serin|'+t]|k['ilik|'+t]
MOR,YES=(170,128,255),(96,214,150);dn=z['serin_deniz'];W=1560;bh=round(1500*910/1180)
P=Image.new('RGB',(W,2*(bh+190)+10),(12,16,20));D=ImageDraw.Draw(P);yaz=lambda p,s,n,b=0,c=(236,240,244):D.text(p,s,c,f(n,b))
def har(y,bas,kat,buyut=0):
    m=np.full(dn.shape+(3,),SU,np.uint8)
    for a,c in kat:
        if buyut:a=nd.binary_dilation(a,iterations=buyut)
        m[a&dn]=c
    m[~dn]=KARA;yaz((30,y+22),bas,40,1);P.paste(Image.fromarray(m[r0:r1,c0:c1]).resize((1500,bh),Image.LANCZOS),(30,y+90))
    return lambda lo,la:(30+((lo+52)/.08-c0)/(c1-c0)*1500,y+90+((74-la)/.08-r0)/(r1-r0)*bh)
def ok(a,b):
    D.line((*a,*b),fill=(255,255,255),width=9);v=np.array(b)-a;v=v/np.hypot(*v);n=np.array((-v[1],v[0]));b=np.array(b);D.polygon([tuple(b+v*22),tuple(b-v*8+n*20),tuple(b-v*8-n*20)],fill=(255,255,255))
def et(p,s):
    x=D.textbbox(p,s,f(30,1));D.rounded_rectangle((x[0]-10,x[1]-8,x[2]+10,x[3]+9),8,fill=(12,16,20));yaz(p,s,30,1)
def leg(y,h):
    x=30
    for c,s in h:D.rectangle((x,y,x+32,y+32),fill=c);yaz((x+44,y-2),s,28);x+=44+D.textlength(s,f(28))+44
q=har(0,'Küçük süzgeçli balina iç denize giriyor',[(g('suzgecli-kis'),MOR),(g('suzgecli-balina'),DOLU)])
ok(q(-33,31.6),q(-23.5,28));et(q(-20,27),'Kışın kıstaktan');et(q(-3,45.5),'Yeni yazlığı');leg(90+bh+22,[(DOLU,'Yazın yaşadığı yer'),(MOR,'Kışlağı')])
y=bh+190;i1,i2,t=g('deniz-inegi',e),g('deniz-inegi'),g('deniz-tembeli')
q=har(y,'Deniz ineği, tembel hayvanın kıyısına varıyor',[(i2,YES),(i1,DOLU),(t,(255,92,92))],4)
et(q(-33,14),'İkisi aynı çayırda');leg(y+90+bh+22,[(DOLU,'İneğin eski yeri'),(YES,'İneğin yeni yeri'),((255,92,92),'Tembel hayvan ve inek birlikte')])
P.save(S+'deniz2.png')
