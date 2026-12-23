"""Kapı takvimi: eğiklik döngüsü atlasın aylarından (uretim/gok/aylar.json), sabit noktalar atlasın tarihinden.
Ortam: ATLAS_REPO, ATLAS_GECICI (çıktı: takvim_ay.png, sl_ay.npy). Ayrıntı ve varsayımlar: atlas-kapi-takvimi.md"""
import os,json,numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/';AY=json.load(open(os.environ['ATLAS_REPO']+'/uretim/gok/aylar.json'))
FZ=[4000,3670,3340,3010,2680,2350,2020,1690,1360,1030,700,370,0];T=np.arange(0,4001)
S3=18.85                                      # gezegen yörünge düzleminin gerilemesi, "/yıl (Güneş Sistemi; VARSAYIM)
p=1296000/AY['eksen_presesyonu_yil']          # "/yıl
donem=lambda s3=S3:1296/(p-s3)                # bin yıl
P=donem();SAL=2.4*(50.4-S3)/(p-S3)            # derece, Dünya'nın 2,4 derecesinden ölçekli
def egri(P,dip_k=1.,dalga=0.):
    """dip_k: erken dipleri çarpar; dalga: erken diplere sonraki buzulların dalgalanmasını ekler (0 yok, 1 tam)."""
    son=[10.,130.]                            # buzul sonları, bin yıl önce
    while son[-1]<4300:son.append(son[-1]+(3*P if son[-1]<850 else P))
    tepe=lambda t:0. if t<100 else 6. if t<900 else np.interp(t,[900,2600,2700,4000],[4,6,12,18])
    def dip(t):
        if t<100:return -120.
        d=.14*np.sin(2*np.pi*t/1200+1)+.10*np.sin(2*np.pi*t/405)
        if t<=900:return max(-120.,np.interp(t,[0,900],[-120,-112])*(1+d))
        # sahibinin değerleri: 1,0 MYÖ -60 m, 2,6 MYÖ -50 m; 2,6'dan öncesi VARSAYIM
        g=-60+(t-1000)/160 if t<=2620 else np.interp(t,[2650,4000],[-22,-8])
        return g*dip_k*(1+dalga*d)
    x,y=[0,8],[0,0]
    for s,e in zip(son,son[1:]):
        d=e-s;er=min(12,.25*d);k=dip(s)
        x+=[s+er*.85,s+er*.85+.25*d,s+.62*d,e-.1*d,e+.5];y+=[k,k*.72,k*.42,tepe(e),tepe(e)]
    x,y=np.array(x),np.array(y);o=np.argsort(x,kind='stable');return np.interp(T,x[o],y[o])
w=[(T<=FZ[k])&(T>FZ[k+1]) if k<11 else T<=FZ[k] for k in range(12)]
def ozet(q):
    e=np.diff(np.r_[0,q.astype(int),0]);A,B=np.where(e==1)[0],np.where(e==-1)[0]
    L=[b-a for a,b in zip(A,B) if 900<a<2650];K=[A[i+1]-B[i] for i in range(len(A)-1) if 900<B[i]<2650]
    G=[b-a for a,b in zip(A,B) if b<=900];H=[A[i+1]-B[i] for i in range(len(A)-1) if B[i]<900]
    return dict(faz=[round(100*q[m].mean()) for m in w],ilk=int(T[q].max()),erken=(len(L),round(np.mean(L)),max(L)),erken_kapali=(round(np.mean(K)),max(K)),gec=(len(G),round(np.mean(G))),gec_kapali=round(np.mean(H)))
if __name__=='__main__':
    g=AY['gelgit']['aylar_toplam_ay'];print('p %.2f donem %.1f salinim %.2f | gelgitten p %.2f'%(p,P,SAL,15.9+34.5*g),'| s3 15-22 icin donem %.1f-%.1f'%(donem(15),donem(22)))
    s=egri(P);np.save(S+'sl_ay.npy',s);print('capa',s[0],s[20],s[130],s.min(),'dongu 900-2600:',round(1700/P))
    for n,h in(('ada',-21),('guney',-45)):
        print(n,ozet(s<=h))
        for ad,q in(('esik -10',s<=h-10),('esik +10',s<=h+10),('dip x0.9',egri(P,.9)<=h),('dip x1.1',egri(P,1.1)<=h),('esik -3',s<=h-3),('esik +3',s<=h+3),('dalgali',egri(P,1,1)<=h),('P33',egri(33)<=h),('P40',egri(40)<=h)):
            z=ozet(q);print('  ',ad,z['faz'],z['ilk'],z['erken_kapali'])
    tr=lambda v:f'{v:.1f}'.replace('.',',')
    f=plt.figure(figsize=(15,7.4),facecolor='white')
    f.text(.03,.95,'Dünyam’ın kapı takvimi',fontsize=22,fontweight='bold',color='#191919')
    f.text(.03,.905,f'Üç ayın eksen presesyonu 23.920 yıl: eğiklik {tr(P)} bin yılda bir {tr(SAL)}° salınır. Siyah noktalar sabit değerler.',fontsize=12,color='#666')
    x=f.add_axes([.135,.42,.84,.40]);x.plot(T/1000,s,color='#666',lw=1);x.set_ylim(-130,25)
    for h,c,l in((-21,'#f47230','ada −21 m'),(-45,'#257de0','güney −45 m')):x.axhline(h,color=c,lw=1.4);x.text(3.985,h-3,l,va='top',fontsize=10.5,color='#191919')
    x.plot([0,.02,.13,1,2.6],[0,-120,6,-60,-50],'o',ms=7,color='#191919',clip_on=False);x.set_ylabel('Deniz seviyesi, m',color='#666',fontsize=11)
    z=f.add_axes([.135,.09,.84,.29]);z.set_ylim(3,0)
    for j,(n,q,c) in enumerate((('Köprü Kıstağı',T<=3000,'#00b894'),('Ada',s<=-21,'#f47230'),('Güney kapısı',s<=-45,'#257de0'))):
        z.fill_between(T/1000,j+.06,j+.62,where=q,step='mid',color=c,lw=0);z.text(4.03,j+.35,n,ha='right',va='center',fontsize=12.5,fontweight='bold',color='#191919')
        for k in range(12):z.text((FZ[k]+FZ[k+1])/2000,j+.8,f'%{100*q[w[k]].mean():.0f}',ha='center',va='center',fontsize=10,color='#666')
    for q in(x,z):
        q.set_xlim(4,0);[q.axvline(k/1000,color='#e7e7e7',lw=.8,zorder=0) for k in FZ];[q.spines[l].set_visible(False) for l in q.spines];q.tick_params(length=0,colors='#666',labelsize=10.5)
    x.set_yticks([0,-40,-80,-120]);x.xaxis.tick_top();x.set_xticks([(FZ[k]+FZ[k+1])/2000 for k in range(12)]);x.set_xticklabels([f'Faz {k}' for k in range(1,13)])
    z.set_yticks([]);z.set_xticks([4,3,2,1,0]);z.set_xticklabels(['4 milyon yıl önce','3','2','1','bugün']);f.savefig(S+'takvim_ay.png',dpi=130)
