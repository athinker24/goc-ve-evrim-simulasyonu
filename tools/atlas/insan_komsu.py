"""Atanın ve orman insansısının yerinde kimler var, hesapta kim yok: python3 insan_komsu.py [ATLAS_GECICI/insan/d1..dN]. Yırtıcı, primat, sürüngen ve iri kuşların hepsi; atanın ya da orman insansısının yerinin en az yüzde 3'ü."""
import os,sys,json,numpy as np;Y0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Y0);import insan_yirtici as yi
S=os.environ['ATLAS_GECICI']+'/';D=json.load(open(os.path.join(Y0,'../../data/species.json')));o={}
for F in map(int,sys.argv[1:]):
    Z=np.load(S+f'insan/d{F}.npz');la,lo=Z['lat'],Z['lon'];c=np.cos(np.radians(la))[:,None]*np.ones(len(lo));Y=np.load(S+f'f{F}_yayilim.npz')
    for u,p in(('ilik','i_'),('serin','c_')):
        M=np.load(S+f'f{F}_{u}/maske3.npz');ix=np.ix_(np.abs(M['lat'][:,None]-la).argmin(0),np.abs(M['lon'][:,None]-lo).argmin(0))
        for n in Y.files:
            if not n.startswith(p) or Y[n].dtype!=np.uint8:continue
            t=n[2:];sp=D.get(t.split('@')[0],{});k=str(sp.get('kademe','?'))
            if k in('kucuk-otobur','buyuk-otobur','cok-buyuk-otobur','taban-kus'):continue
            q=np.unpackbits(Y[n])[:M['A'].size].reshape(M['A'].shape).astype(bool)[ix];a=[round(100*float((c*(q&Z[p+x])).sum()/(c*Z[p+x]).sum())) for x in'AC']
            if max(a)>=3:o.setdefault((t,sp.get('ad'),k,str(sp.get('kutle_kg'))),{})[f'{F}{u[0]}']=a
for x,v in sorted(o.items(),key=lambda z:z[0][2]):print(('  ' if x[0] in yi.PAY['A'] or x[0]=='paradolichopithecus' else 'YOK'),*x,v)
