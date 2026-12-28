"""Kuzey kıyısındaki ata ana evle bağlı mı: python3 insan_kuzey.py <dönem> ... Önce insan_donem.py. Her uçta: kuzeydeki ata (16,6 K kuzeyi) ve ana evle birleşmesi için aşması gereken en geniş yabancı yer, km. Orman ve orman insansısının yeri geçilir sayılır; geçiş kuralı 29 km."""
import os,sys,numpy as np;from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/';E8=np.ones((3,3));KM=3.67
for F in sys.argv[1:]:
    D=np.load(S+f'insan/d{F}.npz');la,lo=D['lat'],D['lon'];w=np.ix_((la>0)&(la<26),(lo>4)&(lo<26));LO,LA=np.meshgrid(lo[(lo>4)&(lo<26)],la[(la>0)&(la<26)]);o=[]
    for u,p in(('ilik','i_'),('serin','c_')):
        A,C=D[p+'A'][w],D[p+'C'][w];N=np.nan_to_num(D['N'+p+'A'][w]) if 'N'+p+'A' in D.files else A.astype(float);e=np.load(S+f'f{F}_{u}/ortam.npz');s=np.ix_(np.abs(e['lat'][:,None]-LA[:,0]).argmin(0),np.abs(e['lon'][:,None]-LO[0]).argmin(0));ka=e['kara'][s];d=nd.distance_transform_edt(~(A|C|np.isin(e['biom'][s],(1,2,4))&ka))*KM;q=A&(LA>16.6);r=None
        for g in(3,7,11,14.6,18,22,26,30,35,40,50,60,80,100,130):
            L,_=nd.label((d<=g)&ka,E8);k=np.bincount(L[q],N[q],L.max()+1);h=np.bincount(L[A&~q],N[A&~q],L.max()+1);k[0]=h[0]=0
            if k.sum()and k[h.argmax()]>.5*k.sum():r=round(2*g);break
        o.append(f'{u}: kuzeyde {N[q].sum():.0f} bin, aralık {r if r else ">260"} km')
    print('dönem',F,'|',' | '.join(o),flush=True)
