# O catálogo chama a banca de "Unisa (Santo Amaro)"; no banco o nome é UNISA (padrão "UNISA 2024 regular - dia 1"). Rodar DEPOIS do roda_lote (ele refaz o nome do catálogo).
import json,sys
P=sys.argv[1]+'/final/partes/banco_parte_59.json'; L=json.load(open(P))
for q in L:
    for k in ('exam','vestibular'): q[k]='UNISA'
    if q.get('prova_completa'): q['prova_completa']=q['prova_completa'].replace('UNISA (SANTO AMARO)','UNISA')
json.dump(L,open(P,'w'),ensure_ascii=False); print('ok',len(L))
