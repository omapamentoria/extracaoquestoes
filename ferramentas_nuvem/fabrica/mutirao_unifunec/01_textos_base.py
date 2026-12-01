# UNIFUNEC Medicina (Prova II): o texto-base que vem logo depois da alternativa E da questão anterior (cabeçalho "Leia ... questões X a Y"
# colado na alternativa E, corpo em apos_alternativas, fonte na fonte da questão anterior) vira texto-base próprio. Também troca "**<sup>–</sup>**<sup>N</sup>"
# por "<sup>–N</sup>" (expoente negativo). Rodar ANTES do roda_lote.py (sem --reextrai). Idempotente (marca "m01").
import json,re
R='/home/user/extracaoquestoes'; B=R+'/_banco/questoes/UNIFUNEC'
def carrega(y,pid): return json.load(open(f'{B}/{y}/{pid}/questoes.json')),json.load(open(f'{B}/{y}/{pid}/textos_base.json'))
def salva(y,pid,qs,tbs):
    json.dump(qs,open(f'{B}/{y}/{pid}/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(f'{B}/{y}/{pid}/textos_base.json','w'),ensure_ascii=False,indent=1)
def move(y,pid,nq,lo,hi,hdr_re,pagina,fonte_no_apos=False):
    qs,tbs=carrega(y,pid)
    if any(t.get('m01') and t['faixa_questoes']==[lo,hi] for t in tbs): return
    por={q['numero']:q for q in qs}; q=por[nq]; E=q['alternativas'][-1]
    m=re.search(hdr_re,E['texto'],re.S); assert m,(pid,nq); hdr=m.group(1).strip(); E['texto']=E['texto'][:m.start()].rstrip()
    corpo=q['apos_alternativas'].strip(); fontes=list(q['fontes']); q['apos_alternativas']=''
    n=len(tbs)+1; tid=f'{pid}-T{n}'
    if fontes:   # a fonte do texto novo está na fonte da questão anterior ({{fonte:1}} no início do enunciado)
        q['enunciado']=re.sub(r'\{\{fonte:1\}\}\s*','',q['enunciado']).strip(); q['fontes']=[]; corpo+='\n\n{{fonte:1}}'
    q['alertas']=[a for a in q.get('alertas',[]) if 'depois das alternativas' not in a]
    ids=[por[k]['id'] for k in range(lo,hi+1)]
    t={'id':tid,'texto':hdr+'\n\n'+corpo,'fontes':fontes,'imagens':[],'alertas':[],'paginas':[pagina],'faixa_questoes':[lo,hi],'questoes':ids,'recortes':[],'m01':True}
    tbs.append(t)
    for k in range(lo,hi+1): por[k]['texto_base_id']=tid; por[k]['textos_base_ids']=[tid]
    salva(y,pid,qs,tbs)
# P7252 (2024): conto "A fronteira de asfalto" (Q6-8), colado depois da Q5
move('2024','P7252',5,6,8,r'(Leia o trecho do conto.*)$',5)
# P7254 (2025): canção "Cálice" (Q5-7), colada depois da Q4
move('2025','P7254',4,5,7,r'(Leia a letra da canção.*)$',5)
# P7259 (2026): poema "Pneumotórax" (Q4-5), colado depois da Q3
move('2026','P7259',3,4,5,r'(Leia o poema \*Pneumotórax\*.*)$',3)
# P7264 (2027): soneto de Gregório de Matos (Q8-10), colado depois da Q7
move('2027','P7264',7,8,10,r'(Leia o soneto de Gregório de Matos.*)$',5)
# expoente negativo
import glob
for f in glob.glob(B+'/*/P*/questoes.json'):
    s=open(f).read(); s2=re.sub(r'\*\*<sup>–</sup>\*\*<sup>(\d+)</sup>',r'<sup>–\1</sup>',s)
    if s2!=s: open(f,'w').write(s2)
# --- ajustes de texto (idempotentes)
def tb_sub(y,pid,tid,pares):
    qs,tbs=carrega(y,pid)
    for t in tbs:
        if t['id']==tid:
            for a,b in pares: t['texto']=t['texto'].replace(a,b)
    salva(y,pid,qs,tbs)
def junta(t):   # linha partida no meio da frase (extrator pôs "\n\n" no lugar do espaço) e hífen de quebra com parágrafo novo
    ps=t.split('\n\n'); out=[]
    for p in ps:
        if out and re.match(r'[a-zà-ú]',p) and not re.search(r'[.:;!?”")»…\]>}]$',out[-1].rstrip()) and not out[-1].endswith('  ') and len(out[-1].split('\n')[-1])>=45:
            out[-1]=(out[-1][:-1]+p) if re.search(r'[a-zà-ú]-$',out[-1]) else out[-1].rstrip()+' '+p
        else: out.append(p)
    return '\n\n'.join(out)
def q_junta(y,pid,ns):
    qs,tbs=carrega(y,pid)
    for q in qs:
        if q['numero'] in ns: q['enunciado']=junta(q['enunciado'])
    salva(y,pid,qs,tbs)
# P7249: a frase de abertura do texto das Q7-8 ("O romance A falência... Leia o trecho") ficou colada na alternativa E da Q6
qs,tbs=carrega('2023','P7249'); q6=[q for q in qs if q['numero']==6][0]; E=q6['alternativas'][-1]
m=re.search(r'\s*(O romance \*A falência\*.*)$',E['texto'],re.S)
if m:
    hdr=m.group(1).strip(); E['texto']=E['texto'][:m.start()].rstrip()
    for t in tbs:
        if t['id']=='P7249-T3': t['texto']=t['texto'].replace('para responder às questões **07** e **08**.',hdr+' para responder às questões **07** e **08**.',1)
    salva('2023','P7249',qs,tbs)
tb_sub('2024','P7252','P7252-T3',[('— Mas quem\n\ncomo','— Mas quem  \ncomo')])
qs,tbs=carrega('2024','P7252')
for t in tbs:
    if t['id']=='P7252-T5': t['texto']=junta(t['texto'])
salva('2024','P7252',qs,tbs)
tb_sub('2026','P7259','P7259-T4',[('esquerdo e\n\no pulmão','esquerdo e o pulmão')])
q_junta('2027','P7264',(11,17))
print('ok')
