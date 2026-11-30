# Correções de texto dos TEXTOS-BASE (valem para todas as questões que os usam). Roda antes do roda_lote; idempotente.
import json,glob
R='/home/user/extracaoquestoes'
FIX={ # prova: [(antigo, novo)]
 'P7852':[("2NaOH (*aq*)\n\n2CHI<sub>3</sub>","2NaOH (*aq*) → 2CHI<sub>3</sub>")],
}
n=0
for pid,L in FIX.items():
    F=glob.glob(f'{R}/_banco/questoes/UEA/*/{pid}/textos_base.json')[0]; d=json.load(open(F))
    for t in d:
        for a,b in L:
            if a in t['texto']: t['texto']=t['texto'].replace(a,b); n+=1
    json.dump(d,open(F,'w'),ensure_ascii=False,indent=1)
print('textos-base corrigidos:',n)
