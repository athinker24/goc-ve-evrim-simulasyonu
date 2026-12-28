"""Beyin dönem dönem büyürken üreme ve bakım bütçesi: python3 insan_bakim2.py
insan_bakim.py'ye eklenen: çocukluk uzadıkça yavru ölüm riskine daha uzun açık kalır (13 yaşından sonraki her yıl %2,5; VARSAYIM). Doğum aralığı beynin kareköküyle uzar; ortak bakım onu kısaltır.
Yavru, doğal sütten kesilme ile erken kesilme arasındaki sürede başkalarınca beslenir. US: beynin üssü (.5); .31 bugünkü insanın 19 yaşındaki ilk doğumuna ayarlıdır. Et: yontanın kişi başına günlük eti (insan-39)."""
import os,sys;US=float(os.environ.get("US",".5"));sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import insan_yirtici as yi
OL=.025
def r(i,a,ek=True):return 100*yi.artis(ilk=i,ara=a,yav=.7*((1-OL)**(i-13) if ek else 1))
def bul(i,h,ek=True):
    lo,hi=1.,9.
    for _ in range(40):m=(lo+hi)/2;lo,hi=(m,hi) if r(i,m,ek)>h else (lo,m)
    return lo
if __name__=='__main__':
    dog=lambda b:(13*(b/400)**US,4.5*(b/400)**US)
    for ek in(False,True):
        R0=r(*dog(440),ek);print('\nçocukluk ölümü',ek,'hedef artış (bugünkü yontan) %.2f'%R0)
        for ad,b in(('bugün',440),('D13',550),('D14',688),('D15',859),('D16',1074),('D17',1343)):
            i,a=dog(b);g=bul(i,R0,ek);fark=a-g;s=[f'{kc*fark/g/k:.0f}' for kc,k in((500,6),(700,5),(900,4))]
            print(f'{ad} beyin {b+30}: ilk doğum {i:.1f} doğal aralık {a:.1f} artış {r(i,a,ek):.2f} | gereken aralık {g:.2f}, erken {fark:.1f} yıl | kişi başına kcal/gün {s}')
