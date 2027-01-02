"""Gemicilik basamakları: python3 son_gemi_cag.py <yayil> <nüfus> <gemici.npz> <çıktı.npz>. Denizden kazanç (son_gemici.py) en çok biriken kıyı ilk bulur; eşik, ilk yer YEL (4200: yelken, gerçekte İÖ 3500 dolayı), GEM (2600: açık deniz yük gemisi, İÖ 1500 dolayı), RUZ (1460: mevsim rüzgârıyla doğrudan geçiş, İÖ 100 dolayı) yıl önce çıkacak biçimde ayarlı; saat çarpanı 0,81.
Bilgi kıyı boyunca VY 3, VG 5, VR 8 km/yıl, karada üçte biri; 300 km içinde çiftçi olmayan kıyı ve denizde altıda bir; her basamak kendi aşabildiği denizi aşarak yayılır. Açılan deniz, karadan uzaklığı: kayık 30, yelken 75, gemi 300 km (iki kıyı arası bunun iki katı), rüzgâr bilgisi sınırsız. VARSAYIM."""
import sys,os,numpy as np;[os.environ.pop(x,None) for x in('GEMI','ACIK','COL')];import son_maden as m;from scipy import ndimage as nd
E,K,la,lo,halk,yer,KM,H,W=m.E,m.K,m.la,m.lo,m.halk,m.yer,m.KM,m.H,m.W
G=np.load(sys.argv[3]);ys=G['ys'];V=G['V'];yy=np.arange(5500,-1,-50);ku=np.cumsum(V,0);kum=np.array([ku[-1]+V[-1]*(2000-y)/500 if y<2000 else [np.interp(-y,-ys,ku[:,q]) for q in range(V.shape[1])] for y in yy]) # 2.000'den sonra son hızla birikir
deniz_u=nd.distance_transform_edt(K)*KM;ky=(K&(deniz_u<=60))|((~K)&(m.off<=30));ka=np.argwhere(ky&K);son=V[-1]
def nok(q):r=ka[np.hypot((ka[:,0]-np.abs(la-G['la'][q]).argmin()),(ka[:,1]-np.abs(lo-G['lo'][q]).argmin())*.9).argmin()];return tuple(r)
import heapq;cs=m.cs
def kcephe(k,hiz,men):
    yol=K|((~K)&(m.off<=men))
    t=np.full((H,W),np.inf);q=[]
    for (i,j),y in k:t[i,j]=min(t[i,j],-y);heapq.heappush(q,(-y,i,j))
    while q:
        u,i,j=heapq.heappop(q)
        if u>t[i,j] or u>0:continue
        v0=(hiz if not K[i,j] or deniz_u[i,j]<=60 else hiz/3)/(1 if (m.yer_y if not K[i,j] else yer)[i,j]>=-u else 6)
        for a in(-1,0,1):
            for c in(-1,0,1):
                x,y=i+a,j+c
                if (a or c) and 0<=x<H and 0<=y<W and yol[x,y]:
                    v=u+np.hypot(a,c*cs[i])*KM/v0
                    if v<t[x,y]:t[x,y]=v;heapq.heappush(q,(v,x,y))
    return np.where(t<=0,-t,-1.)
def cag(ilk,hiz,men,ad):
    o=kum[np.abs(yy-ilk).argmin()].max() if ilk>0 else None;k=[]
    if o is None:q=kum[-1].argmax();k=[(nok(q),ilk)];yer_=[(q,ilk)]
    else:
        ic=np.where((kum>=o).any(0),yy[(kum>=o).argmax(0)],-1);t=np.full((H,W),-1.);yer_=[]
        for q in sorted(np.flatnonzero(ic>0),key=lambda q:-ic[q]):
            p=nok(q)
            if ic[q]>t[p]:k.append((p,ic[q]));yer_.append((q,int(ic[q])));t=kcephe(k,hiz,men)
    t=kcephe(k,hiz,men);print(ad,'başladığı yerler',[(round(float(G['lo'][q]),1),round(float(G['la'][q]),1),'halk',int(G['h'][q]),y) for q,y in yer_]);return t
if __name__=='__main__':
    tY=cag(E('YEL',4200),E('VY',3),75,'yelken');tG=cag(E('GEM',2600),E('VG',5),300,'açık deniz gemisi');tR=cag(E('RUZ',1460),E('VR',8),1e5,'mevsim rüzgârı');tG=np.minimum(tG,np.where(tY>0,tY,tG));n=np.nan_to_num(np.load(sys.argv[2])['n2000'])
    f=lambda t,km:nd.maximum_filter(t,2*int(round(2*km/KM))+1);s=~K;ac=np.full((H,W),-1.);ac=np.where(s&(m.off<=30),1e5,ac)
    for t,km in((tY,75),(tG,300)):ac=np.where(s&(m.off<=km),np.maximum(ac,f(t,km)),ac)
    ac=np.where(s,np.maximum(ac,E('RUZ',1460)*(E('RUZ',1460)>0)-100),ac)
    print('halk | kıyı nüfusunun yarısına varış: yelken, açık deniz gemisi, mevsim rüzgârı')
    for h in range(1,13):
        z=ky&K&(halk==h);w=n[z]
        if w.sum()<1:z=ky&K&(halk==h);w=m.Y['A'][z]
        print(h,*['%6d'%m.np.sort(t[z])[::-1][np.searchsorted(np.cumsum(w[np.argsort(-t[z])]),w.sum()/2)] for t in(tY,tG,tR)],'kıyı nüfusu bin %.0f'%(n[z].sum()/1e3))
    gG=np.where(s&(m.off<=300),f(tG,300),-1);gG=np.where(s&(m.off<=30),f(tG,30),gG)
    np.savez_compressed(sys.argv[4],gG=gG,ac=ac,tY=tY,tG=tG,tR=tR,K=K,la=la,lo=lo)
