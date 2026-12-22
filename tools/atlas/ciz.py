import numpy as np,json
from scipy import ndimage as nd
S=__import__('os').environ['ATLAS_GECICI']+'/'
SP=json.load(open(__import__('os').environ['TUR_REPO']+'/data/species.json'))
O=json.load(open(S+'sonuc.json'));Z=np.load(S+'maske.npz');E=np.load(S+'ortam.npz')
A=E['A'];kara=E['kara'];parca=E['parca'];yan=Z['yan'];sh=A.shape
M={t:np.unpackbits(Z['m_'+t])[:A.size].reshape(sh).astype(bool) for t in SP}
m=lambda t:np.mean(SP[t]['kutle_kg']);kd=lambda t:SP[t]['kademe']
et=lambda t:'etobur' in kd(t) or kd(t)=='surungen'
ada=(yan==4)|((parca!=1)&kara)
def K(t):
    b=SP[t]['koken_bolge'];return ada if b==16 else ((yan==3)|(yan==4) if b>=11 else (yan>0)&(yan<=2))
grup=lambda t:'ada' if SP[t]['koken_bolge']==16 else('K' if SP[t]['koken_bolge']>=11 else 'B')
grup=lambda t:'ada' if SP[t]['koken_bolge']==16 else('K' if SP[t]['koken_bolge']>=11 else 'B')

from PIL import Image as _I
_D=__import__('os').environ['ATLAS_REPO']+'/data/';_k=json.load(open(_D+'tektonik.json'))['blok_kesit'];_b=np.array(_I.open(_D+'blok.png'))
_i=np.argwhere(_b==9).mean(0);KX=(_k[0]+_i[1]/_b.shape[1]*(_k[2]-_k[0]),_k[3]-_i[0]/_b.shape[0]*(_k[3]-_k[1]));print('kistak',KX)

import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.colors import ListedColormap,BoundaryNorm
plt.rcParams['font.family']='Inter'
R=json.load(open(S+'sinif.json'));R['pelagornis-b1']['s']='dar'
C={'yer':'#257de0','dar':'#f2a600','karsi':'#6a4ce2','av':'#dc3c3d'}
AD={'yer':'Yer buluyor','dar':'Yer dar','karsi':'Yalnız karşı kıtada','av':'Yeri var, avı yok'}
SI={'yer':'o','dar':'D','karsi':'s','av':'X'}
from collections import Counter
cn=Counter(r['s'] for r in R.values());print(cn)
json.dump(R,open(S+'sinif_son.json','w'),ensure_ascii=False)
# ---- pano
bol={1:'Soğuk orman',2:'Ilık vadi',3:'Kuru step',4:'Tundra',5:'Büyük bozkır',7:'Muson ovası',8:'Tropik kıyı',9:'Sis çölü',10:'Kuru vadi',11:'Sis kıyısı',12:'İç çöl',13:'Maki',14:'Yağmur ormanı',15:'Savan',16:'Ada'}
cols=[[1,2,3,4,16],[5,7,8,10],[9,11,12,13,14,15]]
fig,ax=plt.subplots(1,3,figsize=(16,15.5),facecolor='white')
rows=[]
for c in cols:
    r=[]
    for b in c:
        r.append(('h',b));r+= [('t',t) for t in sorted([t for t in R if R[t]['b']==b],key=lambda t:-max(R[t]['kb'],1))]
    rows.append(r)
