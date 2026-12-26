"""Altı gölün 24 uçtaki hâli (gol_tarih.py çıktılarından): ATLAS_GECICI içinden python3 gol_izle.py  t tatlı, T tuzlu, d donuk ay, f taşan km3/yıl."""
import json,numpy as np,glob,sys
S='gol/';K={'tuz':(10.5,-20.8,.9),'tatli':(9.6,-18.8,.9),'dogu':(41.9,33.0,.7),'kucuktuz':(32.1,9.5,.7),'plato':(32.4,-10.8,1),'kuzeydogu':(59.2,32.4,1)}
def oku(ad):
    z=np.load(S+ad+'.npz');return z,json.loads(str(z['L']))
if __name__=='__main__':
    for v in ('','_az','_cok'):
        for f in range(1,13):
            for u in('ilik','serin'):
                try:z,L=oku(f'f{f}_{u if f<12 or u=="ilik" else "serin"}{v}')
                except FileNotFoundError:continue
                o=[]
                for k,(y,x,r) in K.items():
                    c=[g for g in L if abs(g['y']-y)<r and abs(g['x']-x)<r]
                    o.append(k+' '+(' + '.join('%d%s %dm %s/%s d%d P%d f%.1f'%(g['alan'],'T' if g['tuz'] else 't',g['derin'],g['kis'],g['yaz'],g['donuk'],g['P'],g['fazla']) for g in c) or 'YOK'))
                print(f,u+v,'|',' | '.join(o))
