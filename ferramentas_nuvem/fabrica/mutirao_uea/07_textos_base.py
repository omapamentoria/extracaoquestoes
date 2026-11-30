# Correções de texto dos TEXTOS-BASE (valem para todas as questões que os usam). Roda antes do roda_lote; idempotente.
import json,glob
R='/home/user/extracaoquestoes'
FIX={ # prova: [(antigo, novo)]
 'P7852':[("2NaOH (*aq*)\n\n2CHI<sub>3</sub>","2NaOH (*aq*) → 2CHI<sub>3</sub>")],
 'P7904':[("\n\ninfluence went beyond","\n\n______ influence went beyond")],
 'P7857':[("que 1 a energia de ativação","que (1) ______ a energia de ativação"),("chamadas de 2 .","chamadas de (2) ______.")],
}
n=0
for pid,L in FIX.items():
    for arq,chave in (('textos_base.json','texto'),('questoes.json','enunciado')):
        F=glob.glob(f'{R}/_banco/questoes/UEA/*/{pid}/{arq}')[0]; d=json.load(open(F))
        for t in d:
            for a,b in L:
                if a in (t.get(chave) or ''): t[chave]=t[chave].replace(a,b); n+=1
        json.dump(d,open(F,'w'),ensure_ascii=False,indent=1)
print('textos-base corrigidos:',n)