mx=max(map(len,rows));print([len(r) for r in rows])
for a,r in zip(ax,rows):
    a.set_xscale('log');a.set_xlim(2,8000);a.set_ylim(mx-.4,-.8)
    for g in(10,100,1000):a.axvline(g,color='#e7e7e7',lw=.8,zorder=0)
    for i,(k,v) in enumerate(r):
        if k=='h':
            a.text(-.62,i+.12,f'Eski Bölge {v}: {bol[v]}',transform=a.get_yaxis_transform(),fontsize=11.5,fontweight='bold',color='#191919',va='center');continue
        q=R[v];s=q['s'];x=max(q['kb'],2.2)
        a.plot([2,x],[i,i],color=C[s],lw=2.4,solid_capstyle='butt',alpha=.45);a.plot(x,i,SI[s],color=C[s],ms=8,mec='white',mew=1)
        if s=='karsi':a.plot(q['cb'],i,SI[s],mfc='white',mec=C[s],mew=1.8,ms=7.5)
        n=q['ad'].replace(' (Bölge 5 kolu)',' (B5 kolu)').replace(' (hibrit)','')
        if v=='tossunnoria':n='Tossunnoria pseudibex'
        n=n if len(n)<35 else n[:33]+'…'
        a.text(-.02,i,n+(' †' if q['son'] else ''),transform=a.get_yaxis_transform(),ha='right',va='center',fontsize=9.5,color='#191919' if s!='yer' else '#444')
    a.set_yticks([]);[a.spines[z].set_visible(False) for z in('left','right','top')];a.spines['bottom'].set_color('#c2c2c2')
    a.set_xticks([10,100,1000]);a.set_xticklabels(['10 bin','100 bin','1 milyon']);a.minorticks_off();a.tick_params(colors='#666',length=0,labelsize=9.5)
    a.set_xlabel('En büyük kesintisiz yaşam alanı, km²',fontsize=9.5,color='#666')
fig.subplots_adjust(left=.17,right=.985,top=.9,bottom=.045,wspace=.72)
fig.text(.015,.972,'107 türden 89’u atlasta kendi kıtasında yer buluyor',fontsize=21,fontweight='bold',color='#191919')
fig.text(.015,.95,'Alan, türün geldiği kıtada ölçüldü. † simülasyonun sonunda sönmüş. İçi boş kare: aynı türün karşı kıtadaki alanı. Eksen logaritmik.',fontsize=11.5,color='#666')
fig.legend(handles=[plt.Line2D([],[],marker=SI[s],color=C[s],lw=0,ms=9,label=f'{AD[s]} ({cn[s]})') for s in C],loc='upper left',bbox_to_anchor=(.008,.943),ncol=4,frameon=False,fontsize=11.5)
fig.savefig(S+'pano.png',dpi=130);plt.close()
# ---- haritalar
lon,lat=E['lon'],E['lat'];st=2;ext=[lon[0],lon[-1],lat[-1],lat[0]]
def zemin(a,b,alt):
    im=np.full(sh+(3,),1.);im[~kara]=(.93,.95,.97);im[kara]=(.86,.86,.86);a.imshow(im[::st,::st],extent=ext,aspect=1.18,interpolation='antialiased')
    a.set_xticks([]);a.set_yticks([]);[z.set_visible(False) for z in a.spines.values()]
    a.text(0,1.075,b,transform=a.transAxes,fontsize=14.5,fontweight='bold',color='#191919');a.text(0,1.02,alt,transform=a.transAxes,fontsize=10.5,color='#666')
def koy(a,m,c):
    im=np.zeros(sh+(4,));im[m]=matplotlib.colors.to_rgba(c);a.imshow(im[::st,::st],extent=ext,aspect=1.18,interpolation='antialiased')
