"""Evcilleşme önerisi kartları: python3 tarim_hayvan_ciz.py <tarim_yabani çıktısı> <png>. Liste ve işler tasarım."""
import sys,os
ck=sys.argv[2];sys.argv=sys.argv[:2]
import tarim_hayvan_yer as y,numpy as np;from PIL import Image;import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from tarim_yabani_ciz import zemin,ex
k=y.k
L=[('spirocerus',[],'Spirocerus','sığırın yerine: et, süt, saban','#d9822b'),('toplu-otlayici',[],'Mızrak boynuzlu','sığırın yerine: et, süt, saban','#d9822b'),('tossunnoria-b5',['tossunnoria'],'Tossunnoria','koyun ve keçi: et, süt, yün','#2f7fc1'),
('palaeolama',[],'Palaeolama','lama: yük, yün, et','#2f7fc1'),('16-A',[],'Beş boynuzlu','ada keçisi: et, süt','#2f7fc1'),('15-B',[],'Dev nehir kemirgeni','domuzun yerine: et','#2f7fc1'),
('step-ati-b5',[],'Bozkır atı','sonradan: binek, çekim','#a0468c'),('dev-deve',[],'Dev deve','sonradan: yük, süt','#a0468c'),('pachyrukhos',['pachyrukhos-ada'],'Pachyrukhos','avluda: et, post','#1f9e89'),
('13-A',[],'Kaya kemirgeni','avluda: et','#1f9e89'),('16-C',['16-C-guney'],'Uçamayan yer kuşu','tavuk: yumurta, et','#1f9e89'),('protocyon',['protocyon-guneybati'],'Protocyon','köpek: bekçi, av','#555555'),('zodiolestes',[],'Zodiolestes','kedinin yerine: kemirgen avı','#555555')]
f,X=plt.subplots(7,4,figsize=(9.6,15.2),dpi=170,gridspec_kw=dict(width_ratios=[1.25,1,1.25,1],wspace=.03,hspace=.3));[x.axis('off') for x in X.ravel()]
for i,(a,ek,ad,isi,c) in enumerate(L):
    r,s=divmod(i,2);p,m=X[r,2*s],X[r,2*s+1]
    p.imshow(Image.open(os.environ['ATLAS_REPO']+f'/data/tur/{a}.webp').convert('RGB'));p.set_title(ad+'\n',loc='left',fontsize=11,fontweight='bold',color=c,pad=2);p.text(0,1.03,isi,transform=p.transAxes,fontsize=8.5,color='#333')
    q=zemin();v=np.any([y.yer(z) for z in [a]+ek],0);q[v]=to_rgb(c);m.imshow(q,extent=ex,aspect=1.22,interpolation='nearest')
    for n,(u,b) in k.HM.items():m.text(u,b,str(n),ha='center',va='center',fontsize=5,color='white',bbox=dict(boxstyle='circle,pad=.15',fc='#333',ec='none'))
f.savefig(ck,bbox_inches='tight',pad_inches=.12)
