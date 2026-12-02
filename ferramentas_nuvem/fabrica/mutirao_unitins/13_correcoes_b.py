#!/usr/bin/env python3
# UNITINS P9652/P9654/P9657: grava correcoes/unitins_b.json (lote "unitins_b"): uma "marca" (com motivo) para cada questao que foi relida/ajustada por 10, 11 e 12.
# A marca tambem faz o roda_lote usar a letra do gabarito oficial nas questoes que o extrator leu como discursivas (sem letra). Idempotente (refaz o arquivo inteiro). Roda DEPOIS de 10, 11 e 12.
import json,os,sys
R="/home/user/extracaoquestoes"; CF=f"{R}/ferramentas_nuvem/fabrica/correcoes/unitins_b.json"
D=f"{R}/_banco/questoes/UNITINS"
C={}
def Qs(pid,ano): return json.load(open(f"{D}/{ano}/{pid}/questoes.json"))
LADO="alternativas lado a lado (a c e / b d) que o extrator leu como discursiva ou com 2-3 alternativas: reagrupadas pela posição no PDF (10_alternativas) e conferido o enunciado; gabarito = oficial"
VIS=" (conferida também no recorte da página)"
visual={"P9652":{2,5,7,25,29,30,53,54,56,57,59},"P9654":{2,19,20},"P9657":{2,3,5,12,13,27,31,33,35,37,39}}
for pid,ano in (("P9652",2019),("P9654",2019),("P9657",2020)):
    for q in Qs(pid,ano):
        o=q["id"]; m=None
        if any(a.startswith("ajuste à mão") for a in q.get("alertas",[])): m="; ".join(a[len("ajuste à mão: "):] for a in q["alertas"] if a.startswith("ajuste à mão") and "10/12_textos_base" not in a)
        if q["gabarito"] is None and not q["anulada"] and q["numero"] and not o.endswith(("-ING","-ESP")): m=(m+"; " if m else "")+LADO
        if o.endswith(("-ING","-ESP")) and q["gabarito"] is None: m=(m+"; " if m else "")+"idioma: alternativas e enunciado conferidos nas págs. 16-18 do PDF; texto-base do inglês (T9) religado às questões 46-50 em inglês; gabarito = oficial (2 letras: inglês/espanhol)"
        if not m and o.endswith(("-ING","-ESP")) is False and q["numero"] in visual[pid] : m="conferida no recorte da página"
        if m:
            if q["numero"] in visual[pid] and "recorte" not in m: m+=VIS
            C[o]={"motivo":m}
C["P9652-Q025"]={"motivo":"tabela (4 alunos x 4 disciplinas) conferida célula a célula no recorte da página"}
C["P9654-Q002"]={"motivo":"alternativas lado a lado reagrupadas (10_alternativas); o texto-base das questões 3-5 (Revista Exame) que vinha grudado na alternativa C foi levado para as questões (12_textos_base); conferida no recorte"}
json.dump(C,open(CF,"w"),ensure_ascii=False,indent=1); print(len(C),"entradas em",CF)
