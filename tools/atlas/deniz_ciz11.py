"""Deniz Fazı 11 görseli: python3 deniz_ciz11.py (önce deniz_faz.py 11). Çıktı ATLAS_GECICI/deniz11.png"""
_d=__file__;_k=open(_d.replace('ciz11','ciz3')).read().split("ic=e['ici']")[0].replace('deniz_f3_kapali','deniz_f11').replace('deniz_f3.','deniz_f11.').replace('__file__',"_d.replace('ciz11','ciz3')")
exec(_k)
from scipy import ndimage as nd
MAV=(120,190,235);GRI=(112,116,104);LOK,LAK=np.meshgrid(np.arange(-52,54,.08),np.arange(74,-9,-.08));D.rectangle((0,0,W,P.height),fill=(12,16,20));yaz_=lambda x,y,s,n,b=0:D.text((x,y),s,font=f(n,b),fill=(236,240,244))
sd,k_=z['serin_deniz'],z['serin_k'];ky_=nd.distance_transform_edt(sd)*8;E8=np.ones((3,3));a=z['serin|kolponomos']
def dalis(l):
    m=sd&((z['serin_d']<=l)|(ky_<=9))&(k_>=1)&(k_<=14)&(LOK<-20)&(LAK<62)&~z['ic']&~z['ici'];L,_=nd.label(m,E8);q=np.unique(L[nd.binary_dilation(a,iterations=12)&m]);return np.isin(L,q[q>0])
yaz_(30,22,'Kıyı ayısı buzulda: iki seçenek',40,1)
r=(int((74-54)/.08),int((74-14)/.08));c=(0,int(26/.08));kw=730;kh=round(kw*(r[1]-r[0])/(c[1]-c[0]))
for j,(l,bas,say,renk) in enumerate(((20,'Bugünkü hâli','kabaca 690 hayvan',DOLU),(40,'40 metreye dalarsa','kabaca 1260: şerit denize doğru geniş',YES))):
    x=30+j*770;m=np.full(sd.shape+(3,),SU,np.uint8);m[~sd]=KARA;m[z['ilik_deniz']&~sd]=GRI;m[nd.binary_dilation(dalis(l),iterations=2)&sd]=renk
    yaz_(x,90,bas,34,1);yaz_(x,134,say,30);P.paste(Image.fromarray(m[r[0]:r[1],c[0]:c[1]]).resize((kw,kh),Image.LANCZOS),(x,185))
leg(185+kh+22,[(DOLU,'Şimdi'),(YES,'Dalarak'),(GRI,'Açılan taban')])
y=185+kh+110;yaz_(30,y,'Buzuldaki yeri, 10. döneme göre',40,1)
# deniz_faz.py çıktısından, dolu yer, serin uç, bin km2: (Faz 10, Faz 11)
V=[('Avcı mors',351,322),('Uzun burunlu yunus',1532,1405),('Desmostylus',40,23),('Uzun boyunlu fok',83,74),('Batı balinası',182,161),('Kıyı ayısı',35,20.2),('Deniz ineği',175,149),('Mors dişli yunus',169,141),('Deniz tembel hayvanı',18,15)]
V.sort(key=lambda v:v[2]/v[1])
for i,(t,b,c_) in enumerate(V):
    yy=y+88+i*78;p=round(100*(1-c_/b));yaz_(30,yy+8,t,34);w=max(round(p*14),8);D.rounded_rectangle((520,yy+4,520+w,yy+54),8,fill=DOLU if p>=30 else MAV);yaz_(536+w,yy+8,f'%{p} daha dar',34,1)
P=P.crop((0,0,W,y+88+len(V)*78+20));P.save(S+'deniz11.png')
