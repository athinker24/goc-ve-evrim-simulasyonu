"""Batıda bulunan yontma nereye yayılıyor: python3 insan_bati.py <dönem> <kapi eki>. Önce insan_kapi.py, KITA=gb insan_cakil.py ilik|serin. Kapı ağı (14 D'nin batısı): ata TASI km içindeki taşla geçinir; bilgi taşlı yerden taşlı yere, arası TASI'nın iki katını aşmayan topluluklarla geçer.
Serin uçta kapı açık. MM: işe yarar en küçük çakıl. Taş: volkanik ya da kuvars. Çıktı insan/yontma_bati<F>.npz; CIZ: harita."""
import os,sys,numpy as np;from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';F,ek=sys.argv[1:3];E8=np.ones((3,3));mm=float(os.environ.get('MM',60));TA=float(os.environ.get('TASI',20));K=np.load(S+f'insan/kapi{F}{ek}.npz');la,lo=K['la'],K['lo'];kar=K['kar'];LO,LA=np.meshgrid(lo,la);X=np.load(S+'insan_sabit.npz');km=(la[0]-la[1])*111.195;SON={};dt=nd.distance_transform_edt
for u,b,n in(('ilik','b_','N'),('serin','b_ac','N_ac')):
    g=np.load(S+f'f{F}_{u}/ortam.npz');s=np.ix_(np.abs(g['lat'][:,None]-la).argmin(0),np.abs(g['lon'][:,None]-lo).argmin(0));A=K[b];N=K[n];kara=g['kara'][s];C=np.load(S+f'insan/gb/cakil_f{F}_{u}.npz')
    assert C['vol'].shape==A.shape,(C['vol'].shape,A.shape)
    y=lambda m:dt(~m)*km<=13
    vol=(X['volk'][s]<=13)|(dt(~((X['cakil'][s]<=150)&(X['dq'][s]>0)))*km<=10)|y(C['vol']>=mm);T=(vol|(X['kuv'][s]<=13)|y(C['kuv']>=mm))&A;G=kara&(dt(~A)*km<=14.6);d=dt(~T)*km;ev=~kar&(LO<12)
    print(F,u,'ata bin: batı',round(float(N[A&ev].sum()),1),'taşlı',round(float(N[T&ev].sum()),1),'volkanik',round(float(N[A&vol&ev].sum()),1),'| karşı',round(float(N[A&kar].sum()),1),'taşlı',round(float(N[T&kar].sum()),1),'volkanik',round(float(N[A&vol&kar].sum()),1))
    def yay(t):
        L,_=nd.label(G&(d<=t),E8);c=np.bincount(L[T&vol&ev],weights=N[T&vol&ev],minlength=L.max()+1);c[0]=0;return T&(L==c.argmax())
    e=None
    for t in list(range(10,62,2))+list(range(65,205,5)):
        B=yay(t);r=(round(float(N[B&ev].sum()),1),round(float(N[B&kar].sum()),1),round(float(N[B&(LO>12)].sum()),1),round(float(LO[B].min()),1))
        if r!=e:print('   taşıma',t,'km: batıda, karşıda, 12 D doğusunda yontan bin; en batı boylam',r);e=r
    SON[u]=yay(TA);SON['T'+u]=T;SON['A'+u]=A;SON['kara'+u]=kara
    m=T&kar;o=np.flatnonzero(m.any(0));print('   karşıda taşlı ata: en doğudaki taş boylamı',round(float(LO[m].max()),2),'batıdaki yontanın en batısı',round(float(LO[SON[u]&~kar].min()),2),'aralık km',round(float((dt(~(SON[u]&~kar))*km)[m].min()),0),'| ılıkta karşıda taşlı yöreler (lon 5 derecelik, bin)',{q:round(float(N[m&(LO>=q)&(LO<q+5)].sum()),1) for q in range(-40,10,5)})
