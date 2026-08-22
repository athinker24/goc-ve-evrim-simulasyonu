# -*- coding: utf-8 -*-
"""species.json uretir. Faz 0 (goc oncesi) envanteri + simulasyonun urettigi 8 yeni tur."""
import io, json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def nesil(kmin, kmax):
    """Kutleden nesil suresi (yil). Faz 11: turlesme sayaci NESILLE isler."""
    m = (kmin + kmax) / 2.0
    for lim, y in ((1, 1), (5, 1.5), (15, 2), (50, 3), (150, 5),
                   (500, 7), (1500, 10), (3000, 15)):
        if m < lim:
            return y
    return 22


# (id, ad, sablon, aile, kademe, kmin, kmax, koken, D, E)
T = [
 # ---- BOLGE 1
 ("leptomeryx","Leptomeryx","Leptomeryx","Leptomerycidae","kucuk-otobur",10,15,1,4,6),
 ("bataklik-geyigi","Bataklık geyiği","Cervalces ızgarası (kurgusal)","Cervidae","buyuk-otobur",800,1000,1,6,6),
 ("eomellivora","Eomellivora","Eomellivora","Mustelidae","kucuk-etobur",5,15,1,7,8),
 ("sarkastodon","Sarkastodon","Sarkastodon","Oxyaenidae (creodont)","dominant-etobur",250,300,1,5,4),
 ("pelagornis-b1","Pelagornis","Pelagornis","Pelagornithidae","buyuk-kus",20,30,1,9,5),
 ("b1-kucuk-kus","Kozalak kıran orman kuşu","crossbill ızgarası","Fringillidae","taban-kus",0.05,0.08,1,8,7),
 # ---- BOLGE 2
 ("pachyrukhos","Pachyrukhos","Pachyrukhos","Hegetotheriidae (notoungulate)","kucuk-otobur",8,12,2,5,6),
 ("spirocerus","Spirocerus","Spirocerus","Bovidae","buyuk-otobur",500,600,2,6,6),
 ("proailurus","Proailurus","Proailurus","Felidae","kucuk-etobur",5,9,2,6,7),
 ("hyaenodon","Hyaenodon","Hyaenodon","Hyaenodontidae (creodont)","dominant-etobur",60,90,2,7,6),
 ("bathornis","Bathornis","Bathornis","Bathornithidae","buyuk-kus",25,40,2,6,6),
 ("uc-parmakli-at","Üç parmaklı at","Hipparion ızgarası","Equidae","buyuk-otobur",200,300,2,8,7),
 # ---- BOLGE 3
 ("dev-leporid","Dev leporid","Nuralagus ızgarası","Leporidae","kucuk-otobur",5,8,3,9,9),
 ("euceratherium","Euceratherium collinum","Euceratherium","Bovidae","buyuk-otobur",550,650,3,7,7),
 ("vulpes-alopecoides","Vulpes alopecoides","Vulpes alopecoides","Canidae","kucuk-etobur",5,8,3,9,9),
 ("homotherium","Homotherium","Homotherium","Felidae (Machairodontinae)","dominant-etobur",150,200,3,9,8),
 ("gyps-melitensis","Gyps melitensis","Gyps melitensis","Accipitridae","buyuk-kus",8,12,3,9,6),
 ("soguk-step-ati","Soğuk step atı","Equus ızgarası","Equidae","buyuk-otobur",300,400,3,8,7),
 # ---- BOLGE 4
 ("mamut","Mamut","Mammuthus primigenius","Elephantidae","cok-buyuk-otobur",6000,8000,4,9,6),
 ("elasmotherium","Elasmotherium sibiricum","Elasmotherium","Rhinocerotidae","cok-buyuk-otobur",3500,4500,4,4,4),
 ("chasmaporthetes","Chasmaporthetes","Chasmaporthetes","Hyaenidae","dominant-etobur",50,70,4,10,9),
 ("puma-pardoides","Büyütülmüş Puma pardoides","Puma pardoides","Felidae","dominant-etobur",80,110,4,7,6),
 ("dev-kuzgun","Dev kuzgun","Corvus ızgarası","Corvidae","buyuk-kus",4,6,4,10,9),
 # ---- BOLGE 5
 ("palaeocastor","Palaeocastor","Palaeocastor","Castoridae","kucuk-otobur",1,2,5,1,7),
 ("tossunnoria-b5","Tossunnoria (Bölge 5 kolu)","Tossunnoria pseudibex","Bovidae (Caprini kök)","buyuk-otobur",60,90,5,6,7),
 ("step-ati-b5","Step atı","Equus","Equidae","buyuk-otobur",300,400,5,8,7),
 ("toplu-otlayici","Toplu otlayıcı","Leptobos ızgarası","Bovidae","buyuk-otobur",600,800,5,7,7),
 ("dev-deve","Dev deve","Paracamelus ızgarası","Camelidae","cok-buyuk-otobur",900,1100,5,8,7),
 ("tarak-boynuzlu-geyik","Tarak boynuzlu nehir geyiği","Eucladoceros ızgarası","Cervidae","buyuk-otobur",300,400,5,6,6),
 ("lynx-issiodorensis","Lynx issiodorensis","Lynx issiodorensis","Felidae","dominant-etobur",30,40,5,9,6),
 ("panthera-blytheae","Panthera blytheae","Panthera blytheae","Felidae","dominant-etobur",40,60,5,4,5),
 ("zodiolestes","Zodiolestes","Zodiolestes","Mustelidae","kucuk-etobur",3,6,5,7,8),
 ("b5-step-kusu","Step avcı kuşu (hibrit)","sekreter kuşu gövdesi + harpy kafa tüyü + kartal gücü","Accipitridae","buyuk-kus",3,5,5,9,7),
 # ---- BOLGE 7
 ("dorcatherium","Dorcatherium","Dorcatherium","Tragulidae","kucuk-otobur",15,25,7,3,5),
 ("sivatherium","Sivatherium giganteum","Sivatherium","Giraffidae","cok-buyuk-otobur",1200,3000,7,6,5),
 ("vishnuonyx","Vishnuonyx","Vishnuonyx","Mustelidae","kucuk-etobur",10,20,7,5,5),
 ("megantereon","Megantereon falconeri","Megantereon","Felidae (Machairodontinae)","dominant-etobur",100,150,7,6,5),
 ("pachycrocuta","Pachycrocuta brevirostris","Pachycrocuta","Hyaenidae","dominant-etobur",110,150,7,8,8),
 ("leptoptilos","Leptoptilos falconeri","Leptoptilos falconeri","Ciconiidae","buyuk-kus",15,20,7,9,6),
 ("kolobin-primat","Yarı-karasal kolobin","Colobinae ızgarası","Cercopithecidae","primat",12,18,7,5,6),
 ("dev-nehir-timsahi","Dev nehir timsahı","Crocodylus ızgarası","Crocodylidae","surungen",500,900,7,3,5),
 ("hexaprotodon-b7","Yarı-sucul megaherbivor","Hexaprotodon ızgarası","Hippopotamidae","cok-buyuk-otobur",800,1200,7,4,6),
 ("boselaphin-b7","Siwalik boselaphin","Selenoportax ızgarası","Bovidae","buyuk-otobur",400,500,7,7,7),
 # ---- BOLGE 8
 ("mangrov-chevrotain","Mangrov-chevrotain","Hyemoschus ızgarası (kurgusal)","Tragulidae","kucuk-otobur",8,14,8,2,4),
 ("stegodon","Stegodon","Stegodon","Stegodontidae","cok-buyuk-otobur",2000,3000,8,10,6),
 ("dev-asya-civeti","Dev Asya civeti","Viverra leakeyi ızgarası","Viverridae","kucuk-etobur",15,25,8,8,8),
 ("huracan","Huracan qiui","Huracan qiui","Ailuridae","dominant-etobur",60,80,8,9,7),
 ("boynuzgaga","Miğferli boynuzgaga","Rhinoplax ızgarası","Bucerotidae","buyuk-kus",2,4,8,7,6),
 ("pithecophaga","Maymun yiyen kartal","Pithecophaga jefferyi","Accipitridae","buyuk-kus",5,8,8,6,5),
 ("paradolichopithecus","Dev karasal papionin","Paradolichopithecus","Cercopithecidae","primat",30,60,8,7,8),
 # ---- BOLGE 9
 ("prodolichotis","Prodolichotis","Prodolichotis","Caviidae (Dolichotinae)","kucuk-otobur",6,10,9,6,7),
 ("palaeolama","Palaeolama","Palaeolama","Camelidae","buyuk-otobur",200,300,9,6,6),
 ("toxodon","Toxodon","Toxodon","Toxodontidae (notoungulate)","cok-buyuk-otobur",900,2000,9,4,5),
 ("lycalopex","Lycalopex sechurae","Lycalopex sechurae","Canidae","kucuk-etobur",3,6,9,7,8),
 ("arctotherium","Arctotherium bonariense","Arctotherium","Ursidae","dominant-etobur",250,400,9,6,6),
 ("protocyon","Protocyon","Protocyon","Canidae (Cerdocyonina)","dominant-etobur",20,25,9,8,8),
 ("pelagornis-chilensis","Pelagornis chilensis","Pelagornis chilensis","Pelagornithidae","buyuk-kus",25,35,9,9,5),
 # ---- BOLGE 10
 ("procapra","Procapra cf. gutturosa","Procapra","Bovidae","kucuk-otobur",18,25,10,6,7),
 ("tossunnoria","Tossunnoria pseudibex","Tossunnoria pseudibex","Bovidae (Caprini kök)","buyuk-otobur",60,90,10,5,7),
 ("karakulak","Karakulak","Caracal caracal","Felidae","kucuk-etobur",8,19,10,7,7),
 ("plesiogulo","Plesiogulo","Plesiogulo","Mustelidae","kucuk-etobur",25,40,10,6,7),
 ("dev-eagle-owl","Dev fosil puhu","Bubo ızgarası","Strigidae","buyuk-kus",4,7,10,7,6),
 # ---- BOLGE 11
 ("11-A","Sis-vahası takipçisi kemirgen","Dolichotinae ızgarası","Caviidae","kucuk-otobur",8,12,11,6,7),
 ("11-B","Sis-burunlu artiodaktil","kurgusal","Camelidae paraleli","buyuk-otobur",60,80,11,5,6),
 ("11-C","Küçük metateryan","sparassodont ızgarası","Sparassodonta","kucuk-etobur",2,3,11,7,8),
 ("11-D","Kıyı fırsatçısı metateryan","sparassodont ızgarası","Sparassodonta","dominant-etobur",25,35,11,5,7),
 ("11-E","Uçamayan dalgıç deniz kuşu","Plotopteridae ızgarası","Plotopteridae","buyuk-kus",15,25,11,2,4),
 # ---- BOLGE 12
 ("12-A","Dev iki ayaklı çöl kemirgeni","Dipodidae ızgarası","Dipodidae","kucuk-otobur",1,3,12,5,7),
 ("12-B","Göçebe artiodaktil","kurgusal","Camelidae paraleli","buyuk-otobur",70,100,12,7,6),
 ("dev-varanid","Dev varanid","Varanus priscus ızgarası","Varanidae","surungen",100,200,12,3,5),
 # ---- BOLGE 13
 ("13-A","Kayalık kemirgen","Prolagus ızgarası","Ochotonidae","kucuk-otobur",3,5,13,5,7),
 ("13-B","Dişli dağ artiodaktili","Hoplitomeryx paraleli","Moschidae paraleli","buyuk-otobur",40,60,13,4,6),
 ("13-C","Pençeli yüksek tarayıcı","chalicothere ızgarası","Chalicotheriidae","buyuk-otobur",400,500,13,3,4),
 ("13-D","Küçük metateryan etobur","sparassodont ızgarası","Sparassodonta","kucuk-etobur",2,4,13,6,8),
 ("13-E","Dominant metateryan","sparassodont ızgarası","Sparassodonta","dominant-etobur",40,60,13,6,8),
 ("13-F","Kıyı yırtıcı kuşu","Haliaeetus ızgarası","Accipitridae","buyuk-kus",5,7,13,9,6),
 ("13-primat","Alet kullanan mevsimsel hepçil","Cebus paraleli","Platyrrhini paraleli","primat",4,5,13,5,7),
 # ---- BOLGE 14
 ("14-A","Ağaç hyraxı","Dendrohyrax ızgarası (kurgusal)","Procaviidae","kucuk-otobur",3,5,14,2,5),
 ("14-B","Perissodaktil megaherbivor","kurgusal (Karar 13)","Perissodactyla","cok-buyuk-otobur",1500,2500,14,3,4),
 ("14-C","Genet tipi küçük etobur","Genetta ızgarası","Viverridae paraleli","kucuk-etobur",2,4,14,5,7),
 ("14-D","Pusucu-tırmanıcı metateryan","sparassodont ızgarası","Sparassodonta","dominant-etobur",70,90,14,3,5),
 ("14-E","Dev asılarak hareket eden meyveci","Ateles ızgarası","Atelidae paraleli","primat",20,25,14,2,5),
 ("14-F","Miğferli boynuzgaga (B14)","Rhinoplax ızgarası","Bucerotidae","buyuk-kus",2,4,14,7,6),
 ("14-G","Orman kartalı (B14)","Pithecophaga ızgarası","Accipitridae","buyuk-kus",5,8,14,6,5),
 # ---- BOLGE 15
 ("15-A","Orman tabanı kemirgeni","Dinomys ızgarası","Dinomyidae","kucuk-otobur",10,15,15,3,6),
 ("15-B","Dev yarı-sucul kemirgen","Neochoerus ızgarası","Caviidae","buyuk-otobur",80,100,15,4,7),
 ("15-C","Savan otlayıcısı","protoceratid ızgarası","Protoceratidae","buyuk-otobur",150,250,15,7,7),
 ("15-D","Uzun bacaklı yüksek tarayıcı","kurgusal (yakınsama)","Protoceratidae paraleli","cok-buyuk-otobur",800,1200,15,5,5),
 ("15-E","Küçük metateryan etobur","sparassodont ızgarası","Sparassodonta","kucuk-etobur",3,5,15,6,8),
 ("15-F","Uçamayan koşucu avcı kuş","phorusrhacid ızgarası","Phorusrhacidae","buyuk-kus",60,80,15,5,6),
 ("15-G","Kılıç dişli metateryan","Thylacosmilus ızgarası","Sparassodonta","dominant-etobur",120,150,15,5,6),
 ("15-primat","Yarı-karasal hepçil primat","Alouatta paraleli","Platyrrhini paraleli","primat",10,12,15,6,8),
 ("15-primat-gece","Gece yaşayan kış uykucusu primat","Aotus + Cheirogaleus mekanizması","Platyrrhini paraleli","primat",0.9,1.1,15,3,6),
 ("halic-timsahi","Tuz bezeli haliç timsahı","Crocodylus porosus ızgarası","Crocodylidae","surungen",400,800,15,8,6),
 # ---- BOLGE 16
 ("16-A","Beş boynuzlu cüce artiodaktil","Hoplitomeryx","Hoplitomerycidae","kucuk-otobur",20,30,16,1,5),
 ("16-B","Dev ada kemirgeni","Leithia ızgarası","Gliridae","kucuk-otobur",5,10,16,1,4),
 ("16-C","Uçamayan yer kuşu","ada ızgarası","Rallidae","buyuk-kus",2,5,16,1,3),
 ("ada-timsahi","Karasal ada timsahı","mekosuchine ızgarası","Mekosuchinae","surungen",150,300,16,2,5),
]

