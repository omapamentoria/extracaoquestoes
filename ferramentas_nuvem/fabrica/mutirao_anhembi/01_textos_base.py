# Anhembi (copia do mutirao_fameca/01_textos_base.py): o texto compartilhado ("Leia ... para responder às questões X a Y") fica depois da alternativa E da questão anterior
# (apos_alternativas) ou colado na alternativa E. Este script DETECTA os casos sozinho, monta o texto-base de verdade
# (textos_base.json), liga às questões X..Y e limpa a questão de origem. Idempotente. Rodar ANTES do roda_lote.py; não usar --reextrai depois.
import json,re,os,copy,glob,sys
R='/home/user/extracaoquestoes'
PIDS=['P6004','P6007','P6009','P6011','P6017','P6020','P6022','P6025','P7036','P6029','P6032']
HDR=re.compile(r'(?:(?:Leia|Considere|Examine|Observe|Read)[^\n]*?quest[õo]es?[^\n]*|\*\*Quest[õo]es[^\n]*|\*\*L[íi]ngua Estrangeira[^\n]*)')
NUM=re.compile(r'quest[õo]es?(?:\s+de(?:\s+n[úu]meros)?)?\s*\**\s*(\d+)\s*\**\s*(?:(?:e|a|à|até|,)\s*\**\s*(\d+)\s*\**)?',re.I)
CASOS={}; REDACAO={}; EXTRA={}; PDFS={}
def ren_img(txt,mp): return re.sub(r'\{\{img:(\d+)\}\}',lambda m:'{{img:%s}}'%mp.get(m.group(1),m.group(1)),txt or '')
for pid in PIDS:
    D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/*/*/{pid}/questoes.json')[0]); qs=json.load(open(D+'/questoes.json')); CASOS[pid]={}
    for q in qs:
        if pid=='P6022' and (q.get('apos_alternativas') or '').strip(): q['apos_alternativas']=re.sub(r'^\*\*\* \* \*\*\*\s*','',q['apos_alternativas'].strip())
        n=int(q['numero']); E=q['alternativas'][-1]['texto'] if q['alternativas'] else ''; apos=(q.get('apos_alternativas') or '').strip()
        m=HDR.search(E) or (HDR.match(apos) if apos else None)
        if not m: continue
        mm=NUM.search(m.group(0))
        if not mm: print('SEM FAIXA',pid,n,m.group(0)[:80]); continue
        lo=int(mm.group(1)); hi=int(mm.group(2) or lo)
        seg=(E[m.start():] if HDR.search(E) else '')+apos
        segtxt=(E[m.start():] if HDR.search(E) else '')+apos
        imgs_tb=set(re.findall(r'\{\{img:(\d+)\}\}',segtxt)); proprias={i for i in re.findall(r'\{\{img:(\d+)\}\}',q['enunciado']+' '.join(a['texto'] for a in q['alternativas'][:-1]))}-imgs_tb
        k_=len(q['fontes'])-len(proprias); ms=list(range(len(q['fontes'])-k_+1,len(q['fontes'])+1)) if (k_>0 and apos) else []
        CASOS[pid][n]=(lo,hi,ms)
    print(pid,CASOS[pid])
