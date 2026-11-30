# Enunciado que o extrator perdeu (ficou vazio) e foi lido no recorte. Roda depois do 01 (que monta os textos-base);
# gravado direto no questoes.json porque o statement_sub do integra.py já enxerga o texto-base na frente. Idempotente.
import json,glob
R='/home/user/extracaoquestoes'
SET={('P6200',2):'De acordo com o neurocientista,'}
for (pid,n),txt in SET.items():
    f=glob.glob(f'{R}/_banco/questoes/*/*/{pid}/questoes.json')[0]; qs=json.load(open(f))
    for q in qs:
        if q['numero']==n and not q['enunciado'].strip(): q['enunciado']=txt; print(pid,n,'enunciado gravado')
    json.dump(qs,open(f,'w'),ensure_ascii=False,indent=1)
