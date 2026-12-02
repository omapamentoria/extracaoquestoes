# Claretiano: o texto compartilhado ("Leia ... para responder às questões X a Y") ficou depois da alternativa E da questão
# anterior (apos_alternativas) ou colado na própria alternativa E. Monta o texto-base de verdade (textos_base.json), liga às
# questões X..Y e limpa a questão de origem. Baseado em mutirao_santa_marcelina/01_textos_base.py. Idempotente; rodar
# ANTES do roda_lote.py (não usar --reextrai depois).
# CASOS: prova -> {questão de origem: (lo, hi, [fontes da origem que pertencem ao texto])}
import json,re,os,copy,glob
R='/home/user/extracaoquestoes'
CASOS={
 'P6042':{1:(2,3,[])},
 'P6045':{1:(2,3,[2]),6:(7,8,[1])},
 'P6048':{4:(5,7,[1])},
 'P6053':{1:(2,9,[1])},
}
HDR=re.compile(r'(?:Leia|Considere|Examine|Observe|Read)[^\n]*?quest[õo]es?[^\n]*')
POEMA=("Leia o poema “É preciso também não ter Filosofia nenhuma”, de Alberto Caeiro, heterônimo de Fernando Pessoa, para responder às questões **03** e **04**.\n\n"
 "Não basta abrir a janela\n\nPara ver os campos e o rio.\n\nNão é bastante não ser cego\n\nPara ver as árvores e as flores.\n\n"
 "É preciso também não ter filosofia nenhuma.\n\nCom filosofia não há árvores: há ideias apenas.\n\nHá só cada um de nós, como uma cave<sup>1</sup>.\n\n"
 "Há só uma janela fechada, e todo o mundo lá fora;\n\nE um sonho do que se poderia ver se ajanela se abrisse,\n\nQue nunca é o que se vê quando se abre a janela.\n\n{{fonte:1}}\n\n<sup>1</sup> cave: fosso, vala.")
