"""Açılan deniz tabanının aylık sıcaklık ve yağışını en yakın karanınkiyle değiştirir: python3 taban_ay.py f5_serin ... (faz_ortam.py eskiden yalnız yıllık değerleri kopyalıyordu; artık kendisi yapıyor). Yinelenmesi zararsız."""
import os,sys,numpy as np;from scipy import ndimage as nd
S=os.environ['ATLAS_GECICI']+'/'
for ad in sys.argv[1:]:
    y=S+ad+'/ortam.npz';z=np.load(y);o={k:z[k] for k in z.files}
    if 'sahan' not in o:print(ad,'taban yok');continue
    m=o['sahan'];ix=nd.distance_transform_edt(~(o['kara']&~m),return_distances=False,return_indices=True);P=o['P'];T=o['T'];w=m&(o['A']>0);once=P.sum(0,dtype=np.float64)
    i,j=ix[0][m],ix[1][m]
    for a in(P,T):
        for t in range(12):a[t][m]=a[t][i,j]
    son=P.sum(0,dtype=np.float64);print(ad,'taban ortalama yıllık yağış: aylıkların toplamı önce',round(once[w].mean()),'sonra',round(son[w].mean()),'yıllık katman',round(float(o['Py'][w].mean())));np.savez_compressed(y,**o)
