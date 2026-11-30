# Junta as respostas do mutirão de conferência (revisao/resp_NN.json) em correcoes/uece.json, testando cada correção no texto publicado.
import json,glob,re,sys,copy
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem']
import corr
R='/home/user/extracaoquestoes'; F=R+'/ferramentas_nuvem/fabrica/correcoes/uece.json'
C=json.load(open(F)); B=json.load(open('/home/user/banco-de-questoes/final/partes/banco_parte_55.json')); por={q['origem_texto']:q for q in B}
SKIP=set(sys.argv[1:])
for f in sorted(glob.glob(R+'/_banco/pendentes/uece/revisao/resp_*.json')):
    d=json.load(open(f))
    for k,v in d.get('corrigir',{}).items():
        if k in SKIP or k in C: continue
        q=por[k]; r={'origem_texto':k,'statement':q['statement'],'alternativas':[dict(a) for a in (eval(q['alternativas']) if isinstance(q['alternativas'],str) else q['alternativas'])],'apos_alternativas':'','imagens_src':[None]*9}
        try: corr.aplica(r,{k:v}); C[k]=v; print('ok',k)
        except Exception as e: print('FALHOU',k,repr(e)[:150],'\n   ',json.dumps(v,ensure_ascii=False)[:300])
json.dump(C,open(F,'w'),ensure_ascii=False,indent=1)
