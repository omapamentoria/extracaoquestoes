#!/usr/bin/env python3
# UNITINS (lote unitins_a): hifen de quebra de linha incerto -> decidido pela grafia da palavra (junta sem hifen as que sao uma palavra so; mantem as compostas)
import sys,os; sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/fabrica']
os.environ.setdefault("CORR_FILE","/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/unitins_a.json")
from mutirao_util import subs,marca
L="unitins_a"
def hy(o,*pares): subs(L,o,list(pares),"hífen de quebra de linha conferido: "+", ".join(a+" → "+b for a,b in pares))
hy("P9659-Q006",("Evo- -Devo","Evo-Devo"),("hetero-cronia","heterocronia"))
hy("P9659-Q024",("halo-mórficos","halomórficos"),("pantano-sa","pantanosa"),("tatu- -canastra","tatu-canastra"))
hy("P9659-Q032",("re-pudiá","repudiá"))
hy("P9659-Q036",("biofarmacêu-tico","biofarmacêutico"),("so-\n\nbre","sobre"),("Bra-\n\nsil","Brasil"),("proces-\n\nso","processo"))
hy("P9659-Q039",("grafa-va","grafava"))
hy("P9659-Q047-ING",("experi-mentan","experimentan"))
hy("P9659-Q050-ESP",("organí-zate","organízate"))
hy("P9663-Q009",("copu-ladores","copuladores"))
hy("P9663-Q021",("subes-timou","subestimou"))
hy("P9663-Q042",("partí-cipe","partícipe"))
hy("P9663-Q045",("rancoro-sa","rancorosa"))
hy("P9665-Q004",("re-sistividades","resistividades"))
hy("P9665-Q007",("organo-trópicas","organotrópicas"),("podem ser organotró-picas.","podem ser organotrópicas."),("podem ser organotró-picas e","podem ser organotrópicas e"))
hy("P9665-Q009",("au-tossustentarem","autossustentarem"))
hy("P9665-Q020",("ca-minhariam","caminhariam"))
hy("P9665-Q036",("as-sediar","assediar"))
hy("P9665-Q042",("partí-cipe","partícipe"))
hy("P9665-Q048-ESP",("luga-reños","lugareños"))
#marca(L,"P9667-Q014","conferido: 'pré-sinápticas' é palavra com hífen; sem quebra incerta (figuras vistas à parte)") if False else None
