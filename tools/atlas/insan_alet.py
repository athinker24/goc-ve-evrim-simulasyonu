"""Yontulmuş taş nerede başlar: yöre yöre fırsat. python3 insan_alet.py 1 2 3 ... Önce o dönemlerin insan_donem.py çıktısı.
Ata nüfusu (orman insansısıyla rekabetten sonra, UZAN .5), volkanik taşa ulaşma, leş koşulu (otobur ESIK kg/km2 üstü), sırtlanlı / sırtlansız, Megantereon'lu."""
import os,sys,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));S=os.environ['ATLAS_GECICI']+'/'
import insan_besin as be;from scipy import ndimage as nd
ES,UZ,TK,CK=(float(os.environ.get(k,d)) for k,d in(('ESIK',1500),('UZAN',.5),('TAS_KM',13),('CAKIL_KM',150)));X=np.load(S+'insan_sabit.npz');ay=be.ayarla()
YO={'güneydoğu':(17,20,2.5,7.7),'orta':(12,19.5,7.7,12.8),'kuzeydoğu':(19.5,25,8.4,16.6),'batı':(5,12,7,12.8),'kuzey kıyısı':(19.5,24.5,16.6,23)}
for F in map(int,sys.argv[1:]):
    Z=np.load(S+f'insan/d{F}.npz');la,lo=Z['lat'],Z['lon'];w=(slice((la>24).sum(),(la>0).sum()),slice((lo<4).sum(),(lo<26).sum()));lx,ly=np.meshgrid(lo[w[1]],la[w[0]]);km=(la[0]-la[1])*111.195
    for u,p in(('ilik','i_'),('serin','c_')):
        e=np.load(S+f'f{F}_{u}/ortam.npz');s=np.ix_((e['lat']<45)&(e['lat']>-2),(e['lon']>-20)&(e['lon']<48));k=lambda x:x[s][w];t=lambda x:np.stack([k(q) for q in x]).astype(float);D=np.load(S+f'insan/kita/dere_f{F}_{u}.npz')
        dy=nd.distance_transform_edt(~((X['dq'][s]>=.5)|(D['qk']>=.05)))[w]*km;r=be.yog(t(e['P']),t(e['T']),k(e['biom']),k(e['kurak']),dy<2,ay);a=np.clip((r['ya']-r['u'])/np.maximum(r['ya'],1e-6),0,1);A,C=Z[p+'A'][w],Z[p+'C'][w];N=np.where(A&C,Z['N'+p+'A'][w]*(1-a)/(1-a*UZ),Z['N'+p+'A'][w])*A
        vk=(X['volk'][s][w]<=TK)|(nd.distance_transform_edt(~((X['cakil'][s]<=CK)&(X['dq'][s]>0)))[w]*km<=10);M=np.load(S+f'f{F}_{u}/maske3.npz');i=np.minimum(np.searchsorted(-M['lat'],-la[w[0]]),len(M['lat'])-1);j=np.minimum(np.searchsorted(M['lon'],lo[w[1]]),len(M['lon'])-1);BM=M['BM'][np.ix_(i,j)];Y=np.load(S+f'f{F}_yayilim.npz')
        tur=lambda n:np.unpackbits(Y[p+n])[:M['A'].size].reshape(M['A'].shape).astype(bool)[np.ix_(i,j)] if p+n in Y.files else np.zeros(A.shape,bool)
        sr,mg=tur('pachycrocuta'),tur('megantereon')|tur('homotherium');T=lambda q:round(float(N[q].sum()),1);print(F,u,'ata bin',round(float(N.sum())),'uzun yaşayan yırtıcı',{n:round(100*float(N[tur(n)].sum()/N.sum())) for n in('pachycrocuta','megantereon','homotherium','huracan','protocyon')})
        for n,(b,c,d,f) in YO.items():
            q=(lx>b)&(lx<c)&(ly>d)&(ly<f);les=BM>=ES;print('  ',n.ljust(10),'nüfus',T(q),'| volkanik taş',T(q&vk),'| +leş',T(q&vk&les),'| +leş, sırtlan yok',T(q&vk&les&~sr),'| +kılıç dişli',T(q&vk&les&mg),'| +kılıç dişli, sırtlan yok',T(q&vk&les&mg&~sr))
        if u=='serin' and os.environ.get('CIZ'):
            import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
            R=dict(a='#ecd3ae',v='#c4511d',s='#1f5fa8');g=np.full(A.shape+(3,),to_rgb('#dbe7ee'));g[k(e['kara'])]=to_rgb('#efece5');z=A&vk&les;g[A]=to_rgb(R['a']);g[z&sr]=to_rgb(R['v']);g[z&~sr]=to_rgb(R['s'])
            plt.rcParams['font.family']='DejaVu Sans';fg,x=plt.subplots(figsize=(7.4,6.6),dpi=200);x.imshow(g,extent=(lx.min(),lx.max(),ly.min(),ly.max()),aspect=1.013,interpolation='nearest');x.set_xlim(6,25);x.set_ylim(2,17.5)
            x.legend(handles=[Patch(color=R[c],label=l) for c,l in(('a','ata yaşıyor'),('v','yontulabilen taş ve leş var, sırtlan da var'),('s','taş ve leş var, sırtlan yok'))],loc='upper left',fontsize=9.8,framealpha=.95,edgecolor='none')
            yz=lambda t,p,o:x.annotate(t,p,o,fontsize=10.5,ha='center',arrowprops=dict(arrowstyle='-',lw=1),bbox=dict(fc='white',ec='none',alpha=.93,pad=2.5));yz('Kuzeydoğu\n12 bin ata taşa ulaşıyor',(21,9.6),(22.3,6.6));yz('Batı\n16 bin ata taşa ulaşıyor',(10.4,8.8),(9.6,5.4))
            x.set_xticks([10,15,20],['10° D','15°','20°']);x.set_yticks([5,10,15],['5° K','10°','15°']);x.tick_params(length=0,colors='#555');[c.set_visible(False) for c in x.spines.values()];x.set_title('Yontulmuş taş nerede başlayabilir (dönem 3)',loc='left',fontsize=12.5,weight='bold');fg.tight_layout(pad=.6);fg.savefig(os.environ['CIZ'])
