"""Dönem ortamlarını repoda kalacak kadar küçültür: python3 donem_paket.py [klasör ...] (ATLAS_GECICI). Çıktı veri-donem/<ad>.npz ve sabit.npz.
Izgara hayvan yerleriyle aynı (678 x 888, ~11 km; ince ızgaranın 3x3 bloğu, ortadaki hücre). oku(ad) sıcaklığı °C, yağışı mm verir.
su, kiyi: ince ızgaradan ölçülmüş km (en çok 255): 10 m3/s üstü ırmağa ya da göle, denize (20 bin km2'den büyük su)."""
import os,sys,numpy as np
from scipy import ndimage as nd
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','veri-donem')
def oku(ad):
    z=np.load(os.path.join(D,ad+'.npz'));o={k:z[k] for k in z.files}
    for k in('Tk','Ts','Ty'):o[k]=o[k].astype(np.float32)/2
    o['Py']=o['Py'].astype(np.float32)*10
    for k in('kara','gol','sahan'):o[k]=np.unpackbits(o[k])[:678*888].reshape(678,888).astype(bool)
    return o
def yaz(kl):
    S=os.environ['ATLAS_GECICI'];E=np.load(f'{S}/{kl}/ortam.npz');M=np.load(f'{S}/{kl}/maske3.npz');h,w=(x//3*3 for x in E['kara'].shape);c=lambda k:E[k][1:h:3,1:w:3]
    q=lambda a,k,t:np.clip(np.rint(np.nan_to_num(a)*k),np.iinfo(t).min,np.iinfo(t).max).astype(t);sh=np.zeros((h//3,w//3),bool)
    o=dict(biom=c('biom'),yapi=c('yapi'),kurak=c('kurak'),Tk=q(c('Tk'),2,np.int8),Ts=q(c('Ts'),2,np.int8),Ty=q(c('Ty'),2,np.int8),Py=q(c('Py'),.1,np.uint16),kara=np.packbits(M['kara']),gol=np.packbits(c('gol')),sahan=np.packbits(c('sahan') if 'sahan' in E.files else sh))
    dkm=(E['lat'][0]-E['lat'][1])*111.195;uz=lambda m:q(np.minimum(nd.distance_transform_edt(~m)[1:h:3,1:w:3]*dkm,255),1,np.uint8);L,_=nd.label(~(E['kara']|E['gol']));b=np.bincount(L.ravel(),E['A'].ravel()*1000)>20;b[0]=False
    o.update(su=uz((E['Q']>=10)|E['gol']),kiyi=uz(b[L]))
    if kl=='f12_bugun':np.savez_compressed(D+'/sabit.npz',lon=E['lon'][1:w:3],lat=E['lat'][1:h:3],A=M['A'],Z=q(c('Z'),1,np.int16),egim=q(c('egim'),2,np.uint8),Q=q(E['Q'][:h,:w].reshape(h//3,3,w//3,3).max((1,3)),1,np.uint16),gor=c('gor'),sekil=c('sekil'),top=c('top'))
    np.savez_compressed(f'{D}/{kl}.npz',**o)
    v=oku(kl);k=M['kara']&(c('biom')>0);print(kl,os.path.getsize(f'{D}/{kl}.npz')//1000,'KB; en büyük sapma °C',float(np.abs(v['Tk']-c('Tk'))[k].max()),'mm',float(np.abs(v['Py']-c('Py'))[k].max()),flush=True)
if __name__=='__main__':
    for a in sys.argv[1:]:yaz(a)
