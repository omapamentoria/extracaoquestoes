#!/usr/bin/env python3
# UERJ: o texto-base compartilhado fica depois da última alternativa da questão anterior (apos_alternativas). Este script
# (idempotente; rodar depois do uerj_prepara.py e ANTES do roda_lote.py, sem --reextrai) faz:
#  1. tira o resto do cabeçalho do começo do enunciado ("Questão41 ", "**QUESTÃO**02 ", "<sup>Questão</sup>");
#  2. apos curto que continua a frase da questão seguinte (primeira letra minúscula) volta para o começo dela;
#  3. apos longo = texto-base: liga às questões da faixa citada no cabeçalho ("QUESTÕES 35 A 37"), ou às questões seguintes do
#     mesmo idioma (bloco de língua estrangeira), ou às seguintes que citam o texto ("(l. n)", "texto", ...) (heurística; relatório no stdout);
#  4. a tabela periódica no fim da prova ("1 2 3 4 5 6 7 8 9 ...") sai da questão 60.
# Uso: uerj_textos.py PID...
import json,re,sys,os,glob,copy
R='/home/user/extracaoquestoes'; sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
HDR=re.compile(r'(?i)quest[õo]es?\s*\**\s*(\d+)\s*\**\s*(?:(?:e|a|à|até|,|-)\s*\**\s*(\d+))?')
PREF=re.compile(r'^(?:<sup>\s*)?\**\s*quest[ãa]o\s*\**(?:</sup>)?\s*\**\s*0*\d{0,3}\s*\**\s*',re.I)
CITA=re.compile(r'\(l\.|\bl\.\s*\d|texto|trecho|verso|poema|narrador|autor|conto|cr[ôo]nica|cartum|tirinha|charge|imagem|letra|can[çc][ãa]o|text|texto|lines?\b|\bligne|\blínea|\bfragment',re.I)
def limpa(e): 
    e2=PREF.sub('',e,1) if re.match(r'(?:<sup>\s*)?\**\s*quest[ãa]o',e,re.I) else e
    return e2.lstrip()