np.savez_compressed(S+f'insan/yontma_bati{F}.npz',la=la,lo=lo,kar=kar,**SON)
# buzulda geçenlerin ılıkta tutunması ve karşının içindeki taşa aralık
F0=SON['serin']&kar;A=SON['Ailik'];L,_=nd.label(SON['karailik']&(dt(~A)*km<=14.6)&(dt(~SON['Tilik'])*km<=TA),E8);i=np.unique(L[SON['Tilik']&kar&(dt(~F0)*km<=29)]);i=i[i>0];Z=SON['Tilik']&kar&np.isin(L,i);L,_=nd.label(SON['karailik']&(dt(~A)*km<=14.6),E8);print('buzulda karşıda yontan bin',round(float(K['N_ac'][F0].sum()),1),'ılıkta orada kalan',round(float(K['N'][Z].sum()),1),'çevresindeki kopuk ata topluluğu',round(float(K['N'][A&kar&np.isin(L,np.unique(L[Z]))].sum()),1) if Z.any() else 0)
R=6371;o=np.deg2rad
for u in('ilik','serin'):
    m=SON['T'+u]&kar&(LO<2);n=SON['T'+u]&kar&(LO>5);P,Q=[np.c_[np.cos(o(LA[x]))*np.cos(o(LO[x])),np.cos(o(LA[x]))*np.sin(o(LO[x])),np.sin(o(LA[x]))] for x in(m,n)]
    from scipy.spatial import cKDTree;d_,_i=cKDTree(P).query(Q);print(u,'karşıda kapı dibinden bir sonraki taşlı ataya kuş uçuşu km',round(2*R*float(np.arcsin(d_.min()/2))))
if os.environ.get('CIZ'):
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
    q=np.full(kar.shape+(3,),to_rgb('#dbe7ee'));q[SON['karaserin']]=to_rgb('#efece5');W=[('#ecd2ab','ata yaşıyor, yontma yok',SON['Aserin']),('#1f5fa8','taş var, bilgi ulaşmıyor',SON['Tserin']&~SON['serin']&(LO<12)),('#c44f1c','yontma bilgisi ulaşıyor',SON['serin'])]
    for c,_,m in W:q[m]=to_rgb(c)
    plt.rcParams['font.family']='DejaVu Sans';f,ax=plt.subplots(2,1,figsize=(7.4,7.6),dpi=200,gridspec_kw=dict(height_ratios=[1,1.35],hspace=.16));ex=(lo[0],lo[-1],la[-1],la[0])
    for x,(a,b,c,d),t in((ax[0],(-39,12,1,22),'Bütün karşı kıta'),(ax[1],(4,12,6.5,12),'Güney kapısı yakından')):
        x.imshow(q,extent=ex,aspect=1.02,interpolation='nearest');x.set_xlim(a,b);x.set_ylim(c,d);x.set_title(t,loc='left',fontsize=11);x.tick_params(length=0,colors='#555',labelsize=9);[k.set_visible(False) for k in x.spines.values()]
    ax[0].set_xticks([-30,-15,0],['30° B','15° B','0°']);ax[0].set_yticks([5,15],['5° K','15°']);ax[1].set_xticks([5,8,11],['5° D','8°','11°']);ax[1].set_yticks([8,10,12],['8° K','10°','12°'])
    ax[1].text(6.1,6.8,'karşı kıta',fontsize=10,ha='center',color='#333');ax[1].text(10.7,6.8,'ev',fontsize=10,ha='center',color='#333')
    f.legend(handles=[Patch(color=c,label=n) for c,n,_ in W],loc='lower center',ncol=3,fontsize=9.5,frameon=False,bbox_to_anchor=(.5,.03));f.suptitle(f'Dönem {F}: batıda bulunan yontma, buzul doruğu, kapı açık',x=.125,y=.94,ha='left',fontsize=12.5,weight='bold');f.savefig(os.environ['CIZ'],bbox_inches='tight',pad_inches=.12)
