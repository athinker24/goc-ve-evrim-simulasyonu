"""Karadan kuzeye en dar susuz adım ve yeri: GECICI=50 python3 tools/atlas/insan_col_yolu.py. insan_dunya.py kurallarıyla."""
import os,sys;os.environ.update(GECICI=os.environ.get('GECICI','1e9'),DENIZ='0',SECIM='0')
src=open('tools/atlas/insan_dunya.py').read().split("def bolge")[0].replace('__file__',"'tools/atlas/x.py'");exec(src)
from scipy.sparse.csgraph import minimum_spanning_tree
for k in('serin','ilik'):
    q=DU[k];U=q['uy']|q['gsu'];d=dt(~U)*q['km'];d=np.where(q['kara'],d,1e9);m=B[k]&q['kara'];
    n0=m;hed=q['uy']&(LA>38)&(LO>0)
    lo_,hi=0,900
    while hi-lo_>5:
        t=(lo_+hi)/2;L,_=nd.label(d<=t/2,E8);x=np.unique(L[m]);ok=np.isin(L,x[x>0])&hed;lo_,hi=(lo_,t) if ok.sum()>50 else (t,hi)
    L,_=nd.label(d<=lo_/2,E8);x=np.unique(L[m]);a=np.isin(L,x[x>0]);L2,_=nd.label(d<=hi/2,E8);x=np.unique(L2[m]);b=np.isin(L2,x[x>0])&~a
    c=b&(nd.distance_transform_edt(~a)*q['km']<40)&(d>lo_/2-12);print(k,'karadan kuzeye en dar susuz adım km',round(hi),'dar yer (boylam, enlem)',[(round(float(LO[i,j]),1),round(float(LA[i,j]),1),round(float(d[i,j])*2)) for i,j in np.argwhere(c)[::max(1,c.sum()//6)]][:8])
    u=q['uy']&(LO>5)&(LO<30);print('   20-40K arası yaşanır alan 5 derecelik kuşak',{g:round(float(q['al'][u&(LA>=g)&(LA<g+5)].sum())) for g in range(15,45,5)})