for pid in sorted(set(CASOS)|set(REDACAO)):
    D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/*/*/{pid}/questoes.json')[0])
    qs=json.load(open(D+'/questoes.json')); tbf=D+'/textos_base.json'
    tbs=json.load(open(tbf)) if os.path.exists(tbf) else []
    por={q['numero']:q for q in qs}
    for n in REDACAO.get(pid,[]):
        q=por[n]
        if not (q.get('apos_alternativas') or '').strip() and not q.get('_redacao_removida'): continue
        # a proposta de redação (textos 1-3 e figuras) não é questão: some, com as fontes que ela trouxe
        q['apos_alternativas']=''; q['_redacao_removida']=True
        if pid=='P6234':   # as 3 fontes do enunciado são dos Textos 1-3 da redação
            q['enunciado']=re.sub(r'\{\{fonte:\d+\}\}\s*','',q['enunciado']).strip(); q['fontes']=[]
        print(pid,'Q%d: redação removida'%n)
    for n,(lo,hi,mvf) in CASOS.get(pid,{}).items():
        q=por[n]; apos=(q.get('apos_alternativas') or '').strip(); E=q['alternativas'][-1]; seg=''
        m=HDR.search(E['texto'])
        if m: seg=E['texto'][m.start():]; E['texto']=E['texto'][:m.start()].rstrip()
        if apos: seg=(seg+'\n\n'+apos).strip()
        if not seg: continue    # já feito
        # figuras do texto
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
        for (pg,x,y,w,h) in EXTRA.get((pid,n),[]):
            k=len(imgs)+1; nome=f'img/TB_Q{n:03d}_extra{k}.png'; pdf=glob.glob(f'{R}/DRIVE NOVO/Privadas/*SANTA MARCELINA/*/*/{PDFS[pid]}')[0]
            os.system(f'pdftoppm -f {pg} -l {pg} -r 150 -x {x} -y {y} -W {w} -H {h} -png -singlefile "{pdf}" "{D}/{nome[:-4]}"')
            imgs.append({'id':k,'arquivo':nome,'pagina':pg,'bbox':[x,y,w,h]}); seg+='\n\n{{img:%d}}'%k
        # fontes que pertencem ao texto-base
        fontes=[]
        for k in sorted(mvf,reverse=True):
            fontes.insert(0,q['fontes'][k-1]); q['fontes'].pop(k-1)
            q['enunciado']=re.sub(r'\{\{fonte:%d\}\}\s*'%k,'',q['enunciado'])
            for kk in range(k+1,len(q['fontes'])+2): q['enunciado']=q['enunciado'].replace('{{fonte:%d}}'%kk,'{{fonte:%d}}'%(kk-1))
        q['enunciado']=q['enunciado'].strip()
        for j,_ in enumerate(fontes,1): seg+='\n\n{{fonte:%d}}'%j
        q['apos_alternativas']=''; q['alertas']=[a for a in q.get('alertas',[]) if 'depois das alternativas' not in a]
        tid=f'{pid}-T{max([int(x["id"].split("-T")[1]) for x in tbs]+[0])+1}'
        cov=[x for x in range(lo,hi+1) if x in por]
        tbs.append({'id':tid,'texto':seg,'fontes':fontes,'imagens':imgs,'alertas':[],'paginas':q['paginas'],'faixa_questoes':[lo,hi],'questoes':[por[x]['id'] for x in cov],'recortes':[]})
        for x in cov: por[x]['texto_base_id']=tid; por[x]['textos_base_ids']=(por[x].get('textos_base_ids') or [])+[tid]
        print(pid,'Q%d -> %s cobre %d-%d, imgs %d, fontes %d'%(n,tid,lo,hi,len(imgs),len(fontes)))
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(tbf,'w'),ensure_ascii=False,indent=1)

# 2a passada: "{{fonte:k}}" no INÍCIO do enunciado de uma questão coberta por um texto-base é a fonte desse texto: vai para o texto-base.
for pid in PIDS:
    D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/*/*/{pid}/questoes.json')[0]); qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json')); por={q['id']:q for q in qs}
    for t in tbs:
        for qid in t['questoes']:
            q=por[qid]; m=re.match(r'\{\{fonte:(\d+)\}\}\s*',q['enunciado'])
            if not m: continue
            k=int(m.group(1)); f=q['fontes'].pop(k-1); q['enunciado']=q['enunciado'][m.end():]
            for kk in range(k+1,len(q['fontes'])+2): q['enunciado']=q['enunciado'].replace('{{fonte:%d}}'%kk,'{{fonte:%d}}'%(kk-1))
            t['fontes'].append(f); t['texto']=t['texto'].rstrip()+'\n\n{{fonte:%d}}'%len(t['fontes']); print(pid,qid,'fonte movida para',t['id'])
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)

# 3a passada (como o 00_liga_faixas da Santa Marcelina): o extrator liga o texto-base só à primeira questão da faixa; liga a todas.
RX=re.compile(r'quest[õo]es?(?:\s+de(?:\s+n[úu]meros)?)?\s*\**\s*(\d+)\s*\**\s*(?:(e|a|à|até|,)\s*\**\s*(\d+)\s*\**)?',re.I)
for pid in PIDS:
    D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/*/*/{pid}/questoes.json')[0]); qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json')); por={int(q['numero']):q for q in qs}
    for t in tbs:
        m=RX.search(re.sub(r'<[^>]+>','',t['texto'][:400]))
        if not m: continue
        lo=int(m.group(1)); hi=int(m.group(3)) if m.group(3) else lo
        if hi<lo or hi-lo>12: print(pid,t['id'],'FAIXA ESTRANHA',lo,hi); continue
        for n in range(lo,hi+1):
            q=por.get(n)
            if q is None or t['id'] in (q.get('textos_base_ids') or []): continue
            q['textos_base_ids']=(q.get('textos_base_ids') or [])+[t['id']]; q['texto_base_id']=q.get('texto_base_id') or t['id']
            if q['id'] not in t['questoes']: t['questoes'].append(q['id'])
            print(pid,t['id'],'ligado a Q%d'%n)
        t['faixa_ligada']=[lo,hi]
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
