#!/usr/bin/env python3
# PUC-Campinas: (a) cabecalhos de texto-base que o extrator deixou colados na alternativa E da questao anterior (P6570 Q47->Q48, P6585 Q14->Q15-17);
# (b) liga cada texto-base a TODAS as questoes da faixa ("questoes de numeros 4 a 6": o extrator liga so a primeira). Idempotente.
# Rodar depois da extracao e ANTES do roda_lote.py (nao usar --reextrai depois: ele apaga estas edicoes).
import json,glob,re,os
R='/home/user/extracaoquestoes'; B=R+'/_banco/questoes/PUC-Campinas'
def pasta(pid): return glob.glob(f'{B}/*/{pid}')[0]
def abre(pid): D=pasta(pid); return D,json.load(open(D+'/questoes.json')),json.load(open(D+'/textos_base.json'))
def grava(D,qs,tbs): json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
# (a1) P6570-Q48: o cabecalho "Instrucoes: ... 48 a 50" ficou na alternativa E da Q47
D,qs,tbs=abre('P6570')
for t in tbs:
    if t['questoes']==['P6570-Q048'] and t['texto'].lstrip().startswith('considere o texto abaixo'):
        t['texto']='<u>Instruções:</u> Para responder às questões de números 48 a 50 '+t['texto'].lstrip()
q47=[q for q in qs if q['numero']==47][0]; e=q47['alternativas'][-1]['texto']
m=re.search(r'\s*_{6,}\s*<u>Instruções:</u> Para responder às questões de números 48 a 50\s*$',e)
if m: q47['alternativas'][-1]['texto']=e[:m.start()].rstrip()
grava(D,qs,tbs)
# (a2) P6585-Q15 a 17: o texto "Baixe filmes, salve o planeta" ficou colado na alternativa E da Q14
D,qs,tbs=abre('P6585')
q14=[q for q in qs if q['numero']==14][0]; e=q14['alternativas'][-1]['texto']
m=re.search(r'\s*_{6,}\s*(<u>Atenção:</u> Para responder às questões de números 15 a 17.*)$',e,re.S)
if m:
    texto=m.group(1).strip(); q14['alternativas'][-1]['texto']=e[:m.start()].rstrip()
    tbs.append({'id':'P6585-TX15','texto':texto,'questoes':[],'fontes':[]})
grava(D,qs,tbs)
# (a5) textos-base que so existem dentro do enunciado reescrito da primeira questao da faixa (o texto-base do extrator era lixo ou estava na questao errada):
# cria o texto-base a partir dele (ate o marcador) e a ligacao por faixa (b) leva a todas as questoes
CORR0=json.load(open(R+'/ferramentas_nuvem/fabrica/correcoes/puc_camp.json'))
for pid,novo,orig,marca in [('P6570','P6570-TX18','P6570-Q018','(Adaptado de **Pesquisa Fapesp**. n. 135. Maio 2007. p. 37)'),
                            ('P6589','P6589-TX47','P6589-Q047','(**Revista Geo** n. 20, p. 19)'),
                            ('P6602','P6602-TX07','P6602-Q008','p.76)')]:
    D,qs,tbs=abre(pid); ep=CORR0[orig]['enunciado_proprio']; base=ep[:ep.index(marca)+len(marca)]
    for t in tbs:
        if t['id']==novo: t['texto']=base; break
    else: tbs.append({'id':novo,'texto':base,'questoes':[],'fontes':[]})
    grava(D,qs,tbs)
# (a3) glifo sem traducao "(cid:16)" dentro de textos-base = travessao/menos (lido no recorte pelo mutirao); "-15 °C" em P6570-T6
for f in glob.glob(B+'/*/P6*/textos_base.json'):
    tbs=json.load(open(f)); mud=False
    for t in tbs:
        x=t['texto']
        x=x.replace('(cid:16)*15 <sup>o</sup>C','*−15 <sup>o</sup>C').replace('(cid:16)','–')
        if x!=t['texto']: t['texto']=x; mud=True
    if mud: json.dump(tbs,open(f,'w'),ensure_ascii=False,indent=1)
# (a3b) cabecalho de pagina e linhas de separacao dentro dos textos-base
for f in glob.glob(B+'/*/P6*/textos_base.json'):
    tbs=json.load(open(f)); mud=False
    for t in tbs:
        x=re.sub(r'PUCCAMP-\d\d-Língua Portuguesa[ \t]*\n*','',t['texto']); x=re.sub(r'\*\*ESPECÍFICAS\*\*[ \t]*\n*','',x); x=re.sub(r'(^|\n)[ \t]*_{6,}[ \t]*(?=\n|$)','',x); x=re.sub(r'\n{3,}','\n\n',x).strip()
        if x!=t['texto']: t['texto']=x; mud=True
    if mud: json.dump(tbs,open(f,'w'),ensure_ascii=False,indent=1)
