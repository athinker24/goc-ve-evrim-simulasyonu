"""Atanın soğuk sınırı bedenle ne kadar kayar: python3 insan_isi.py [kütle kg]. Dinlenirken ısı üretimi 3,39 m^0,75 W (Kleiber); ısı kaybı 0,76 g^0,574 mL O2/saat/°C (Bradley ve Deavers 1980, memeliler). Yalnız kaymaya bakılır; mutlak değer rüzgâr ve yuvayı bilmez."""
import sys
def fark(m,k=1):return 3.39*m**.75/(.76*(m*1000)**.574*20.1/3600*k)
m=float(sys.argv[1]) if len(sys.argv)>1 else 42
for n,a,k in(('bugün',m,1),('kürk yüzde 10 yalıtkan',m,.9),('kürk yüzde 20 yalıtkan',m,.8),('kütle +%10',m*1.1,1),('kütle +%25',m*1.25,1)):print(f'{n:24s} ısı üretimini artırmadan dayandığı en düşük sıcaklık {37-fark(a,k):.1f} °C, kayma {fark(m)-fark(a,k):+.1f}')
