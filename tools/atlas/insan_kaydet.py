"""Dönemin insansı yerlerini paketler: python3 insan_kaydet.py <dönem>. d<F> (büyük kıta) ve kapi<F>_kurk (karşı kıta) -> veri-donem/insan."""
import os,sys,shutil,numpy as np
S=os.environ['ATLAS_GECICI']+'/insan/';F=sys.argv[1];H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../veri-donem/insan/')
a=np.load(S+f'd{F}.npz');np.savez_compressed(H+f'd{F}.npz',**{k:np.packbits(a[k]) for k in('i_A','c_A','i_C','c_C')},sekil=np.array(a['i_A'].shape),lat=a['lat'],lon=a['lon'])
k=np.load(S+f'kapi{F}_kurk.npz');np.savez_compressed(H+f'd{F}-karsi.npz',i_A=np.packbits(k['b_']&k['kar']),c_A=np.packbits(k['b_ac']&k['kar']),sekil=np.array(k['b_'].shape),lat=k['la'],lon=k['lo']);shutil.copy(S+f'd{F}.json',H)
