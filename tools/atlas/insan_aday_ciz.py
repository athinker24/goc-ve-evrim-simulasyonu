"""Dört ata adayının ilk ve en soğuk dönemdeki yeri, büyük kıtanın güneyi: python3 insan_aday_ciz.py <çıktı.png>. Önce insan_aday.py."""
import os,sys,json,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
S=os.environ['ATLAS_GECICI']+'/'
AD={'A':('Açık ağaçlık insansısı','#c4511d'),'C':('Orman insansısı','#1b6e4a'),'B':('Sert yemiş insansısı','#a07a10'),'D':('Dev insansı','#5b4a9c')}
D=[('f1_ilik','4 milyon yıl önce, ılık'),('f11_serin','son büyük buzullar, soğuk'),('f12_bugun','bugün')]
plt.rcParams['font.family']='DejaVu Sans';fg,ax=plt.subplots(4,3,figsize=(9,12.6),dpi=200)
for i,(a,(ad,r)) in enumerate(AD.items()):
    for j,(f,n) in enumerate(D):
        M=np.load(f'{S}{f}/maske3.npz');Y=np.load(f'{S}f{f.split("_")[0][1:]}_yayilim.npz');g=Y[{'ilik':'gi','serin':'gc','bugun':'gn'}[f.split('_')[1]]]
        m=np.unpackbits(np.load(f'{S}aday/{f}.npz')[a])[:g.size].reshape(g.shape).astype(bool)&(g==1)
        q=np.full(g.shape+(3,),(.86,.91,.94));q[M['kara']]=(.80,.79,.76);q[g==1]=(.93,.92,.89);q[m]=matplotlib.colors.to_rgb(r)
        x=ax[i,j];lo,la=M['lon'],M['lat'];x.imshow(q,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1/np.cos(np.radians(18)),interpolation='nearest');x.set_xlim(-8,36);x.set_ylim(-1,40);x.set_xticks([]);x.set_yticks([])
        for k in x.spines.values():k.set_visible(False)
        v=json.load(open(f'{S}aday/{f}.json'))[a]['bk']['alan'];x.text(.03,.04,(f'{v} bin km²' if v else 'yer kalmıyor'),transform=x.transAxes,fontsize=10,weight='bold',color='#222',bbox=dict(fc='white',ec='none',alpha=.85,pad=2))
        if i==0:x.set_title(n,fontsize=10.5,pad=22,color='#444')
        if j==0:x.text(0,1.03,f'{ad}',transform=x.transAxes,fontsize=11.5,weight='bold',color=r)
fg.subplots_adjust(.02,.01,.98,.94,.04,.12);fg.savefig(sys.argv[1])
