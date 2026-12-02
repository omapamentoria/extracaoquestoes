#!/usr/bin/env python3
# UNIMONTES: final/notas_gabarito_unimontes.json {id: texto} (nota_revisao fica vazio): questoes anuladas, retificadas e a origem do gabarito.
import json,sys
B=sys.argv[1] if len(sys.argv)>1 else "/home/user/banco-de-questoes"
NOTA={"P9608":("Gabarito divulgado de acordo o edital do processo, anulando as questões 23 e 26.",[]),
      "P9610":("Gabarito divulgado de acordo o edital do processo.",[]),"P9612":("Gabarito divulgado de acordo o edital do processo.",[]),"P9614":("Gabarito divulgado de acordo o edital do processo.",[]),
      "P9609":("Gabarito divulgado de acordo o edital do processo, retificando a questão 04 e anulando as questões 07, 19, 29, 32, 36 e 37.",[4]),
      "P9613":("Gabarito divulgado de acordo o edital do processo, retificando a questão 04 e anulando a questão 19.",[4]),
      "P9615":("Gabarito divulgado de acordo o edital do processo, retificando a questão 04 e anulando a questão 19.",[4]),
      "P9611":("Gabarito divulgado de acordo o edital do processo, retificando as questões 04 e 25 e anulando a questão 19.",[4,25])}
DOC={"P9618":"GABARITO DAS PROVAS - 15/12/2024 (Edital 4/2024), caderno 101","P9619":"GABARITO DAS PROVAS - 15/12/2024 (Edital 4/2024), caderno 201","P9622":"GABARITO DAS PROVAS - 30/11/2025 (Edital 4/2025), caderno 101"}
out={}
for q in json.load(open(B+"/final/partes/banco_parte_94.json")):
    p=q["origem_texto"].split("-")[0]; n=q["prova_completa_ordem"]
    if p in NOTA:
        nota,ret=NOTA[p]
        if q["gabarito"]=="anulada": out[str(q["id"])]=f"Questão anulada pela banca. Gabarito oficial da Unimontes (após recursos): “{nota}”"
        elif n in ret and q.get("idioma") is None: out[str(q["id"])]=f"Gabarito retificado pela banca após recurso. Gabarito oficial da Unimontes (após recursos): “{nota}”"
    else:
        out[str(q["id"])]=f"Gabarito do documento oficial da Unimontes “{DOC[p]}”; o documento não diz se é preliminar ou definitivo (tratado como oficial, decisão do Matheus)."
json.dump(out,open(B+"/final/notas_gabarito_unimontes.json","w"),ensure_ascii=False,indent=1)
print(len(out),"notas;",sum(1 for v in out.values() if v.startswith("Questão anulada")),"anuladas;",sum(1 for v in out.values() if v.startswith("Gabarito retificado")),"retificadas")
