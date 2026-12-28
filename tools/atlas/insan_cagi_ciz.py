"""Sınıf başına insandan sonraki durum: python3 insan_cagi_ciz.py <png>"""
import os,sys,json,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
L=json.load(open(os.environ['TUR_REPO']+'/veri-donem/insan/insan-cagi-hesap.json'))['turler'];SI=[('otobur','İri otoburlar'),('yirtici','Büyük yırtıcılar'),('primat','Primatlar'),('kucuk','Küçük memeliler'),('kus','Kuşlar'),('surungen','Sürüngenler'),('gol','Göl hayvanları'),('deniz','Deniz hayvanları')]
D=[('sondu','#8f2d1b','Söndü','w'),('agir-azaldi','#d98a4a','Yarıdan az kaldı','k'),('azaldi','#e9d3a2','Azaldı','k'),('ayni','#3f7a55','Hemen hemen aynı','w')];plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(7.6,5.2),dpi=200)
for i,(s,a) in enumerate(SI):
    l=0
    for d,c,n,k in D:
        v=sum(y['sinif']==s and y['durum']==d for y in L)
        if v:x.barh(i,v,left=l,color=c,edgecolor='white',linewidth=1.5,height=.72,label=n if i==0 else None);x.text(l+v/2,i,str(v),ha='center',va='center',color=k,fontsize=10);l+=v
x.set_yticks(range(8),[a for _,a in SI],fontsize=11);x.invert_yaxis();x.set_xticks([]);x.tick_params(length=0);[s.set_visible(False) for s in x.spines.values()];x.set_title('İnsandan sonra 147 tür',loc='left',fontsize=13,weight='bold')
from matplotlib.patches import Patch
f.legend(handles=[Patch(color=c,label=n) for _,c,n,_ in D],loc='lower center',ncol=4,frameon=False,fontsize=10);f.tight_layout(rect=(0,.06,1,1));f.savefig(sys.argv[1])
