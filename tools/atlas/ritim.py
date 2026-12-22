import os,numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family']='Inter'
S=os.environ['ATLAS_GECICI']+'/'
FZ=[4000,3670,3340,3010,2680,2350,2020,1690,1360,1030,700,370,0]
T=np.arange(0,4001)
# eksen: presesyon p=15,9+34,5m "/yil (gunes + ay torku), eğiklik donemi 1296000/(p-18,85); m = ay torku / Dunya'nin ayi
def ay(P):
    p=1296/P+18.85;m=(p-15.9)/34.5;return m,2.4*(18.85/(p-18.85))/(18.85/(50.4-18.85))
def egri(P):
    """P: egiklik donemi (bin yil). Buzul sonu her P'de; 900 bin yildan sonra 120 bin yilda bir. Capalar atlasin tarihinden."""
    son=[10.];
    while son[-1]<4300: son.append(son[-1]+(120 if son[-1]<850 else P))
    son=np.array(son)
    def tepe(t): return 6. if 100<t<900 else 0. if t<100 else np.interp(t,[900,2600,2700,4000],[4,6,12,18])
    def dip(t):
        if t<100:return -120.
        g=np.interp(t,[0,900,1000,2600,2650,4000],[-120,-112,-90,-55,-22,-8])
        return max(-120.,g*(1+.14*np.sin(2*np.pi*t/1200+1)+.10*np.sin(2*np.pi*t/405)))
    x=[0,8];y=[0,0]            # denizin kronolojisi, bugunden geriye
    for i,s in enumerate(son[:-1]):
        e=son[i+1];d=e-s;er=min(12,.25*d)
        x+=[s+er*.85,s+er*.85+.25*d,s+.62*d,e-.1*d+.0];y+=[dip(s),dip(s)*.72,dip(s)*.42,tepe(e)]
        x+=[e+.5];y+=[tepe(e)]
    x=np.array(x);y=np.array(y);o=np.argsort(x,kind='stable');return np.interp(T,x[o],y[o])
if __name__=='__main__':
    AD=[(30,'Hızlı ritim','Ay daha yakın ya da ağır'),(40,'Orta ritim','Ay Dünya’nınki gibi'),(60,'Ağır ritim','Ay daha uzak ya da hafif')]
    if os.environ.get('UC_AY'):AD=[(25.5,'Üç ay','A, B ve C aylarının toplam çekişi')]
    f=plt.figure(figsize=(15,15.6),facecolor='white')
    f.text(.03,.975,'Dünyam’ın buzul takvimi' if len(AD)==1 else 'Dünyam’ın buzul ritmi: üç aday',fontsize=22,fontweight='bold',color='#191919')
    f.text(.03,.957,'Noktalar atlasın tarihinden; döngü uzunluğu uc-ay reposundaki üç ayın gelgit çekişinden.' if len(AD)==1 else 'Üçü de atlasın tarihindeki beş noktadan geçer; fark, 2,6 ile 0,9 milyon yıl arasındaki döngünün uzunluğu.',fontsize=12,color='#666')
    for i,(P,a,b) in enumerate(AD):
        s=egri(P);np.save(S+f'sl_{P}.npy',s);m,ac=ay(P);y=.68-.315*i
        f.text(.03,y+.245,a,fontsize=15.5,fontweight='bold',color='#191919');f.text(.03,y+.228,f'{b} (Dünya’nın ayının {m:.1f} katı). 0,9 milyon yıldan önce {str(P).replace('.',',')} bin yılda bir buzul; eksen yaklaşık {ac:.1f}° salınır.'.replace(f'{m:.1f}',f'{m:.1f}'.replace('.',',')).replace(f'{ac:.1f}',f'{ac:.1f}'.replace('.',',')),fontsize=11.5,color='#666')
        x=f.add_axes([.135,y+.082,.84,.125]);x.plot(T/1000,s,color='#666',lw=.9);x.set_ylim(-140,25)
        for h,c in((-21,'#f47230'),(-45,'#257de0')):x.axhline(h,color=c,lw=1.3)
        for tt,v in((130,6),(20,-120)):x.plot(tt/1000,v,'o',ms=6,color='#191919')
        z=f.add_axes([.135,y+.012,.84,.062]);z.set_ylim(2,0)
        for j,(n,h,c) in enumerate((('Ada',-21,'#f47230'),('Güney kapısı',-45,'#257de0'))):
            q=s<=h;z.fill_between(T/1000,j+.06,j+.6,where=q,step='mid',color=c,lw=0);z.text(4.03,j+.35,n,ha='right',va='center',fontsize=11.5,fontweight='bold',color='#191919');pr=[]
            for k in range(12):
                w=(T<=FZ[k])&(T>FZ[k+1]) if k<11 else T<=FZ[k];pr.append(round(100*q[w].mean()));z.text((FZ[k]+FZ[k+1])/2000,j+.8,f'%{pr[-1]}',ha='center',va='center',fontsize=9,color='#666')
            e=np.diff(np.r_[0,q.astype(int),0]);A,B=np.where(e==1)[0],np.where(e==-1)[0]
            L=[bb-aa for aa,bb in zip(A,B) if 900<aa<2600];K=[A[r+1]-B[r] for r in range(len(A)-1) if 900<B[r]<2600]
            print(P,n,pr,'ilk',T[q].max(),'2600-900 acik suresi ort/en',np.mean(L).round(),max(L),'nabiz',len(L),'kapali ort/en',np.mean(K).round(),max(K),'ay %.2f salinim %.1f'%(m,ac))
        for q in(x,z):
            q.set_xlim(4,0);[q.axvline(k/1000,color='#e7e7e7',lw=.8,zorder=0) for k in FZ];[q.spines[l].set_visible(False) for l in q.spines];q.tick_params(length=0,colors='#666',labelsize=9.5)
        x.set_yticks([0,-40,-80,-120]);x.xaxis.tick_top();x.set_xticks([(FZ[k]+FZ[k+1])/2000 for k in range(12)]);x.set_xticklabels([f'Faz {k}' for k in range(1,13)]);z.set_yticks([]);z.set_xticks([4,3,2,1,0]);z.set_xticklabels(['4 milyon yıl önce','3','2','1','bugün'])
        print(' capa',s[0],s[20],s[130],s.min())
    f.savefig(S+('takvim_uc_ay.png' if len(AD)==1 else 'ritim.png'),dpi=115,bbox_inches='tight',pad_inches=.25)
