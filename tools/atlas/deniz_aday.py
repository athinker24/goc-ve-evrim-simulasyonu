"""Yeni deniz hayvanı adaylarına yer var mı: python3 deniz_aday.py (önce deniz_faz.py 12). Bugün ve son buzulda uygun yer, bin km2; harita: ATLAS_GECICI/deniz_aday.png
Sınırlar TASARIM; yayılma ve tarih hesaplanmaz."""
import sys
_d=__file__
sys.argv=['x'];exec(open(_d.replace('aday.py','faz.py')).read().split('if __name__')[0])
z=np.load(S+'deniz_f12.npz')
def aday(u):
    g=lambda x:z[f'{u}_{x}'];dn,d,k,s,yk,ag,tat=map(g,('deniz','d','k','s','yuk','agiz','tat'));ky_=nd.distance_transform_edt(dn)*8;p=lambda a,x,y:(a>=x)&(a<=y);sig=lambda l:(d<=l)|(ky_<=9);I=z['ic' if u=='serin' else 'ici'];o=dn&~tat
    return {'Kıyı ahtapotu':o&sig(60)&p(k,8,20),'Dev avcı ahtapot':o&(d>150)&(ky_<400)&p(k,4,16),'Yelkenli ahtapot':o&(d>200)&(k>=17),'Düz kabuklu':o&p(d,60,500)&p(k,6,18),'Sarmal kabuklu':o&p(d,30,300)&(k>=18),
     'Dev deniz kaplumbağası':o&(s>=20)&(k>=14)&(ky_<600),'Deniz akrebi':dn&ag&(d<=40)&p(k,3,20),'Kütük zambağı':o&(d>100)&p(k,8,24)&(ky_<700),'Süzgeçli zırhlı':o&(d>100)&p(k,-2,12),'Deniz varanı':o&sig(15)&(k>=18)}
M={u:aday(u) for u in('ilik','serin')}
for t in M['ilik']:
    a=lambda u,m:round(float((A*np.where((M[u][t]&(z[u+'_d']>60)) if t in('Kıyı ahtapotu',) else False,.1,1))[M[u][t]&m].sum()));print('%-24s bugün %6d (iç deniz %5d) son buzul %6d'%(t,a('ilik',True),a('ilik',z['ici']),a('serin',True)))
# sıcaklık sınırı sınaması: kışın en az kaç derece isterse son buzulda ne kalır
for t,der,yz in(('Yelkenli ahtapot',200,0),('Dev deniz kaplumbağası',0,1),('Sarmal kabuklu',30,0),('Deniz varanı',0,0)):
    r=[]
    for e in(12,14,16,18,20):
        for u in('ilik','serin'):
            g=lambda x:z[f'{u}_{x}'];dn=g('deniz')&~g('tat');ky_=nd.distance_transform_edt(g('deniz'))*8
            m=dn&(g('d')>der)&(g('k')>=e)
            if t=='Sarmal kabuklu':m&=g('d')<=300
            if yz:m&=(g('s')>=e+4)&(ky_<600)
            if t=='Deniz varanı':m&=(g('d')<=15)|(ky_<=9)
            r.append(round(float(A[m].sum())))
    print(t,'kış >=12,14,16,18,20 (bugün, buzul):',list(zip(r[::2],r[1::2])))
g=lambda u,x:z[f'{u}_{x}'];print('en ılık kış suyu, buzul',round(float(np.nanmax(g('serin','k')[g('serin','deniz')])),1),'bugün',round(float(np.nanmax(g('ilik','k')[g('ilik','deniz')])),1))
from PIL import Image,ImageDraw,ImageFont
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
AD=list(M['ilik']);h,w=g('ilik','deniz').shape;W=700;H=round(h*W/w);im=Image.new('RGB',(W*2+60,(H+54)*5+20),'#f6f1e4');dr=ImageDraw.Draw(im)
for i,t in enumerate(AD):
    m=nd.binary_dilation(M['ilik'][t],iterations=2)&g('ilik','deniz');c=np.zeros((h,w,3),np.uint8);c[:]=(196,184,154);c[g('ilik','deniz')]=(216,229,234);c[m]=(190,60,40)
    x,y=20+(i%2)*(W+20),10+(i//2)*(H+54);dr.text((x,y+8),t,fill='#2a2a2a',font=f(28));im.paste(Image.fromarray(c).resize((W,H),Image.LANCZOS),(x,y+46))
im.save(S+'deniz_aday.png');print(im.size)
