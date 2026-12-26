"""Deniz tembel hayvanı daha serin suya dayansa buzulda ne kazanır: python3 deniz_soguk.py <faz>. Uygun yer, bin km2, en düşük kış sıcaklığına göre."""
import sys
f=int(sys.argv[1]);sys.argv=['x'];exec(open(__file__.replace('soguk.py','faz.py')).read().split('if __name__')[0])
UC.setdefault(10,{'serin':(-5,-95)});UC.setdefault(11,{'serin':(-6,-119)})
o=ortam(f,'serin',False);dn=o['deniz'];yk=yakin(o['yuk'],150,dn)&((o['d']<=35)|(o['kiyi']<=9))&~o['tat'];O={'serin':o}
G=(LO<-20)&(LA<30)
print(f,'güneybatı, bin km2:',{e:round(alan('deniz-tembeli','serin',yk&(o['k']>=e)&G)) for e in(17,16,15,14,13)},'sıcaklık sınırı olmasa',round(alan('deniz-tembeli','serin',yk&G)))
