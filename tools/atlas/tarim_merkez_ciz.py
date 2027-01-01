"""Tarım merkezleri ve tarihleri: python3 tarim_merkez_ciz.py <tarim_yabani çıktısı> <png>. Tarih = 10.000 - (11.700 - Yeryüzü tarihi), yıl önce (VARSAYIM: aynı ekin aynı gecikmeyle)."""
import sys;ck=sys.argv[2];sys.argv=sys.argv[:2]
import numpy as np,matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;import tarim_yabani_kume as k;from tarim_yabani_ciz import YURT,zemin,ex
d=lambda y:10-(11.7-y)
# (ad, no, harita yeri, [(ekin, ekime başlama Yeryüzü bin yıl, yerleşme aralığı Yeryüzü)])
M=[('Kuzeybatı',6,(-33,37),'Buğday',None,(10.6,9.9)),('Güneybatı',3,(-28,8),'Manyok, mısır',10.35,(8.7,8.7)),('Güney ortası',2,(-2,14),'Çeltik',10.0,(6.9,6.6)),('Güneydoğu',1,(13,11),'Sorgum',None,(5.5,5.0))]
SON=[('Sığır yerine Spirocerus',6,10.3,10.3),('Palaeolama',1,6.0,5.0),('Bozkır atı',8,4.2,4.2)]
R={h:c for _,h,c,_ in YURT};R[8]='#555555'
if __name__=='__main__':
    for m in M+SON:print(m[0],[round(d(x),2) for x in (m[5] if len(m)>4 else m[2:4])],'ekim' ,round(d(m[4]),2) if len(m)>4 and m[4] else None)
    f,(x,t)=plt.subplots(2,1,figsize=(7.4,11.2),dpi=200,gridspec_kw=dict(height_ratios=[2.3,1],hspace=.06));q=zemin()
    for ad,h,c,es in YURT[:4]:
        n=sum((k.Z[e]&(k.halk==h)).astype(int) for e in es.split())>=2;q[n]=to_rgb(c)
    x.imshow(q,extent=ex,aspect=1.22,interpolation='nearest');x.axis('off');x.set_title('Tarımın doğduğu dört merkez',loc='left',fontsize=14,fontweight='bold')
    for h,(a,b) in k.HM.items():x.text(a,b,str(h),ha='center',va='center',fontsize=7.5,fontweight='bold',color='white',bbox=dict(boxstyle='circle,pad=.22',fc='#333',ec='white',lw=.7))
    for (ad,h,_,ek,_,(y0,y1)),(a,b) in zip(M,[(-21,43.5),(-44,18.5),(-17,23.5),(9,23.5)]):
        u='yaklaşık %s yıl önce'%f'{round(d((y0+y1)/2)*10)*100:,}'.replace(',','.');x.text(a,b,f'{ad}: {ek}\n{u}',fontsize=8.8,color=R[h],fontweight='bold',va='top',linespacing=1.35,bbox=dict(fc='white',ec='none',alpha=.82,pad=2))
    x.annotate('boğaz: 15 ve 21 km',(7,9.8),(-1,1),fontsize=8,color='#333',ha='center',arrowprops=dict(arrowstyle='-',color='#333',lw=.8))
    L=[(f'{m[0]}: {m[3].split(", ")[-1].lower()}',m[1],m[4],m[5]) for m in M]+[(s[0],s[1],None,s[2:]) for s in SON]
    for i,(ad,h,e,(y0,y1)) in enumerate(L):
        a,b=d(y0),d(y1);a,b=(a+.12,b-.12) if a-b<.2 else (a,b)
        if e:t.plot([d(e),a],[i,i],color=R[h],lw=2,ls=(0,(1.5,1.2)))
        t.barh(i,a-b,left=b,height=.5,color=R[h]);t.text(10.25,i,ad,ha='right',va='center',fontsize=8.8,color='#222')
    t.axvspan(2,3,color='#ddd',zorder=0);t.text(2.5,-.75,'büyük ölçek\nhedefi',ha='center',va='center',fontsize=7.5,color='#555');t.set_xlim(10.1,0);t.set_ylim(len(L)-.4,-1.2);t.set_yticks([]);t.set_xticks(range(0,11,2),['bugün']+[f'{i}.000' for i in range(2,11,2)],fontsize=8);t.set_xlabel('yıl önce (kalın: evcil hale gelme; noktalı: yabanisini ekme)',fontsize=8);[s.set_visible(False) for s in t.spines.values()];t.tick_params(length=0);t.grid(axis='x',color='#eee');t.set_axisbelow(True)
    f.savefig(ck,bbox_inches='tight',pad_inches=.15)
