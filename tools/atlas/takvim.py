import numpy as np
S=__import__('os').environ['ATLAS_GECICI']+'/'
x=[]
for l in open(S+'LR04stack.txt'):
    p=l.split()
    try:x.append((float(p[0]),float(p[1])))
    except:pass
x=np.array(x);x=x[x[:,0]<=4005];t=np.arange(0,4001,1.);d=np.interp(t,x[:,0],x[:,1])
k=120/(d[(t>10)&(t<30)].max()-3.23);sl=-(d-3.23)*k;print('m/permil',k)
np.save(S+'sl.npy',sl)
F=[(4000-330*i,4000-330*(i+1)) for i in range(11)]+[(370,0)]
F=[(4000,3670),(3670,3340),(3340,3010),(3010,2680),(2680,2350),(2350,2020),(2020,1690),(1690,1360),(1360,1030),(1030,700),(700,370),(370,0)]
def nab(m):
    m=m.astype(int);e=np.diff(np.r_[0,m,0]);return list(zip(np.where(e==1)[0],np.where(e==-1)[0]))
for h in(-11,-22,-32,-45):
    print('esik',h)
    for i,(a,b) in enumerate(F):
        s=(t<=a)&(t>b if b else t>=0);q=sl[s];n=[y-x for x,y in nab(q<=h)]
        print(i+1,a,'min %.0f max %.0f'%(q.min(),q.max()),'acik %%%.0f'%(100*(q<=h).mean()),'nabiz',len(n),'en uzun',max(n or[0]))
