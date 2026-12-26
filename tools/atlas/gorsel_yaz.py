"""Hayvan görsel tarifleri: data/gorsel/<grup>.json dosyasından okunur belge yazar. python3 tools/atlas/gorsel_yaz.py 01-ada
Ortak üslup tek yerde (USLUP) durur; her İngilizce prompt onunla biter, böylece 120 resim aynı elden çıkmış gibi olur."""
import json,os,sys
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');g=sys.argv[1];J=json.load(open(f'{K}/data/gorsel/{g}.json'))
USLUP=("Style: natural-history plate in fine ink line and watercolour on cream paper, museum quality, realistic anatomy, fine fur, feather or scale detail. Exactly one adult animal, whole body visible from nose to tail tip, "
"strict side view, facing left, filling about two thirds of the frame. Soft overcast daylight. The habitat is painted behind it, paler and less detailed, and fills the whole sheet up to slightly ragged watercolour edges. Landscape format, 4:3. The cream paper runs past all four edges of the image: no torn paper edge, no white margin. No text, no labels, no border, no people, no other animals.")
o=[f"# Hayvan görselleri: {J['baslik']}",'',J['giris'],'']
for t in J['turler']:
    U=USLUP                                                   # 'uslup': bu türe uymayan sözlerin karşılığı (ör. koloni)
    for a,b in t.get('uslup',[]):assert a in U,a;U=U.replace(a,b)
    assert all(t.get(k) for k in('id','ad','kunye','tr','en','degil')),t['id']
    o+=[f"## {t['ad']}",'',f"`{t['id']}` · {t['kunye']}",'',t['tr'],'',*([f"![{t['ad']}]({t['resim']})",''] if t.get('resim') else []),'```text',f"Create one image. {t['en']} {t['degil']} {U}",'```','']
open(f'{K}/atlas-gorsel-{g}.md','w').write('\n'.join(o));print(g,len(J['turler']),'tarif')
