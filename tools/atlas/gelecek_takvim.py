"""Geleceğin kapı takvimi: python3 gelecek_takvim.py [ciz]. ritim.py'nin son 0,9 milyon yıllık kalıbını (üç eğiklik salınımında bir buzul) bugünden 1650 bin yıl ileri uzatır.
Ortam: ATLAS_REPO, ATLAS_GECICI (çıktı: sl_gelecek.npy; ciz ile gelecek_takvim.png). Varsayımlar: atlas-gelecek-takvimi.md"""
import os,sys,numpy as np,ritim as R
SON=1650;T=np.arange(0,SON+1)
def egri(P=R.P,k=1.,tepe=(6.,0.),bas=10.):
    """T: bugünden sonra bin yıl. k dipleri çarpar. Bugünkü ılık çağ 0 m; sonrakiler +6 m (geçmişteki 0,1-0,9 MYÖ ile aynı)."""
    d=3*P;x,y=[],[];b=-bas;t=0.
    def dip(u):t=-u;return max(-120.,-120*(1+.14*np.sin(2*np.pi*t/1200+1)+.10*np.sin(2*np.pi*t/405)))*k
    while b<SON+200:
        e,s=b,b+d;m=tepe[1] if b<0 else tepe[0];q=dip(s);er=12
        x+=[e-.5,e+.1*d,s-.62*d,s-er*.85-.25*d,s-er*.85];y+=[m,m,q*.42,q*.72,q];b=s
    return np.interp(T,x,y)
def ac(q):
    e=np.diff(np.r_[0,q.astype(int),0]);return list(zip(np.where(e==1)[0],np.where(e==-1)[0]))
if __name__=='__main__':
    s=egri();np.save(R.S+'sl_gelecek.npy',s);print('dongu %.1f'%(3*R.P),'dip',round(s.min()),'tepe',round(s.max()))
    print('ILIK (deniz >= 0):',ac(s>=0));print('dipler:',[(int(a+np.argmin(s[a:b])),round(float(s[a:b].min()))) for a,b in ac(s<=-45)])
    F=[(330*i,330*(i+1)) for i in range(5)]
    for n,h in(('ada',-21),('guney',-45)):
        print(n,ac(s<=h),[round(100*(s[a:b]<=h).mean()) for a,b in F])
        for ad,z in(('P33',egri(33)),('P40',egri(40)),('dip x0.8',egri(k=.8)),('dip x0.5',egri(k=.5))):print('  ',ad,[round(100*(z[a:b]<=h).mean()) for a,b in F],'ilk',ac(z<=h)[0][0],'ılık son iki',ac(z>=0)[-2:])
    g=np.load(R.S+'sl_ay.npy')[:900];print('geçmiş 0,9: güney %',round(100*(g<=-45).mean()),'ılık (>=0) %',round(100*(g>=0).mean()),'gelecek',round(100*(s<=-45).mean()),round(100*(s>=0).mean()))
    if 'ciz' in sys.argv:
        plt=R.plt;plt.rcParams['font.family']='DejaVu Sans';f,(x,z)=plt.subplots(2,1,figsize=(8,4.9),dpi=200,gridspec_kw=dict(height_ratios=[3,1],hspace=.2),sharex=True)
        x.plot(T,s,color='#666',lw=1.2);x.axhline(-45,color='#257de0',lw=1.1);x.text(1655,-45,' kapı eşiği\n −45 m',fontsize=8.5,va='center',color='#257de0')
        for a,b in ac(s>=0):x.axvspan(a,b,color='#f3c77b',lw=0,alpha=.75)
        a,b=ac(s>=0)[-1];x.annotate('insan (öneri)',((a+b)/2,8),(1290,27),fontsize=9.5,weight='bold',color='#a33f10',arrowprops=dict(arrowstyle='-',color='#a33f10'));x.set_ylim(-128,38);x.set_ylabel('Deniz, m',color='#666');x.set_yticks([0,-40,-80,-120]);x.text(0,41,'Sarı: bugünkü gibi ılık çağ',fontsize=9,color='#8a6414')
        z.fill_between(T,0,1,where=s<=-45,step='mid',color='#257de0',lw=0);z.set_yticks([]);z.set_ylabel('Güney\nkapısı\naçık',rotation=0,ha='right',va='center',fontsize=9)
        for q in(x,z):[q.axvline(330*i,color='#ddd',lw=.8,zorder=0) for i in range(6)];[c.set_visible(False) for c in q.spines.values()];q.tick_params(length=0,colors='#666');q.set_xlim(0,1650)
        for i in range(5):z.text(330*i+165,1.07,f'Dönem {13+i}',ha='center',va='bottom',fontsize=9.5)
        z.set_xticks([330*i for i in range(6)]);z.set_xticklabels(['bugün','330','660','990','1320','1650\nbin yıl sonra'],fontsize=8.5);z.tick_params(axis='x',pad=5);x.set_title('Gelecek 1,65 milyon yıl: buzullar ve güney kapısı',loc='left',fontsize=12.5,weight='bold');f.savefig(R.S+'gelecek_takvim.png',bbox_inches='tight',pad_inches=.12)
