"""Büyüyen beynin üreme bedeli ve ortak bakım: python3 insan_bakim.py
İlk doğum yaşı ve doğum aralığı beynin kareköküyle uzar (VARSAYIM, insan-37). Bedeli silen doğum aralığı ve bunun için topluluğun sütten erken kesilen yavruya vermesi gereken yiyecek."""
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import insan_yirtici as yi
r=lambda i,a,**k:100*yi.artis(ilk=i,ara=a,**k);b0=440/400;taban=(13*b0**.5,4.5*b0**.5);R0=r(*taban)
print('bugün, yontan doğu (460 cm3): ilk doğum %.1f aralık %.2f artış %.2f %%/yıl'%(*taban,R0))
def ara_bul(i,h):
    lo,hi=1.5,9
    for _ in range(40):m=(lo+hi)/2;lo,hi=(m,hi) if r(i,m)>h else (lo,m)
    return lo
for art in(1.1,1.25):
    i,a=(x*art**.5 for x in taban);print('beyin +%%%.0f: ilk %.1f aralık %.2f artış %.2f'%(100*art-100,i,a,r(i,a)))
    g=ara_bul(i,R0);erken=a-g
    y0=yi.artis(ilk=i,ara=a,yav=.7);lo,hi=.7,1.
    for _ in range(40):m=(lo+hi)/2;lo,hi=(m,hi) if r(i,a,yav=m)<R0 else (lo,m)
    print('   bedeli silen: aralık %.2f (%.2f yıl kısa) YA DA erişkinliğe ulaşan yavru %%70 yerine %%%.1f'%(g,erken,100*lo))
    for kc in(500,700,900):
        # her doğum aralığında bir yavru 'erken' yıl boyunca başkalarınca beslenir; toplulukta her 5 bireye bir doğuran dişi (insan 25'te 4-6)
        for kisi in(4,6):
            q=kc*erken/g/kisi;print('   yavruya günde %d kcal, %d kişiye bir anne: kişi başına günde %.0f kcal'%(kc,kisi,q),end=' |')
        print()
