"""Deniz Fazı 7 görseli: python3 deniz_ciz7.py (önce deniz_faz.py 7). Çıktı ATLAS_GECICI/deniz7.png"""
_d=__file__;_k=open(_d.replace('ciz7','ciz3')).read().split("ic=e['ici']")[0].replace('deniz_f3_kapali','deniz_f7').replace('deniz_f3.','deniz_f7.').replace('__file__',"_d.replace('ciz7','ciz3')")
exec(_k)
LOK=np.meshgrid(np.arange(-52,54,.08),np.arange(74,-9,-.08))[0];dn0=z['ilik_deniz']
def kat(u):
    b=(z[u+'|suzgecli-balina']|z[u+'|suzgecli-kis'])&~z['ici']&~z['ic'];i=(z[u+'|ic-balina']|z[u+'|ic-kis'])
    return [(b&(LOK<0),DOLU),(b&(LOK>0),YES),(i,MOR)]
dn=dn0;har(0,'Tek balinadan üç tür: sıcak dönem',kat('ilik'))
L=[(DOLU,'Batı balinası'),(YES,'Doğu balinası'),(MOR,'Acı su balinası')];leg(90+bh+22,L)
y=bh+190;dn=z['serin_deniz'];har(y,'Aynı türler buzulda',kat('serin'));leg(y+90+bh+22,L)
P.save(S+'deniz7.png')
