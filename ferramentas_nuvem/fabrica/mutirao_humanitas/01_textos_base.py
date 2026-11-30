# Humanitas (modelo: Santa Marcelina): o texto compartilhado ("Leia ... para responder às questões X a Y") fica depois da alternativa E da
# questão anterior (apos_alternativas) ou colado na própria alternativa E. Este script monta o texto-base de verdade
# (textos_base.json), liga às questões X..Y e limpa a questão de origem. Idempotente (rodar ANTES do roda_lote.py; não usar --reextrai depois).
# CASOS: prova -> {questao_de_origem: (lo, hi, [fontes_da_origem_que_pertencem_ao_texto])}
# REDACAO: questões cujo apos_alternativas é só a proposta de redação (fora do banco): é apagada, com as fontes/figuras dela.
import json,re,os,copy,glob
R='/home/user/extracaoquestoes'
CASOS={
 'P6444':{6:(7,8,[])},
 'P6446':{8:(9,10,[])},
 'P6461':{7:(8,10,[1])},
 'P6464':{5:(6,8,[1])},
 'P6491':{3:(4,6,[])},
}
# Figura do texto-base que o extrator descartou: recorte feito a mão (mutirao_humanitas/recorta.py) guardado em correcoes/humanitas_img/
EXTRA={('P6491',3):['P6491_TB3_charge.png']}
REDACAO={}
HDR=re.compile(r'(?:Leia|Considere|Examine|Observe|Read)[^\n]*?quest[õo]es?[^\n]*')
PDFS={'P6170':'FASM_2015.pdf'}
def ren_img(txt,mp): return re.sub(r'\{\{img:(\d+)\}\}',lambda m:'{{img:%s}}'%mp.get(m.group(1),m.group(1)),txt or '')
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
        for arq in EXTRA.get((pid,n),[]):
            k=len(imgs)+1; nome=f'img/TB_Q{n:03d}_extra{k}.png'; os.makedirs(D+'/img',exist_ok=True)
            import shutil; shutil.copy(f'{R}/ferramentas_nuvem/fabrica/correcoes/humanitas_img/{arq}',f'{D}/{nome}')
            imgs.append({'id':k,'arquivo':nome,'pagina':0,'bbox':[]}); seg+='\n\n{{img:%d}}'%k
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
# Ajustes de forma dos textos-base montados acima (idempotente): cabeçalho separado do texto; primeira estrofe do soneto de Camões com os versos em linhas
AJ={('P6461','P6461-T4'):[(r'(às questões de \*\*08\*\* a \*\*10\*\*\.) (?=Oh!)',r'\1\n\n'),
   ('Oh! Como se me alonga de ano em ano A peregrinação cansada minha! Como se encurta e como ao fim caminha Este meu breve e vão discurso humano!','Oh! Como se me alonga de ano em ano  \nA peregrinação cansada minha!  \nComo se encurta e como ao fim caminha  \nEste meu breve e vão discurso humano!')],
  ('P6464','P6464-T5'):[(r'(às questões de \*\*06\*\* a \*\*08\*\*\.) (?=Não possu)',r'\1\n\n')]}
for (pid,tid),regras in AJ.items():
    D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/*/*/{pid}/questoes.json')[0]); tbf=D+'/textos_base.json'; tbs=json.load(open(tbf))
    for t in tbs:
        if t['id']==tid:
            for a,b in regras:
                t['texto']=re.sub(a,b,t['texto']) if a.startswith('(') else t['texto'].replace(a,b)
    json.dump(tbs,open(tbf,'w'),ensure_ascii=False,indent=1)
