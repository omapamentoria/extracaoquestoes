# Dia 2 (P9712 P9720 P9724 P9728 P9732 P9736): textos-base. (1) acentos soltos nos textos-base de 2023 (acentos.py); (2) tira o titulo "PROVA DE GEOGRAFIA ..." que o
# extrator tratou como texto-base; (3) a proposta de redacao deixa de ser texto-base (e o "Texto I" de ingles, que veio colado nela, vira texto-base proprio);
# (4) o texto-base e ligado a TODAS as questoes da faixa escrita no cabecalho ("Questoes 48 a 51", "questoes de 31 a 33"). Idempotente; rodar antes do roda_lote (sem --reextrai).
import json,re,glob,os,subprocess,sys
R='/home/user/extracaoquestoes'; sys.path[:0]=[R+'/ferramentas_nuvem/fabrica/mutirao_urca',R+'/ferramentas_nuvem/enem']
import acentos,hif; from catalogo import CAT
RX=re.compile(r'quest[õo]es?(?:\s+de)?\s*(\d+)\s*(?:(e|a|à)\s*(\d+))?',re.I)
MANUAL={'P9732':{'P9732-T1':(31,39)}}   # "Leia o texto a seguir e responda às questões." sem faixa: as questoes 31-39 citam o texto (conferido nos enunciados)
for pid in ['P9712','P9720','P9724','P9728','P9732','P9736']:
    D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/URCA/*/{pid}/questoes.json')[0]); qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json')); por={int(q['numero']):q for q in qs}
    nao=D+'/textos_nao_ligados.json'; nl=json.load(open(nao)) if os.path.exists(nao) else []
    pdf=R+'/'+CAT[pid]['caminho']; Tsk=acentos.skel(re.sub(r'\s+',' ',subprocess.run(['pdftotext',pdf,'-'],capture_output=True,text=True).stdout))
    Dic=acentos.dicionario(pdf)[0] if pid in ('P9732','P9736') else None
    novos=[]
    for t in tbs:
        tx=t['texto']
        if Dic is not None:
            tx,falhas,_=acentos.aplica(tx,Dic)
            if falhas: print(pid,t['id'],'FALHA acento',falhas)
        pl=re.sub(r'[*_]|</?u>','',tx).strip()
        if re.fullmatch(r'PROVA DE [^\n]{0,60}',pl): print(pid,t['id'],'titulo de prova removido'); continue
        m=re.search(r'PROVA DE INGL[ÊE]S[^\n]*\n+',tx)
        if re.match(r'(PROPOSTA DE REDA|PROVA DE REDA|REDA[ÇC][ÃA]O)',pl,re.I):
            if m and m.end()<len(tx): tx=tx[m.end():].strip(); print(pid,t['id'],'redação removida; fica o texto de inglês')
            else: print(pid,t['id'],'redação removida'); continue
        tx=re.sub(r'^(\*\*)?PROVA DE [^\n]*\n+','',tx).strip()
        # hifen de quebra de linha: so se a palavra junta existe no PDF e a com hifen nao
        pares=[]
        for tok in sorted(set(re.findall(r'[A-Za-zÀ-ÿ]+-[a-zà-ÿ]+',tx))):
            a=acentos.skel(tok)
            if a in Tsk: continue
            if a.replace('-','') in Tsk:
                if hif.junta(tok): pares.append((tok,tok.replace('-',''))); tx=tx.replace(tok,tok.replace('-',''))
            else: print(pid,t['id'],'? hifen',tok)
        if pares: print(pid,t['id'],'hifens desfeitos:',pares)
        t=dict(t,texto=tx)
        # imagens e fontes: ficam so as citadas no texto ({{img:N}}, {{fonte:N}}), renumeradas (a redacao tirada levou as dela)
        for campo,mk in (('imagens','img'),('fontes','fonte')):
            ref=sorted({int(k) for k in re.findall(r'\{\{%s:(\d+)\}\}'%mk,tx)}); lst=t.get(campo) or []
            if [k for k in ref]!=list(range(1,len(ref)+1)) or len(lst)!=len(ref):
                nv={k:j for j,k in enumerate(ref,1)}; t[campo]=[lst[k-1] for k in ref if k-1<len(lst)]
                t['texto']=re.sub(r'\{\{%s:(\d+)\}\}'%mk,lambda m:'{{%s:%d}}'%(mk,nv[int(m.group(1))]),t['texto'])
        novos.append(t)
    # religa pela faixa do cabecalho
    for q in qs: q['textos_base_ids']=[]; q['texto_base_id']=None
    for t in novos:
        lo_hi=MANUAL.get(pid,{}).get(t['id'])
        if lo_hi is None:
            m=RX.search(re.sub(r'<[^>]+>|\*','',t['texto'][:300]))
            if not m: print(pid,t['id'],'SEM FAIXA:',repr(t['texto'][:80])); lo_hi=None
            else: lo_hi=(int(m.group(1)),int(m.group(3) or m.group(1)))
        if lo_hi is None: t['questoes']=[]; continue
        t['faixa_questoes']=list(lo_hi); t['questoes']=[por[n]['id'] for n in range(lo_hi[0],lo_hi[1]+1) if n in por]
        for n in range(lo_hi[0],lo_hi[1]+1):
            if n in por: por[n]['textos_base_ids'].append(t['id']); por[n]['texto_base_id']=por[n]['texto_base_id'] or t['id']
        print(pid,t['id'],'-> questões',lo_hi,len(t['texto']),'car.')
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(novos,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