# (a4) sobras de pagina antes do cabecalho do texto-base ("éster. éter.", "JEAN ANIME", "**QUÍMICA**"): tira o que vem antes de "Atenção/Instruções"
for f in glob.glob(B+'/*/P6*/textos_base.json'):
    tbs=json.load(open(f)); mud=False
    for t in tbs:
        m=re.search(r'<u>\s*(Aten[cç][aã]o|Instru[cç][õo]es):?</u>|^\s*(Aten[cç][aã]o|Instru[cç][õo]es):',t['texto'])
        if m and 0<m.start()<250 and 'quest' in t['texto'][m.start():m.start()+160]:
            pre=t['texto'][:m.start()]
            if not re.search(r'[.?!]\s*\n\n.{80}',pre,re.S) and len(pre)<250: t['texto']=t['texto'][m.start():]; mud=True
    if mud: json.dump(tbs,open(f,'w'),ensure_ascii=False,indent=1)
# questoes cujo enunciado o mutirao reescreveu por inteiro (ja traz o texto-base) ou que receberam o texto-base a mao: nao ligar de novo
CORR=json.load(open(R+'/ferramentas_nuvem/fabrica/correcoes/puc_camp.json'))
def inteiro(o): return bool(CORR.get(o,{}).get('enunciado_proprio'))
PULA={'P6695-Q024','P6695-Q025'}
# (b) liga as faixas
RX=re.compile(r'quest[õo]es?(?:\s+de\s+n[úu]meros)?\s*\**\s*(\d+)\s*\**\s*(?:(e|a|à|até|,)\s*\**\s*(\d+)\s*\**)?',re.I)
n_lig=0
for D in sorted(glob.glob(B+'/*/P6*')):
    pid=os.path.basename(D)
    if not os.path.exists(D+'/textos_base.json'): continue
    qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json')); por={q['numero']:q for q in qs}
    for t in tbs:
        head=re.sub(r'<[^>]+>','',t['texto'][:400]); m=RX.search(head)
        if not m or 'PUCCAMP' in head[:20]:
            continue
        lo=int(m.group(1)); hi=int(m.group(3)) if m.group(3) else lo
        if hi<lo or hi-lo>12: print(pid,t['id'],'FAIXA ESTRANHA',lo,hi); continue
        for n in range(lo,hi+1):
            q=por.get(n)
            ja=q is not None and (q['id'] in PULA or (inteiro(q['id']) and m.group(0) in re.sub(r'<[^>]+>','',CORR[q['id']]['enunciado_proprio'])))   # o enunciado reescrito ja traz o texto-base
            if ja:   # desfaz a ligacao (do extrator ou de rodada anterior): o texto-base ja esta no enunciado
                if t['id'] in (q.get('textos_base_ids') or []):
                    q['textos_base_ids']=[b for b in q['textos_base_ids'] if b!=t['id']]
                    if q.get('texto_base_id')==t['id']: q['texto_base_id']=(q['textos_base_ids'] or [None])[0]
                    t['questoes']=[x for x in t['questoes'] if x!=q['id']]
                continue
            if q is None or t['id'] in (q.get('textos_base_ids') or []): continue
            q['textos_base_ids']=(q.get('textos_base_ids') or [])+[t['id']]; q['texto_base_id']=q.get('texto_base_id') or t['id']
            if q['id'] not in t['questoes']: t['questoes'].append(q['id']); n_lig+=1
        t['faixa_ligada']=[lo,hi]
    grava(D,qs,tbs)
UNLINK={('P6570-Q018','P6570-T7'),('P6701E-Q004','P6701E-T2'),('P6695-Q034','P6695-T9'),('P6695-Q032','P6695-T9'),('P6695-Q033','P6695-T9')}   # texto-base do extrator que traz a questao 21 inteira (lixo): o enunciado reescrito ja tem o texto certo
norm=lambda x:re.sub(r'\W+','',re.sub(r'<[^>]+>|\{\{[^}]+\}\}','',x or '').lower())
for D in sorted(glob.glob(B+'/*/P6*')):
    if not os.path.exists(D+'/textos_base.json'): continue
    qs=json.load(open(D+'/questoes.json')); tbs={t['id']:t for t in json.load(open(D+'/textos_base.json'))}; mud=False
    for q in qs:
        ep=(CORR.get(q['id'],{}).get('enunciado_proprio'))
        for b in list(q.get('textos_base_ids') or []):
            if (q['id'],b) in UNLINK:
                q['textos_base_ids'].remove(b); mud=True; q['texto_base_id']=(q['textos_base_ids'] or [None])[0]
                if b in tbs: tbs[b]['questoes']=[x for x in tbs[b]['questoes'] if x!=q['id']]
        if not ep: continue
        for b in list(q.get('textos_base_ids') or []):
            t=tbs.get(b)
            if t and len(norm(t['texto']))>60 and norm(t['texto'])[:60] in norm(ep):
                q['textos_base_ids'].remove(b); mud=True
                if q.get('texto_base_id')==b: q['texto_base_id']=(q['textos_base_ids'] or [None])[0]
                t['questoes']=[x for x in t['questoes'] if x!=q['id']]
    if mud: json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(list(tbs.values()),open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
print('ligações novas texto-base -> questão:',n_lig)
