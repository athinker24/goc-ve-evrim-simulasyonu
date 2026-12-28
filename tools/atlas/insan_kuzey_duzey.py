"""Kuzey kıyısı ile ana ev, atanın kendi geçiş kuralıyla (insan_donem.aga) hangi deniz düzeyinde bağlı: FAZ=12 ... python3 insan_kuzey_duzey.py <uç> ... Önce KITA=1 insan_dere.py <uç> <faz>.
Uygun yerler sayılır (tutulan değil); orman insansısının ormanı yalnız geçilir. Ortam değişkenleri insan_donem.py ile aynı (ADIM_A, SU, ORMAN_A). Yazılan: kuzeydeki uygun yer (bin km2), ana evle aynı ağda olan payı; ADIM_A artırılırsa bağlandığı en küçük adım."""
import os,sys;ucl=sys.argv[1:];_d=os.path.dirname(os.path.abspath(__file__));exec(open(_d+'/insan_donem.py').read().split("O={u:oku(u)")[0])
exec('def aga'+open(_d+'/insan_donem.py').read().split('def aga')[1].split('def nufus')[0])
for u in ucl:
    O={u:oku(u)};q=O[u];LO,LA=np.meshgrid(q['lo'],q['la']);ev=(LO>4)&(LO<26)&(LA<26)&(LA>0);m=q['uy']['A']&ev;k=m&(LA>16.6);h=m&~k;ta=q['al'];r=None;A0=AA;ilkpay=None
    for a in(A0,40,60,80,120,160,240):
        AA=a;G,_=aga(u,'A');lab=connected_components(G,directed=False)[1].reshape(m.shape);n=np.bincount(lab[h],ta[h],lab.max()+1);p=float(ta[k&(lab==n.argmax())].sum()/max(ta[k].sum(),1e-9))
        if ilkpay is None:ilkpay=p
        if p>.5:r=a;break
    AA=A0;print(F,u,'kuzeyde uygun %.0f bin km2 | ana evle aynı ağda %%%.0f | bağlanması için adım'%(ta[k].sum(),100*ilkpay),r if r else '>240',flush=True)
