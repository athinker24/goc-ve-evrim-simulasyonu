"""Güneydeki iki orman arasında aşılması gereken en büyük boşluk, sıcaklığa göre. ort_e<NN>.npz: iklim_kos.py --dT koşularından faz_ortam.py çıktıları."""
import os,sys,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from insan_ayrilma import oku
from scipy import ndimage as nd;S=os.environ['ATLAS_GECICI']+'/'
# GD ormanı (17,5D 6,5K) ile KD ormanı (21,3D 13K) arasında aşılması gereken en büyük boşluk (km): 4'er km'lik adımla genişlet
for ad,p in(('serin +3','f1_serin/ortam.npz'),('+4','ort_e40.npz'),('ılık +4,5','f1_ilik/ortam.npz'),('+5','ort_e50.npz'),('+5,5','ort_e55.npz'),('+6','ort_e60.npz'),('+7,5','ort_e75.npz'),('+9','ort_e90.npz')):
    d=oku(S+p);LO,LA=np.meshgrid(d['lo'],d['la']);K,a=d['kara'],d['alan'];out=[]
    for en in(1,25):   # en az 1 ya da 25 km2'lik orman parçaları basamak sayılır
        L,n=nd.label(d['C'],np.ones((3,3)));v=np.bincount(L.ravel(),a.ravel()*1000);C=d['C']&(v[L]>=en);u=nd.distance_transform_edt(~C)*d['km'];r=None
        gd=C&(LA<7)&(LO>16.5);kd=C&(LA>11.5)&(LA<15)&(LO>19.5)
        for g in np.arange(0,160,3.3):
            l,_=nd.label((u<=g/2+.01)&K,np.ones((3,3)));A_,B_=(np.bincount(l[m]).argmax() for m in(gd,kd))
            if A_==B_ and A_:r=g;break
        out.append(None if r is None else round(float(r)))
    print(ad,'boşluk km (basamak >=1 / >=25 km2)',out)
