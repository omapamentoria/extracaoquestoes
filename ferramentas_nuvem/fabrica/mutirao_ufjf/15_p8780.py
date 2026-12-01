# UFJF 2024 PISM 2 dia 1 = P8780: o extrator já fez os textos I–IV em texto (T5, T3, T4); falta só os títulos da Folha (Q4), em recorte da página, e o texto III também na Q4.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
tb_recortes("P8780","TF","Títulos e subtítulos (Folha de S.Paulo)",[(6,356,711),(7,65,185)],(4,4))
qf,qs,por=prova("P8780"); tf=os.path.dirname(qf)+"/textos_base.json"; tb=json.load(open(tf))
RM={"P8780-TI","P8780-TII","P8780-TIII","P8780-TIV"}
tb=[t for t in tb if t["id"] not in RM]
for t in tb:
    if t["id"]=="P8780-T3": t["questoes"]=["P8780-Q003","P8780-Q004"]; t["faixa_questoes"]=[3,4]
json.dump(tb,open(tf,"w"),ensure_ascii=False,indent=1)
for x in qs: x["textos_base_ids"]=[t for t in x["textos_base_ids"] if t not in RM]
por[1]["texto_base_id"]="P8780-T5"; por[2]["texto_base_id"]="P8780-T5"; por[3]["texto_base_id"]="P8780-T3"; por[4]["textos_base_ids"]=["P8780-T3","P8780-TF"]; por[4]["texto_base_id"]="P8780-T3"
por[5]["textos_base_ids"]=["P8780-T4"]; por[5]["texto_base_id"]="P8780-T4"; por[3]["imagens"]=[]
salva(qf,qs); limpa_q("P8780",(1,2,3,4,5))
for n in (2,3,4): motivo("P8780",n,"sobras de texto-base tiradas das questões; títulos da Folha como texto-base da Q4 (recorte das págs. 6–7); texto III ligado à Q3 e Q4 (UFJF/15)")