def ren_img(txt,mp): return re.sub(r'\{\{img:(\d+)\}\}',lambda m:'{{img:%s}}'%mp.get(m.group(1),m.group(1)),txt or '')
for pid in CASOS:
    D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/*/*/{pid}/questoes.json')[0])
    qs=json.load(open(D+'/questoes.json')); tbf=D+'/textos_base.json'
    tbs=json.load(open(tbf)) if os.path.exists(tbf) else []
    por={q['numero']:q for q in qs}
    def novo_id(): return f'{pid}-T{max([int(x["id"].split("-T")[1]) for x in tbs]+[0])+1}'
    if pid=='P6048' and not any('Caeiro' in t['texto'] for t in tbs):
        # o poema de Caeiro (questões 3-4) não foi extraído (página em duas colunas): texto conferido no PDF (pdftotext da p. 3 + recorte)
        q2,q3,q4=por[2],por[3],por[4]
        q2['alternativas'][-1]['texto']=q2['alternativas'][-1]['texto'].split(' Leia o poema')[0].rstrip(); q2['apos_alternativas']=''
        q3['enunciado']='No poema, o eu lírico'
        q3['alternativas'][0]['texto']='cria uma atmosfera de dúvida sobre a necessidade de se conhecer a Filosofia; ora valorizando o mundo concreto, ora o mundo das ideias.'
        q4['enunciado']='“Não basta <u>abrir a janela</u>\n\nPara ver <u>os campos e o rio.”</u>\n\nNas orações de que fazem parte, os termos sublinhados exercem, respectivamente, função de'
        for q in (q2,q3,q4): q['alertas']=[a for a in q.get('alertas',[]) if 'depois das alternativas' not in a and 'enunciado vazio' not in a]
        tid=novo_id()
        tbs.append({'id':tid,'texto':POEMA,'fontes':['(https://brasilescola.uol.com.br)'],'imagens':[],'alertas':[],'paginas':[3],'faixa_questoes':[3,4],'questoes':[q3['id'],q4['id']],'recortes':[]})
        for x in (q3,q4): x['texto_base_id']=tid; x['textos_base_ids']=(x.get('textos_base_ids') or [])+[tid]
        print(pid,'poema de Caeiro ->',tid)
    for n,(lo,hi,mvf) in CASOS.get(pid,{}).items():
        q=por[n]; apos=(q.get('apos_alternativas') or '').strip(); E=q['alternativas'][-1]; seg=''
        m=HDR.search(E['texto'])
        if m: seg=E['texto'][m.start():]; E['texto']=E['texto'][:m.start()].rstrip()
        if apos: seg=(seg+'\n\n'+apos).strip()
        if not seg: continue    # já feito
        ids=sorted({int(x) for x in re.findall(r'\{\{img:(\d+)\}\}',seg)})
        imgs=[]; mp={}
        for k,i in enumerate([i for i in q['imagens'] if i['id'] in ids],1):
            mp[i['id']]=k; j=copy.deepcopy(i); j['id']=k; imgs.append(j)
        seg=re.sub(r'\{\{img:(\d+)\}\}',lambda m:'{{img:%d}}'%mp[int(m.group(1))],seg)
        fica=[i for i in q['imagens'] if i['id'] not in ids]; nova={str(i['id']):str(k) for k,i in enumerate(fica,1)}
        for i,k in zip(fica,range(1,len(fica)+1)): i['id']=k
        q['imagens']=fica
        q['enunciado']=ren_img(q['enunciado'],nova)
        for a in q['alternativas']: a['texto']=ren_img(a['texto'],nova)
        fontes=[]
        for k in sorted(mvf,reverse=True):
            fontes.insert(0,q['fontes'][k-1]); q['fontes'].pop(k-1)
            q['enunciado']=re.sub(r'\{\{fonte:%d\}\}\s*'%k,'',q['enunciado'])
            for kk in range(k+1,len(q['fontes'])+2): q['enunciado']=q['enunciado'].replace('{{fonte:%d}}'%kk,'{{fonte:%d}}'%(kk-1))
        q['enunciado']=q['enunciado'].strip()
        for j,_ in enumerate(fontes,1): seg+='\n\n{{fonte:%d}}'%j
        q['apos_alternativas']=''; q['alertas']=[a for a in q.get('alertas',[]) if 'depois das alternativas' not in a]
        tid=novo_id()
        cov=[x for x in range(lo,hi+1) if x in por]
        tbs.append({'id':tid,'texto':seg,'fontes':fontes,'imagens':imgs,'alertas':[],'paginas':q['paginas'],'faixa_questoes':[lo,hi],'questoes':[por[x]['id'] for x in cov],'recortes':[]})
        for x in cov: por[x]['texto_base_id']=tid; por[x]['textos_base_ids']=(por[x].get('textos_base_ids') or [])+[tid]
        print(pid,'Q%d -> %s cobre %d-%d, imgs %d, fontes %d'%(n,tid,lo,hi,len(imgs),len(fontes)))
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(tbf,'w'),ensure_ascii=False,indent=1)
# P6053: quebras de linha com hífen no conto "Um apólogo" (conferido no PDF: en-rolada, pa-pel são palavras partidas no fim da linha)
D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/*/*/P6053/questoes.json')[0]); tbs=json.load(open(D+'/textos_base.json')); qs=json.load(open(D+'/questoes.json'))
for t in tbs:
    t['texto']=t['texto'].replace('en-\n\nrolada','enrolada').replace('pa-\n\npel','papel')
for q in qs:
    if q['numero']==1: q['alertas']=[a for a in q.get('alertas',[]) if 'hífen' not in a]
json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1); json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1)
# P6045: itálico partido no título do romance (Memórias de um sargento de milícias)
D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/*/*/P6045/questoes.json')[0]); tbs=json.load(open(D+'/textos_base.json'))
import re as _re
for t in tbs: t['texto']=_re.sub(r'\*Memórias de um sargento de\*\s*\*milícias\*','*Memórias de um sargento de milícias*',t['texto'])
json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
