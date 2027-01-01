"""Uygun yerleri kümelere ayırır: python3 tarim_yabani_kume.py <tarim_yabani çıktısı>. 60 km'den yakın parçalar tek küme (VARSAYIM). Halk: en yakın merkez."""
import sys,numpy as np;from scipy import ndimage as nd
Z=np.load(sys.argv[1]);la,lo=Z['lat'],Z['lon'];km=(la[0]-la[1])*111.195;A=km*km*np.cos(np.radians(la))[:,None]*np.ones((1,len(lo)))/1e3
HM={1:(17,9),2:(-13,8),3:(-31,7),4:(-10,31),5:(-40.5,30),6:(-37,39),7:(20,35),8:(3,46),9:(12,57),10:(-26,47)}
r=np.radians;LO,LA=np.meshgrid(lo,la)
halk=np.stack([np.sin(r(LA))*np.sin(r(y))+np.cos(r(LA))*np.cos(r(y))*np.cos(r(LO-x)) for x,y in HM.values()]).argmax(0)+1
def kume(v):
    L,n=nd.label(nd.distance_transform_edt(~v)*km<=30);L=L*v;out=[]
    for i in range(1,n+1):
        m=L==i;a=A[m].sum();out.append((a,(LO*A)[m].sum()/a,(LA*A)[m].sum()/a,np.bincount(halk[m],A[m],11)))
    return L,sorted(out,key=lambda t:-t[0])
if __name__=='__main__':
    for e in Z.files:
        if e in('lat','lon','kara','M') or e[-2:] in('_z','_d'):continue
        L,o=kume(Z[e]);h=np.bincount(halk[Z[e]],A[Z[e]],11)
        print(f"{e:9s} {h.sum():6.0f} bin km2 | halk: "+' '.join(f'{i}:{h[i]:.0f}' for i in range(1,11) if h[i]>=3)+' | '+'  '.join(f'[{a:.0f} @{abs(x):.0f}{"D" if x>0 else "B"} {y:.0f}]' for a,x,y,_ in o[:5] if a>=5))