for pid in sys.argv[1:]:
    c=CAT[pid]; D=f"{R}/_banco/questoes/{c['vestibular']}/{c['ano']}/{pid}"; qs=json.load(open(D+'/questoes.json')); tbf=D+'/textos_base.json'
    tbs=json.load(open(tbf)) if os.path.exists(tbf) else []
    for q in qs: q['enunciado']=limpa(q['enunciado'])
    for i,q in enumerate(qs):
        apos=(q.get('apos_alternativas') or '').strip()
        if not apos: continue
        nx=qs[i+1] if i+1<len(qs) else None
        if nx is None:
            if re.match(r'^1 2 3 4 5',apos): q['apos_alternativas']=''; q['alertas']=[a for a in q.get('alertas',[]) if 'depois das alternativas' not in a]; print(pid,q['id'],'tabela periódica final removida')
            else: print(pid,q['id'],'APOS NO FIM sem destino',repr(apos[:60]))
            continue
        if len(apos)<250 and nx['enunciado'][:1].islower():
            nx['enunciado']=apos+' '+nx['enunciado']; q['apos_alternativas']=''; q['alertas']=[a for a in q.get('alertas',[]) if 'depois das alternativas' not in a]; print(pid,q['id'],'continuação ->',nx['id']); continue
        # continuação do texto-base da própria questão (o texto corre por várias páginas, entre as questões): junta ao texto-base já ligado
        if q.get('texto_base_id') and re.match(r'(?s)\s*(\*\*\*|[a-zà-ú])',apos) and not re.match(r'(?is)\s*(utilize|com base|as quest)',apos):
            tb=[t for t in tbs if t['id']==q['texto_base_id']][0]
            ids_=sorted({int(k) for k in re.findall(r'\{\{img:(\d+)\}\}',apos)})
            if not ids_ and '{{fonte:' not in apos:
                tb['texto']=tb['texto'].rstrip()+'\n\n'+apos; q['apos_alternativas']=''; q['alertas']=[a_ for a_ in q.get('alertas',[]) if 'depois das alternativas' not in a_]
                print(pid,q['id'],'continuação do texto-base',tb['id']); continue
        # faixa
        m=HDR.search(apos.split('\n\n')[0]) if re.match(r'(?i)[\W]*(utilize|as quest|leia|releia|para responder|a partir|considere|observe)',apos) else None
        if m and m.group(1): 
            lo=int(m.group(1)); hi=int(m.group(2) or lo); alvo=[x for x in qs[i+1:] if lo<=x['numero']<=hi and x.get('idioma')==nx.get('idioma')]; how='cabeçalho %d-%d'%(lo,hi)
        elif nx.get('idioma'):
            alvo=[]; 
            for x in qs[i+1:]:
                if x.get('idioma')==nx['idioma']: alvo.append(x)
                else: break
            how='bloco '+nx['idioma']
        else:
            alvo=[nx]; how='heurística'
            for x in qs[i+2:]:
                if x.get('idioma') or x.get('apos_alternativas','').strip() and len(x['apos_alternativas'])>250: break
                if CITA.search(x['enunciado']) and not re.match(r'(?i)(observe|considere)',x['enunciado']): alvo.append(x)
                else: break
        # imagens e fontes do apos
        ids=sorted({int(k) for k in re.findall(r'\{\{img:(\d+)\}\}',apos)}); fids=sorted({int(k) for k in re.findall(r'\{\{fonte:(\d+)\}\}',apos)})
        mov=[im for im in q['imagens'] if im['id'] in ids]; keep=[im for im in q['imagens'] if im['id'] not in ids]
        mp={}; imgs=[]
        for k,im in enumerate(mov,1): mp[im['id']]=k; j=copy.deepcopy(im); j['id']=k; imgs.append(j)
        body=re.sub(r'\{\{img:(\d+)\}\}',lambda m_:'{{img:%d}}'%mp[int(m_.group(1))],apos)
        # renumera as imagens que ficam na questão
        mk={im['id']:k for k,im in enumerate(keep,1)}
        for im in keep: im['id']=mk[im['id']]
        def ren(t): return re.sub(r'\{\{img:(\d+)\}\}',lambda m_:'{{img:%d}}'%mk.get(int(m_.group(1)),int(m_.group(1))) if int(m_.group(1)) in mk else m_.group(0),t)
        # (ids do enunciado/alternativas eram >= que os movidos? so renumera se mudou)
        q['imagens']=keep
        if any(k!=v for k,v in mk.items()):
            q['enunciado']=ren(q['enunciado']); 
            for a in q['alternativas']: a['texto']=ren(a['texto'])
        fontes=[]; fm={}
        for k,fi in enumerate(fids,1): fm[fi]=k; fontes.append(q['fontes'][fi-1])
        body=re.sub(r'\{\{fonte:(\d+)\}\}',lambda m_:'{{fonte:%d}}'%fm[int(m_.group(1))],body)
        if fids:
            rest=[f for k,f in enumerate(q['fontes'],1) if k not in fm]; rm={k:n for n,k in enumerate([k for k in range(1,len(q['fontes'])+1) if k not in fm],1)}
            q['fontes']=rest
            q['enunciado']=re.sub(r'\{\{fonte:(\d+)\}\}',lambda m_:'{{fonte:%d}}'%rm[int(m_.group(1))] if int(m_.group(1)) in rm else '',q['enunciado'])
        q['apos_alternativas']=''; q['alertas']=[a for a in q.get('alertas',[]) if 'depois das alternativas' not in a]
        tid=f'{pid}-T{max([int(x["id"].split("-T")[1]) for x in tbs]+[0])+1}'
        tbs.append({'id':tid,'texto':body,'fontes':fontes,'imagens':imgs,'alertas':[],'paginas':q['paginas'],'faixa_questoes':[min(x['numero'] for x in alvo),max(x['numero'] for x in alvo)],'questoes':[x['id'] for x in alvo],'recortes':[]})
        for x in alvo: x['texto_base_id']=tid; x['textos_base_ids']=(x.get('textos_base_ids') or [])+[tid]
        print(pid,q['id'],'->',tid,how,'cobre',[x['id'][-8:] for x in alvo],'|',repr(apos[:40]))
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(tbf,'w'),ensure_ascii=False,indent=1)
