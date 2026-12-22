import json,numpy as np
from PIL import Image
from scipy import ndimage as nd
K=__import__('os').environ['ATLAS_REPO']+'/girdi/';Image.MAX_IMAGE_PIXELS=None
k=json.load(open(K+'tektonik/kayit.json'));e=k['egri_16k'];print(e)
s=np.asarray(Image.open(K+'dunyam_ana_16k.png'),np.float32);print(s.shape)
lon=np.arange(-45,45,.03);lat=np.arange(65,-3,-.03);LO,LA=np.meshgrid(lon,lat)
Y=((90-LA)/180*2048-.5-k['oy'])/k['sy'];X=((LO+180)/360*4096-.5-k['ox'])/k['sx']
pk=.03/(180/2048)/k['sy'];print('hucre basina 16k piksel',pk)
E8=np.ones((3,3))
import os
from PIL import Image as I
G=json.load(open(K+'../data/atlas.json'))['data']['regions']['global']['bounds']
dk=np.array(I.open(K+'../data/doku.png').convert('RGB'))[...,0]/255
kr=nd.map_coordinates(dk,[(G[3]-LA)/(G[3]-G[1])*dk.shape[0]-.5,(LO-G[0])/(G[2]-G[0])*dk.shape[1]-.5],order=1)>=.5
for sg in(.45,1.0):
    g=nd.map_coordinates(nd.gaussian_filter(s,sg*pk),[Y,X],order=1,mode='nearest')
    d=np.where(kr,0,np.maximum(float(e['derin_m'])*np.clip(1-g/float(e['deniz']),0,1)**(1/float(e['derin_us'])),.1))
    np.save(__import__('os').environ['ATLAS_GECICI']+f'/d{sg}.npy',d.astype(np.float32))
    px=lambda lo,la:(int((65-la)/.03),int((lo+45)/.03))
    N={'buyuk':(20,45),'gb':(-25,15),'ada':(-10.7,31.5),'adacik':(6.9,9.4)}
    print('sm',sg,{a:float(d[px(*p)]) for a,p in N.items()})
    def esik(a,b,yasak):
        m0=d.copy()
        for(x0,x1,y0,y1) in yasak:m0[(LO>x0)&(LO<x1)&(LA>y0)&(LA<y1)]=1e9
        lo,hi=0,2000
        while hi-lo>.5:
            c=(lo+hi)/2;L,_=nd.label(m0<=c,E8);q=L[px(*N[a])];lo,hi=(lo,c) if q and q==L[px(*N[b])] else (c,hi)
        return round(hi,1)
    kis=(-31,-26,29.5,33);ic=(-20,2,12,36)  # ic deniz ve ada kapatilir: yalniz guney kapisi
    gun=(-3,14,3,14)
    print(' guney kapisi tam',esik('buyuk','gb',[kis,ic]),' adacik-buyuk',esik('buyuk','adacik',[kis,ic]),'adacik-gb',esik('gb','adacik',[kis,ic]))
    print(' ada-buyuk (guney kapali, kistak kapali)',esik('ada','buyuk',[kis,gun,(-30,-5,3,27)]),'ada-gb',esik('ada','gb',[kis,gun,(-24,20,33,45),(-5,20,3,45)]))
    print(' kistak haric kuzeybati: buyuk-gb ada uzerinden/iç deniz',esik('buyuk','gb',[kis,gun]))
    for t in(20,40,60,120):print(t,'yeni kara %',100*((d<=t)&~kr).sum()/kr.sum())
