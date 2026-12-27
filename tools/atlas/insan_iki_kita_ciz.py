"""İki kıtada ata, buzul doruğu: python3 insan_iki_kita_ciz.py <dönem> <kapi eki> <çıktı.png>. Önce insan_et.py <dönem>, insan_kapi.py."""
import os,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.colors import to_rgb;from matplotlib.patches import Patch
S=os.environ['ATLAS_GECICI']+'/';F,ek,cik=sys.argv[1:4];e=np.load(S+f'f{F}_serin/ortam.npz');w=np.ix_((e['lat']<37)&(e['lat']>-2),(e['lon']>-45)&(e['lon']<27));la,lo=e['lat'][w[0].ravel()],e['lon'][w[1].ravel()];q=np.full((len(la),len(lo),3),to_rgb('#dbe7ee'));q[e['kara'][w]]=to_rgb('#efece5')
def koy(m,a,b):
    i,j=np.abs(a[:,None]-la).argmin(0),np.abs(b[:,None]-lo).argmin(0);return m[np.ix_(i,j)]&(np.abs(a[i]-la)<.04)[:,None]&(np.abs(b[j]-lo)<.04)[None]
D=np.load(S+f'insan/d{F}.npz');K=np.load(S+f'insan/kapi{F}{ek}.npz');Y=np.load(S+f'insan/yontma{F}.npz')
q[koy(K['b_ac']&K['kar'],K['la'],K['lo'])]=to_rgb('#eeb27a');q[koy(D['c_A'],D['lat'],D['lon'])]=to_rgb('#5f7f95');q[koy(Y['B'],Y['lat'],Y['lon'])]=to_rgb('#b0330f')
plt.rcParams['font.family']='DejaVu Sans';f,x=plt.subplots(figsize=(7.4,5),dpi=200);x.imshow(q,extent=(lo[0],lo[-1],la[-1],la[0]),aspect=1.06,interpolation='nearest')
for t,p,s in(('Köprü Kıstağı',(-28.5,31),(-12,34.8)),('en kuzeydeki ata:\nkıstağa 1100 km',(-14.5,23.4),(-8,29)),('Güney kapısı',(8.2,9.3),(4,18))):x.annotate(t,p,s,fontsize=9.8,ha='center',va='center',arrowprops=dict(arrowstyle='-',lw=1),bbox=dict(fc='white',ec='none',alpha=.93,pad=2.5))
x.legend(handles=[Patch(color=c,label=l) for c,l in((('#b0330f','evinde, yontuyor'),('#5f7f95','evinde, aletsiz'),('#eeb27a','karşı kıtada, aletsiz')) if int(F)<8 else (('#b0330f','yontan doğu:\nküçük diş, büyük beyin'),('#5f7f95','evin batısı ve kuzeyi:\neski biçim'),('#eeb27a','karşı kıta:\nbüyük diş')))],loc='upper center',bbox_to_anchor=(.5,-.07),ncol=3,fontsize=9.8,frameon=False)
x.set_xticks([-30,-15,0,15],['30° B','15° B','0°','15° D']);x.set_yticks([0,10,20,30],['0°','10° K','20°','30°']);x.tick_params(length=0,colors='#555');[c.set_visible(False) for c in x.spines.values()];x.set_title(f'Dönem {F}: {"iki kıtanın atası" if int(F)<8 else "tek tür, üç yerel biçim"}, buzul doruğu',loc='left',fontsize=12.5,weight='bold');f.savefig(cik,bbox_inches='tight',pad_inches=.12)
k=koy(K['b_ac']&K['kar'],K['la'],K['lo']);i=np.argwhere(k)[0];print('en kuzey',lo[i[1]],la[i[0]])
