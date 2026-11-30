# Lista, por prova, os textos "Leia ... para responder às questões X a Y" e as questões da faixa que ficaram sem o texto.
import json,re,glob
HDR=re.compile(r'(Leia|Considere|Examine|Observe|Read|Analise|Com base)[^\n]{0,300}?quest[õo]es?(?:\s+de(?:\s+n[úu]meros)?)?\s*\**(\d+)\**(?:\s*(?:e|a|à|ao)\s*\**(\d+)\**)?',re.I)
PIDS='P6438 P6441 P6444 P6446 P6449 P6452 P6455 P6458 P6461 P6464 P6469 P6474 P6482 P6486 P6491 P6496 P6501'.split()
for pid in PIDS:
    D=glob.glob(f'/home/user/extracaoquestoes/_banco/questoes/HUMANITAS/*/{pid}')[0]
    qs=json.load(open(D+'/questoes.json')); por={q['numero']:q for q in qs}
    out=[]
    for q in qs:
        for campo,t in (('enun',q['enunciado']),('altE',q['alternativas'][-1]['texto'] if q['alternativas'] else ''),('apos',q.get('apos_alternativas') or '')):
            for m in HDR.finditer(t):
                lo=int(m.group(2));hi=int(m.group(3) or lo)
                if hi<lo or hi-lo>12: continue
                miss=[n for n in range(lo,hi+1) if n in por and n!=q['numero'] and not por[n].get('textos_base_ids')]
                out.append((q['numero'],campo,f'{lo}-{hi}','sem texto:'+str(miss) if miss else 'ok'))
    print(pid,out)
