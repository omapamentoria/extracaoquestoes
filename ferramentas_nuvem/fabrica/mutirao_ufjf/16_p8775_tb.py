# UFJF P8775: texto-base errado do extrator (T3/T4 pegou parte das discursivas) -> Texto I (notícia + ofício, Q1-3) em recortes das págs. 3-4.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
qf,qs,por=prova("P8775"); tf=os.path.dirname(qf)+"/textos_base.json"; tb=json.load(open(tf))
tb=[t for t in tb if t["id"] not in ("P8775-T3","P8775-T4")]; json.dump(tb,open(tf,"w"),ensure_ascii=False,indent=1)
for x in qs: x["textos_base_ids"]=[t for t in x["textos_base_ids"] if t not in ("P8775-T3","P8775-T4")]; 
for n in (1,2,3): por[n]["texto_base_id"]=None
salva(qf,qs)
tb_recortes("P8775","TI","Texto I",[(3,170,779),(4,73,251)],(1,3))
for n in (1,2,3): motivo("P8775",n,"texto-base errado do extrator (incluía parte das discursivas) trocado pelo Texto I em recortes das págs. 3–4 (UFJF/16)")