# (id, ad, ata, ayrilma_fazi, ayrilma_bolgesi, sebep, kmin, kmax, aciklama)
YENI = [
 ("b9-primat","Bölge 9 gece primatı","15-primat-gece",10,9,"cografi",0.6,0.8,
  "Simülasyonun ilk türü. Sal ile 15→9 (Faz 8), üç faz kesintisiz izolasyon."),
 ("b9-primat-guney","Güney lomas gece primatı","b9-primat",12,9,"cografi",0.45,0.55,
  "Lomas vahaları bir takımada; izolasyon buzularasında oluyor."),
 ("proailurus-bati","Batı vadi Proailurus'u","proailurus",11,2,"iklimsel",7,11,
  "Refugia. Tam ağaçsıl, uzun kuyruklu, geniş pençeli."),
 ("leptomeryx-kuzey","Kuzey cep Leptomeryx'i","leptomeryx",11,1,"iklimsel",8,12,
  "En izole cep. Kaçış stratejisi ani yön değiştirmeden DONUP KALMAYA döndü."),
 ("palaeocastor-kuzey","Kuzey Palaeocastor","palaeocastor",11,5,"cografi",1.5,2.5,
  "K4 engel değil MOTOR: kazıcı tür hiç gen akışı yapmaz, popülasyonlar zaten ayrıydı."),
 ("palaeocastor-guney","Güney Palaeocastor","palaeocastor",11,5,"cografi",0.7,1.2,
  "Yarı-çöl kuşağı. Daha küçük, açık renkli, çok daha derin yuva."),
 ("dev-leporid-guney","Güney dev leporid","dev-leporid",12,5,"cografi",4,6,
  "Faz 11'de alt tür, Faz 12'de ayrı tür."),
 ("vulpes-13","Bölge 13 tilkisi","vulpes-alopecoides",12,13,"cografi",4,7,
  "Köprü kapandı, gen akışı bitti."),
]

