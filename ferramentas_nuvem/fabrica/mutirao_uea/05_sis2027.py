# SIS 2027 (P7904–P7906): o cabeçalho "QuEsT ãO 14" (versalete) ficou no começo do enunciado; tira.
import json,re,glob
R='/home/user/extracaoquestoes'; n=0
for pid in ('P7904','P7905','P7906'):
    F=glob.glob(f'{R}/_banco/questoes/UEA/2027/{pid}/questoes.json')[0]; qs=json.load(open(F))
    for q in qs:
        e=re.sub(r"^\s*\*{0,2}Qu ?E ?s ?T ?ã ?O\s*\d+\*{0,2}\s*","",q['enunciado'],flags=re.I)
        if e!=q['enunciado']: q['enunciado']=e; n+=1
    json.dump(qs,open(F,'w'),ensure_ascii=False,indent=1)
print('cabeçalhos tirados:',n)
