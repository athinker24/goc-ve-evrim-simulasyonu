"""Bugünün dünyasını 120 adıyla insan betiklerine açar: ılık = bugünkü atlas (0 m), serin = son buzul (dönem 12). Hayvan yerleri f12_yayilim'in bugünkü (n_) hâli. python3 insan_bugun.py; sonra FAZ=120 ile insan_dere.py, insan_donem.py, insan_kapi.py ..."""
import os,numpy as np
S=os.environ['ATLAS_GECICI']+'/'
for a,b in(('f120_ilik','f12_bugun'),('f120_serin','f12_serin')):
    if not os.path.lexists(S+a):os.symlink(b,S+a)
Y=np.load(S+'f12_yayilim.npz');o={k:Y[k] for k in Y.files if k[:2]=='c_' or k=='gc'};o.update({'i_'+k[2:]:Y[k] for k in Y.files if k[:2]=='n_'});o['gi']=Y['gn'];np.savez_compressed(S+'f120_yayilim.npz',**o);print(len(o),'katman')
