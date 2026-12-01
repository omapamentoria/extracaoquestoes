# Conferencia: cada questao do pipeline tem que estar no segmento de leitura (stream.py) do seu numero.
# P = fracao das palavras da questao (enunciado+alternativas) no segmento; INI = as 5 primeiras palavras do enunciado aparecem no inicio do segmento.
# Uso: 05_confere.py PID... -> /tmp/uf/confere.json e lista as suspeitas (P<0.85 ou INI falso).
import sys,json,glob,re,collections,os
R='/home/user/extracaoquestoes'; sys.path[:0]=[R+'/ferramentas_nuvem/enem',os.path.dirname(os.path.abspath(__file__))]
from catalogo import CAT
from stream import stream,segmentos,norm
res={}
for pid in sys.argv[1:]:
    f=glob.glob(f'{R}/_banco/questoes/UFPEL/*/{pid}/questoes.json')[0]; qs=json.load(open(f))
    seg=segmentos(stream(R+'/'+CAT[pid]['caminho']))
    for q in qs:
        e=norm(re.sub(r'\{\{[^}]*\}\}',' ',q['enunciado'])); alt=[norm(re.sub(r'\{\{[^}]*\}\}',' ',a['texto'])) for a in q['alternativas']]
        allt=e+[w for a in alt for w in a]
        if not allt: res[q['id']]={'P':0,'obs':'vazia'}; continue
        best=(-1,False)
        for s in seg.get(q['numero'],[]):
            cs=collections.Counter(s); P=sum(1 for w in allt if cs.get(w))/len(allt)
            ini=(len(e)<5) or (' '.join(e[:5]) in ' '.join(s[:600]))
            if (P,ini)>best: best=(P,ini)
        res[q['id']]={'P':round(best[0],2),'ini':best[1]} if best[0]>=0 else {'P':None,'obs':'sem segmento'}
json.dump(res,open('/tmp/uf/confere.json','w'),ensure_ascii=False,indent=1)
bad={k:v for k,v in res.items() if v['P'] is None or v['P']<0.85 or v.get('ini') is False}
print(len(res),'questões;',len(bad),'suspeitas'); print(dict(collections.Counter(k.split('-')[0] for k in bad)))
for k,v in sorted(bad.items())[:60]: print(k,v)
