"""Kıyı ayısı daha derine dalabilse buzulda ne kazanır: python3 deniz_dalis.py <faz>. Batı kıyısında, bugünkü yerinin 100 km yakınındaki uygun yer, bin km2"""
import sys
faz=sys.argv[1];sys.argv=['x'];exec(open(__file__.replace('dalis.py','faz.py')).read().split('if __name__')[0])
z=np.load(S+f'deniz_f{faz}.npz')
for u in('serin','ilik'):
    d,k,dn=z[u+'_d'],z[u+'_k'],z[u+'_deniz'];ky_=nd.distance_transform_edt(dn)*8;g=z[u+'|kolponomos']
    for l in(20,30,40,50,60):
        m=dn&((d<=l)|(ky_<=9))&(k>=1)&(k<=14)&(LO<-20)&(LA<62)&~z['ici']&~z['ic'];L,_=nd.label(m,E8);q=np.unique(L[yakin(g,100,dn)&m]);m=np.isin(L,q[q>0])
        a=float((A*np.where(d>l,.1*min(l/20,3),1))[m].sum());print(faz,u,f'{l} m dalış: {a:.0f} bin km2, 100 kg {a*34:.0f} hayvan, 75 kg {a*34*(4/3)**.75:.0f}')