def leg(a,hs):a.legend(handles=[Patch(color=c,label=l) for c,l in hs],loc='upper left',bbox_to_anchor=(-.012,-.005),ncol=3 if len(hs)>2 else 1,fontsize=11,frameon=False)
fig,axs=plt.subplots(2,2,figsize=(15,16.6),facecolor='white');axs=axs.ravel()
B=(yan>0)&(yan<=2);Kk=yan==3;bm=E['biom']
n=sum((M[t]&K(t)) for t in SP if not R[t]['son']).astype(int)
a=axs[0];zemin(a,'Tür sayısı','Herkes kendi kıtasında kalırsa, bir noktada kaç tasarlanmış tür var')
sk=['#efefef','#cce3fd','#84b9f3','#338ced','#1757ac','#0e3d7e'];ed=[0,1,4,8,12,17,99];d=np.ma.masked_where(~kara,n)
a.imshow(d[::st,::st],extent=ext,aspect=1.18,cmap=ListedColormap(sk),norm=BoundaryNorm(ed,6),interpolation='nearest')
leg(a,list(zip(sk,['yok','1-3','4-7','8-11','12-16','17 ve üstü'])))
j=np.argwhere(np.isin(yan,[3])&(E['lat'][:,None]>27)&(E['lat'][:,None]<33));
a=axs[1];zemin(a,'Savan ve kuru orman: çoğu güneybatıda','Eski Bölge 7 ve Bölge 15 türleri aynı ortamı istiyor; bağlantı güney kapısından')
sB=M['sivatherium']|M['boselaphin-b7']|M['kolobin-primat'];sK=M['15-G']|M['15-C']
koy(a,sB&sK&B,'#257de0');koy(a,sB&sK&Kk,'#f47230')
leg(a,[('#257de0',f'Büyük kıtada {A[sB&sK&B].sum():.1f} milyon km²'),('#f47230',f'Güneybatı kıtasında {A[sB&sK&Kk].sum():.1f} milyon km²')])
a=axs[2];zemin(a,'Sis kıyısı: iki fauna, tek kıyı','Eski Bölge 9 türleri büyük kıtada, 11 türleri güneybatıda doğmuştu')
s9=M['b9-primat']|M['prodolichotis'];z9=nd.binary_dilation(s9,iterations=4)&kara
koy(a,z9&B,'#257de0');koy(a,z9&Kk,'#f47230')
leg(a,[('#257de0',f'Bölge 9 türlerine kendi kıtasında kalan: {A[s9&B].sum()*1000:.0f} bin km²'),('#f47230',f'Güneybatı kıyısı, Bölge 11 türlerinin yeri: {A[s9&Kk].sum()*1000:.0f} bin km²')])
a=axs[3];zemin(a,'Avsız orman','Soğuk ormanlar: 100 kg üstü herhangi bir otoburun yaşayabildiği ve yaşayamadığı yer')
u=np.zeros(sh,bool)
for t in SP:
    if not et(t) and 'kus' not in kd(t) and m(t)>=100 and grup(t)=='B':u|=M[t]
o=np.isin(bm,[6,7]);koy(a,o&u,'#257de0');koy(a,o&~u,'#dc3c3d')
print('soguk orman',A[o].sum(),'avsiz',A[o&~u].sum())
leg(a,[('#257de0',f'Büyük otobur var: {A[o&u].sum():.1f} milyon km²'),('#dc3c3d',f'Yok: {A[o&~u].sum():.1f} milyon km²')])
KX=(-28.5,31.2)
for a in axs[:2]:
    for t,xy,d in(('Köprü Kıstağı (çöl)',KX,(-20,41.5)),('Güney kapısı (sığ boğaz)',(7,9.5),(-1,4))):
        a.annotate(t,xy=xy,xytext=d,fontsize=10.5,fontweight='bold',color='#191919',arrowprops=dict(arrowstyle='-',color='#191919',lw=1.2),bbox=dict(fc='white',ec='none',alpha=.85,pad=2))
        a.plot(*xy,'o',ms=9,mfc='none',mec='#191919',mew=1.6)
fig.subplots_adjust(left=.02,right=.98,top=.95,bottom=.045,hspace=.2,wspace=.05)
[tx.set_text(tx.get_text().replace('.',',') if 'milyon km' in tx.get_text() else tx.get_text()) for a in axs for tx in a.get_legend().get_texts()];fig.savefig(S+'harita.png',dpi=110)
for i,nm in((1,'yagmur'),(3,'savan'),(5,'iliman'),(6,'serin'),(7,'tayga'),(9,'maki'),(11,'bozkir'),(12,'tundra'),(14,'soguk col')):
    q=bm==i;print(nm,'tur ort',np.average(n[q],weights=A[q]).round(1),'buyuk otobur kapsama B',(A[q&u].sum()/A[q].sum()).round(2))