sp = {}
for (i, ad, sab, aile, kad, kmn, kmx, kok, d, e) in T:
    sp[i] = {"ad": ad, "sablon": sab, "aile": aile, "kademe": kad,
             "kutle_kg": [kmn, kmx], "nesil_yil": nesil(kmn, kmx),
             "koken_bolge": kok, "ilk_faz": 0, "d_skor": d, "e_skor": e,
             "ata": None, "ayrilma_fazi": None, "ayrilma_bolgesi": None}

for (i, ad, ata, fz, bl, seb, kmn, kmx, acik) in YENI:
    p = sp[ata]
    sp[i] = {"ad": ad, "sablon": p["sablon"], "aile": p["aile"], "kademe": p["kademe"],
             "kutle_kg": [kmn, kmx], "nesil_yil": nesil(kmn, kmx),
             "koken_bolge": bl, "ilk_faz": fz, "d_skor": p["d_skor"], "e_skor": p["e_skor"],
             "ata": ata, "ayrilma_fazi": fz, "ayrilma_bolgesi": bl,
             "ayrilma_sebebi": seb, "not": acik}

# ozel isaretler
sp["mamut"]["ozel_kapilar"] = ["K3-hortumlu"]
sp["stegodon"]["ozel_kapilar"] = ["K3-hortumlu"]
sp["15-primat-gece"]["ozel_kapilar"] = ["K3-torpor"]
sp["halic-timsahi"]["ozel_kapilar"] = ["K3-timsah"]
sp["palaeocastor"]["kapali_kapilar"] = ["K4-kazici"]
sp["palaeocastor"]["not"] = "K4 on bir faz boyunca engeldi, Faz 11'de MOTOR oldu."

out = os.path.join(BASE, 'data')
os.makedirs(out, exist_ok=True)
with io.open(os.path.join(out, 'species.json'), 'w', encoding='utf-8') as fh:
    json.dump(sp, fh, ensure_ascii=False, indent=1)

from collections import Counter
print('data/species.json — %d tür (%d Faz 0 + %d türleşme)' % (len(sp), len(T), len(YENI)))
print('kademe dağılımı:', dict(Counter(v['kademe'] for v in sp.values())))
print('bölge başına:', dict(sorted(Counter(v['koken_bolge'] for v in sp.values()).items())))
